# Devirtualized pseudocode — chain driver_140497310

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497310` |
| seed | `0x2f0efed84e42f15e` |
| insns_emulated | `4000` |
| expected_insns | `2078` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25450` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1964 |
| raw mem_writes | 5515 |
| stmts after lifting | 3913 |
| constant-only writes before fold | 1942 |
| constant-only writes after fold  | 1942 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1345 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25452
```

## CSE common sub-expressions

```
    t1 = (v3373 - v3300)
    t2 = (v3409 + v3388)
    t3 = (v3424 + v3416)
    t4 = (v3467 - v3461)
    t5 = (v3304 - v3375)
    t6 = (v3517 - v3497)
    t7 = (v3605 + v3525)
    t8 = (v3461 + v3300)
    t9 = (v3683 + v3685)
   t10 = (v3497 + v3388)
   t11 = (v3954 - v3461)
   t12 = (v3962 + v3977)
   t13 = (v3994 - v3685)
   t14 = (v4010 + v4002)
   t15 = (v4435 ^ v4433)
   t16 = (v4439 * v4433)
   t17 = (v4450 >> 0x3c)
   t18 = (v4476 >> 0x34)
   t19 = zext<?>(v4487)
   t20 = (v4480 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t21 = (v4490 ^ v4446)
   t22 = (v4497 * v4433)
   t23 = (v4510 ^ v4508)
   t24 = (v4512 * v4508)
   t25 = (v4523 >> 0x3c)
   t26 = (v4532 >> 0x34)
   t27 = zext<?>(v4543)
   t28 = (v4536 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t29 = (v4546 ^ v4519)
   t30 = (v4553 * v4508)
   t31 = (v4504 ^ v4560)
   t32 = (v4571 + v4564)
   t33 = (v4594 ^ v4592)
   t34 = (v4598 * v4592)
   t35 = (v4609 >> 0x3c)
   t36 = (v4618 >> 0x34)
   t37 = zext<?>(v4629)
   t38 = (v4622 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t39 = (v4632 ^ v4605)
   t40 = (v4639 * v4592)
   t41 = (v4646 ^ v4560)
   t42 = (v4657 ^ v4650)
   t43 = (v4668 ^ v4666)
   t44 = (v4683 * v4666)
   t45 = (v4694 >> 0x3c)
   t46 = (v4703 >> 0x34)
   t47 = zext<?>(v4714)
   t48 = (v4707 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t49 = (v4717 ^ v4690)
   t50 = (v4724 * v4666)
   t51 = (v4731 ^ v4560)
   t52 = (v4742 ^ v4735)
   t53 = (v4744 | v4659)
   t54 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t55 = (v4891 ^ v4889)
   t56 = (v4893 * v4889)
   t57 = (v4904 >> 0x3c)
   t58 = (v4913 >> 0x34)
   t59 = zext<?>(v4924)
   t60 = (v4917 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
   t61 = (v4927 ^ v4900)
   t62 = (v4947 * v4889)
   t63 = (v4954 ^ v4560)
   t64 = concat(0x0, ((v4973 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4979)
   t66 = (v5220 * v4987)
   t67 = (v5248 - v5222)
   t68 = (v5258 + v5222)
   t69 = (v5449 - v5456)
   t70 = (v5472 + v5464)
   t71 = (v5578 - v5532)
   t72 = (v5551 - v5532)
   t73 = (v5607 - v5590)
   t74 = (v5669 + v5615)
   t75 = (v5716 + v5532)
   t76 = (v5697 - v5532)
   t77 = (v5726 - v5590)
   t78 = (v5761 - v5718)
   t79 = (v5742 - v5773)
   t80 = (v5787 + v5779)
   t81 = (v5718 + v4771)
   t82 = (v5797 + v5773)
   t83 = (v5813 + v5805)
   t84 = (v5815 + v5843)
   t85 = (v5868 + v5875)
   t86 = (v4784 - v5877)
   t87 = (v5885 + v5893)
   t88 = (v5903 * v5895)
   t89 = (v5877 + v5905)
   t90 = (v5893 - v5909)
   t91 = (v5905 + v5929)
   t92 = (v5895 - v5933)
   t93 = (v6014 + v5875)
   t94 = (v6016 + v6007)
   t95 = (v6040 & v5986)
   t96 = (v6042 + v5917)
   t97 = (v6032 - v5929)
   t98 = (v6049 - v5929)
   t99 = (v5929 + v5909)
  t100 = (v6057 - v6092)
  t101 = (v6065 - v6092)
  t102 = (v5967 - v6092)
  t103 = (v6073 + v6092)
  t104 = (v6153 - v6180)
  t105 = (v6161 + v6180)
  t106 = (v6200 + v6192)
  t107 = (v6202 + v6212)
  t108 = (v6258 - v6256)
  t109 = (v6270 * v6260)
  t110 = (v6256 + v6272)
  t111 = (v6284 - v6276)
  t112 = (v6248 + v6286)
  t113 = (v6272 + v6304)
  t114 = (v6260 - v6308)
  t115 = (v4812 - v6276)
  t116 = (v6341 - v6304)
  t117 = (v6024 >> 0x29)
  t118 = (v6349 - v6326)
  t119 = (v6374 - v6276)
  t120 = (v6393 - v6304)
  t121 = (v6401 - v6326)
  t122 = (v6304 + v6276)
  t123 = (v6316 - v6425)
  t124 = (v6433 + v6425)
  t125 = (v6441 - v6457)
  t126 = (v6449 + v6457)
  t127 = (v6469 + v6477)
  t128 = (v6509 - v6491)
  t129 = (v6530 | v6268)
  t130 = (v6532 | v6096)
  t131 = (v6511 + v6546)
  t132 = (v6539 * v6548)
  t133 = zext<?>(v6560)
  t134 = zext<?>(v6568)
  t135 = zext<?>(v6594)
  t136 = (v6627 >> 0x18)
  t137 = zext<?>(v6636)
  t138 = zext<?>(v6639)
  t139 = concat(0x0, (((~(v6656) & ~(v6660)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v6673) & ~(v6677)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6681)
  t142 = zext<?>(v6692)
  t143 = zext<?>(v6701)
  t144 = (v6702 << 0x18)
  t145 = zext<?>(v6728)
  t146 = zext<?>(v6736)
  t147 = (v6762 >> 0x30)
  t148 = zext<?>(v6782)
  t149 = concat(0x0, (((~(v6806) & ~(v6810)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6823)
  t151 = zext<?>(v6832)
  t152 = zext<?>(v6843)
  t153 = concat(0x0, ((v6866 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6870)
  t155 = zext<?>(v6878)
  t156 = concat(0x0, (((~(v6895) & ~(v6899)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6903)
  t158 = zext<?>(v6912)
  t159 = zext<?>(v6921)
  t160 = zext<?>(v6932)
  t161 = concat(0x0, ((v6953 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6996)
  t163 = zext<?>(v7004)
  t164 = zext<?>(v7012)
  t165 = zext<?>(v7023)
  t166 = zext<?>(v7032)
  t167 = zext<?>(v7041)
  t168 = (v7052 & v6719)
  t169 = (v7050 << 0x30)
  t170 = (v7054 + v7061)
  t171 = (v6546 - v6550)
  t172 = (v7076 + v6511)
  t173 = (v7084 - v7094)
  t174 = (v6550 + v7094)
  t175 = (v7068 + v7096)
  t176 = (v7144 - v7162)
  t177 = (v7152 + v7162)
  t178 = (v7182 + v7174)
  t179 = (v7184 + v7194)
  t180 = (v7366 - v7368)
  t181 = (v7378 * v7380)
  t182 = (v7386 * v7380)
  t183 = (v7380 * v7370)
  t184 = (v7368 + v7392)
  t185 = (v7221 - v7396)
  t186 = (v7412 + v7404)
  t187 = (v7392 + v7424)
  t188 = (v7370 - v7428)
  t189 = -(v7396)
  t190 = (v7450 - v7424)
  t191 = (v7458 - v7446)
  t192 = (v7478 - v7396)
  t193 = (v7480 - v7424)
  t194 = (v7488 - v7446)
  t195 = (v7424 + v7396)
  t196 = (v7528 - v7512)
  t197 = (v7520 + v7512)
  t198 = (v7530 - v7546)
  t199 = (v7538 + v7546)
  t200 = (v7558 + v7566)
  t201 = (v7740 + v7388)
  t202 = (v7388 - v7750)
  t203 = (v7762 + v7754)
  t204 = (v7784 + v7776)
  t205 = (v7776 - v7794)
  t206 = (v7806 + v7798)
  t207 = (v7828 + v7820)
  t208 = (v7820 - v7838)
  t209 = (v7850 + v7842)
  t210 = (v7382 + v2792)
  t211 = (v7864 + v7750)
  t212 = (v7880 + v7794)
  t213 = (v7896 + v7838)
  t214 = (v7904 + v7860)
  t215 = (v7920 + v7912)
  t216 = (v7922 + v5847)
  t217 = (v8001 * v7986)
  t218 = zext<?>(v8009)
  t219 = zext<?>(v8012)
  t220 = zext<?>(v8022)
  t221 = zext<?>(v8025)
  t222 = (v8033 >> 0x1c)
  t223 = zext<?>(v8042)
  t224 = zext<?>(v8045)
  t225 = concat(0x0, ((v8069 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v8077)
  t227 = (v8080 << 0x1c)
  t228 = (v8026 | v8082)
  t229 = (v8096 >> 0x38)
  t230 = concat(extract<63:8>(v8078), ((v8121 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, (((v8069 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((v8069 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8109)))
  t233 = zext<?>(v8141)
  t234 = (v8142 << 0x38)
  t235 = (v8089 & v8151)
  t236 = (v8153 | v8144)
  t237 = (v8269 - v8265)
  t238 = (v8279 - v8256)
  t239 = (v8289 + v8281)
  t240 = (v8256 + v8265)
  t241 = (v8314 + v8310)
  t242 = (v8343 - v8160)
  t243 = zext<?>(v8368)
  t244 = zext<?>(v8373)
  t245 = zext<?>(v8389)
  t246 = (v8390 << 0x1c)
  t247 = (v8374 | v8400)
  t248 = zext<?>(v8414)
  t249 = concat(extract<63:8>(v8109), (extract<7:0>(v8109) + zext<?>(v8424)))
  t250 = zext<?>(v8439)
  t251 = (v8440 << 0x38)
  t252 = (v8407 & v8449)
  t253 = (v8451 | v8442)
  t254 = (v8474 - v8467)
  t255 = (v8484 + v8476)
  t256 = (v8467 + v8322)
  t257 = (v8498 + v8494)
  t258 = (v8267 - v8458)
  t259 = (v8271 - v8819)
  t260 = (v8834 + v8826)
  t261 = (v8819 + v8322)
  t262 = (v8848 + v8844)
  t263 = (v10279 ^ v10275)
  t264 = (v10281 * v10275)
  t265 = (v10292 >> 0x3c)
  t266 = (v10318 >> 0x6)
  t267 = zext<?>(v10329)
  t268 = (v10322 >> (zext<64>(extract<7:0>(v10294)) & 0x3f))
  t269 = (v10332 ^ v10288)
  t270 = (v10351 * v10275)
  t271 = (v10364 ^ v10362)
  t272 = (v10366 * v10362)
  t273 = (v10377 >> 0x3c)
  t274 = (v10386 >> 0x6)
  t275 = zext<?>(v10397)
  t276 = (v10390 >> (zext<64>(extract<7:0>(v10379)) & 0x3f))
  t277 = (v10400 ^ v10373)
  t278 = (v10407 * v10362)
  t279 = (v10414 ^ v10358)
  t280 = (v10425 ^ v10418)
  t281 = (v10436 ^ v10434)
  t282 = (v10440 * v10434)
  t283 = (v10451 >> 0x3c)
  t284 = (v10460 >> 0x6)
  t285 = zext<?>(v10471)
  t286 = (v10464 >> (zext<64>(extract<7:0>(v10453)) & 0x3f))
  t287 = (v10474 ^ v10447)
  t288 = (v10481 * v10434)
  t289 = (v10488 ^ v10358)
  t290 = (v10499 ^ v10492)
  t291 = (v10501 | v10427)
  t292 = concat(0x0, ((v10555 == 1) ? 0x1 : 0x0))
  t293 = (v10561 ^ v10559)
  t294 = (v10563 * v10559)
  t295 = (v10574 >> 0x3c)
  t296 = (v10583 >> 0x6)
  t297 = zext<?>(v10594)
  t298 = (v10587 >> (zext<64>(extract<7:0>(v10576)) & 0x3f))
  t299 = concat(0x0, (((v10555 == 1) ? 0x1 : 0x0) & 0x1))
  t300 = (v10597 ^ v10570)
  t301 = (v10622 * v10559)
  t302 = (v10629 ^ v10358)
  t303 = concat(0x0, ((v10655 == 1) ? 0x1 : 0x0))
  t304 = (v10663 ^ v10661)
  t305 = (v10665 * v10661)
  t306 = (v10676 >> 0x3c)
  t307 = (v10685 >> 0x6)
  t308 = zext<?>(v10696)
  t309 = (v10689 >> (zext<64>(extract<7:0>(v10678)) & 0x3f))
  t310 = zext<?>(v10707)
  t311 = zext<?>(v10710)
  t312 = (v10699 ^ v10672)
  t313 = (v10729 * v10661)
  t314 = (v10736 ^ v10358)
  t315 = (v10740 - v10343)
  t316 = (v10747 - v10548)
  t317 = (v10787 + v10766)
  t318 = (v10801 ^ v10797)
  t319 = (v10803 * v10797)
  t320 = (v10814 >> 0x3c)
  t321 = (v10851 >> 0x20)
  t322 = zext<?>(v10862)
  t323 = (v10855 >> (zext<64>(extract<7:0>(v10816)) & 0x3f))
  t324 = (v10865 ^ v10810)
  t325 = (v10872 * v10797)
  t326 = (v10885 ^ v10883)
  t327 = (v10889 * v10883)
  t328 = (v10900 >> 0x3c)
  t329 = (v10909 >> 0x20)
  t330 = zext<?>(v10920)
  t331 = (v10913 >> (zext<64>(extract<7:0>(v10902)) & 0x3f))
  t332 = (v10923 ^ v10896)
  t333 = (v10930 * v10883)
  t334 = (v10937 ^ v10879)
  t335 = (v10948 ^ v10941)
  t336 = (v10959 ^ v10957)
  t337 = (v10963 * v10957)
  t338 = (v10974 >> 0x3c)
  t339 = (v10983 >> 0x20)
  t340 = zext<?>(v10994)
  t341 = (v10987 >> (zext<64>(extract<7:0>(v10976)) & 0x3f))
  t342 = (v10997 ^ v10970)
  t343 = (v11004 * v10957)
  t344 = (v11011 ^ v10879)
  t345 = (v11022 ^ v11015)
  t346 = (v10789 * v10711)
  t347 = (v10774 + v11031)
  t348 = (v11046 + v10343)
  t349 = (v11056 - v11048)
  t350 = (v11024 | v10950)
  t351 = concat(extract<63:8>(v10950), ((v11088 == 1) ? 0x1 : 0x0))
  t352 = (v11117 ^ v11115)
  t353 = (v11119 * v11115)
  t354 = (v11130 >> 0x3c)
  t355 = (v11139 >> 0x20)
  t356 = zext<?>(v11150)
  t357 = (v11143 >> (zext<64>(extract<7:0>(v11132)) & 0x3f))
  t358 = concat(extract<63:8>(v10950), (((v11088 == 1) ? 0x1 : 0x0) & 0x1))
  t359 = (v11153 ^ v11126)
  t360 = (v11184 * v11115)
  t361 = (v11191 ^ v10879)
  t362 = concat(0x0, ((v11217 == 1) ? 0x1 : 0x0))
  t363 = (v11227 ^ v11223)
  t364 = (v11229 * v11223)
  t365 = (v11240 >> 0x3c)
  t366 = (v11249 >> 0x20)
  t367 = zext<?>(v11260)
  t368 = (v11253 >> (zext<64>(extract<7:0>(v11242)) & 0x3f))
  t369 = zext<?>(v11271)
  t370 = zext<?>(v11274)
  t371 = (v11263 ^ v11236)
  t372 = (v11282 * v11223)
  t373 = (v11289 ^ v10879)
  t374 = (v11293 - v10343)
  t375 = (v11300 - v10548)
  t376 = (v11308 - v11031)
  t377 = (v11316 - v11079)
  t378 = (v11332 + v11324)
  t379 = (v11048 + v9516)
  t380 = (v11342 + v11079)
  t381 = (v11358 + v11350)
  t382 = (v11334 * v11275)
  t383 = (v11360 + v11368)
  t384 = -(v11395)
  t385 = (v11463 * v11395)
  t386 = -(v11459)
  t387 = (v11465 + v11469)
  t388 = (v11500 - v11395)
  t389 = (v11493 + v8322)
  t390 = (v11510 + v11502)
  t391 = (v11560 + v11526)
  t392 = (v11578 + v11459)
  t393 = (v11618 | v10531)
  t394 = (v11562 * v11620)
  t395 = (v11594 - v11627)
  t396 = (v11602 - v11627)
  t397 = (v11610 + v11627)
  t398 = (v11652 - v11670)
  t399 = (v11660 + v11670)
  t400 = (v11674 * v11372)
  t401 = (v11682 + v11701)
  t402 = (v11726 - v11724)
  t403 = concat(extract<63:8>(v11701), 0x6e)
  t404 = (v11800 - v11724)
  t405 = (v11810 * v11631)
  t406 = (v11724 + v11822)
  t407 = (v11838 - v11822)
  t408 = -(v11822)
  t409 = (v11830 + v11856)
  t410 = (v11840 - v11856)
  t411 = (v11868 * v11372)
  t412 = (v11876 + v11860)
  t413 = zext<?>(v11903)
  t414 = zext<?>(v11911)
  t415 = zext<?>(v11924)
  t416 = zext<?>(v11929)
  t417 = zext<?>(v11937)
  t418 = (v11952 >> 0x1c)
  t419 = zext<?>(v11961)
  t420 = zext<?>(v11964)
  t421 = zext<?>(v11983)
  t422 = zext<?>(v11986)
  t423 = concat(0x0, (((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0))
  t424 = zext<?>(v12038)
  t425 = zext<?>(v12054)
  t426 = zext<?>(v12063)
  t427 = (v12055 << 0x1c)
  t428 = (v12085 >> 0x38)
  t429 = concat(0x0, extract<7:0>(v12087))
  t430 = concat(extract<63:8>(v11965), 0x0)
  t431 = concat(extract<63:8>(v12039), (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v12197)
  t433 = zext<?>(v12206)
  t434 = concat(extract<63:8>(v12207), ((v12220 == 1) ? 0x1 : 0x0))
  t435 = concat(0x0, ((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)))
  t436 = concat(0x0, (((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)) | (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0)))
  t437 = concat(0x0, ((((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)) | (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12087)))
  t438 = concat(0x0, (zext<16>(((((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)) | (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12087))) * 0xf7))
  t439 = (v12078 & v12266)
  t440 = concat(0x0, (extract<7:0>(v12087) + extract<7:0>((zext<16>(((((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)) | (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12087))) * 0xf7))))
  t441 = zext<?>(v12284)
  t442 = (v12285 << 0x38)
  t443 = (v12268 | v12287)
  t444 = (v12322 - v12294)
  t445 = (v12340 - v12294)
  t446 = (v12350 * v12358)
  t447 = (v12366 & v12364)
  t448 = (v12312 & v12364)
  t449 = (v11901 >> 0x27)
  t450 = zext<?>(v12398)
  t451 = zext<?>(v12414)
  t452 = zext<?>(v12438)
  t453 = (v12439 << 0x27)
  t454 = -(v12447)
  t455 = (v12456 + v12449)
  t456 = (v12447 + v12360)
  t457 = (v12464 - v12360)
  t458 = (v12496 - v12488)
  t459 = (v12472 + v12508)
  t460 = (v12498 - v12508)
  t461 = (v12520 * v12528)
  t462 = (v12530 + v12512)
  t463 = (v12608 | v12506)
  t464 = (v12612 | v12560)
  t465 = (v12737 * v12739)
  t466 = (v12741 * v12730)
  t467 = (v12745 + v8003)
  t468 = (v12796 * v12560)
  t469 = (v12772 - v12808)
  t470 = -(v12808)
  t471 = (v12816 + v12840)
  t472 = (v12824 - v12840)
  t473 = (v12852 * v12610)
  t474 = (v12860 + v12844)
  t475 = (v12892 + v8322)
  t476 = (v12894 + v12885)
  t477 = zext<?>(v12912)
  t478 = zext<?>(v12927)
  t479 = (v12902 >> 0x10)
  t480 = (v12948 - v12941)
  t481 = (v12962 >> 0x20)
  t482 = (v13054 + v13052)
  t483 = (v13058 + v13056)
  t484 = (v13068 - v13056)
  t485 = (v13082 >> 0x20)
  t486 = (v13109 + v13054)
  t487 = (v13060 >> 0x30)
  t488 = (v13111 + v9474)
  t489 = zext<?>(v13134)
  t490 = zext<?>(v13137)
  t491 = zext<?>(v13150)
  t492 = (v13164 >> 0x10)
  t493 = (v13126 >> 0x30)
  t494 = (v13272 * v10711)
  t495 = (v13262 - v13280)
  t496 = (v13292 + v13284)
  t497 = (v13284 - v13302)
  t498 = (v13314 + v13306)
  t499 = (v13316 * v12610)
  t500 = (v13352 + v13280)
  t501 = (v13360 + v13302)
  t502 = (v13368 + v13324)
  t503 = (v13384 + v13376)
  t504 = (v13386 + v12642)
  t505 = (v13568 * v13566)
  t506 = (v13574 >> 0x20)
  t507 = (v13583 >> 0x3c)
  t508 = (v13576 >> (zext<64>(extract<7:0>(v13585)) & 0x3f))
  t509 = (v13592 ^ v13570)
  t510 = (v13601 * v13566)
  t511 = (v13608 ^ v13562)
  t512 = (v13564 << 0x30)
  t513 = (v13619 | v13458)
  t514 = (v13633 * v13612)
  t515 = -(v13635)
  t516 = (v13651 * v13612)
  t517 = (v13657 ^ v13562)
  t518 = (v13659 ^ v13653)
  t519 = (v13673 * v13612)
  t520 = (v13679 - v13675)
  t521 = extract<63:56>(v2048)
  t522 = extract<55:48>(v2048)
  t523 = extract<47:40>(v2048)
  t524 = extract<39:32>(v2048)
  t525 = extract<31:24>(v2048)
  t526 = extract<23:16>(v2048)
  t527 = extract<15:8>(v2048)
  t528 = extract<63:56>(v2050)
  t529 = extract<55:48>(v2050)
  t530 = extract<47:40>(v2050)
  t531 = extract<39:32>(v2050)
  t532 = extract<31:24>(v2050)
  t533 = extract<23:16>(v2050)
  t534 = extract<15:8>(v2050)
  t535 = extract<63:56>(v2054)
  t536 = extract<55:48>(v2054)
  t537 = extract<47:40>(v2054)
  t538 = extract<39:32>(v2054)
  t539 = extract<31:24>(v2054)
  t540 = extract<23:16>(v2054)
  t541 = extract<15:8>(v2054)
  t542 = extract<63:56>(v2058)
  t543 = extract<55:48>(v2058)
  t544 = extract<47:40>(v2058)
  t545 = extract<39:32>(v2058)
  t546 = extract<31:24>(v2058)
  t547 = extract<23:16>(v2058)
  t548 = extract<15:8>(v2058)
  t549 = extract<63:56>(v2056)
  t550 = extract<55:48>(v2056)
  t551 = extract<47:40>(v2056)
  t552 = extract<39:32>(v2056)
  t553 = extract<31:24>(v2056)
  t554 = extract<23:16>(v2056)
  t555 = extract<15:8>(v2056)
  t556 = extract<63:56>(v2051)
  t557 = extract<55:48>(v2051)
  t558 = extract<47:40>(v2051)
  t559 = extract<39:32>(v2051)
  t560 = extract<31:24>(v2051)
  t561 = extract<23:16>(v2051)
  t562 = extract<15:8>(v2051)
  t563 = extract<63:56>(v2053)
  t564 = extract<55:48>(v2053)
  t565 = extract<47:40>(v2053)
  t566 = extract<39:32>(v2053)
  t567 = extract<31:24>(v2053)
  t568 = extract<23:16>(v2053)
  t569 = extract<15:8>(v2053)
  t570 = extract<63:56>(v2055)
  t571 = extract<55:48>(v2055)
  t572 = extract<47:40>(v2055)
  t573 = extract<39:32>(v2055)
  t574 = extract<31:24>(v2055)
  t575 = extract<23:16>(v2055)
  t576 = extract<15:8>(v2055)
  t577 = extract<63:56>(v2057)
  t578 = extract<55:48>(v2057)
  t579 = extract<47:40>(v2057)
  t580 = extract<39:32>(v2057)
  t581 = extract<31:24>(v2057)
  t582 = extract<23:16>(v2057)
  t583 = extract<15:8>(v2057)
  t584 = extract<63:56>(v2403)
  t585 = extract<55:48>(v2403)
  t586 = extract<47:40>(v2403)
  t587 = extract<39:32>(v2403)
  t588 = extract<31:24>(v2403)
  t589 = extract<23:16>(v2403)
  t590 = extract<15:8>(v2403)
  t591 = extract<63:56>(v2059)
  t592 = extract<55:48>(v2059)
  t593 = extract<47:40>(v2059)
  t594 = extract<39:32>(v2059)
  t595 = extract<31:24>(v2059)
  t596 = extract<23:16>(v2059)
  t597 = extract<15:8>(v2059)
  t598 = extract<63:56>(v2049)
  t599 = extract<55:48>(v2049)
  t600 = extract<47:40>(v2049)
  t601 = extract<39:32>(v2049)
  t602 = extract<31:24>(v2049)
  t603 = extract<23:16>(v2049)
  t604 = extract<15:8>(v2049)
  t605 = extract<63:56>(v3371)
  t606 = extract<55:48>(v3371)
  t607 = extract<47:40>(v3371)
  t608 = extract<39:32>(v3371)
  t609 = extract<31:24>(v3371)
  t610 = extract<23:16>(v3371)
  t611 = extract<15:8>(v3371)
  t612 = extract<63:56>(v3388)
  t613 = extract<55:48>(v3388)
  t614 = extract<47:40>(v3388)
  t615 = extract<39:32>(v3388)
  t616 = extract<31:24>(v3388)
  t617 = extract<23:16>(v3388)
  t618 = extract<15:8>(v3388)
  t619 = extract<63:56>(v3689)
  t620 = extract<55:48>(v3689)
  t621 = extract<47:40>(v3689)
  t622 = extract<39:32>(v3689)
  t623 = extract<31:24>(v3689)
  t624 = extract<23:16>(v3689)
  t625 = extract<15:8>(v3689)
  t626 = extract<31:0>(v4452)
  t627 = extract<31:0>(v4525)
  t628 = extract<63:56>(v4573)
  t629 = extract<55:48>(v4573)
  t630 = extract<47:40>(v4573)
  t631 = extract<39:32>(v4573)
  t632 = extract<31:24>(v4573)
  t633 = extract<23:16>(v4573)
  t634 = extract<15:8>(v4573)
  t635 = extract<31:0>(v4611)
  t636 = extract<63:56>(v4596)
  t637 = extract<55:48>(v4596)
  t638 = extract<47:40>(v4596)
  t639 = extract<39:32>(v4596)
  t640 = extract<31:24>(v4596)
  t641 = extract<23:16>(v4596)
  t642 = extract<15:8>(v4596)
  t643 = extract<31:0>(v4696)
  t644 = extract<63:56>(v4786)
  t645 = extract<55:48>(v4786)
  t646 = extract<47:40>(v4786)
  t647 = extract<39:32>(v4786)
  t648 = extract<31:24>(v4786)
  t649 = extract<23:16>(v4786)
  t650 = extract<15:8>(v4786)
  t651 = extract<63:56>(v4814)
  t652 = extract<55:48>(v4814)
  t653 = extract<47:40>(v4814)
  t654 = extract<39:32>(v4814)
  t655 = extract<31:24>(v4814)
  t656 = extract<23:16>(v4814)
  t657 = extract<15:8>(v4814)
  t658 = extract<63:56>(v4827)
  t659 = extract<55:48>(v4827)
  t660 = extract<47:40>(v4827)
  t661 = extract<39:32>(v4827)
  t662 = extract<31:24>(v4827)
  t663 = extract<23:16>(v4827)
  t664 = extract<15:8>(v4827)
  t665 = extract<63:56>(v4840)
  t666 = extract<55:48>(v4840)
  t667 = extract<47:40>(v4840)
  t668 = extract<39:32>(v4840)
  t669 = extract<31:24>(v4840)
  t670 = extract<23:16>(v4840)
  t671 = extract<15:8>(v4840)
  t672 = extract<63:56>(v4853)
  t673 = extract<55:48>(v4853)
  t674 = extract<47:40>(v4853)
  t675 = extract<39:32>(v4853)
  t676 = extract<31:24>(v4853)
  t677 = extract<23:16>(v4853)
  t678 = extract<15:8>(v4853)
  t679 = extract<31:0>(v4906)
  t680 = (v4958 - v4965)
  t681 = (extract<31:0>(v4977) & extract<31:0>(v4887))
  t682 = extract<63:56>(v4980)
  t683 = extract<55:48>(v4980)
  t684 = extract<47:40>(v4980)
  t685 = extract<39:32>(v4980)
  t686 = extract<31:24>(v4979)
  t687 = extract<23:16>(v4979)
  t688 = extract<15:8>(v4979)
  t689 = extract<63:56>(v5847)
  t690 = extract<55:48>(v5847)
  t691 = extract<47:40>(v5847)
  t692 = extract<39:32>(v5847)
  t693 = extract<31:24>(v5847)
  t694 = extract<23:16>(v5847)
  t695 = extract<15:8>(v5847)
  t696 = extract<63:56>(v6216)
  t697 = extract<55:48>(v6216)
  t698 = extract<47:40>(v6216)
  t699 = extract<39:32>(v6216)
  t700 = extract<31:24>(v6216)
  t701 = extract<23:16>(v6216)
  t702 = extract<15:8>(v6216)
  t703 = extract<63:56>(v6511)
  t704 = extract<55:48>(v6511)
  t705 = extract<47:40>(v6511)
  t706 = extract<39:32>(v6511)
  t707 = extract<31:24>(v6511)
  t708 = extract<23:16>(v6511)
  t709 = extract<15:8>(v6511)
  t710 = extract<31:0>(v6558)
  t711 = (v6568 & 0xffffff)
  t712 = extract<31:0>(v6629)
  t713 = -(v6594)
  t714 = (v6636 + extract<31:0>(v6662))
  t715 = (v6681 - v6639)
  t716 = (v6692 - extract<31:0>(v6679))
  t717 = (v6681 & 0xffffff)
  t718 = (v6701 & 0xffffff)
  t719 = extract<63:56>(v6764)
  t720 = extract<55:48>(v6764)
  t721 = extract<47:40>(v6764)
  t722 = extract<39:32>(v6764)
  t723 = extract<31:24>(v6764)
  t724 = extract<23:16>(v6764)
  t725 = extract<15:8>(v6764)
  t726 = extract<31:0>(v6764)
  t727 = -(v6728)
  t728 = (extract<31:0>(v6629) - 0x582ebf36)
  t729 = (v6823 + extract<31:0>(v6662))
  t730 = (v6832 & 0xffffff)
  t731 = (v6843 - 0x42e39c)
  t732 = (extract<31:0>(v6868) & extract<31:0>(v6662))
  t733 = (v6870 | extract<31:0>(v6812))
  t734 = (v6736 - v6728)
  t735 = (0x582ebf36 + v6639)
  t736 = (v6903 + extract<31:0>(v6679))
  t737 = -(v6912)
  t738 = (v6921 & 0xffffff)
  t739 = (v6932 - 0x42e39c)
  t740 = extract<63:56>(v6957)
  t741 = extract<55:48>(v6957)
  t742 = extract<47:40>(v6957)
  t743 = extract<39:32>(v6957)
  t744 = extract<31:24>(v6957)
  t745 = extract<23:16>(v6957)
  t746 = extract<15:8>(v6957)
  t747 = extract<63:56>(v6970)
  t748 = extract<55:48>(v6970)
  t749 = extract<47:40>(v6970)
  t750 = extract<39:32>(v6970)
  t751 = extract<31:24>(v6970)
  t752 = extract<23:16>(v6970)
  t753 = extract<15:8>(v6970)
  t754 = extract<63:56>(v6481)
  t755 = extract<55:48>(v6481)
  t756 = extract<47:40>(v6481)
  t757 = extract<39:32>(v6481)
  t758 = extract<31:24>(v6481)
  t759 = extract<23:16>(v6481)
  t760 = extract<15:8>(v6481)
  t761 = (extract<31:0>(v6994) & extract<31:0>(v6679))
  t762 = (v6996 | extract<31:0>(v6901))
  t763 = (v7004 + v6782)
  t764 = (v7023 + v6878)
  t765 = (v7032 - v7012)
  t766 = extract<63:56>(v7198)
  t767 = extract<55:48>(v7198)
  t768 = extract<47:40>(v7198)
  t769 = extract<39:32>(v7198)
  t770 = extract<31:24>(v7198)
  t771 = extract<23:16>(v7198)
  t772 = extract<15:8>(v7198)
  t773 = extract<63:56>(v7570)
  t774 = extract<55:48>(v7570)
  t775 = extract<47:40>(v7570)
  t776 = extract<39:32>(v7570)
  t777 = extract<31:24>(v7570)
  t778 = extract<23:16>(v7570)
  t779 = extract<15:8>(v7570)
  t780 = extract<63:56>(v7948)
  t781 = extract<55:48>(v7948)
  t782 = extract<47:40>(v7948)
  t783 = extract<39:32>(v7948)
  t784 = extract<31:24>(v7948)
  t785 = extract<23:16>(v7948)
  t786 = extract<15:8>(v7948)
  t787 = extract<63:56>(v7986)
  t788 = extract<55:48>(v7986)
  t789 = extract<47:40>(v7986)
  t790 = extract<39:32>(v7986)
  t791 = extract<31:24>(v7986)
  t792 = extract<23:16>(v7986)
  t793 = extract<15:8>(v7986)
  t794 = extract<31:0>(v8003)
  t795 = (v8009 & 0xfffffff)
  t796 = extract<31:0>((v8003 + v8020))
  t797 = (v8022 & 0xfffffff)
  t798 = extract<31:0>(v8035)
  t799 = (v8042 & 0xfffffff)
  t800 = extract<31:24>(v8045)
  t801 = extract<23:16>(v8045)
  t802 = extract<15:8>(v8045)
  t803 = (v8025 - 0x88)
  t804 = extract<31:0>((v8075 + v8035))
  t805 = extract<63:56>(v8003)
  t806 = extract<55:48>(v8003)
  t807 = extract<47:40>(v8003)
  t808 = extract<39:32>(v8003)
  t809 = extract<31:24>(v8003)
  t810 = extract<23:16>(v8003)
  t811 = extract<15:8>(v8003)
  t812 = (v8077 & 0xfffffff)
  t813 = ((((v8069 == 1) ? 0x1 : 0x0) & ((v8121 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8109))
  t814 = zext<?>(v8140)
  t815 = extract<63:56>(v8160)
  t816 = extract<55:48>(v8160)
  t817 = extract<47:40>(v8160)
  t818 = extract<39:32>(v8160)
  t819 = extract<31:24>(v8160)
  t820 = extract<23:16>(v8160)
  t821 = extract<15:8>(v8160)
  t822 = extract<63:56>(v8324)
  t823 = extract<55:48>(v8324)
  t824 = extract<47:40>(v8324)
  t825 = extract<39:32>(v8324)
  t826 = extract<31:24>(v8324)
  t827 = extract<23:16>(v8324)
  t828 = extract<15:8>(v8324)
  t829 = extract<63:56>(v8353)
  t830 = extract<55:48>(v8353)
  t831 = extract<47:40>(v8353)
  t832 = extract<39:32>(v8353)
  t833 = extract<31:24>(v8353)
  t834 = extract<23:16>(v8353)
  t835 = extract<15:8>(v8353)
  t836 = extract<31:0>((0x4 + v8003))
  t837 = (v8368 & 0xfffffff)
  t838 = (v8373 - v8012)
  t839 = (extract<31:0>(v8035) + zext<?>(v8383))
  t840 = (v8389 & 0xfffffff)
  t841 = (v8414 - v8045)
  t842 = (extract<7:0>(v8109) + zext<?>(v8424))
  t843 = zext<?>(v8438)
  t844 = extract<63:56>(v8322)
  t845 = extract<55:48>(v8322)
  t846 = extract<47:40>(v8322)
  t847 = extract<39:32>(v8322)
  t848 = extract<31:24>(v8322)
  t849 = extract<23:16>(v8322)
  t850 = extract<15:8>(v8322)
  t851 = extract<63:56>(v8517)
  t852 = extract<55:48>(v8517)
  t853 = extract<47:40>(v8517)
  t854 = extract<39:32>(v8517)
  t855 = extract<31:24>(v8517)
  t856 = extract<23:16>(v8517)
  t857 = extract<15:8>(v8517)
  t858 = extract<63:56>(v8587)
  t859 = extract<55:48>(v8587)
  t860 = extract<47:40>(v8587)
  t861 = extract<39:32>(v8587)
  t862 = extract<31:24>(v8587)
  t863 = extract<23:16>(v8587)
  t864 = extract<15:8>(v8587)
  t865 = extract<63:56>(v8856)
  t866 = extract<55:48>(v8856)
  t867 = extract<47:40>(v8856)
  t868 = extract<39:32>(v8856)
  t869 = extract<31:24>(v8856)
  t870 = extract<23:16>(v8856)
  t871 = extract<15:8>(v8856)
  t872 = extract<63:56>(v9516)
  t873 = extract<55:48>(v9516)
  t874 = extract<47:40>(v9516)
  t875 = extract<39:32>(v9516)
  t876 = extract<31:24>(v9516)
  t877 = extract<23:16>(v9516)
  t878 = extract<15:8>(v9516)
  t879 = extract<63:56>(v9529)
  t880 = extract<55:48>(v9529)
  t881 = extract<47:40>(v9529)
  t882 = extract<39:32>(v9529)
  t883 = extract<31:24>(v9529)
  t884 = extract<23:16>(v9529)
  t885 = extract<15:8>(v9529)
  t886 = extract<63:56>(v9542)
  t887 = extract<55:48>(v9542)
  t888 = extract<47:40>(v9542)
  t889 = extract<39:32>(v9542)
  t890 = extract<31:24>(v9542)
  t891 = extract<23:16>(v9542)
  t892 = extract<15:8>(v9542)
  t893 = extract<63:56>(v9555)
  t894 = extract<55:48>(v9555)
  t895 = extract<47:40>(v9555)
  t896 = extract<39:32>(v9555)
  t897 = extract<31:24>(v9555)
  t898 = extract<23:16>(v9555)
  t899 = extract<15:8>(v9555)
  t900 = extract<63:56>(v9568)
  t901 = extract<55:48>(v9568)
  t902 = extract<47:40>(v9568)
  t903 = extract<39:32>(v9568)
  t904 = extract<31:24>(v9568)
  t905 = extract<23:16>(v9568)
  t906 = extract<15:8>(v9568)
  t907 = extract<63:56>(v9594)
  t908 = extract<55:48>(v9594)
  t909 = extract<47:40>(v9594)
  t910 = extract<39:32>(v9594)
  t911 = extract<31:24>(v9594)
  t912 = extract<23:16>(v9594)
  t913 = extract<15:8>(v9594)
  t914 = extract<63:56>(v9607)
  t915 = extract<55:48>(v9607)
  t916 = extract<47:40>(v9607)
  t917 = extract<39:32>(v9607)
  t918 = extract<31:24>(v9607)
  t919 = extract<23:16>(v9607)
  t920 = extract<15:8>(v9607)
  t921 = extract<63:56>(v9620)
  t922 = extract<55:48>(v9620)
  t923 = extract<47:40>(v9620)
  t924 = extract<39:32>(v9620)
  t925 = extract<31:24>(v9620)
  t926 = extract<23:16>(v9620)
  t927 = extract<15:8>(v9620)
  t928 = extract<31:0>(v10294)
  t929 = extract<31:0>(v10379)
  t930 = extract<31:0>(v10453)
  t931 = extract<31:0>(v10576)
  t932 = (v10633 - v10640)
  t933 = extract<31:0>(v10678)
  t934 = (((v10555 == 1) ? 0x1 : 0x0) & 0x1)
  t935 = zext<?>(v10706)
  t936 = (extract<31:0>(v10659) & v10707)
  t937 = extract<63:56>(v10711)
  t938 = extract<55:48>(v10711)
  t939 = extract<47:40>(v10711)
  t940 = extract<39:32>(v10711)
  t941 = extract<31:24>(v10710)
  t942 = extract<23:16>(v10710)
  t943 = extract<15:8>(v10710)
  t944 = extract<31:0>(v10816)
  t945 = extract<31:0>(v10902)
  t946 = extract<31:0>(v10976)
  t947 = extract<31:0>(v11132)
  t948 = extract<63:56>(v11164)
  t949 = extract<55:48>(v11164)
  t950 = extract<47:40>(v11164)
  t951 = extract<39:32>(v11164)
  t952 = extract<31:24>(v11164)
  t953 = extract<23:16>(v11164)
  t954 = extract<15:8>(v11164)
  t955 = (v11195 - v11202)
  t956 = extract<31:0>(v11242)
  t957 = (((v11088 == 1) ? 0x1 : 0x0) & 0x1)
  t958 = zext<?>(v11270)
  t959 = (extract<31:0>(v11221) & v11271)
  t960 = extract<63:56>(v11374)
  t961 = extract<55:48>(v11374)
  t962 = extract<47:40>(v11374)
  t963 = extract<39:32>(v11374)
  t964 = extract<31:24>(v11374)
  t965 = extract<23:16>(v11374)
  t966 = extract<15:8>(v11374)
  t967 = extract<63:56>(v11620)
  t968 = extract<55:48>(v11620)
  t969 = extract<47:40>(v11620)
  t970 = extract<39:32>(v11620)
  t971 = extract<31:24>(v11620)
  t972 = extract<23:16>(v11620)
  t973 = extract<15:8>(v11620)
  t974 = extract<63:56>(v11372)
  t975 = extract<55:48>(v11372)
  t976 = extract<47:40>(v11372)
  t977 = extract<39:32>(v11372)
  t978 = extract<31:24>(v11274)
  t979 = extract<23:16>(v11274)
  t980 = extract<15:8>(v11274)
  t981 = extract<63:56>(v11705)
  t982 = extract<55:48>(v11705)
  t983 = extract<47:40>(v11705)
  t984 = extract<39:32>(v11705)
  t985 = extract<31:24>(v11705)
  t986 = extract<23:16>(v11705)
  t987 = extract<15:8>(v11705)
  t988 = extract<63:56>(v11880)
  t989 = extract<55:48>(v11880)
  t990 = extract<47:40>(v11880)
  t991 = extract<39:32>(v11880)
  t992 = extract<31:24>(v11880)
  t993 = extract<23:16>(v11880)
  t994 = extract<15:8>(v11880)
  t995 = extract<31:0>(v11901)
  t996 = (v11924 & 0xfffffff)
  t997 = (v11911 & 0xfffffff)
  t998 = extract<31:0>(v11954)
  t999 = (v11961 & 0xfffffff)
  t1000 = -(v11937)
  t1001 = (v11983 & 0xfffffff)
  t1002 = -(extract<31:0>(v12026))
  t1003 = (0xfffffff & v12054)
  t1004 = (v12063 - v12038)
  t1005 = (v11986 + extract<31:0>(v12026))
  t1006 = -(v12197)
  t1007 = (v12206 & 0xfffffff)
  t1008 = (extract<7:0>(v12087) + extract<7:0>((zext<16>(((((((~(v12020) & ~(v12024)) == 1) ? 0x1 : 0x0) & ((v12220 == 1) ? 0x1 : 0x0)) | (((~(v12172) & ~(v12176)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12087))) * 0xf7)))
  t1009 = zext<?>(v12283)
  t1010 = extract<31:0>(v12389)
  t1011 = (v12375 - v12368)
  t1012 = (extract<31:0>(v12389) + zext<?>(v12408))
  t1013 = (v12414 - (v12398 + zext<?>(v12432)))
  t1014 = extract<63:56>(v12642)
  t1015 = extract<55:48>(v12642)
  t1016 = extract<47:40>(v12642)
  t1017 = extract<39:32>(v12642)
  t1018 = extract<31:24>(v12642)
  t1019 = extract<23:16>(v12642)
  t1020 = extract<15:8>(v12642)
  t1021 = extract<63:56>(v12655)
  t1022 = extract<55:48>(v12655)
  t1023 = extract<47:40>(v12655)
  t1024 = extract<39:32>(v12655)
  t1025 = extract<31:24>(v12655)
  t1026 = extract<23:16>(v12655)
  t1027 = extract<15:8>(v12655)
  t1028 = extract<63:56>(v12668)
  t1029 = extract<55:48>(v12668)
  t1030 = extract<47:40>(v12668)
  t1031 = extract<39:32>(v12668)
  t1032 = extract<31:24>(v12668)
  t1033 = extract<23:16>(v12668)
  t1034 = extract<15:8>(v12668)
  t1035 = extract<63:56>(v12534)
  t1036 = extract<55:48>(v12534)
  t1037 = extract<47:40>(v12534)
  t1038 = extract<39:32>(v12534)
  t1039 = extract<31:24>(v12534)
  t1040 = extract<23:16>(v12534)
  t1041 = extract<15:8>(v12534)
  t1042 = extract<63:56>(v12749)
  t1043 = extract<55:48>(v12749)
  t1044 = extract<47:40>(v12749)
  t1045 = extract<39:32>(v12749)
  t1046 = extract<31:24>(v12749)
  t1047 = extract<23:16>(v12749)
  t1048 = extract<15:8>(v12749)
  t1049 = extract<63:56>(v12864)
  t1050 = extract<55:48>(v12864)
  t1051 = extract<47:40>(v12864)
  t1052 = extract<39:32>(v12864)
  t1053 = extract<31:24>(v12864)
  t1054 = extract<23:16>(v12864)
  t1055 = extract<15:8>(v12864)
  t1056 = (0x73fc - extract<31:0>(v12902))
  t1057 = extract<31:0>(v12902)
  t1058 = extract<15:8>(v12902)
  t1059 = extract<15:0>(v12902)
  t1060 = extract<31:24>(v12962)
  t1061 = extract<23:16>(v12962)
  t1062 = extract<15:8>(v12962)
  t1063 = extract<7:0>(v12962)
  t1064 = extract<31:0>(v12962)
  t1065 = extract<15:8>(v12977)
  t1066 = extract<7:0>(v12977)
  t1067 = extract<15:0>(v12977)
  t1068 = extract<31:24>(v13082)
  t1069 = extract<23:16>(v13082)
  t1070 = extract<15:8>(v13082)
  t1071 = extract<31:0>(v13082)
  t1072 = extract<15:8>(v13097)
  t1073 = extract<15:0>(v13097)
  t1074 = extract<31:0>(v13126)
  t1075 = (v13134 - extract<31:0>(v13119))
  t1076 = extract<31:0>(v13119)
  t1077 = extract<15:8>(v13119)
  t1078 = extract<7:0>(v13119)
  t1079 = extract<15:0>(v13119)
  t1080 = extract<15:8>(v13173)
  t1081 = extract<15:0>(v13173)
  t1082 = extract<31:24>(v13166)
  t1083 = extract<23:16>(v13166)
  t1084 = extract<15:8>(v13166)
  t1085 = extract<31:0>(v13166)
  t1086 = extract<63:56>(v13440)
  t1087 = extract<55:48>(v13440)
  t1088 = extract<47:40>(v13440)
  t1089 = extract<39:32>(v13440)
  t1090 = extract<31:24>(v13440)
  t1091 = extract<23:16>(v13440)
  t1092 = extract<15:8>(v13440)
  t1093 = extract<63:56>(v13448)
  t1094 = extract<55:48>(v13448)
  t1095 = extract<47:40>(v13448)
  t1096 = extract<31:24>(v13448)
  t1097 = extract<23:16>(v13448)
  t1098 = extract<15:8>(v13448)
  t1099 = extract<63:56>(v13480)
  t1100 = extract<55:48>(v13480)
  t1101 = extract<47:40>(v13480)
  t1102 = extract<31:24>(v13480)
  t1103 = extract<23:16>(v13480)
  t1104 = extract<15:8>(v13480)
  t1105 = extract<63:56>(v13478)
  t1106 = extract<55:48>(v13478)
  t1107 = extract<47:40>(v13478)
  t1108 = extract<39:32>(v13478)
  t1109 = extract<31:24>(v13478)
  t1110 = extract<23:16>(v13478)
  t1111 = extract<15:8>(v13478)
  t1112 = extract<7:0>(v13626)
  t1113 = (0x2 * extract<7:0>(v13626))
  t1114 = (0x3 * extract<7:0>(v13626))
  t1115 = (0x4 * extract<7:0>(v13626))
  t1116 = (0x5 * extract<7:0>(v13626))
  t1117 = (0x6 * extract<7:0>(v13626))
  t1118 = (0x7 * extract<7:0>(v13626))
  t1119 = (0x8 * extract<7:0>(v13626))
  t1120 = (0x9 * extract<7:0>(v13626))
  t1121 = (0xa * extract<7:0>(v13626))
  t1122 = (0xb * extract<7:0>(v13626))
  t1123 = (0xc * extract<7:0>(v13626))
  t1124 = (0xd * extract<7:0>(v13626))
  t1125 = (0xe * extract<7:0>(v13626))
  t1126 = (0xf * extract<7:0>(v13626))
  t1127 = (0x10 * extract<7:0>(v13626))
  t1128 = (0x11 * extract<7:0>(v13626))
  t1129 = (0x12 * extract<7:0>(v13626))
  t1130 = (0x13 * extract<7:0>(v13626))
  t1131 = (0x14 * extract<7:0>(v13626))
  t1132 = (0x15 * extract<7:0>(v13626))
  t1133 = (0x16 * extract<7:0>(v13626))
  t1134 = (0x17 * extract<7:0>(v13626))
  t1135 = (0x18 * extract<7:0>(v13626))
  t1136 = (0x19 * extract<7:0>(v13626))
  t1137 = (0x1a * extract<7:0>(v13626))
  t1138 = (0x1b * extract<7:0>(v13626))
  t1139 = (0x1c * extract<7:0>(v13626))
  t1140 = (0x1d * extract<7:0>(v13626))
  t1141 = (0x1e * extract<7:0>(v13626))
  t1142 = (0x1f * extract<7:0>(v13626))
  t1143 = (0x20 * extract<7:0>(v13626))
  t1144 = (0x21 * extract<7:0>(v13626))
  t1145 = (0x22 * extract<7:0>(v13626))
  t1146 = (0x23 * extract<7:0>(v13626))
  t1147 = (0x24 * extract<7:0>(v13626))
  t1148 = (0x25 * extract<7:0>(v13626))
  t1149 = (0x26 * extract<7:0>(v13626))
  t1150 = (0x27 * extract<7:0>(v13626))
  t1151 = (0x28 * extract<7:0>(v13626))
  t1152 = (0x29 * extract<7:0>(v13626))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6c34a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140764b75: mov rbp, rsp
    rbp = v2770;

    // 0x140764b7f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140764b8e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140764b9d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140764bcc: mov r8, rsi
    r8 = v2849;

    // 0x140764bdd: mov r9, r15
    r9 = v2859;

    // 0x140764be0: xor r9, rdi
    r9 = v2861;

    // 0x140764be7: mov rdx, r9
    rdx = v2872;

    // 0x140764bf7: mov rsi, r9
    rsi = v2872;

    // 0x140764c11: mov r11, r15
    r11 = v2859;

    // 0x140764c14: xor r11, r9
    r11 = v2929;

    // 0x140764c1b: mov rdx, r11
    rdx = v2940;

    // 0x140764c22: mov r14, r11
    r14 = v2940;

    // 0x140764c47: mov r9, r15
    r9 = v2859;

    // 0x140764c4a: xor r9, rdi
    r9 = v2995;

    // 0x140764c51: mov rdx, r9
    rdx = v3006;

    // 0x140764c58: mov r11, r9
    r11 = v3006;

    // 0x140764ca9: mov r9, r15
    r9 = v2859;

    // 0x140764cac: xor r9, rdi
    r9 = v3106;

    // 0x140764cb3: mov rdx, r9
    rdx = v3117;

    // 0x140764cba: mov r11, r9
    r11 = v3117;

    // 0x140764cf0: mov rdi, rcx
    rdi = v3182;

    // 0x140764d43: mov rdx, r10
    rdx = v3300;

    // 0x140764d50: sub rdx, r8
    rdx = v3306;

    // 0x140764d56: imul rdx, rcx
    rdx = v3314;

    // 0x140764d70: mov r8, rdx
    r8 = v3356;

    // 0x140764d77: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140764d7f: mov rdx, rcx
    rdx = v3371;

    // 0x140764d82: mov rsi, rcx
    rsi = v3371;

    // 0x140764d89: sub rdx, r10
    rdx = t1;

    // 0x140764d9d: add rcx, rdx
    rcx = t2;

    // 0x140764daa: add rbx, rcx
    rbx = t3;

    // 0x140764dca: imul rbx, r8
    rbx = v3426;

    // 0x140764dce: mov rcx, r9
    rcx = v3304;

    // 0x140764dd4: sub rcx, rbx
    rcx = t4;

    // 0x140764ddb: add rdx, rcx
    rdx = v3475;

    // 0x140764deb: mov rax, r13
    rax = v2818;

    // 0x140764df2: sub r9, rsi
    r9 = t5;

    // 0x140764df5: sub r9, r14
    r9 = t6;

    // 0x140764e02: mov r13, r15
    r13 = v2859;

    // 0x140764e05: xor r13, r11
    r13 = v3533;

    // 0x140764e0c: mov rsi, r13
    rsi = v3544;

    // 0x140764e1b: mov rdi, r13
    rdi = v3544;

    // 0x140764e39: add r12, r9
    r12 = t7;

    // 0x140764e4d: mov r13, r15
    r13 = v2859;

    // 0x140764e50: mov r11, r15
    r11 = v2859;

    // 0x140764e53: xor r11, r9
    r11 = v3626;

    // 0x140764e5a: mov rsi, r11
    rsi = v3639;

    // 0x140764e61: mov r15, r11
    r15 = v3639;

    // 0x140764e75: lea rcx, [rbx + r10]
    rcx = t8;

    // 0x140764e79: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3487;

    // 0x140764e7e: add rcx, rdx
    rcx = t9;

    // 0x140764ead: mov r9, r13
    r9 = v3628;

    // 0x140764eb0: mov rdi, r13
    rdi = v3628;

    // 0x140764eb7: xor r9, r8
    r9 = v3741;

    // 0x140764ebe: mov rsi, r9
    rsi = v3765;

    // 0x140764ec5: mov r11, r9
    r11 = v3765;

    // 0x140764f09: xor rdi, r8
    rdi = v3859;

    // 0x140764f10: mov rsi, rdi
    rsi = v3868;

    // 0x140764f17: mov r11, rdi
    r11 = v3868;

    // 0x140764f4d: add r14, qword ptr [rbp - 0x18]
    r14 = t10;

    // 0x140764f51: sub r14, rbx
    r14 = t11;

    // 0x140764f56: imul r12, rax
    r12 = v3607;

    // 0x140764f5a: mov r10, rax
    r10 = v3970;

    // 0x140764f61: add r14, r12
    r14 = t12;

    // 0x140764f64: sub r14, rdx
    r14 = t13;

    // 0x140764f71: add rdx, r14
    rdx = t14;

    // 0x140764f7e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x140764faf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x140764fb6: mov rcx, qword ptr [rbx + 0xa8]
    rcx = v2315;

    // 0x140764fbd: mov r9, rcx
    r9 = v4069;

    // 0x140764fda: mov r14, qword ptr [rbp - 0x30]
    r14 = v3356;

    // 0x140764fde: imul rax, r14
    rax = v4050;

    // 0x140764fe5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3189;

    // 0x140764fe9: add rsi, r8
    rsi = v4073;

    // 0x140764ff3: mov r9, r8
    r9 = v4136;

    // 0x14076500b: add rsi, rdi
    rsi = v4156;

    // 0x14076502b: imul r9, r10
    r9 = v4195;

    // 0x140765035: mov r10, qword ptr [rbp - 0x10]
    r10 = v3264;

    // 0x140765039: imul rsi, r10
    rsi = v4168;

    // 0x140765053: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3234;

    // 0x14076505e: add rax, r8
    rax = v4255;

    // 0x14076508b: imul rcx, r14
    rcx = v4305;

    // 0x1407650af: imul rdi, r10
    rdi = v4344;

    // 0x1407650c0: mov r10, r11
    r10 = v4022;

    // 0x1407650ed: imul r8, r15
    r8 = v4385;

    // 0x1407650f4: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140765105: mov r8, rcx
    r8 = v4431;

    // 0x140765108: mov r11, rcx
    r11 = v4431;

    // 0x14076510b: xor r8, rdi
    r8 = t15;

    // 0x14076510e: imul r8, rdi
    r8 = t16;

    // 0x140765112: mov rsi, r8
    rsi = v4446;

    // 0x140765115: shr rsi, 0x3c
    rsi = t17;

    // 0x140765122: mov r9, r8
    r9 = v4446;

    // 0x140765127: shr r9, cl
    r9 = t18;

    // 0x14076512a: mov ecx, esi
    rcx = t19;

    // 0x14076512c: shr r9, cl
    r9 = t20;

    // 0x14076512f: xor r9, r8
    r9 = t21;

    // 0x140765132: imul r9, rdi
    r9 = t22;

    // 0x140765140: mov r10, r11
    r10 = v4437;

    // 0x140765143: xor r10, r8
    r10 = t23;

    // 0x140765146: imul r10, r8
    r10 = t24;

    // 0x14076514a: mov rsi, r10
    rsi = v4519;

    // 0x14076514d: shr rsi, 0x3c
    rsi = t25;

    // 0x140765151: mov rdi, r10
    rdi = v4519;

    // 0x140765156: shr rdi, cl
    rdi = t26;

    // 0x140765159: mov ecx, esi
    rcx = t27;

    // 0x14076515b: shr rdi, cl
    rdi = t28;

    // 0x14076515e: xor rdi, r10
    rdi = t29;

    // 0x140765161: imul rdi, r8
    rdi = t30;

    // 0x140765165: xor r9, rdi
    r9 = t31;

    // 0x140765172: add rcx, r9
    rcx = t32;

    // 0x140765183: mov r10, r11
    r10 = v4437;

    // 0x140765186: mov r14, r11
    r14 = v4437;

    // 0x140765189: xor r10, r9
    r10 = t33;

    // 0x14076518c: imul r10, r9
    r10 = t34;

    // 0x140765190: mov rsi, r10
    rsi = v4605;

    // 0x140765193: shr rsi, 0x3c
    rsi = t35;

    // 0x140765197: mov r11, r10
    r11 = v4605;

    // 0x14076519c: shr r11, cl
    r11 = t36;

    // 0x14076519f: mov ecx, esi
    rcx = t37;

    // 0x1407651a1: shr r11, cl
    r11 = t38;

    // 0x1407651a4: xor r11, r10
    r11 = t39;

    // 0x1407651a7: imul r11, r9
    r11 = t40;

    // 0x1407651ab: xor r11, rdi
    r11 = t41;

    // 0x1407651b8: xor r10, r11
    r10 = t42;

    // 0x1407651c5: mov r11, r14
    r11 = v4596;

    // 0x1407651c8: mov r13, r14
    r13 = v4596;

    // 0x1407651d2: xor r11, r9
    r11 = t43;

    // 0x1407651d5: imul r11, r9
    r11 = t44;

    // 0x1407651d9: mov rsi, r11
    rsi = v4690;

    // 0x1407651dc: shr rsi, 0x3c
    rsi = t45;

    // 0x1407651e0: mov r14, r11
    r14 = v4690;

    // 0x1407651e5: shr r14, cl
    r14 = t46;

    // 0x1407651e8: mov ecx, esi
    rcx = t47;

    // 0x1407651ea: shr r14, cl
    r14 = t48;

    // 0x1407651ed: xor r14, r11
    r14 = t49;

    // 0x1407651f0: imul r14, r9
    r14 = t50;

    // 0x1407651f4: xor r14, rdi
    r14 = t51;

    // 0x140765201: xor rcx, r14
    rcx = t52;

    // 0x140765204: imul rdx, r15
    rdx = v4012;

    // 0x14076520b: or rcx, r10
    rcx = t53;

    // 0x14076520e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x140765215: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14076521f: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x140765223: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140765239: mov r15, qword ptr [rcx + 0x50]
    r15 = v2054;

    // 0x14076523d: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x14076524b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x140765256: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x140765261: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14076526f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3324;

    // 0x140765273: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4117;

    // 0x14076527f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3689;

    // 0x140765287: sete r9b
    r9 = t54;

    // 0x140765295: mov r11, r13
    r11 = v4670;

    // 0x140765298: xor r11, rdx
    r11 = t55;

    // 0x14076529b: imul r11, rdx
    r11 = t56;

    // 0x14076529f: mov rsi, r11
    rsi = v4900;

    // 0x1407652a2: shr rsi, 0x3c
    rsi = t57;

    // 0x1407652a6: mov r13, r11
    r13 = v4900;

    // 0x1407652ab: shr r13, cl
    r13 = t58;

    // 0x1407652ae: mov ecx, esi
    rcx = t59;

    // 0x1407652b0: shr r13, cl
    r13 = t60;

    // 0x1407652c1: xor r13, r11
    r13 = t61;

    // 0x1407652c4: imul r13, rdx
    r13 = t62;

    // 0x1407652c8: xor r13, rdi
    r13 = t63;

    // 0x1407652dd: sete al
    rax = t64;

    // 0x1407652e0: and eax, r9d
    rax = t65;

    // 0x1407652e3: mov r12, rax
    r12 = v4980;

    // 0x1407652f4: mov r11, r8
    r11 = v4885;

    // 0x1407652f7: mov rdi, r8
    rdi = v4885;

    // 0x1407652fa: xor rdi, rax
    rdi = v5000;

    // 0x140765301: mov rsi, rdi
    rsi = v5013;

    // 0x140765308: mov r8, qword ptr [rbp - 0x48]
    r8 = v2818;

    // 0x140765315: mov rdx, rdi
    rdx = v5013;

    // 0x140765333: mov r9, r11
    r9 = v5002;

    // 0x140765336: xor r9, rdi
    r9 = v5076;

    // 0x14076533d: mov rsi, r9
    rsi = v5087;

    // 0x140765344: mov rax, r9
    rax = v5087;

    // 0x140765372: mov rdi, r11
    rdi = v5002;

    // 0x140765375: mov r13, r11
    r13 = v5002;

    // 0x140765378: xor rdi, rdx
    rdi = v5147;

    // 0x14076537f: mov rsi, rdi
    rsi = v5160;

    // 0x140765386: mov r11, rdi
    r11 = v5160;

    // 0x1407653aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v4573;

    // 0x1407653ae: imul r10, r12
    r10 = t66;

    // 0x1407653b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3356;

    // 0x1407653ca: sub rdi, r10
    rdi = t67;

    // 0x1407653cd: imul rdi, rdx
    rdi = v5250;

    // 0x1407653e1: mov r11, r13
    r11 = v5151;

    // 0x1407653eb: xor r11, r9
    r11 = v5271;

    // 0x1407653f2: mov rsi, r11
    rsi = v5293;

    // 0x1407653f9: mov r12, r11
    r12 = v5293;

    // 0x14076540d: mov rsi, r8
    rsi = v5228;

    // 0x140765428: mov r8, rdx
    r8 = v5370;

    // 0x140765439: mov r11, r13
    r11 = v5151;

    // 0x14076543c: xor r11, r9
    r11 = v5376;

    // 0x140765443: mov rsi, r11
    rsi = v5387;

    // 0x14076544a: mov r13, r11
    r13 = v5387;

    // 0x140765468: add rdi, r10
    rdi = t68;

    // 0x14076546b: sub r13, rdi
    r13 = t69;

    // 0x140765478: add r12, r13
    r12 = t70;

    // 0x140765489: mov r9, qword ptr [rbp - 0x70]
    r9 = v3628;

    // 0x14076548d: mov r8, r9
    r8 = v5488;

    // 0x140765490: xor r8, rax
    r8 = v5486;

    // 0x140765497: mov rsi, r8
    rsi = v5499;

    // 0x14076549e: mov rdx, r8
    rdx = v5499;

    // 0x1407654af: add r12, rdi
    r12 = v5456;

    // 0x1407654c0: mov r8, qword ptr [rbp - 0x58]
    r8 = v3182;

    // 0x1407654c4: mov rax, qword ptr [rbp - 0x10]
    rax = v3264;

    // 0x1407654cb: mov r10, qword ptr [rbp - 0x48]
    r10 = v2818;

    // 0x1407654dc: sub rsi, r12
    rsi = t71;

    // 0x1407654e2: imul rsi, rax
    rsi = v5580;

    // 0x1407654e6: mov rbx, rax
    rbx = v5588;

    // 0x1407654f0: sub rdx, r12
    rdx = t72;

    // 0x1407654f3: sub rdx, rsi
    rdx = t73;

    // 0x140765500: mov rcx, r9
    rcx = v5488;

    // 0x140765503: xor rcx, rdi
    rcx = v5623;

    // 0x14076550a: mov rax, rcx
    rax = v5634;

    // 0x140765511: mov r13, rcx
    r13 = v5634;

    // 0x140765514: mov r9, rcx
    r9 = v5634;

    // 0x14076552c: add rax, rdx
    rax = t74;

    // 0x14076553a: mov rdx, r13
    rdx = v5690;

    // 0x140765548: mov r13, r8
    r13 = v5562;

    // 0x14076554b: lea rcx, [rsi + rax]
    rcx = v5590;

    // 0x14076554f: add rcx, r12
    rcx = t75;

    // 0x140765552: sub rdx, r12
    rdx = t76;

    // 0x140765555: sub rdx, rsi
    rdx = t77;

    // 0x140765558: sub rdx, rax
    rdx = v5734;

    // 0x14076555e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3234;

    // 0x140765572: sub rsi, rcx
    rsi = t78;

    // 0x140765578: imul rsi, rax
    rsi = v5763;

    // 0x14076557c: mov r12, rax
    r12 = v5771;

    // 0x14076557f: sub rdx, rsi
    rdx = t79;

    // 0x14076558c: add rax, rdx
    rax = t80;

    // 0x14076558f: add rcx, qword ptr [rbp - 0xc8]
    rcx = t81;

    // 0x140765596: add rcx, rsi
    rcx = t82;

    // 0x1407655a3: add rdx, rcx
    rdx = t83;

    // 0x1407655a6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x1407655b0: imul rax, rcx
    rax = v5789;

    // 0x1407655b4: add rdx, rax
    rdx = t84;

    // 0x1407655c8: mov r11, qword ptr [rbp - 0x50]
    r11 = v3371;

    // 0x1407655cc: add rsi, r11
    rsi = t85;

    // 0x1407655cf: sub r14, rsi
    r14 = t86;

    // 0x1407655dc: add r14, rdi
    r14 = t87;

    // 0x1407655df: mov rax, qword ptr [rbp - 0x38]
    rax = v4980;

    // 0x1407655e3: imul rax, r14
    rax = t88;

    // 0x1407655e7: add rsi, rax
    rsi = t89;

    // 0x1407655ea: sub rdi, rsi
    rdi = t90;

    // 0x1407655ed: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5151;

    // 0x1407655f4: lea rdx, [rdi + rcx]
    rdx = v5917;

    // 0x1407655f8: imul rdx, qword ptr [rbp - 0x40]
    rdx = v5927;

    // 0x1407655fd: add rax, rdx
    rax = t91;

    // 0x140765609: mov r8, qword ptr [rbp - 0x20]
    r8 = v4870;

    // 0x140765610: sub r14, rax
    r14 = t92;

    // 0x140765648: add rax, r11
    rax = t93;

    // 0x14076564b: add rax, rcx
    rax = t94;

    // 0x14076564e: add r8, rdi
    r8 = v5917;

    // 0x140765651: mov rcx, rax
    rcx = v6024;

    // 0x140765654: and rcx, r9
    rcx = t95;

    // 0x140765657: add rcx, rdi
    rcx = t96;

    // 0x14076565a: sub r8, rdx
    r8 = t97;

    // 0x14076565d: sub rcx, rdx
    rcx = t98;

    // 0x140765660: add rdx, rsi
    rdx = t99;

    // 0x140765663: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5420;

    // 0x140765667: or rdi, rbx
    rdi = v5594;

    // 0x14076566a: mov rsi, r14
    rsi = v5967;

    // 0x14076566d: imul rsi, rdi
    rsi = v6090;

    // 0x140765671: mov rbx, rdi
    rbx = v6083;

    // 0x140765674: sub r8, rsi
    r8 = t100;

    // 0x140765677: sub rcx, rsi
    rcx = t101;

    // 0x14076567a: sub r14, rsi
    r14 = t102;

    // 0x14076567d: add rdx, rsi
    rdx = t103;

    // 0x140765688: sub rcx, r8
    rcx = v6106;

    // 0x14076568b: sub r14, r8
    r14 = v6114;

    // 0x14076568e: add rdx, r8
    rdx = v6122;

    // 0x140765695: imul rcx, r12
    rcx = v6145;

    // 0x140765699: sub r14, rcx
    r14 = t104;

    // 0x14076569c: add rdx, rcx
    rdx = t105;

    // 0x1407656a9: add rcx, rdx
    rcx = t106;

    // 0x1407656ac: mov r11, qword ptr [rbp - 0x18]
    r11 = v5825;

    // 0x1407656b0: imul r14, r11
    r14 = v6184;

    // 0x1407656b4: add rcx, r14
    rcx = t107;

    // 0x1407656c5: mov r9, r10
    r9 = v5569;

    // 0x1407656d8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4840;

    // 0x1407656dc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4786;

    // 0x1407656e3: sub r14, rdi
    r14 = t108;

    // 0x1407656e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4980;

    // 0x1407656ea: mov rcx, rsi
    rcx = v6268;

    // 0x1407656ed: imul rcx, r14
    rcx = t109;

    // 0x1407656f1: add rdi, rcx
    rdi = t110;

    // 0x1407656f4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3371;

    // 0x1407656f8: sub rdx, rdi
    rdx = t111;

    // 0x1407656fb: add r10, rdx
    r10 = t112;

    // 0x1407656fe: mov r8, qword ptr [rbp - 0x40]
    r8 = v5230;

    // 0x140765702: imul r10, r8
    r10 = v6294;

    // 0x140765706: add rcx, r10
    rcx = t113;

    // 0x140765709: sub r14, rcx
    r14 = t114;

    // 0x14076570c: mov rdx, r14
    rdx = v6316;

    // 0x14076570f: imul rdx, rbx
    rdx = v6324;

    // 0x140765717: sub r15, rdi
    r15 = t115;

    // 0x14076571a: sub r15, r10
    r15 = t116;

    // 0x140765726: shr rax, cl
    rax = t117;

    // 0x140765729: sub r15, rdx
    r15 = t118;

    // 0x140765730: sub rax, rdi
    rax = t119;

    // 0x140765733: sub rax, r10
    rax = t120;

    // 0x140765736: sub rax, rdx
    rax = t121;

    // 0x140765739: sub rax, r15
    rax = v6409;

    // 0x14076573c: add r15, rdx
    r15 = v6326;

    // 0x14076573f: add r10, rdi
    r10 = t122;

    // 0x140765742: sub r14, r15
    r14 = t123;

    // 0x140765745: add r10, r15
    r10 = t124;

    // 0x140765748: imul rax, r12
    rax = v6417;

    // 0x14076574c: sub r14, rax
    r14 = t125;

    // 0x14076574f: add r10, rax
    r10 = t126;

    // 0x140765752: imul r14, r11
    r14 = v6461;

    // 0x140765756: add r10, r14
    r10 = t127;

    // 0x14076576a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4814;

    // 0x140765771: sub rcx, rax
    rcx = t128;

    // 0x14076577b: mov rdi, r8
    rdi = v6302;

    // 0x14076577e: or rdi, rsi
    rdi = t129;

    // 0x140765781: or rdi, rbx
    rdi = t130;

    // 0x14076578e: lea rax, [rcx + r14]
    rax = t131;

    // 0x140765792: imul rdi, rax
    rdi = t132;

    // 0x140765796: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4870;

    // 0x14076579c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4827;

    // 0x1407657a0: or eax, ecx
    rax = t133;

    // 0x1407657a2: lea r9d, [rdx + rcx]
    r9 = t134;

    // 0x1407657a6: mov rsi, rcx
    rsi = v6558;

    // 0x1407657a9: mov ebx, r9d
    rbx = t134;

    // 0x1407657b8: and ebx, ecx
    rbx = t135;

    // 0x1407657bd: mov r8, rdx
    r8 = v6554;

    // 0x1407657ca: mov rcx, rsi
    rcx = v6571;

    // 0x1407657cd: shr rcx, 0x18
    rcx = t136;

    // 0x1407657d1: lea r12d, [r8 + rcx]
    r12 = t137;

    // 0x1407657d5: or r8d, ecx
    r8 = t138;

    // 0x1407657dc: seta sil
    rsi = t139;

    // 0x1407657e6: seta r13b
    r13 = t140;

    // 0x1407657ea: add r12d, esi
    r12 = t141;

    // 0x1407657ed: mov ebx, r12d
    rbx = t141;

    // 0x1407657f0: sub r12d, r8d
    r12 = t142;

    // 0x1407657f3: sub r12d, r13d
    r12 = t143;

    // 0x1407657f6: mov r15d, r12d
    r15 = t143;

    // 0x1407657f9: shl r12, 0x18
    r12 = t144;

    // 0x1407657fd: or r9, r12
    r9 = v6712;

    // 0x140765805: and ebx, eax
    rbx = t145;

    // 0x140765807: and r15d, eax
    r15 = t146;

    // 0x140765812: mov rax, qword ptr [rbp - 0x28]
    rax = v4827;

    // 0x140765816: shr rax, 0x30
    rax = t147;

    // 0x14076581e: or edx, eax
    rdx = t148;

    // 0x140765828: seta dl
    rdx = t149;

    // 0x14076582b: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x140765834: sub ecx, eax
    rcx = t150;

    // 0x140765836: add ecx, esi
    rcx = t151;

    // 0x14076583e: and ecx, r11d
    rcx = t152;

    // 0x14076584d: sete r11b
    r11 = t153;

    // 0x140765851: and r11d, esi
    r11 = t154;

    // 0x140765854: or r11d, edx
    r11 = t155;

    // 0x14076585c: seta cl
    rcx = t156;

    // 0x14076585f: add eax, r8d
    rax = t157;

    // 0x140765862: add eax, r13d
    rax = t158;

    // 0x140765865: neg eax
    rax = t159;

    // 0x14076586c: and eax, edx
    rax = t160;

    // 0x140765873: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x14076587a: mov rax, qword ptr [rbp - 0x10]
    rax = v5847;

    // 0x140765881: mov rax, qword ptr [rbp - 0x70]
    rax = v6216;

    // 0x14076588d: sete dl
    rdx = t161;

    // 0x140765890: and edx, r13d
    rdx = t162;

    // 0x140765893: or edx, ecx
    rdx = t163;

    // 0x140765895: add edx, dword ptr [rbp - 0x68]
    rdx = t164;

    // 0x140765898: mov rax, qword ptr [rbp - 0x20]
    rax = v6744;

    // 0x14076589c: add eax, dword ptr [rbp - 0x28]
    rax = t165;

    // 0x14076589f: add eax, r11d
    rax = t166;

    // 0x1407658a2: sub eax, edx
    rax = t167;

    // 0x1407658a4: mov rcx, rax
    rcx = v7042;

    // 0x1407658b1: and rax, r9
    rax = t168;

    // 0x1407658b4: shl rcx, 0x30
    rcx = t169;

    // 0x1407658b8: add rax, rcx
    rax = t170;

    // 0x1407658bb: sub r14, rdi
    r14 = t171;

    // 0x1407658be: mov rcx, r14
    rcx = v7076;

    // 0x1407658c1: add r14, qword ptr [rbp - 0x98]
    r14 = t172;

    // 0x1407658c8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6491;

    // 0x1407658cc: sub rcx, rdx
    rcx = t173;

    // 0x1407658cf: add rdi, rdx
    rdi = t174;

    // 0x1407658d2: add rax, rcx
    rax = t175;

    // 0x1407658d5: mov r8, qword ptr [rbp - 0x58]
    r8 = v5714;

    // 0x1407658dd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5151;

    // 0x1407658e4: add rcx, r15
    rcx = v7096;

    // 0x1407658e7: sub rcx, rax
    rcx = v7128;

    // 0x1407658ea: sub r14, rax
    r14 = v7086;

    // 0x1407658ed: add rdi, rax
    rdi = v7104;

    // 0x1407658f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v5777;

    // 0x1407658f4: imul rcx, r13
    rcx = v7136;

    // 0x1407658f8: sub r14, rcx
    r14 = t176;

    // 0x1407658fb: add rdi, rcx
    rdi = t177;

    // 0x140765908: add rax, rdi
    rax = t178;

    // 0x14076590b: mov r12, qword ptr [rbp - 0x18]
    r12 = v5825;

    // 0x14076590f: imul r14, r12
    r14 = v7166;

    // 0x140765913: add rax, r14
    rax = t179;

    // 0x140765927: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x140765941: mov r9, qword ptr [rbp - 0x100]
    r9 = v2805;

    // 0x140765952: or rax, r8
    rax = v7120;

    // 0x140765955: mov r14, r8
    r14 = v7120;

    // 0x14076596e: add r8, rsi
    r8 = v7243;

    // 0x140765979: add rdi, qword ptr [rbp - 0x80]
    rdi = v5986;

    // 0x14076598b: add rdi, rax
    rdi = v7293;

    // 0x14076598e: add rdx, rax
    rdx = v7285;

    // 0x140765991: imul rdi, r13
    rdi = v7307;

    // 0x140765995: add r8, rdi
    r8 = v7323;

    // 0x14076599b: imul rdx, r12
    rdx = v7335;

    // 0x1407659a9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4853;

    // 0x1407659b0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4596;

    // 0x1407659b7: sub r9, rdi
    r9 = t180;

    // 0x1407659c4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4980;

    // 0x1407659c8: imul rax, rdx
    rax = t181;

    // 0x1407659d6: imul r8, rdx
    r8 = t182;

    // 0x1407659da: imul rdx, r9
    rdx = t183;

    // 0x1407659de: add rdi, rdx
    rdi = t184;

    // 0x1407659e1: sub rcx, rdi
    rcx = t185;

    // 0x1407659ee: add rsi, rcx
    rsi = t186;

    // 0x1407659f1: mov r10, qword ptr [rbp - 0x40]
    r10 = v5230;

    // 0x1407659f5: imul rsi, r10
    rsi = v7414;

    // 0x1407659f9: add rdx, rsi
    rdx = t187;

    // 0x1407659fc: sub r9, rdx
    r9 = t188;

    // 0x1407659ff: mov r11, qword ptr [rbp - 0x78]
    r11 = v6096;

    // 0x140765a03: imul r11, r9
    r11 = v7436;

    // 0x140765a07: sub r15, rdi
    r15 = t189;

    // 0x140765a0a: sub r15, rsi
    r15 = t190;

    // 0x140765a0d: sub r15, r11
    r15 = t191;

    // 0x140765a14: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4799;

    // 0x140765a1b: sub rdx, rdi
    rdx = t192;

    // 0x140765a1e: sub rdx, rsi
    rdx = t193;

    // 0x140765a21: sub rdx, r11
    rdx = t194;

    // 0x140765a24: sub rdx, r15
    rdx = v7496;

    // 0x140765a27: add r15, r11
    r15 = v7446;

    // 0x140765a2a: add rsi, rdi
    rsi = t195;

    // 0x140765a2d: mov rcx, r9
    rcx = v7436;

    // 0x140765a30: sub rcx, r15
    rcx = t196;

    // 0x140765a33: add rsi, r15
    rsi = t197;

    // 0x140765a36: imul rdx, r13
    rdx = v7504;

    // 0x140765a3a: sub rcx, rdx
    rcx = t198;

    // 0x140765a3d: add rsi, rdx
    rsi = t199;

    // 0x140765a40: imul rcx, r12
    rcx = v7550;

    // 0x140765a44: add rsi, rcx
    rsi = t200;

    // 0x140765a72: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4771;

    // 0x140765ae4: add rcx, r8
    rcx = t201;

    // 0x140765ae7: imul rcx, r10
    rcx = v7742;

    // 0x140765aeb: sub r8, rcx
    r8 = t202;

    // 0x140765af8: add rdx, r8
    rdx = t203;

    // 0x140765b00: sub r8, rdx
    r8 = v7754;

    // 0x140765b0d: add rsi, r8
    rsi = t204;

    // 0x140765b10: imul rsi, qword ptr [rbp - 0x88]
    rsi = v7786;

    // 0x140765b18: sub r8, rsi
    r8 = t205;

    // 0x140765b25: add rdi, r8
    rdi = t206;

    // 0x140765b2c: sub r8, rdi
    r8 = v7798;

    // 0x140765b39: add r9, r8
    r9 = t207;

    // 0x140765b3c: imul r9, r13
    r9 = v7830;

    // 0x140765b40: sub r8, r9
    r8 = t208;

    // 0x140765b4d: add r10, r8
    r10 = t209;

    // 0x140765b50: imul r10, r12
    r10 = v7852;

    // 0x140765b54: add rax, qword ptr [rbp - 0xd0]
    rax = t210;

    // 0x140765b5b: add rax, rcx
    rax = t211;

    // 0x140765b5e: add rax, rdx
    rax = v7872;

    // 0x140765b61: add rax, rsi
    rax = t212;

    // 0x140765b64: add rax, rdi
    rax = v7888;

    // 0x140765b67: add rax, r9
    rax = t213;

    // 0x140765b6a: add rax, r10
    rax = t214;

    // 0x140765b77: add rcx, rax
    rcx = t215;

    // 0x140765b7a: add rcx, qword ptr [rbp - 0x10]
    rcx = t216;

    // 0x140765b7e: mov r12, rbx
    r12 = v6955;

    // 0x140765b88: pop rbp
    rbp = v2057;

    // 0x142bd308f: mov rbp, rsp
    rbp = v7953;

    // 0x142bd30a0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142bd30af: mov r14, qword ptr [r12 + 0x1ac]
    r14 = v7721;

    // 0x142bd30c1: imul r12, rax
    r12 = t217;

    // 0x142bd30ca: mov r15d, r12d
    r15 = t218;

    // 0x142bd30cd: and r15d, esi
    r15 = t219;

    // 0x142bd30d5: lea edi, [r12 + rax]
    rdi = t220;

    // 0x142bd30d9: and edi, esi
    rdi = t221;

    // 0x142bd30db: mov rdx, r12
    rdx = v8003;

    // 0x142bd30de: shr rdx, 0x1c
    rdx = t222;

    // 0x142bd30e2: mov ecx, edx
    rcx = t223;

    // 0x142bd30e4: and ecx, esi
    rcx = t224;

    // 0x142bd30ed: setb cl
    rcx = t225;

    // 0x142bd30f0: lea eax, [rcx + rdx]
    rax = t226;

    // 0x142bd30f3: mov r8, rax
    r8 = v8078;

    // 0x142bd30f6: shl r8, 0x1c
    r8 = t227;

    // 0x142bd30fa: or rdi, r8
    rdi = t228;

    // 0x142bd30fd: mov r9, r12
    r9 = v8003;

    // 0x142bd3107: shr r9, 0x38
    r9 = t229;

    // 0x142bd3110: sete al
    rax = t230;

    // 0x142bd3113: and cl, al
    rcx = t231;

    // 0x142bd3115: add cl, r9b
    rcx = t232;

    // 0x142bd3118: movzx eax, cl
    rax = t233;

    // 0x142bd311b: shl rax, 0x38
    rax = t234;

    // 0x142bd3129: and rdi, rcx
    rdi = t235;

    // 0x142bd312c: or rdi, rax
    rdi = t236;

    // 0x142bd3182: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7938;

    // 0x142bd3189: mov r10, qword ptr [rcx + 0x120]
    r10 = v2057;

    // 0x142bd3197: mov r11, rbx
    r11 = v8267;

    // 0x142bd319a: sub r11, r10
    r11 = t237;

    // 0x142bd319d: mov rcx, r11
    rcx = v8271;

    // 0x142bd31a0: sub rcx, rax
    rcx = t238;

    // 0x142bd31ad: add r8, rcx
    r8 = t239;

    // 0x142bd31b9: imul r8, rcx
    r8 = v8291;

    // 0x142bd31bd: add rax, r10
    rax = t240;

    // 0x142bd31c0: mov r13, r10
    r13 = v8265;

    // 0x142bd31c3: add rax, r8
    rax = t241;

    // 0x142bd31ca: mov rax, rbx
    rax = v8267;

    // 0x142bd31cd: sub rax, rdi
    rax = t242;

    // 0x142bd31d0: imul rax, rcx
    rax = v8345;

    // 0x142bd31d8: lea r10d, [r12 + 4]
    r10 = t243;

    // 0x142bd31e2: and r10d, eax
    r10 = t244;

    // 0x142bd31e8: adc edx, 0
    rdx = t245;

    // 0x142bd31eb: mov edi, edx
    rdi = t245;

    // 0x142bd31ed: shl rdx, 0x1c
    rdx = t246;

    // 0x142bd31f1: or r10, rdx
    r10 = t247;

    // 0x142bd31f4: and edi, eax
    rdi = t248;

    // 0x142bd31f9: adc r9b, 0
    r9 = t249;

    // 0x142bd31fd: movzx edx, r9b
    rdx = t250;

    // 0x142bd3201: shl rdx, 0x38
    rdx = t251;

    // 0x142bd320f: and r10, rsi
    r10 = t252;

    // 0x142bd3212: or r10, rdx
    r10 = t253;

    // 0x142bd3222: mov rdx, r11
    rdx = v8271;

    // 0x142bd3225: sub rdx, rdi
    rdx = t254;

    // 0x142bd3232: add rsi, rdx
    rsi = t255;

    // 0x142bd3235: imul rsi, rcx
    rsi = v8486;

    // 0x142bd3239: add rdi, r13
    rdi = t256;

    // 0x142bd3243: add rdi, rsi
    rdi = t257;

    // 0x142bd3257: mov r12, qword ptr [rbp - 0x90]
    r12 = v7938;

    // 0x142bd325e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x142bd3266: mov rdx, rbx
    rdx = v8267;

    // 0x142bd326c: mov rdi, rdx
    rdi = v8551;

    // 0x142bd327f: sub rbx, r10
    rbx = t258;

    // 0x142bd3282: imul rbx, rcx
    rbx = v8579;

    // 0x142bd328a: imul rsi, rcx
    rsi = v8571;

    // 0x142bd32a2: mov rbx, r8
    rbx = v8623;

    // 0x142bd32cb: imul r8, rbx
    r8 = v8654;

    // 0x142bd32f3: imul rsi, rcx
    rsi = v8720;

    // 0x142bd3324: imul rdi, rbx
    rdi = v8759;

    // 0x142bd333c: sub r11, rsi
    r11 = t259;

    // 0x142bd3349: add rdx, r11
    rdx = t260;

    // 0x142bd334c: imul rdx, rcx
    rdx = v8836;

    // 0x142bd3350: add rsi, r13
    rsi = t261;

    // 0x142bd3353: add rsi, rdx
    rsi = t262;

    // 0x142bd335a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142bd33aa: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8906;

    // 0x142bd33cc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8195;

    // 0x142bd33d0: imul rcx, rdi
    rcx = v8958;

    // 0x142bd341f: imul rdx, rdi
    rdx = v9073;

    // 0x142bd3456: mov r15, rcx
    r15 = v9138;

    // 0x142bd3459: imul rsi, rbx
    rsi = v9112;

    // 0x142bd345d: mov r13, rbx
    r13 = v8625;

    // 0x142bd3464: mov r9, qword ptr [r12 + 0x1a4]
    r9 = v7698;

    // 0x142bd346c: mov r11, r12
    r11 = v8545;

    // 0x142bd3479: mov r8, r9
    r8 = v9165;

    // 0x142bd3483: mov rdx, r8
    rdx = v9180;

    // 0x142bd3491: mov rbx, r8
    rbx = v9180;

    // 0x142bd34b2: mov r12, r9
    r12 = v9165;

    // 0x142bd34bc: mov rdx, r12
    rdx = v9260;

    // 0x142bd34c3: mov rsi, r12
    rsi = v9260;

    // 0x142bd34e8: mov r8, r9
    r8 = v9165;

    // 0x142bd34f2: mov rdx, r8
    rdx = v9326;

    // 0x142bd34f9: mov r12, r8
    r12 = v9326;

    // 0x142bd3527: mov r8, r9
    r8 = v9165;

    // 0x142bd3531: mov rdx, r8
    rdx = v9397;

    // 0x142bd3538: mov r12, r8
    r12 = v9397;

    // 0x142bd355c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9026;

    // 0x142bd3563: imul rdx, r13
    rdx = v9457;

    // 0x142bd358b: mov rcx, qword ptr [r11]
    rcx = v6957;

    // 0x142bd3595: mov rcx, qword ptr [r11 + 8]
    rcx = v6970;

    // 0x142bd359d: mov rcx, qword ptr [r11 + 0x30]
    rcx = v6481;

    // 0x142bd35a5: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x142bd35b0: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v7198;

    // 0x142bd35be: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v7347;

    // 0x142bd35cc: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x142bd35da: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x142bd35e8: mov rcx, qword ptr [r11 + 0x170]
    rcx = v7570;

    // 0x142bd3603: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8160;

    // 0x142bd3607: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8353;

    // 0x142bd3624: mov rdx, r9
    rdx = v9659;

    // 0x142bd362b: mov r13, r9
    r13 = v9659;

    // 0x142bd3642: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8324;

    // 0x142bd3663: mov rax, qword ptr [rbp - 0x28]
    rax = v8587;

    // 0x142bd366e: mov r11, rcx
    r11 = v9746;

    // 0x142bd367b: mov r10, r12
    r10 = v9744;

    // 0x142bd367e: xor r10, rsi
    r10 = v9750;

    // 0x142bd3685: mov rdx, r10
    rdx = v9761;

    // 0x142bd3693: mov r9, r10
    r9 = v9761;

    // 0x142bd36a3: mov r15, r11
    r15 = v9811;

    // 0x142bd36b4: mov rbx, r12
    rbx = v9744;

    // 0x142bd36b7: xor rbx, r11
    rbx = v9831;

    // 0x142bd36be: mov rdx, rbx
    rdx = v9842;

    // 0x142bd36c5: mov r8, rbx
    r8 = v9842;

    // 0x142bd36ed: mov r10, r12
    r10 = v9744;

    // 0x142bd36f0: xor r10, rsi
    r10 = v9904;

    // 0x142bd36f7: mov rdx, r10
    rdx = v9915;

    // 0x142bd36fe: mov r11, r10
    r11 = v9915;

    // 0x142bd373f: mov r15, r14
    r15 = v7999;

    // 0x142bd3742: mov r14, qword ptr [rbp - 0x10]
    r14 = v8225;

    // 0x142bd3757: sub rsi, rdi
    rsi = v10025;

    // 0x142bd375a: imul rsi, rdx
    rsi = v10027;

    // 0x142bd3775: mov r10, r12
    r10 = v9744;

    // 0x142bd3778: xor r10, r8
    r10 = v10059;

    // 0x142bd377f: mov rdx, r10
    rdx = v10070;

    // 0x142bd3786: mov r11, r10
    r11 = v10070;

    // 0x142bd379a: mov r8, r14
    r8 = v10005;

    // 0x142bd37c5: mov rbx, rdx
    rbx = v10156;

    // 0x142bd37d6: mov r10, r12
    r10 = v9744;

    // 0x142bd37e0: xor r10, r8
    r10 = v10176;

    // 0x142bd37e7: mov rdx, r10
    rdx = v10198;

    // 0x142bd37ee: mov r11, r10
    r11 = v10198;

    // 0x142bd37f8: shr r11, cl
    r11 = v10215;

    // 0x142bd3805: add rsi, rdi
    rsi = v10035;

    // 0x142bd3822: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7986;

    // 0x142bd3829: mov r8, r10
    r8 = v10277;

    // 0x142bd382c: xor r8, rdi
    r8 = t263;

    // 0x142bd382f: imul r8, rdi
    r8 = t264;

    // 0x142bd3833: mov rdx, r8
    rdx = v10288;

    // 0x142bd3836: shr rdx, 0x3c
    rdx = t265;

    // 0x142bd3841: mov r9, r8
    r9 = v10288;

    // 0x142bd3846: shr r9, cl
    r9 = t266;

    // 0x142bd3849: mov ecx, edx
    rcx = t267;

    // 0x142bd384b: shr r9, cl
    r9 = t268;

    // 0x142bd3852: add r14, rsi
    r14 = v10249;

    // 0x142bd3855: xor r9, r8
    r9 = t269;

    // 0x142bd3858: imul r9, rdi
    r9 = t270;

    // 0x142bd3866: mov rdi, r10
    rdi = v10277;

    // 0x142bd3869: xor rdi, rsi
    rdi = t271;

    // 0x142bd386c: imul rdi, rsi
    rdi = t272;

    // 0x142bd3870: mov rdx, rdi
    rdx = v10373;

    // 0x142bd3873: shr rdx, 0x3c
    rdx = t273;

    // 0x142bd3877: mov r8, rdi
    r8 = v10373;

    // 0x142bd387c: shr r8, cl
    r8 = t274;

    // 0x142bd387f: mov ecx, edx
    rcx = t275;

    // 0x142bd3881: shr r8, cl
    r8 = t276;

    // 0x142bd3884: xor r8, rdi
    r8 = t277;

    // 0x142bd3887: imul r8, rsi
    r8 = t278;

    // 0x142bd388b: xor r8, r9
    r8 = t279;

    // 0x142bd3898: xor rsi, r8
    rsi = t280;

    // 0x142bd38a5: mov r8, r10
    r8 = v10277;

    // 0x142bd38a8: mov r11, r10
    r11 = v10277;

    // 0x142bd38ab: xor r8, rdi
    r8 = t281;

    // 0x142bd38ae: imul r8, rdi
    r8 = t282;

    // 0x142bd38b2: mov rdx, r8
    rdx = v10447;

    // 0x142bd38b5: shr rdx, 0x3c
    rdx = t283;

    // 0x142bd38b9: mov r10, r8
    r10 = v10447;

    // 0x142bd38be: shr r10, cl
    r10 = t284;

    // 0x142bd38c1: mov ecx, edx
    rcx = t285;

    // 0x142bd38c3: shr r10, cl
    r10 = t286;

    // 0x142bd38c6: xor r10, r8
    r10 = t287;

    // 0x142bd38c9: imul r10, rdi
    r10 = t288;

    // 0x142bd38cd: xor r10, r9
    r10 = t289;

    // 0x142bd38da: xor rcx, r10
    rcx = t290;

    // 0x142bd38e0: mov r13, r15
    r13 = v10003;

    // 0x142bd38e3: mov r10, qword ptr [rbp - 0x20]
    r10 = v8195;

    // 0x142bd38fe: imul rdi, rdx
    rdi = v10523;

    // 0x142bd3902: mov r15, rdi
    r15 = v10544;

    // 0x142bd3905: or rcx, rsi
    rcx = t291;

    // 0x142bd3908: sete bl
    rbx = t292;

    // 0x142bd3915: mov rdi, r11
    rdi = v10438;

    // 0x142bd3918: xor rdi, rsi
    rdi = t293;

    // 0x142bd391b: imul rdi, rsi
    rdi = t294;

    // 0x142bd391f: mov rdx, rdi
    rdx = v10570;

    // 0x142bd3922: shr rdx, 0x3c
    rdx = t295;

    // 0x142bd3926: mov r8, rdi
    r8 = v10570;

    // 0x142bd392b: shr r8, cl
    r8 = t296;

    // 0x142bd392e: mov ecx, edx
    rcx = t297;

    // 0x142bd3930: shr r8, cl
    r8 = t298;

    // 0x142bd393d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8517;

    // 0x142bd3945: and bl, r10b
    rbx = t299;

    // 0x142bd3948: xor r8, rdi
    r8 = t300;

    // 0x142bd394b: imul r8, rsi
    r8 = t301;

    // 0x142bd394f: xor r8, r9
    r8 = t302;

    // 0x142bd3961: sete dl
    rdx = t303;

    // 0x142bd3964: mov r10, rdx
    r10 = v10657;

    // 0x142bd3971: mov rdi, r11
    rdi = v10438;

    // 0x142bd3974: xor rdi, rsi
    rdi = t304;

    // 0x142bd3977: imul rdi, rsi
    rdi = t305;

    // 0x142bd397b: mov rdx, rdi
    rdx = v10672;

    // 0x142bd397e: shr rdx, 0x3c
    rdx = t306;

    // 0x142bd3982: mov r8, rdi
    r8 = v10672;

    // 0x142bd3987: shr r8, cl
    r8 = t307;

    // 0x142bd398a: mov ecx, edx
    rcx = t308;

    // 0x142bd398c: shr r8, cl
    r8 = t309;

    // 0x142bd398f: movzx eax, bl
    rax = t310;

    // 0x142bd3992: and r10d, eax
    r10 = t311;

    // 0x142bd3999: xor r8, rdi
    r8 = t312;

    // 0x142bd399c: imul r8, rsi
    r8 = t313;

    // 0x142bd39a0: xor r8, r9
    r8 = t314;

    // 0x142bd39a3: sub r8, r14
    r8 = t315;

    // 0x142bd39ad: sub r8, r15
    r8 = t316;

    // 0x142bd39b0: mov rbx, r15
    rbx = v10548;

    // 0x142bd39c1: add r15, r8
    r15 = t317;

    // 0x142bd39ce: mov r8, qword ptr [rbp - 0x18]
    r8 = v9542;

    // 0x142bd39d2: mov rdi, r8
    rdi = v10799;

    // 0x142bd39d5: xor rdi, rsi
    rdi = t318;

    // 0x142bd39d8: imul rdi, rsi
    rdi = t319;

    // 0x142bd39dc: mov rdx, rdi
    rdx = v10810;

    // 0x142bd39df: shr rdx, 0x3c
    rdx = t320;

    // 0x142bd39f1: mov r10, rdi
    r10 = v10810;

    // 0x142bd39f6: shr r10, cl
    r10 = t321;

    // 0x142bd39f9: mov ecx, edx
    rcx = t322;

    // 0x142bd39fb: shr r10, cl
    r10 = t323;

    // 0x142bd39fe: xor r10, rdi
    r10 = t324;

    // 0x142bd3a01: imul r10, rsi
    r10 = t325;

    // 0x142bd3a0f: mov rdi, r8
    rdi = v10799;

    // 0x142bd3a12: mov r9, r8
    r9 = v10799;

    // 0x142bd3a15: xor rdi, rsi
    rdi = t326;

    // 0x142bd3a18: imul rdi, rsi
    rdi = t327;

    // 0x142bd3a1c: mov rdx, rdi
    rdx = v10896;

    // 0x142bd3a1f: shr rdx, 0x3c
    rdx = t328;

    // 0x142bd3a23: mov r11, rdi
    r11 = v10896;

    // 0x142bd3a28: shr r11, cl
    r11 = t329;

    // 0x142bd3a2b: mov ecx, edx
    rcx = t330;

    // 0x142bd3a2d: shr r11, cl
    r11 = t331;

    // 0x142bd3a30: xor r11, rdi
    r11 = t332;

    // 0x142bd3a33: imul r11, rsi
    r11 = t333;

    // 0x142bd3a37: xor r11, r10
    r11 = t334;

    // 0x142bd3a44: xor r8, r11
    r8 = t335;

    // 0x142bd3a51: mov rdi, r9
    rdi = v10887;

    // 0x142bd3a54: mov r12, r9
    r12 = v10887;

    // 0x142bd3a57: xor rdi, rsi
    rdi = t336;

    // 0x142bd3a5a: imul rdi, rsi
    rdi = t337;

    // 0x142bd3a5e: mov rdx, rdi
    rdx = v10970;

    // 0x142bd3a61: shr rdx, 0x3c
    rdx = t338;

    // 0x142bd3a65: mov r11, rdi
    r11 = v10970;

    // 0x142bd3a6a: shr r11, cl
    r11 = t339;

    // 0x142bd3a6d: mov ecx, edx
    rcx = t340;

    // 0x142bd3a6f: shr r11, cl
    r11 = t341;

    // 0x142bd3a72: xor r11, rdi
    r11 = t342;

    // 0x142bd3a75: imul r11, rsi
    r11 = t343;

    // 0x142bd3a79: xor r11, r10
    r11 = t344;

    // 0x142bd3a86: xor rcx, r11
    rcx = t345;

    // 0x142bd3a89: imul r15, qword ptr [rbp - 0x10]
    r15 = t346;

    // 0x142bd3a91: mov r11, qword ptr [rbp - 0x50]
    r11 = v8625;

    // 0x142bd3a98: lea rdi, [rbx + r15]
    rdi = t347;

    // 0x142bd3a9c: add rdi, r14
    rdi = t348;

    // 0x142bd3aa9: sub rsi, rdi
    rsi = t349;

    // 0x142bd3ab3: imul rsi, rdx
    rsi = v11058;

    // 0x142bd3ab7: or rcx, r8
    rcx = t350;

    // 0x142bd3ac4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8682;

    // 0x142bd3ad6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8798;

    // 0x142bd3ae2: sete r8b
    r8 = t351;

    // 0x142bd3af0: mov rdx, r12
    rdx = v10961;

    // 0x142bd3af3: xor rdx, r9
    rdx = t352;

    // 0x142bd3af6: imul rdx, r9
    rdx = t353;

    // 0x142bd3afa: mov rbx, rdx
    rbx = v11126;

    // 0x142bd3afd: shr rbx, 0x3c
    rbx = t354;

    // 0x142bd3b01: mov r13, rdx
    r13 = v11126;

    // 0x142bd3b06: shr r13, cl
    r13 = t355;

    // 0x142bd3b09: mov ecx, ebx
    rcx = t356;

    // 0x142bd3b0b: shr r13, cl
    r13 = t357;

    // 0x142bd3b18: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8856;

    // 0x142bd3b1c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9555;

    // 0x142bd3b27: and r8b, r11b
    r8 = t358;

    // 0x142bd3b2a: xor r13, rdx
    r13 = t359;

    // 0x142bd3b2d: imul r13, r9
    r13 = t360;

    // 0x142bd3b31: xor r13, r10
    r13 = t361;

    // 0x142bd3b43: sete dl
    rdx = t362;

    // 0x142bd3b46: mov r11, rdx
    r11 = v11219;

    // 0x142bd3b53: mov r12, qword ptr [rbp - 0x18]
    r12 = v9542;

    // 0x142bd3b57: mov rbx, r12
    rbx = v11225;

    // 0x142bd3b5a: xor rbx, r9
    rbx = t363;

    // 0x142bd3b5d: imul rbx, r9
    rbx = t364;

    // 0x142bd3b61: mov rdx, rbx
    rdx = v11236;

    // 0x142bd3b64: shr rdx, 0x3c
    rdx = t365;

    // 0x142bd3b68: mov r13, rbx
    r13 = v11236;

    // 0x142bd3b6d: shr r13, cl
    r13 = t366;

    // 0x142bd3b70: mov ecx, edx
    rcx = t367;

    // 0x142bd3b72: shr r13, cl
    r13 = t368;

    // 0x142bd3b75: movzx eax, r8b
    rax = t369;

    // 0x142bd3b79: and r11d, eax
    r11 = t370;

    // 0x142bd3b7c: xor r13, rbx
    r13 = t371;

    // 0x142bd3b7f: imul r13, r9
    r13 = t372;

    // 0x142bd3b83: xor r13, r10
    r13 = t373;

    // 0x142bd3b86: sub r13, qword ptr [rbp - 0xc8]
    r13 = t374;

    // 0x142bd3b8d: sub r13, qword ptr [rbp - 0x48]
    r13 = t375;

    // 0x142bd3b91: sub r13, r15
    r13 = t376;

    // 0x142bd3b94: sub r13, rsi
    r13 = t377;

    // 0x142bd3ba1: add rax, r13
    rax = t378;

    // 0x142bd3ba4: add rdi, qword ptr [rbp - 0xb8]
    rdi = t379;

    // 0x142bd3bab: add rdi, rsi
    rdi = t380;

    // 0x142bd3bb8: add rcx, rdi
    rcx = t381;

    // 0x142bd3bbb: imul rax, r11
    rax = t382;

    // 0x142bd3bbf: mov r15, r11
    r15 = v11275;

    // 0x142bd3bc2: add rcx, rax
    rcx = t383;

    // 0x142bd3bc9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9811;

    // 0x142bd3bcd: mov r11, qword ptr [rbp - 0x60]
    r11 = v9529;

    // 0x142bd3bf1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10510;

    // 0x142bd3c00: mov rsi, r14
    rsi = v11094;

    // 0x142bd3c06: mov rdx, rax
    rdx = v11409;

    // 0x142bd3c09: sub rdx, r11
    rdx = t384;

    // 0x142bd3c0c: add rdx, rsi
    rdx = v11443;

    // 0x142bd3c0f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v11451;

    // 0x142bd3c1e: imul rsi, r11
    rsi = t385;

    // 0x142bd3c22: sub rax, rdx
    rax = t386;

    // 0x142bd3c25: add rsi, rax
    rsi = t387;

    // 0x142bd3c28: mov r10, qword ptr [rbp - 0x28]
    r10 = v10156;

    // 0x142bd3c3d: mov r9, rax
    r9 = v11469;

    // 0x142bd3c40: sub r9, r11
    r9 = t388;

    // 0x142bd3c43: add r8, qword ptr [rbp - 0xc0]
    r8 = t389;

    // 0x142bd3c4a: add r8, r9
    r8 = t390;

    // 0x142bd3c4d: sub r8, rsi
    r8 = v11518;

    // 0x142bd3c58: mov rdi, r14
    rdi = v11094;

    // 0x142bd3c68: add rcx, r8
    rcx = t391;

    // 0x142bd3c6b: add rdi, r9
    rdi = v11502;

    // 0x142bd3c6e: add rbx, r11
    rbx = v11395;

    // 0x142bd3c71: add rbx, rdx
    rbx = t392;

    // 0x142bd3c74: sub rdi, rsi
    rdi = v11570;

    // 0x142bd3c77: sub rax, rsi
    rax = v11469;

    // 0x142bd3c7a: add rbx, rsi
    rbx = v11586;

    // 0x142bd3c7d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10711;

    // 0x142bd3c81: or rdx, qword ptr [rbp - 0x30]
    rdx = t393;

    // 0x142bd3c85: imul rcx, rdx
    rcx = t394;

    // 0x142bd3c89: mov r9, rdx
    r9 = v11620;

    // 0x142bd3c90: sub rdi, rcx
    rdi = t395;

    // 0x142bd3c93: sub rax, rcx
    rax = t396;

    // 0x142bd3c96: add rbx, rcx
    rbx = t397;

    // 0x142bd3c99: mov r8, qword ptr [rbp - 0x20]
    r8 = v11066;

    // 0x142bd3c9d: imul rdi, r8
    rdi = v11644;

    // 0x142bd3ca1: sub rax, rdi
    rax = t398;

    // 0x142bd3ca4: add rbx, rdi
    rbx = t399;

    // 0x142bd3cab: imul rax, r15
    rax = t400;

    // 0x142bd3caf: add rbx, rax
    rbx = t401;

    // 0x142bd3cb6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9555;

    // 0x142bd3cbd: mov rsi, r12
    rsi = v11225;

    // 0x142bd3cc0: sub rsi, rcx
    rsi = t402;

    // 0x142bd3cc3: mov al, byte ptr [rbp - 0x58]
    rax = t403;

    // 0x142bd3cc6: or al, byte ptr [rbp - 1]
    rax = t403;

    // 0x142bd3cd7: or r10, rax
    r10 = v11758;

    // 0x142bd3cde: mov rax, r10
    rax = v11776;

    // 0x142bd3ce5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9607;

    // 0x142bd3cec: sub rdx, rcx
    rdx = t404;

    // 0x142bd3cef: sub rdx, rax
    rdx = v11802;

    // 0x142bd3cf2: imul rdx, r9
    rdx = t405;

    // 0x142bd3cf6: add rdx, rax
    rdx = v11818;

    // 0x142bd3cf9: add rcx, rdx
    rcx = t406;

    // 0x142bd3cfc: mov rax, rsi
    rax = v11728;

    // 0x142bd3cff: sub rax, rdx
    rax = t407;

    // 0x142bd3d02: neg rdx
    rdx = t408;

    // 0x142bd3d05: imul rdx, r8
    rdx = v11848;

    // 0x142bd3d09: add rcx, rdx
    rcx = t409;

    // 0x142bd3d0c: sub rax, rdx
    rax = t410;

    // 0x142bd3d0f: imul rax, r15
    rax = t411;

    // 0x142bd3d13: add rax, rcx
    rax = t412;

    // 0x142bd3d1d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9594;

    // 0x142bd3d24: or eax, r11d
    rax = t413;

    // 0x142bd3d27: lea r15d, [r14 + r11]
    r15 = t414;

    // 0x142bd3d2b: mov ecx, r15d
    rcx = t414;

    // 0x142bd3d31: mov eax, r11d
    rax = t415;

    // 0x142bd3d39: and eax, edx
    rax = t416;

    // 0x142bd3d3b: and ecx, edx
    rcx = t417;

    // 0x142bd3d40: mov rdi, r11
    rdi = v11901;

    // 0x142bd3d43: shr rdi, 0x1c
    rdi = t418;

    // 0x142bd3d47: mov r13d, edi
    r13 = t419;

    // 0x142bd3d4a: and r13d, edx
    r13 = t420;

    // 0x142bd3d53: mov r12, r14
    r12 = v11094;

    // 0x142bd3d5a: lea r8d, [r12 + rdi]
    r8 = t421;

    // 0x142bd3d5e: or edi, r12d
    rdi = t422;

    // 0x142bd3d6e: seta al
    rax = t423;

    // 0x142bd3d71: add r8d, esi
    r8 = t421;

    // 0x142bd3d74: mov edx, r8d
    rdx = t421;

    // 0x142bd3d77: and edx, r10d
    rdx = t424;

    // 0x142bd3d7d: sub r8d, eax
    r8 = t425;

    // 0x142bd3d80: and r10d, r8d
    r10 = t426;

    // 0x142bd3d83: shl r8, 0x1c
    r8 = t427;

    // 0x142bd3d87: or r15, r8
    r15 = v12071;

    // 0x142bd3d8a: mov r9, r11
    r9 = v11901;

    // 0x142bd3d8d: shr r9, 0x38
    r9 = t428;

    // 0x142bd3d91: mov r8, r14
    r8 = v11094;

    // 0x142bd3d9b: or bl, r9b
    rbx = t429;

    // 0x142bd3d9e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10510;

    // 0x142bd3dae: seta r13b
    r13 = t430;

    // 0x142bd3dc9: seta dl
    rdx = t431;

    // 0x142bd3dcc: mov r10, qword ptr [rbp - 0x110]
    r10 = v8997;

    // 0x142bd3dd3: mov r12, qword ptr [rbp - 0x98]
    r12 = v9459;

    // 0x142bd3dda: mov r13, qword ptr [rbp - 0x100]
    r13 = v9230;

    // 0x142bd3de5: add edi, eax
    rdi = t432;

    // 0x142bd3de7: neg edi
    rdi = t433;

    // 0x142bd3def: sete dil
    rdi = t434;

    // 0x142bd3df3: and al, dil
    rax = t435;

    // 0x142bd3df6: or al, dl
    rax = t436;

    // 0x142bd3df8: add al, bl
    rax = t437;

    // 0x142bd3dfa: mul cl
    rax = t438;

    // 0x142bd3dfc: add r8b, r9b
    r8 = t429;

    // 0x142bd3dff: add r8b, sil
    r8 = t429;

    // 0x142bd3e0c: and r15, rcx
    r15 = t439;

    // 0x142bd3e0f: add r8b, al
    r8 = t440;

    // 0x142bd3e12: movzx eax, r8b
    rax = t441;

    // 0x142bd3e16: shl rax, 0x38
    rax = t442;

    // 0x142bd3e1a: or r15, rax
    r15 = t443;

    // 0x142bd3e1d: mov rcx, r14
    rcx = v11094;

    // 0x142bd3e20: or rcx, r11
    rcx = v11901;

    // 0x142bd3e23: lea rax, [r14 + r11]
    rax = v11901;

    // 0x142bd3e27: mov rdx, rax
    rdx = v12310;

    // 0x142bd3e2d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9568;

    // 0x142bd3e34: sub r9, r15
    r9 = t444;

    // 0x142bd3e37: mov rcx, r9
    rcx = v12324;

    // 0x142bd3e3a: mov r13, qword ptr [rbp - 0x58]
    r13 = v11776;

    // 0x142bd3e42: mov r8, qword ptr [rbp - 0x120]
    r8 = v8925;

    // 0x142bd3e49: sub r8, r15
    r8 = t445;

    // 0x142bd3e4c: sub r8, rcx
    r8 = v12342;

    // 0x142bd3e4f: mov r12, qword ptr [rbp - 0x48]
    r12 = v11620;

    // 0x142bd3e53: imul r8, r12
    r8 = t446;

    // 0x142bd3e61: mov rdi, r11
    rdi = v11901;

    // 0x142bd3e64: and rdi, rsi
    rdi = t447;

    // 0x142bd3e67: and rdx, rsi
    rdx = t448;

    // 0x142bd3e6e: shr r11, 0x27
    r11 = t449;

    // 0x142bd3e75: or ebx, r11d
    rbx = t450;

    // 0x142bd3e7b: adc r14d, r11d
    r14 = t451;

    // 0x142bd3e84: sbb r14d, ebx
    r14 = t452;

    // 0x142bd3e87: lea rdx, [rcx + r15]
    rdx = v12294;

    // 0x142bd3e8b: shl r14, 0x27
    r14 = t453;

    // 0x142bd3e8f: sub rax, rdx
    rax = t454;

    // 0x142bd3e92: add rax, r14
    rax = t455;

    // 0x142bd3e95: add rdx, r8
    rdx = t456;

    // 0x142bd3e98: sub rax, r8
    rax = t457;

    // 0x142bd3e9b: add r8, rcx
    r8 = v12360;

    // 0x142bd3e9e: mov rsi, r9
    rsi = v12324;

    // 0x142bd3ea1: sub rsi, r8
    rsi = t458;

    // 0x142bd3ea4: mov r10, qword ptr [rbp - 0x20]
    r10 = v11066;

    // 0x142bd3ea8: imul rax, r10
    rax = v12480;

    // 0x142bd3eac: add rdx, rax
    rdx = t459;

    // 0x142bd3eaf: sub rsi, rax
    rsi = t460;

    // 0x142bd3eb2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11372;

    // 0x142bd3eb6: imul rsi, rdi
    rsi = t461;

    // 0x142bd3eba: add rsi, rdx
    rsi = t462;

    // 0x142bd3ec7: mov rax, qword ptr [rbp - 0x108]
    rax = v9581;

    // 0x142bd3ed2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9744;

    // 0x142bd3ed9: sub rax, rdx
    rax = v12544;

    // 0x142bd3edc: mov r9, r12
    r9 = v12358;

    // 0x142bd3edf: mov r11, qword ptr [rbp - 0x60]
    r11 = v11758;

    // 0x142bd3ee3: or r11, r12
    r11 = v12358;

    // 0x142bd3ee6: mov r8, qword ptr [rbp - 0x28]
    r8 = v10156;

    // 0x142bd3eea: or r11, r8
    r11 = v12564;

    // 0x142bd3ef1: sub rcx, rdx
    rcx = v12546;

    // 0x142bd3ef4: add rdx, r11
    rdx = v12580;

    // 0x142bd3ef7: sub rcx, r11
    rcx = v12584;

    // 0x142bd3efa: mov rax, rdi
    rax = v12528;

    // 0x142bd3efd: mov rbx, rdi
    rbx = v12528;

    // 0x142bd3f00: or rax, r10
    rax = t463;

    // 0x142bd3f07: add rcx, rdx
    rcx = v12592;

    // 0x142bd3f0a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10132;

    // 0x142bd3f18: mov r12, qword ptr [rbp - 0x90]
    r12 = v7938;

    // 0x142bd3f1f: mov r14, qword ptr [rbp - 0x78]
    r14 = v11374;

    // 0x142bd3f27: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11705;

    // 0x142bd3f30: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11880;

    // 0x142bd3f4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11745;

    // 0x142bd3f58: or rax, r9
    rax = t464;

    // 0x142bd3f5b: or rax, rcx
    rax = v12723;

    // 0x142bd3f68: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7986;

    // 0x142bd3f6f: imul rcx, rdx
    rcx = t465;

    // 0x142bd3f73: imul rcx, rax
    rcx = t466;

    // 0x142bd3f77: add rcx, qword ptr [rbp - 0x138]
    rcx = t467;

    // 0x142bd3f86: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9620;

    // 0x142bd3f8d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11100;

    // 0x142bd3f91: sub rcx, rsi
    rcx = v12768;

    // 0x142bd3f94: mov rdi, r13
    rdi = v12334;

    // 0x142bd3f9b: mov rax, rdx
    rax = v12739;

    // 0x142bd3f9e: sub rax, rsi
    rax = v12786;

    // 0x142bd3fa1: sub rax, rdi
    rax = v12788;

    // 0x142bd3fa4: imul rax, r9
    rax = t468;

    // 0x142bd3fa8: add rax, rdi
    rax = v12804;

    // 0x142bd3fab: add rsi, rax
    rsi = v12808;

    // 0x142bd3fae: sub rcx, rax
    rcx = t469;

    // 0x142bd3fb1: neg rax
    rax = t470;

    // 0x142bd3fb4: imul rax, r10
    rax = v12832;

    // 0x142bd3fb8: add rsi, rax
    rsi = t471;

    // 0x142bd3fbb: sub rcx, rax
    rcx = t472;

    // 0x142bd3fbe: imul rcx, rbx
    rcx = t473;

    // 0x142bd3fc2: add rcx, rsi
    rcx = t474;

    // 0x142bd3fe8: add rcx, qword ptr [rbp - 0xc0]
    rcx = t475;

    // 0x142bd3fef: add rcx, rax
    rcx = t476;

    // 0x142bd3ff7: sub eax, ecx
    rax = t477;

    // 0x142bd3ff9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9811;

    // 0x142bd4000: add eax, ecx
    rax = t478;

    // 0x142bd400b: shr rcx, 0x10
    rcx = t479;

    // 0x142bd4019: sub rax, rcx
    rax = t480;

    // 0x142bd4020: add rax, rcx
    rax = v12941;

    // 0x142bd402b: shr rax, 0x20
    rax = t481;

    // 0x142bd406b: mov r11, qword ptr [rbp - 0x130]
    r11 = v8547;

    // 0x142bd4072: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9516;

    // 0x142bd4079: lea rcx, [rsi + r11]
    rcx = t482;

    // 0x142bd4087: add rax, rcx
    rax = t483;

    // 0x142bd4094: sub rdx, rcx
    rdx = t484;

    // 0x142bd409b: add rdx, rax
    rdx = v13060;

    // 0x142bd40a6: shr rdx, 0x20
    rdx = t485;

    // 0x142bd40bd: add rcx, rsi
    rcx = t486;

    // 0x142bd40c0: shr rax, 0x30
    rax = t487;

    // 0x142bd40c4: add rcx, qword ptr [rbp - 0x128]
    rcx = t488;

    // 0x142bd40cb: mov edx, ecx
    rdx = t489;

    // 0x142bd40cd: sub edx, eax
    rdx = t490;

    // 0x142bd40d2: add edx, eax
    rdx = t491;

    // 0x142bd40dd: mov rax, rcx
    rax = v13126;

    // 0x142bd40e0: shr rax, 0x10
    rax = t492;

    // 0x142bd40e4: shr rcx, 0x30
    rcx = t493;

    // 0x142bd411f: add rcx, rdx
    rcx = v13204;

    // 0x142bd4122: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13206;

    // 0x142bd413b: sub rdx, rsi
    rdx = v13218;

    // 0x142bd414b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v13250;

    // 0x142bd4160: imul r8, qword ptr [rbp - 0x10]
    r8 = t494;

    // 0x142bd4165: sub rdx, r8
    rdx = t495;

    // 0x142bd4172: add r9, rdx
    r9 = t496;

    // 0x142bd4175: imul r9, r10
    r9 = v13294;

    // 0x142bd4179: sub rdx, r9
    rdx = t497;

    // 0x142bd4186: add r10, rdx
    r10 = t498;

    // 0x142bd4189: imul r10, rbx
    r10 = t499;

    // 0x142bd418d: add rax, r11
    rax = v13052;

    // 0x142bd4193: add rax, rsi
    rax = v13336;

    // 0x142bd4199: add rax, r8
    rax = t500;

    // 0x142bd419c: add rax, r9
    rax = t501;

    // 0x142bd419f: add rax, r10
    rax = t502;

    // 0x142bd41ac: add rcx, rax
    rcx = t503;

    // 0x142bd41af: add rcx, r14
    rcx = t504;

    // 0x142bd41b9: pop rbp
    rbp = v7948;

    // 0x1403b5bc8: mov rsp, r12
    rsp = v12640;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12655;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12668;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v12534;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12623;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v12749;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12864;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13434;

    // 0x14014ff7b: mov rax, rcx
    rax = v13428;

    // 0x14014ff88: mov r10, rsi
    r10 = v13562;

    // 0x14014ff8b: imul r10, r8
    r10 = t505;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13570;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t506;

    // 0x14014ff96: mov rcx, r10
    rcx = v13570;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t507;

    // 0x14014ff9d: shr rbx, cl
    rbx = t508;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13484;

    // 0x14014ffa3: xor rbx, r10
    rbx = t509;

    // 0x14014ffa6: imul rbx, r8
    rbx = t510;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t511;

    // 0x14014ffad: shl rax, 0x30
    rax = t512;

    // 0x14014ffb1: or rax, r9
    rax = t513;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t514;

    // 0x14014ffc9: neg rcx
    rcx = t515;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t516;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t517;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t518;

    // 0x14014fff8: imul rdx, rbx
    rdx = t519;

    // 0x140150003: sub r9, rdx
    r9 = t520;

    // 0x140150006: mov rdx, rax
    rdx = v13626;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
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
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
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
    *(uint8_t*)0x7fff001fee97 = t535;
    *(uint8_t*)0x7fff001fee96 = t536;
    *(uint8_t*)0x7fff001fee95 = t537;
    *(uint8_t*)0x7fff001fee94 = t538;
    *(uint8_t*)0x7fff001fee93 = t539;
    *(uint8_t*)0x7fff001fee92 = t540;
    *(uint8_t*)0x7fff001fee91 = t541;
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
    *(uint8_t*)0x7fff001feecf = t542;
    *(uint8_t*)0x7fff001feece = t543;
    *(uint8_t*)0x7fff001feecd = t544;
    *(uint8_t*)0x7fff001feecc = t545;
    *(uint8_t*)0x7fff001feecb = t546;
    *(uint8_t*)0x7fff001feeca = t547;
    *(uint8_t*)0x7fff001feec9 = t548;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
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
    *(uint8_t*)0x7fff001fef2f = t556;
    *(uint8_t*)0x7fff001fef2e = t557;
    *(uint8_t*)0x7fff001fef2d = t558;
    *(uint8_t*)0x7fff001fef2c = t559;
    *(uint8_t*)0x7fff001fef2b = t560;
    *(uint8_t*)0x7fff001fef2a = t561;
    *(uint8_t*)0x7fff001fef29 = t562;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t563;
    *(uint8_t*)0x7fff001fef3e = t564;
    *(uint8_t*)0x7fff001fef3d = t565;
    *(uint8_t*)0x7fff001fef3c = t566;
    *(uint8_t*)0x7fff001fef3b = t567;
    *(uint8_t*)0x7fff001fef3a = t568;
    *(uint8_t*)0x7fff001fef39 = t569;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t570;
    *(uint8_t*)0x7fff001fef46 = t571;
    *(uint8_t*)0x7fff001fef45 = t572;
    *(uint8_t*)0x7fff001fef44 = t573;
    *(uint8_t*)0x7fff001fef43 = t574;
    *(uint8_t*)0x7fff001fef42 = t575;
    *(uint8_t*)0x7fff001fef41 = t576;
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
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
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
    *(uint8_t*)0x7fff001fef97 = t584;
    *(uint8_t*)0x7fff001fef96 = t585;
    *(uint8_t*)0x7fff001fef95 = t586;
    *(uint8_t*)0x7fff001fef94 = t587;
    *(uint8_t*)0x7fff001fef93 = t588;
    *(uint8_t*)0x7fff001fef92 = t589;
    *(uint8_t*)0x7fff001fef91 = t590;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t591;
    *(uint8_t*)0x7fff001fef9e = t592;
    *(uint8_t*)0x7fff001fef9d = t593;
    *(uint8_t*)0x7fff001fef9c = t594;
    *(uint8_t*)0x7fff001fef9b = t595;
    *(uint8_t*)0x7fff001fef9a = t596;
    *(uint8_t*)0x7fff001fef99 = t597;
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
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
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

    // 0x140497327: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6c35b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6c36c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140764b74: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140764b87: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140764b96: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x140764c82: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v2984;

    // 0x140764cdb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe40b07a4e2719b6c;

    // 0x140764cec: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x140764cf3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3182;

    // 0x140764d03: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd7feca75dda2436;

    // 0x140764d09: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3234;

    // 0x140764d1c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3cdd8fc93eb51b12;

    // 0x140764d23: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x140764d31: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3cdd8fc93eb51b11;

    // 0x140764d5a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x140764d6a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x91df1050510a646e;

    // 0x140764d73: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x140764d85: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v3371;

    // 0x140764d8c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t612;
    *(uint8_t*)0x7fff001fee1e = t613;
    *(uint8_t*)0x7fff001fee1d = t614;
    *(uint8_t*)0x7fff001fee1c = t615;
    *(uint8_t*)0x7fff001fee1b = t616;
    *(uint8_t*)0x7fff001fee1a = t617;
    *(uint8_t*)0x7fff001fee19 = t618;
    *(uint64_t*)0x7fff001fee18 = v3388;

    // 0x140764dee: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x140764e28: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140764e81: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t619;
    *(uint8_t*)0x7fff001fedf6 = t620;
    *(uint8_t*)0x7fff001fedf5 = t621;
    *(uint8_t*)0x7fff001fedf4 = t622;
    *(uint8_t*)0x7fff001fedf3 = t623;
    *(uint8_t*)0x7fff001fedf2 = t624;
    *(uint8_t*)0x7fff001fedf1 = t625;
    *(uint64_t*)0x7fff001fedf0 = v3689;

    // 0x140764e95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764e9c: mov dword ptr [rbp - 0xb0], r10d
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140764eb3: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3628;

    // 0x140764edc: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3679;

    // 0x140764eef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764ef9: mov dword ptr [rbp - 0xb4], esi
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x140764f40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140764f47: mov dword ptr [rbp - 0xac], esi
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140764f5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x140764fec: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4117;

    // 0x14076512a: mov ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x140765159: mov ecx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x140765175: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t628;
    *(uint8_t*)0x7fff001fedd6 = t629;
    *(uint8_t*)0x7fff001fedd5 = t630;
    *(uint8_t*)0x7fff001fedd4 = t631;
    *(uint8_t*)0x7fff001fedd3 = t632;
    *(uint8_t*)0x7fff001fedd2 = t633;
    *(uint8_t*)0x7fff001fedd1 = t634;
    *(uint64_t*)0x7fff001fedd0 = v4573;

    // 0x14076519f: mov ecx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x1407651cb: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t636;
    *(uint8_t*)0x7fff001fed4e = t637;
    *(uint8_t*)0x7fff001fed4d = t638;
    *(uint8_t*)0x7fff001fed4c = t639;
    *(uint8_t*)0x7fff001fed4b = t640;
    *(uint8_t*)0x7fff001fed4a = t641;
    *(uint8_t*)0x7fff001fed49 = t642;
    *(uint64_t*)0x7fff001fed48 = v4596;

    // 0x1407651e8: mov ecx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x140765218: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4771;

    // 0x140765227: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t644;
    *(uint8_t*)0x7fff001fed56 = t645;
    *(uint8_t*)0x7fff001fed55 = t646;
    *(uint8_t*)0x7fff001fed54 = t647;
    *(uint8_t*)0x7fff001fed53 = t648;
    *(uint8_t*)0x7fff001fed52 = t649;
    *(uint8_t*)0x7fff001fed51 = t650;
    *(uint64_t*)0x7fff001fed50 = v4786;

    // 0x140765232: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4799;

    // 0x140765244: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t651;
    *(uint8_t*)0x7fff001fed9e = t652;
    *(uint8_t*)0x7fff001fed9d = t653;
    *(uint8_t*)0x7fff001fed9c = t654;
    *(uint8_t*)0x7fff001fed9b = t655;
    *(uint8_t*)0x7fff001fed9a = t656;
    *(uint8_t*)0x7fff001fed99 = t657;
    *(uint64_t*)0x7fff001fed98 = v4814;

    // 0x140765252: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t658;
    *(uint8_t*)0x7fff001fee0e = t659;
    *(uint8_t*)0x7fff001fee0d = t660;
    *(uint8_t*)0x7fff001fee0c = t661;
    *(uint8_t*)0x7fff001fee0b = t662;
    *(uint8_t*)0x7fff001fee0a = t663;
    *(uint8_t*)0x7fff001fee09 = t664;
    *(uint64_t*)0x7fff001fee08 = v4827;

    // 0x14076525d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t665;
    *(uint8_t*)0x7fff001fedce = t666;
    *(uint8_t*)0x7fff001fedcd = t667;
    *(uint8_t*)0x7fff001fedcc = t668;
    *(uint8_t*)0x7fff001fedcb = t669;
    *(uint8_t*)0x7fff001fedca = t670;
    *(uint8_t*)0x7fff001fedc9 = t671;
    *(uint64_t*)0x7fff001fedc8 = v4840;

    // 0x140765268: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t672;
    *(uint8_t*)0x7fff001fed46 = t673;
    *(uint8_t*)0x7fff001fed45 = t674;
    *(uint8_t*)0x7fff001fed44 = t675;
    *(uint8_t*)0x7fff001fed43 = t676;
    *(uint8_t*)0x7fff001fed42 = t677;
    *(uint8_t*)0x7fff001fed41 = t678;
    *(uint64_t*)0x7fff001fed40 = v4853;

    // 0x14076527b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4870;

    // 0x1407652ae: mov ecx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1407652bd: mov qword ptr [rcx + rax], r12
    *(uint64_t*)0x7fff001fed58 = v4423;

    // 0x1407652d5: cmp r13, rax
    *(bytes<0>*)<sym> = t680;

    // 0x1407652e0: and eax, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x1407652e6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t682;
    *(uint8_t*)0x7fff001fedfe = t683;
    *(uint8_t*)0x7fff001fedfd = t684;
    *(uint8_t*)0x7fff001fedfc = t685;
    *(uint8_t*)0x7fff001fedfb = t686;
    *(uint8_t*)0x7fff001fedfa = t687;
    *(uint8_t*)0x7fff001fedf9 = t688;
    *(uint64_t*)0x7fff001fedf8 = v4980;

    // 0x1407653bc: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5230;

    // 0x1407653e4: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5151;

    // 0x140765422: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9e6eb43fb9d38cf0;

    // 0x14076545a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5420;

    // 0x1407654e9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5588;

    // 0x14076553d: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v5690;

    // 0x1407655ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5825;

    // 0x1407655b7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t689;
    *(uint8_t*)0x7fff001fee26 = t690;
    *(uint8_t*)0x7fff001fee25 = t691;
    *(uint8_t*)0x7fff001fee24 = t692;
    *(uint8_t*)0x7fff001fee23 = t693;
    *(uint8_t*)0x7fff001fee22 = t694;
    *(uint8_t*)0x7fff001fee21 = t695;
    *(uint64_t*)0x7fff001fee20 = v5847;

    // 0x14076562d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5986;

    // 0x140765680: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5714;

    // 0x140765691: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5777;

    // 0x1407656b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t696;
    *(uint8_t*)0x7fff001fedc6 = t697;
    *(uint8_t*)0x7fff001fedc5 = t698;
    *(uint8_t*)0x7fff001fedc4 = t699;
    *(uint8_t*)0x7fff001fedc3 = t700;
    *(uint8_t*)0x7fff001fedc2 = t701;
    *(uint8_t*)0x7fff001fedc1 = t702;
    *(uint64_t*)0x7fff001fedc0 = v6216;

    // 0x140765713: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v6096;

    // 0x140765766: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6491;

    // 0x140765774: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t703;
    *(uint8_t*)0x7fff001fed9e = t704;
    *(uint8_t*)0x7fff001fed9d = t705;
    *(uint8_t*)0x7fff001fed9c = t706;
    *(uint8_t*)0x7fff001fed9b = t707;
    *(uint8_t*)0x7fff001fed9a = t708;
    *(uint8_t*)0x7fff001fed99 = t709;
    *(uint64_t*)0x7fff001fed98 = v6511;

    // 0x1407657a0: or eax, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x1407657a2: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x1407657b8: and ebx, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x1407657d1: lea r12d, [r8 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x1407657d5: or r8d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x1407657da: cmp eax, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1407657e3: cmp r9d, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1407657ea: add r12d, esi
    *(bytes<0>*)<sym> = t714;

    // 0x1407657f0: sub r12d, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x1407657f3: sub r12d, r13d
    *(bytes<0>*)<sym> = t716;

    // 0x140765805: and ebx, eax
    *(bytes<0>*)<sym> = t717;

    // 0x140765807: and r15d, eax
    *(bytes<0>*)<sym> = t718;

    // 0x14076580e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6744;

    // 0x14076581a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t719;
    *(uint8_t*)0x7fff001fee0e = t720;
    *(uint8_t*)0x7fff001fee0d = t721;
    *(uint8_t*)0x7fff001fee0c = t722;
    *(uint8_t*)0x7fff001fee0b = t723;
    *(uint8_t*)0x7fff001fee0a = t724;
    *(uint8_t*)0x7fff001fee09 = t725;
    *(uint64_t*)0x7fff001fee08 = v6764;

    // 0x14076581e: or edx, eax
    *(bytes<0>*)<sym> = t726;

    // 0x140765820: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = t723;
    *(uint8_t*)0x7fff001fedca = t724;
    *(uint8_t*)0x7fff001fedc9 = t725;
    *(uint32_t*)0x7fff001fedc8 = v6782;

    // 0x140765825: cmp r11d, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x140765834: sub ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x140765836: add ecx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x14076583e: and ecx, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x14076584a: cmp ecx, r12d
    *(bytes<0>*)<sym> = t731;

    // 0x140765851: and r11d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x140765854: or r11d, edx
    *(bytes<0>*)<sym> = t733;

    // 0x140765859: cmp r15d, ebx
    *(bytes<0>*)<sym> = t734;

    // 0x14076585f: add eax, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x140765862: add eax, r13d
    *(bytes<0>*)<sym> = t736;

    // 0x140765865: neg eax
    *(bytes<0>*)<sym> = t737;

    // 0x14076586c: and eax, edx
    *(bytes<0>*)<sym> = t738;

    // 0x140765870: cmp eax, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x14076587e: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x140765885: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t747;
    *(uint8_t*)0x7fff001fee4e = t748;
    *(uint8_t*)0x7fff001fee4d = t749;
    *(uint8_t*)0x7fff001fee4c = t750;
    *(uint8_t*)0x7fff001fee4b = t751;
    *(uint8_t*)0x7fff001fee4a = t752;
    *(uint8_t*)0x7fff001fee49 = t753;
    *(uint64_t*)0x7fff001fee48 = v6970;

    // 0x140765889: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t754;
    *(uint8_t*)0x7fff001fee76 = t755;
    *(uint8_t*)0x7fff001fee75 = t756;
    *(uint8_t*)0x7fff001fee74 = t757;
    *(uint8_t*)0x7fff001fee73 = t758;
    *(uint8_t*)0x7fff001fee72 = t759;
    *(uint8_t*)0x7fff001fee71 = t760;
    *(uint64_t*)0x7fff001fee70 = v6481;

    // 0x140765890: and edx, r13d
    *(bytes<0>*)<sym> = t761;

    // 0x140765893: or edx, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x140765895: add edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t763;

    // 0x14076589c: add eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t726;

    // 0x14076589f: add eax, r11d
    *(bytes<0>*)<sym> = t764;

    // 0x1407658a2: sub eax, edx
    *(bytes<0>*)<sym> = t765;

    // 0x140765916: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t766;
    *(uint8_t*)0x7fff001fef2e = t767;
    *(uint8_t*)0x7fff001fef2d = t768;
    *(uint8_t*)0x7fff001fef2c = t769;
    *(uint8_t*)0x7fff001fef2b = t770;
    *(uint8_t*)0x7fff001fef2a = t771;
    *(uint8_t*)0x7fff001fef29 = t772;
    *(uint64_t*)0x7fff001fef28 = v7198;

    // 0x1407659a2: mov qword ptr [rbx + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7347;

    // 0x140765a47: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t773;
    *(uint8_t*)0x7fff001fefb6 = t774;
    *(uint8_t*)0x7fff001fefb5 = t775;
    *(uint8_t*)0x7fff001fefb4 = t776;
    *(uint8_t*)0x7fff001fefb3 = t777;
    *(uint8_t*)0x7fff001fefb2 = t778;
    *(uint8_t*)0x7fff001fefb1 = t779;
    *(uint64_t*)0x7fff001fefb0 = v7570;

    // 0x140765a88: mov dword ptr [rbx + 0x198], edx
    *(uint32_t*)0x7fff001fefd8 = 0x72b55087;

    // 0x140765a9e: mov dword ptr [rbx + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0x921c9937;

    // 0x140765aa4: mov dword ptr [rbx + 0x1a0], 0x4ed57412
    *(uint32_t*)0x7fff001fefe0 = 0x4ed57412;

    // 0x140765ab8: mov qword ptr [rbx + 0x1a4], rcx
    *(uint64_t*)0x7fff001fefe4 = v7698;

    // 0x140765ad3: mov qword ptr [rbx + 0x1ac], rcx
    *(uint64_t*)0x7fff001fefec = v7721;

    // 0x142bd308e: push rbp
    *(uint8_t*)0x7fff001fee37 = t780;
    *(uint8_t*)0x7fff001fee36 = t781;
    *(uint8_t*)0x7fff001fee35 = t782;
    *(uint8_t*)0x7fff001fee34 = t783;
    *(uint8_t*)0x7fff001fee33 = t784;
    *(uint8_t*)0x7fff001fee32 = t785;
    *(uint8_t*)0x7fff001fee31 = t786;
    *(uint64_t*)0x7fff001fee30 = v7948;

    // 0x142bd3099: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v7938;

    // 0x142bd30a8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t787;
    *(uint8_t*)0x7fff001fed86 = t788;
    *(uint8_t*)0x7fff001fed85 = t789;
    *(uint8_t*)0x7fff001fed84 = t790;
    *(uint8_t*)0x7fff001fed83 = t791;
    *(uint8_t*)0x7fff001fed82 = t792;
    *(uint8_t*)0x7fff001fed81 = t793;
    *(uint64_t*)0x7fff001fed80 = v7986;

    // 0x142bd30ca: mov r15d, r12d
    *(bytes<0>*)<sym> = t794;

    // 0x142bd30cd: and r15d, esi
    *(bytes<0>*)<sym> = t795;

    // 0x142bd30d5: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t796;

    // 0x142bd30d9: and edi, esi
    *(bytes<0>*)<sym> = t797;

    // 0x142bd30e2: mov ecx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x142bd30e4: and ecx, esi
    *(bytes<0>*)<sym> = t799;

    // 0x142bd30e6: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t800;
    *(uint8_t*)0x7fff001fee1a = t801;
    *(uint8_t*)0x7fff001fee19 = t802;
    *(uint32_t*)0x7fff001fee18 = v8045;

    // 0x142bd30eb: cmp edi, eax
    *(bytes<0>*)<sym> = t803;

    // 0x142bd30f0: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t804;

    // 0x142bd3100: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t805;
    *(uint8_t*)0x7fff001fecfe = t806;
    *(uint8_t*)0x7fff001fecfd = t807;
    *(uint8_t*)0x7fff001fecfc = t808;
    *(uint8_t*)0x7fff001fecfb = t809;
    *(uint8_t*)0x7fff001fecfa = t810;
    *(uint8_t*)0x7fff001fecf9 = t811;
    *(uint64_t*)0x7fff001fecf8 = v8003;

    // 0x142bd310b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t812;

    // 0x142bd3118: movzx eax, cl
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x142bd312f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t815;
    *(uint8_t*)0x7fff001fedfe = t816;
    *(uint8_t*)0x7fff001fedfd = t817;
    *(uint8_t*)0x7fff001fedfc = t818;
    *(uint8_t*)0x7fff001fedfb = t819;
    *(uint8_t*)0x7fff001fedfa = t820;
    *(uint8_t*)0x7fff001fedf9 = t821;
    *(uint64_t*)0x7fff001fedf8 = v8160;

    // 0x142bd313f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x491cd35c6fd9592a;

    // 0x142bd3146: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8195;

    // 0x142bd3156: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa0dd0a1f69068fbe;

    // 0x142bd315c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8225;

    // 0x142bd316a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa0dd0a1f69068fbd;

    // 0x142bd3171: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bd31c6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t822;
    *(uint8_t*)0x7fff001fedf6 = t823;
    *(uint8_t*)0x7fff001fedf5 = t824;
    *(uint8_t*)0x7fff001fedf4 = t825;
    *(uint8_t*)0x7fff001fedf3 = t826;
    *(uint8_t*)0x7fff001fedf2 = t827;
    *(uint8_t*)0x7fff001fedf1 = t828;
    *(uint64_t*)0x7fff001fedf0 = v8324;

    // 0x142bd31d4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t829;
    *(uint8_t*)0x7fff001fee06 = t830;
    *(uint8_t*)0x7fff001fee05 = t831;
    *(uint8_t*)0x7fff001fee04 = t832;
    *(uint8_t*)0x7fff001fee03 = t833;
    *(uint8_t*)0x7fff001fee02 = t834;
    *(uint8_t*)0x7fff001fee01 = t835;
    *(uint64_t*)0x7fff001fee00 = v8353;

    // 0x142bd31d8: lea r10d, [r12 + 4]
    *(bytes<0>*)<sym> = t836;

    // 0x142bd31e2: and r10d, eax
    *(bytes<0>*)<sym> = t837;

    // 0x142bd31e5: cmp r10d, r15d
    *(bytes<0>*)<sym> = t838;

    // 0x142bd31e8: adc edx, 0
    *(bytes<0>*)<sym> = t839;

    // 0x142bd31f4: and edi, eax
    *(bytes<0>*)<sym> = t840;

    // 0x142bd31f6: cmp edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t841;

    // 0x142bd31fd: movzx edx, r9b
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x142bd323c: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t844;
    *(uint8_t*)0x7fff001fed76 = t845;
    *(uint8_t*)0x7fff001fed75 = t846;
    *(uint8_t*)0x7fff001fed74 = t847;
    *(uint8_t*)0x7fff001fed73 = t848;
    *(uint8_t*)0x7fff001fed72 = t849;
    *(uint8_t*)0x7fff001fed71 = t850;
    *(uint64_t*)0x7fff001fed70 = v8322;

    // 0x142bd3246: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t851;
    *(uint8_t*)0x7fff001fedce = t852;
    *(uint8_t*)0x7fff001fedcd = t853;
    *(uint8_t*)0x7fff001fedcc = t854;
    *(uint8_t*)0x7fff001fedcb = t855;
    *(uint8_t*)0x7fff001fedca = t856;
    *(uint8_t*)0x7fff001fedc9 = t857;
    *(uint64_t*)0x7fff001fedc8 = v8517;

    // 0x142bd3286: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t858;
    *(uint8_t*)0x7fff001fee0e = t859;
    *(uint8_t*)0x7fff001fee0d = t860;
    *(uint8_t*)0x7fff001fee0c = t861;
    *(uint8_t*)0x7fff001fee0b = t862;
    *(uint8_t*)0x7fff001fee0a = t863;
    *(uint8_t*)0x7fff001fee09 = t864;
    *(uint64_t*)0x7fff001fee08 = v8587;

    // 0x142bd329b: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x9c0f0ee6f9dc5f8;

    // 0x142bd32d2: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v8682;

    // 0x142bd331a: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v8547;

    // 0x142bd332b: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8798;

    // 0x142bd3356: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t865;
    *(uint8_t*)0x7fff001fedbe = t866;
    *(uint8_t*)0x7fff001fedbd = t867;
    *(uint8_t*)0x7fff001fedbc = t868;
    *(uint8_t*)0x7fff001fedbb = t869;
    *(uint8_t*)0x7fff001fedba = t870;
    *(uint8_t*)0x7fff001fedb9 = t871;
    *(uint64_t*)0x7fff001fedb8 = v8856;

    // 0x142bd33a3: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe9;
    *(uint8_t*)0x7fff001fed16 = 0x3f;
    *(uint8_t*)0x7fff001fed15 = 0x5a;
    *(uint8_t*)0x7fff001fed14 = 0xde;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0x6e;
    *(uint8_t*)0x7fff001fed11 = 0xc7;
    *(uint64_t*)0x7fff001fed10 = v8925;

    // 0x142bd33d7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xe9;
    *(uint8_t*)0x7fff001fed26 = 0x3f;
    *(uint8_t*)0x7fff001fed25 = 0xda;
    *(uint8_t*)0x7fff001fed24 = 0xdd;
    *(uint8_t*)0x7fff001fed23 = 0xc8;
    *(uint8_t*)0x7fff001fed22 = 0x8e;
    *(uint8_t*)0x7fff001fed21 = 0xb7;
    *(uint64_t*)0x7fff001fed20 = v8997;

    // 0x142bd33ee: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9026;

    // 0x142bd3460: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v8625;

    // 0x142bd34a1: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v9230;

    // 0x142bd3567: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x16;
    *(uint8_t*)0x7fff001fed9e = 0xc0;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint8_t*)0x7fff001fed9b = 0x37;
    *(uint8_t*)0x7fff001fed9a = 0x91;
    *(uint8_t*)0x7fff001fed99 = 0x38;
    *(uint64_t*)0x7fff001fed98 = v9459;

    // 0x142bd3571: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x6;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x37;
    *(uint8_t*)0x7fff001fed0c = 0xfa;
    *(uint8_t*)0x7fff001fed0b = 0x97;
    *(uint8_t*)0x7fff001fed0a = 0xcf;
    *(uint8_t*)0x7fff001fed09 = 0x6a;
    *(uint64_t*)0x7fff001fed08 = v9474;

    // 0x142bd358e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t872;
    *(uint8_t*)0x7fff001fed7e = t873;
    *(uint8_t*)0x7fff001fed7d = t874;
    *(uint8_t*)0x7fff001fed7c = t875;
    *(uint8_t*)0x7fff001fed7b = t876;
    *(uint8_t*)0x7fff001fed7a = t877;
    *(uint8_t*)0x7fff001fed79 = t878;
    *(uint64_t*)0x7fff001fed78 = v9516;

    // 0x142bd3599: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t879;
    *(uint8_t*)0x7fff001fedd6 = t880;
    *(uint8_t*)0x7fff001fedd5 = t881;
    *(uint8_t*)0x7fff001fedd4 = t882;
    *(uint8_t*)0x7fff001fedd3 = t883;
    *(uint8_t*)0x7fff001fedd2 = t884;
    *(uint8_t*)0x7fff001fedd1 = t885;
    *(uint64_t*)0x7fff001fedd0 = v9529;

    // 0x142bd35a1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t886;
    *(uint8_t*)0x7fff001fee1e = t887;
    *(uint8_t*)0x7fff001fee1d = t888;
    *(uint8_t*)0x7fff001fee1c = t889;
    *(uint8_t*)0x7fff001fee1b = t890;
    *(uint8_t*)0x7fff001fee1a = t891;
    *(uint8_t*)0x7fff001fee19 = t892;
    *(uint64_t*)0x7fff001fee18 = v9542;

    // 0x142bd35a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t893;
    *(uint8_t*)0x7fff001fed8e = t894;
    *(uint8_t*)0x7fff001fed8d = t895;
    *(uint8_t*)0x7fff001fed8c = t896;
    *(uint8_t*)0x7fff001fed8b = t897;
    *(uint8_t*)0x7fff001fed8a = t898;
    *(uint8_t*)0x7fff001fed89 = t899;
    *(uint64_t*)0x7fff001fed88 = v9555;

    // 0x142bd35b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t900;
    *(uint8_t*)0x7fff001fed3e = t901;
    *(uint8_t*)0x7fff001fed3d = t902;
    *(uint8_t*)0x7fff001fed3c = t903;
    *(uint8_t*)0x7fff001fed3b = t904;
    *(uint8_t*)0x7fff001fed3a = t905;
    *(uint8_t*)0x7fff001fed39 = t906;
    *(uint64_t*)0x7fff001fed38 = v9568;

    // 0x142bd35c5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9581;

    // 0x142bd35d3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t907;
    *(uint8_t*)0x7fff001fed56 = t908;
    *(uint8_t*)0x7fff001fed55 = t909;
    *(uint8_t*)0x7fff001fed54 = t910;
    *(uint8_t*)0x7fff001fed53 = t911;
    *(uint8_t*)0x7fff001fed52 = t912;
    *(uint8_t*)0x7fff001fed51 = t913;
    *(uint64_t*)0x7fff001fed50 = v9594;

    // 0x142bd35e1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t914;
    *(uint8_t*)0x7fff001fed5e = t915;
    *(uint8_t*)0x7fff001fed5d = t916;
    *(uint8_t*)0x7fff001fed5c = t917;
    *(uint8_t*)0x7fff001fed5b = t918;
    *(uint8_t*)0x7fff001fed5a = t919;
    *(uint8_t*)0x7fff001fed59 = t920;
    *(uint64_t*)0x7fff001fed58 = v9607;

    // 0x142bd35ef: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t921;
    *(uint8_t*)0x7fff001fed1e = t922;
    *(uint8_t*)0x7fff001fed1d = t923;
    *(uint8_t*)0x7fff001fed1c = t924;
    *(uint8_t*)0x7fff001fed1b = t925;
    *(uint8_t*)0x7fff001fed1a = t926;
    *(uint8_t*)0x7fff001fed19 = t927;
    *(uint64_t*)0x7fff001fed18 = v9620;

    // 0x142bd35fd: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x72;
    *(uint8_t*)0x7fff001fed96 = 0xb5;
    *(uint8_t*)0x7fff001fed95 = 0x50;
    *(uint8_t*)0x7fff001fed94 = 0x87;
    *(uint32_t*)0x7fff001fed94 = 0x72b55087;

    // 0x142bd3646: mov qword ptr [rax + rcx], r11
    *(uint64_t*)0x7fff001fecf0 = v9646;

    // 0x142bd3660: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1614e1d72f60e813;

    // 0x142bd36a6: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9811;

    // 0x142bd3749: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10007;

    // 0x142bd3761: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xdb;
    *(uint8_t*)0x7fff001fed46 = 0xd3;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x9d;
    *(uint8_t*)0x7fff001fed42 = 0x3f;
    *(uint8_t*)0x7fff001fed41 = 0xdf;
    *(uint64_t*)0x7fff001fed40 = v10039;

    // 0x142bd37b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x7c;
    *(uint8_t*)0x7fff001fed4e = 0xc9;
    *(uint8_t*)0x7fff001fed4d = 0x73;
    *(uint8_t*)0x7fff001fed4c = 0x26;
    *(uint8_t*)0x7fff001fed4b = 0xf9;
    *(uint8_t*)0x7fff001fed4a = 0x22;
    *(uint8_t*)0x7fff001fed49 = 0xfa;
    *(uint64_t*)0x7fff001fed48 = v10132;

    // 0x142bd37c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10156;

    // 0x142bd37d9: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9744;

    // 0x142bd3849: mov ecx, edx
    *(bytes<0>*)<sym> = t928;

    // 0x142bd387f: mov ecx, edx
    *(bytes<0>*)<sym> = t929;

    // 0x142bd38c1: mov ecx, edx
    *(bytes<0>*)<sym> = t930;

    // 0x142bd38fa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10531;

    // 0x142bd392e: mov ecx, edx
    *(bytes<0>*)<sym> = t931;

    // 0x142bd3941: mov dword ptr [rcx + rdx], r12d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142bd395e: cmp r8, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x142bd398a: mov ecx, edx
    *(bytes<0>*)<sym> = t933;

    // 0x142bd398f: movzx eax, bl
    *(bytes<0>*)<sym> = t934;
    *(bytes<0>*)<sym> = t935;

    // 0x142bd3992: and r10d, eax
    *(bytes<0>*)<sym> = t936;

    // 0x142bd3995: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t937;
    *(uint8_t*)0x7fff001fee26 = t938;
    *(uint8_t*)0x7fff001fee25 = t939;
    *(uint8_t*)0x7fff001fee24 = t940;
    *(uint8_t*)0x7fff001fee23 = t941;
    *(uint8_t*)0x7fff001fee22 = t942;
    *(uint8_t*)0x7fff001fee21 = t943;
    *(uint64_t*)0x7fff001fee20 = v10711;

    // 0x142bd39a6: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x16;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0xdd;
    *(uint8_t*)0x7fff001fed69 = 0xd0;
    *(uint64_t*)0x7fff001fed68 = v10343;

    // 0x142bd39b3: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v10548;

    // 0x142bd39e3: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xbd;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0xad;
    *(uint8_t*)0x7fff001fedac = 0x3f;
    *(uint8_t*)0x7fff001fedab = 0x17;
    *(uint8_t*)0x7fff001fedaa = 0x32;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v10510;

    // 0x142bd39f9: mov ecx, edx
    *(bytes<0>*)<sym> = t944;

    // 0x142bd3a2b: mov ecx, edx
    *(bytes<0>*)<sym> = t945;

    // 0x142bd3a6d: mov ecx, edx
    *(bytes<0>*)<sym> = t946;

    // 0x142bd3aaf: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11066;

    // 0x142bd3ade: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11100;

    // 0x142bd3b09: mov ecx, ebx
    *(bytes<0>*)<sym> = t947;

    // 0x142bd3b23: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001fecf7 = t948;
    *(uint8_t*)0x7fff001fecf6 = t949;
    *(uint8_t*)0x7fff001fecf5 = t950;
    *(uint8_t*)0x7fff001fecf4 = t951;
    *(uint8_t*)0x7fff001fecf3 = t952;
    *(uint8_t*)0x7fff001fecf2 = t953;
    *(uint8_t*)0x7fff001fecf1 = t954;
    *(uint64_t*)0x7fff001fecf0 = v11164;

    // 0x142bd3b40: cmp r13, rcx
    *(bytes<0>*)<sym> = t955;

    // 0x142bd3b70: mov ecx, edx
    *(bytes<0>*)<sym> = t956;

    // 0x142bd3b75: movzx eax, r8b
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x142bd3b79: and r11d, eax
    *(bytes<0>*)<sym> = t959;

    // 0x142bd3bc5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t960;
    *(uint8_t*)0x7fff001fedbe = t961;
    *(uint8_t*)0x7fff001fedbd = t962;
    *(uint8_t*)0x7fff001fedbc = t963;
    *(uint8_t*)0x7fff001fedbb = t964;
    *(uint8_t*)0x7fff001fedba = t965;
    *(uint8_t*)0x7fff001fedb9 = t966;
    *(uint64_t*)0x7fff001fedb8 = v11374;

    // 0x142bd3c8c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t967;
    *(uint8_t*)0x7fff001fedee = t968;
    *(uint8_t*)0x7fff001feded = t969;
    *(uint8_t*)0x7fff001fedec = t970;
    *(uint8_t*)0x7fff001fedeb = t971;
    *(uint8_t*)0x7fff001fedea = t972;
    *(uint8_t*)0x7fff001fede9 = t973;
    *(uint64_t*)0x7fff001fede8 = v11620;

    // 0x142bd3ca7: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t974;
    *(uint8_t*)0x7fff001fede6 = t975;
    *(uint8_t*)0x7fff001fede5 = t976;
    *(uint8_t*)0x7fff001fede4 = t977;
    *(uint8_t*)0x7fff001fede3 = t978;
    *(uint8_t*)0x7fff001fede2 = t979;
    *(uint8_t*)0x7fff001fede1 = t980;
    *(uint64_t*)0x7fff001fede0 = v11372;

    // 0x142bd3cb2: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t981;
    *(uint8_t*)0x7fff001fedc6 = t982;
    *(uint8_t*)0x7fff001fedc5 = t983;
    *(uint8_t*)0x7fff001fedc4 = t984;
    *(uint8_t*)0x7fff001fedc3 = t985;
    *(uint8_t*)0x7fff001fedc2 = t986;
    *(uint8_t*)0x7fff001fedc1 = t987;
    *(uint64_t*)0x7fff001fedc0 = v11705;

    // 0x142bd3ccc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11745;

    // 0x142bd3cd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11758;

    // 0x142bd3cda: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11776;

    // 0x142bd3d16: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t988;
    *(uint8_t*)0x7fff001fee1e = t989;
    *(uint8_t*)0x7fff001fee1d = t990;
    *(uint8_t*)0x7fff001fee1c = t991;
    *(uint8_t*)0x7fff001fee1b = t992;
    *(uint8_t*)0x7fff001fee1a = t993;
    *(uint8_t*)0x7fff001fee19 = t994;
    *(uint64_t*)0x7fff001fee18 = v11880;

    // 0x142bd3d24: or eax, r11d
    *(bytes<0>*)<sym> = t995;

    // 0x142bd3d27: lea r15d, [r14 + r11]
    *(bytes<0>*)<sym> = t995;

    // 0x142bd3d31: mov eax, r11d
    *(bytes<0>*)<sym> = t995;

    // 0x142bd3d39: and eax, edx
    *(bytes<0>*)<sym> = t996;

    // 0x142bd3d3b: and ecx, edx
    *(bytes<0>*)<sym> = t997;

    // 0x142bd3d47: mov r13d, edi
    *(bytes<0>*)<sym> = t998;

    // 0x142bd3d4a: and r13d, edx
    *(bytes<0>*)<sym> = t999;

    // 0x142bd3d5a: lea r8d, [r12 + rdi]
    *(bytes<0>*)<sym> = t998;

    // 0x142bd3d5e: or edi, r12d
    *(bytes<0>*)<sym> = t998;

    // 0x142bd3d63: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3d6b: cmp r15d, ecx
    *(bytes<0>*)<sym> = t1000;

    // 0x142bd3d77: and edx, r10d
    *(bytes<0>*)<sym> = t1001;

    // 0x142bd3d7d: sub r8d, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x142bd3d80: and r10d, r8d
    *(bytes<0>*)<sym> = t1003;

    // 0x142bd3dab: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3db5: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd3dc6: cmp r10d, edx
    *(bytes<0>*)<sym> = t1004;

    // 0x142bd3de1: mov qword ptr [r12 + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12184;

    // 0x142bd3de5: add edi, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x142bd3de7: neg edi
    *(bytes<0>*)<sym> = t1006;

    // 0x142bd3de9: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t1007;

    // 0x142bd3e12: movzx eax, r8b
    *(bytes<0>*)<sym> = t1008;
    *(bytes<0>*)<sym> = t1009;

    // 0x142bd3e75: or ebx, r11d
    *(bytes<0>*)<sym> = t1010;

    // 0x142bd3e78: cmp rdx, rdi
    *(bytes<0>*)<sym> = t1011;

    // 0x142bd3e7b: adc r14d, r11d
    *(bytes<0>*)<sym> = t1012;

    // 0x142bd3e81: cmp rdx, rax
    *(bytes<0>*)<sym> = v12375;

    // 0x142bd3e84: sbb r14d, ebx
    *(bytes<0>*)<sym> = t1013;

    // 0x142bd3f23: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t1014;
    *(uint8_t*)0x7fff001fee46 = t1015;
    *(uint8_t*)0x7fff001fee45 = t1016;
    *(uint8_t*)0x7fff001fee44 = t1017;
    *(uint8_t*)0x7fff001fee43 = t1018;
    *(uint8_t*)0x7fff001fee42 = t1019;
    *(uint8_t*)0x7fff001fee41 = t1020;
    *(uint64_t*)0x7fff001fee40 = v12642;

    // 0x142bd3f2b: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1021;
    *(uint8_t*)0x7fff001fee4e = t1022;
    *(uint8_t*)0x7fff001fee4d = t1023;
    *(uint8_t*)0x7fff001fee4c = t1024;
    *(uint8_t*)0x7fff001fee4b = t1025;
    *(uint8_t*)0x7fff001fee4a = t1026;
    *(uint8_t*)0x7fff001fee49 = t1027;
    *(uint64_t*)0x7fff001fee48 = v12655;

    // 0x142bd3f34: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1028;
    *(uint8_t*)0x7fff001fee76 = t1029;
    *(uint8_t*)0x7fff001fee75 = t1030;
    *(uint8_t*)0x7fff001fee74 = t1031;
    *(uint8_t*)0x7fff001fee73 = t1032;
    *(uint8_t*)0x7fff001fee72 = t1033;
    *(uint8_t*)0x7fff001fee71 = t1034;
    *(uint64_t*)0x7fff001fee70 = v12668;

    // 0x142bd3f39: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1035;
    *(uint8_t*)0x7fff001fef2e = t1036;
    *(uint8_t*)0x7fff001fef2d = t1037;
    *(uint8_t*)0x7fff001fef2c = t1038;
    *(uint8_t*)0x7fff001fef2b = t1039;
    *(uint8_t*)0x7fff001fef2a = t1040;
    *(uint8_t*)0x7fff001fef29 = t1041;
    *(uint64_t*)0x7fff001fef28 = v12534;

    // 0x142bd3f41: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12623;

    // 0x142bd3f7e: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1042;
    *(uint8_t*)0x7fff001fef9e = t1043;
    *(uint8_t*)0x7fff001fef9d = t1044;
    *(uint8_t*)0x7fff001fef9c = t1045;
    *(uint8_t*)0x7fff001fef9b = t1046;
    *(uint8_t*)0x7fff001fef9a = t1047;
    *(uint8_t*)0x7fff001fef99 = t1048;
    *(uint64_t*)0x7fff001fef98 = v12749;

    // 0x142bd3fc5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1049;
    *(uint8_t*)0x7fff001fefb6 = t1050;
    *(uint8_t*)0x7fff001fefb5 = t1051;
    *(uint8_t*)0x7fff001fefb4 = t1052;
    *(uint8_t*)0x7fff001fefb3 = t1053;
    *(uint8_t*)0x7fff001fefb2 = t1054;
    *(uint8_t*)0x7fff001fefb1 = t1055;
    *(uint64_t*)0x7fff001fefb0 = v12864;

    // 0x142bd3ff7: sub eax, ecx
    *(bytes<0>*)<sym> = t1056;

    // 0x142bd4000: add eax, ecx
    *(bytes<0>*)<sym> = t1057;

    // 0x142bd4002: mov word ptr [r12 + 0x198], ax
    *(uint8_t*)0x7fff001fefd9 = t1058;
    *(uint16_t*)0x7fff001fefd8 = t1059;

    // 0x142bd4023: mov dword ptr [r12 + 0x19a], eax
    *(uint8_t*)0x7fff001fefdd = t1060;
    *(uint8_t*)0x7fff001fefdc = t1061;
    *(uint8_t*)0x7fff001fefdb = t1062;
    *(uint8_t*)0x7fff001fefda = t1063;
    *(uint32_t*)0x7fff001fefda = t1064;

    // 0x142bd402f: mov word ptr [r12 + 0x19e], ax
    *(uint8_t*)0x7fff001fefdf = t1065;
    *(uint8_t*)0x7fff001fefde = t1066;
    *(uint16_t*)0x7fff001fefde = t1067;

    // 0x142bd404a: mov word ptr [r12 + 0x1a0], ax
    *(uint16_t*)0x7fff001fefe0 = 0x5087;

    // 0x142bd4062: mov word ptr [r12 + 0x1a2], ax
    *(uint16_t*)0x7fff001fefe2 = 0x72b5;

    // 0x142bd409e: mov dword ptr [r12 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = t1068;
    *(uint8_t*)0x7fff001fefe6 = t1069;
    *(uint8_t*)0x7fff001fefe5 = t1070;
    *(uint32_t*)0x7fff001fefe4 = t1071;

    // 0x142bd40aa: mov word ptr [r12 + 0x1a8], dx
    *(uint8_t*)0x7fff001fefe9 = t1072;
    *(uint16_t*)0x7fff001fefe8 = t1073;

    // 0x142bd40cb: mov edx, ecx
    *(bytes<0>*)<sym> = t1074;

    // 0x142bd40cd: sub edx, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x142bd40d2: add edx, eax
    *(bytes<0>*)<sym> = t1076;

    // 0x142bd40d4: mov word ptr [r12 + 0x1aa], dx
    *(uint8_t*)0x7fff001fefeb = t1077;
    *(uint8_t*)0x7fff001fefea = t1078;
    *(uint16_t*)0x7fff001fefea = t1079;

    // 0x142bd40e8: mov word ptr [r12 + 0x1b0], cx
    *(uint8_t*)0x7fff001feff1 = t1080;
    *(uint16_t*)0x7fff001feff0 = t1081;

    // 0x142bd40f1: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = t1082;
    *(uint8_t*)0x7fff001fefee = t1083;
    *(uint8_t*)0x7fff001fefed = t1084;
    *(uint32_t*)0x7fff001fefec = t1085;

    // 0x1403b5bcb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b5bd0;

    // 0x1403b5bd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b5bdc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1086;
    *(uint8_t*)0x7fff001feff6 = t1087;
    *(uint8_t*)0x7fff001feff5 = t1088;
    *(uint8_t*)0x7fff001feff4 = t1089;
    *(uint8_t*)0x7fff001feff3 = t1090;
    *(uint8_t*)0x7fff001feff2 = t1091;
    *(uint8_t*)0x7fff001feff1 = t1092;
    *(uint64_t*)0x7fff001feff0 = v13440;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1093;
    *(uint8_t*)0x7fff001fefee = t1094;
    *(uint8_t*)0x7fff001fefed = t1095;
    *(uint8_t*)0x7fff001fefeb = t1096;
    *(uint8_t*)0x7fff001fefea = t1097;
    *(uint8_t*)0x7fff001fefe9 = t1098;
    *(uint64_t*)0x7fff001fefe8 = v13448;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1099;
    *(uint8_t*)0x7fff001fefe6 = t1100;
    *(uint8_t*)0x7fff001fefe5 = t1101;
    *(uint8_t*)0x7fff001fefe3 = t1102;
    *(uint8_t*)0x7fff001fefe2 = t1103;
    *(uint8_t*)0x7fff001fefe1 = t1104;
    *(uint64_t*)0x7fff001fefe0 = v13480;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1105;
    *(uint8_t*)0x7fff001fefde = t1106;
    *(uint8_t*)0x7fff001fefdd = t1107;
    *(uint8_t*)0x7fff001fefdc = t1108;
    *(uint8_t*)0x7fff001fefdb = t1109;
    *(uint8_t*)0x7fff001fefda = t1110;
    *(uint8_t*)0x7fff001fefd9 = t1111;
    *(uint64_t*)0x7fff001fefd8 = v13478;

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
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;
```
