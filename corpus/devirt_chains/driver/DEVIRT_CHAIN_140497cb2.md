# Devirtualized pseudocode — chain driver_140497cb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497cb2` |
| seed | `0x1a96fe509d2fa6ac` |
| insns_emulated | `2191` |
| expected_insns | `3711` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1992 |
| raw mem_writes | 2005 |
| stmts after lifting | 3997 |
| constant-only writes before fold | 2067 |
| constant-only writes after fold  | 2067 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1414 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4010)
    t2 = zext<?>(v4013)
    t3 = zext<?>(v4021)
    t4 = zext<?>(v4024)
    t5 = concat(extract<63:8>(v4032), (extract<7:0>(v4024) ^ extract<7:0>(v4013)))
    t6 = concat(extract<63:8>(v4032), ((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)))
    t7 = concat(extract<63:8>(v4032), (((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013)))
    t8 = zext<?>(v4055)
    t9 = (v4060 ^ v4058)
   t10 = (v4062 * v4058)
   t11 = (v4073 >> 0x3c)
   t12 = (v4082 >> 0x20)
   t13 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
   t14 = (v4091 ^ v4069)
   t15 = (v4105 ^ v4107)
   t16 = (v4109 * v4107)
   t17 = (v4120 >> 0x3c)
   t18 = (v4129 >> 0x20)
   t19 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t20 = (v4098 * v4058)
   t21 = (v4138 ^ v4116)
   t22 = (v4149 * v4107)
   t23 = (v4156 ^ v4145)
   t24 = (v4169 ^ v4167)
   t25 = (v4171 * v4167)
   t26 = (v4182 >> 0x3c)
   t27 = (v4191 >> 0x20)
   t28 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t29 = (v4207 ^ v4160)
   t30 = (v4200 ^ v4178)
   t31 = (v4216 * v4167)
   t32 = (v4223 ^ v4145)
   t33 = (v4234 ^ v4227)
   t34 = (v4236 | v4209)
   t35 = (v4056 ^ v4250)
   t36 = (v4252 * v4250)
   t37 = (v4263 >> 0x3c)
   t38 = (v4272 >> 0x20)
   t39 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t40 = (v4281 ^ v4259)
   t41 = (v4288 * v4250)
   t42 = (v4295 ^ v4145)
   t43 = (v4306 ^ v4299)
   t44 = (v4308 | v4243)
   t45 = concat(extract<63:8>(v4032), ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))
   t46 = concat(extract<63:8>(v4315), ((v4320 == 0) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v4315), (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013)))))
   t48 = concat(extract<63:8>(v4333), (extract<7:0>(v4024) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))))
   t49 = concat(extract<63:8>(v4333), ((extract<7:0>(v4024) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))) & extract<7:0>(v4024)))
   t50 = concat(extract<63:8>(v4333), (((extract<7:0>(v4024) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))) & extract<7:0>(v4024)) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))))
   t51 = zext<?>(v4387)
   t52 = (v4000 * v4388)
   t53 = (v4371 + v4401)
   t54 = concat(extract<63:8>(v6242), (v4386 & 0x1))
   t55 = zext<?>(v6332)
   t56 = (v6305 * v6333)
   t57 = (v6323 + v6335)
   t58 = (v6415 | v6339)
   t59 = (v6417 | v6299)
   t60 = (v6398 * v6424)
   t61 = concat(extract<63:8>(v6424), 0x0)
   t62 = (v6603 * v6605)
   t63 = (v6607 * v6596)
   t64 = (v6611 + v6605)
   t65 = (v6623 * v6625)
   t66 = (v6627 * v6596)
   t67 = (v6631 + v6625)
   t68 = (v6733 * v6729)
   t69 = zext<?>(v6956)
   t70 = zext<?>(v6959)
   t71 = zext<?>(v6968)
   t72 = zext<?>(v7018)
   t73 = zext<?>(v7021)
   t74 = (v7022 * v6729)
   t75 = (v7051 * v7045)
   t76 = (v7057 * v6731)
   t77 = (v7030 + v7064)
   t78 = -(v7086)
   t79 = (v7053 + v7090)
   t80 = zext<?>(v7112)
   t81 = concat(0x0, (extract<15:0>(v7112) + zext<?>(v7129)))
   t82 = zext<?>(v7143)
   t83 = zext<?>(v7151)
   t84 = (v7159 * v7152)
   t85 = (v7161 + v7064)
   t86 = (v7173 + v7086)
   t87 = (v7165 + v7189)
   t88 = (v7189 - v7215)
   t89 = (v7197 + v7215)
   t90 = (v7219 * v7235)
   t91 = (v7227 + v7237)
   t92 = (v7282 * v7284)
   t93 = (v7317 * v7284)
   t94 = (v7309 + v7335)
   t95 = -(v7335)
   t96 = (v7347 * v7235)
   t97 = (v7355 + v7339)
   t98 = (v7384 * v6424)
   t99 = (v7504 * v7235)
  t100 = (v7554 + v7538)
  t101 = (v7675 * v7359)
  t102 = (v7719 + v7683)
  t103 = (v7727 + v6341)
  t104 = (v7743 + v7735)
  t105 = (v7796 - v7790)
  t106 = concat(0x0, (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((v7859 == 1) ? 0x1 : 0x0))
  t109 = (v7865 | v7825)
  t110 = (v7885 * v7798)
  t111 = zext<?>(v7891)
  t112 = zext<?>(v7894)
  t113 = zext<?>(v7902)
  t114 = (v7913 + v2053)
  t115 = (v8088 ^ v7806)
  t116 = (v8097 - v8090)
  t117 = (v8107 + v8099)
  t118 = (v8109 * v7878)
  t119 = (v8090 + v8081)
  t120 = (v8121 + v8117)
  t121 = zext<?>(v8148)
  t122 = zext<?>(v8151)
  t123 = zext<?>(v8159)
  t124 = (v8177 ^ v7806)
  t125 = (v7798 - v8179)
  t126 = (v8194 + v8186)
  t127 = (v8196 * v7878)
  t128 = (v8179 + v8081)
  t129 = (v8208 + v8204)
  t130 = (v8241 ^ v7806)
  t131 = (v8258 - v8243)
  t132 = (v8268 + v8260)
  t133 = (v8270 * v7878)
  t134 = (v8243 + v7792)
  t135 = (v8282 + v8278)
  t136 = zext<?>(v8298)
  t137 = zext<?>(v8301)
  t138 = zext<?>(v8309)
  t139 = (v8325 ^ v7806)
  t140 = (v8334 - v8327)
  t141 = (v8344 + v8336)
  t142 = (v8346 * v7878)
  t143 = (v8327 + v7792)
  t144 = (v8358 + v8354)
  t145 = (v8395 ^ v7806)
  t146 = (v8404 ^ v7806)
  t147 = (v8406 - v8397)
  t148 = (v8421 + v8413)
  t149 = (v8423 * v7844)
  t150 = (v8435 - v8397)
  t151 = (v8437 - v8431)
  t152 = (v8453 + v8445)
  t153 = (v8397 + v7792)
  t154 = (v8463 + v8431)
  t155 = (v8455 * v7825)
  t156 = (v8471 + v8479)
  t157 = (v8512 ^ v7806)
  t158 = (v8521 ^ v7806)
  t159 = (v8523 - v8514)
  t160 = (v8538 + v8530)
  t161 = (v8540 * v7844)
  t162 = (v8552 - v8514)
  t163 = (v8554 - v8548)
  t164 = (v8570 + v8562)
  t165 = (v8514 + v7792)
  t166 = (v8580 + v8548)
  t167 = (v8572 * v7825)
  t168 = (v8588 + v8596)
  t169 = (v8629 ^ v7806)
  t170 = (v8638 ^ v7806)
  t171 = (v8640 - v8631)
  t172 = (v8655 + v8647)
  t173 = (v8657 * v7844)
  t174 = (v8669 - v8631)
  t175 = (v8671 - v8665)
  t176 = (v8687 + v8679)
  t177 = (v8631 + v7792)
  t178 = (v8697 + v8665)
  t179 = (v8689 * v7825)
  t180 = (v8705 + v8713)
  t181 = (v8746 ^ v7806)
  t182 = (v8755 - v8748)
  t183 = (v8765 + v8757)
  t184 = (v8767 * v7878)
  t185 = (v8748 + v7792)
  t186 = (v8779 + v8775)
  t187 = (v8802 ^ v7806)
  t188 = (v8811 ^ v7806)
  t189 = (v8813 - v8804)
  t190 = (v8828 + v8820)
  t191 = (v8830 * v7844)
  t192 = (v8842 - v8804)
  t193 = (v8844 - v8838)
  t194 = (v8860 + v8852)
  t195 = (v8804 + v7792)
  t196 = (v8870 + v8838)
  t197 = (v8862 * v7825)
  t198 = (v8878 + v8886)
  t199 = (v8919 ^ v7806)
  t200 = (v8928 ^ v7806)
  t201 = (v8930 - v8921)
  t202 = (v8945 + v8937)
  t203 = (v8947 * v7844)
  t204 = (v8959 - v8921)
  t205 = (v8961 - v8955)
  t206 = (v8977 + v8969)
  t207 = (v8921 + v7792)
  t208 = (v8987 + v8955)
  t209 = (v8979 * v7825)
  t210 = (v8995 + v9003)
  t211 = (v9036 ^ v7806)
  t212 = (v9045 - v9038)
  t213 = (v9055 + v9047)
  t214 = (v9057 * v7844)
  t215 = (v9038 + v7792)
  t216 = (v9069 + v9065)
  t217 = zext<?>(v9085)
  t218 = zext<?>(v9088)
  t219 = zext<?>(v9096)
  t220 = (v9114 ^ v7806)
  t221 = (v9123 - v9116)
  t222 = (v9133 + v9125)
  t223 = (v9135 * v7844)
  t224 = (v9116 + v7792)
  t225 = (v9147 + v9143)
  t226 = (v9163 ^ v7806)
  t227 = (v9183 + v9165)
  t228 = (v9217 ^ v7806)
  t229 = (v9226 ^ v7806)
  t230 = (v9228 - v9219)
  t231 = (v9243 + v9235)
  t232 = (v9245 * v7844)
  t233 = (v9257 - v9219)
  t234 = (v9259 - v9253)
  t235 = (v9275 + v9267)
  t236 = (v9219 + v7792)
  t237 = (v9285 + v9253)
  t238 = (v9277 * v7825)
  t239 = (v9293 + v9301)
  t240 = (v9334 ^ v7806)
  t241 = (v9343 ^ v7806)
  t242 = (v9345 - v9336)
  t243 = (v9360 + v9352)
  t244 = (v9362 * v7844)
  t245 = (v9374 - v9336)
  t246 = (v9376 - v9370)
  t247 = (v9392 + v9384)
  t248 = (v9336 + v7792)
  t249 = (v9402 + v9370)
  t250 = (v9394 * v7825)
  t251 = (v9410 + v9418)
  t252 = (v9451 ^ v7806)
  t253 = (v9460 - v9453)
  t254 = (v9470 + v9462)
  t255 = (v9472 * v7878)
  t256 = (v9453 + v7792)
  t257 = (v9484 + v9480)
  t258 = (v9507 ^ v7806)
  t259 = (v9516 ^ v7806)
  t260 = (v9518 - v9509)
  t261 = (v9533 + v9525)
  t262 = (v9535 * v7844)
  t263 = (v9547 - v9509)
  t264 = (v9549 - v9543)
  t265 = (v9565 + v9557)
  t266 = (v9509 + v7792)
  t267 = (v9575 + v9543)
  t268 = (v9567 * v7825)
  t269 = (v9583 + v9591)
  t270 = (v9624 ^ v7806)
  t271 = (v9633 ^ v7806)
  t272 = (v9635 - v9626)
  t273 = (v9650 + v9642)
  t274 = (v9652 * v7844)
  t275 = (v9664 - v9626)
  t276 = (v9666 - v9660)
  t277 = (v9682 + v9674)
  t278 = (v9626 + v7792)
  t279 = (v9692 + v9660)
  t280 = (v9684 * v7825)
  t281 = (v9711 + v9719)
  t282 = (v9744 ^ v7806)
  t283 = (v8250 - v9746)
  t284 = (v9761 + v9753)
  t285 = (v9771 * v7844)
  t286 = (v9777 ^ v7806)
  t287 = (v9779 - v9746)
  t288 = (v9786 - v9773)
  t289 = (v9802 + v9794)
  t290 = (v9804 * v7825)
  t291 = concat(0x0, (((~(v9827) & ~(v9831)) == 1) ? 0x1 : 0x0))
  t292 = (v9763 - v9773)
  t293 = (v9746 + v7792)
  t294 = (v9854 + v9773)
  t295 = (v9846 - v9812)
  t296 = (v9862 + v9812)
  t297 = (v9870 * v9833)
  t298 = (v9878 + v9886)
  t299 = (v9909 ^ v7806)
  t300 = (v9918 ^ v7806)
  t301 = (v9920 - v9911)
  t302 = (v9935 + v9927)
  t303 = (v9911 + v8027)
  t304 = (v9953 + v9945)
  t305 = (v9937 * v7825)
  t306 = (v9955 + v9963)
  t307 = (v9986 * v8053)
  t308 = (v9994 ^ v9992)
  t309 = (v9998 * v9992)
  t310 = (v10009 >> 0x3c)
  t311 = (v10018 >> 0x20)
  t312 = (v10020 >> (zext<64>(extract<7:0>(v10011)) & 0x3f))
  t313 = (v10027 ^ v10005)
  t314 = (v10043 ^ v10041)
  t315 = (v10045 * v10041)
  t316 = (v10056 >> 0x3c)
  t317 = (v10065 >> 0x20)
  t318 = (v10067 >> (zext<64>(extract<7:0>(v10058)) & 0x3f))
  t319 = (v10034 * v9992)
  t320 = (v10074 ^ v10052)
  t321 = (v10085 * v10041)
  t322 = (v10098 ^ v10096)
  t323 = (v10100 * v10096)
  t324 = (v10111 >> 0x3c)
  t325 = (v10120 >> 0x20)
  t326 = (v10122 >> (zext<64>(extract<7:0>(v10113)) & 0x3f))
  t327 = (v10129 ^ v10107)
  t328 = (v10136 * v10096)
  t329 = (v10143 ^ v10092)
  t330 = (v10154 ^ v10147)
  t331 = (v10165 ^ v10163)
  t332 = (v10180 * v10163)
  t333 = (v10191 >> 0x3c)
  t334 = (v10200 >> 0x20)
  t335 = (v10202 >> (zext<64>(extract<7:0>(v10193)) & 0x3f))
  t336 = (v10209 ^ v10187)
  t337 = (v10216 * v10163)
  t338 = (v10223 ^ v10092)
  t339 = (v10234 ^ v10227)
  t340 = (v10081 ^ v10092)
  t341 = (v10261 + v10243)
  t342 = (v10236 | v10156)
  t343 = concat(0x0, ((v10283 == 1) ? 0x1 : 0x0))
  t344 = (v10289 ^ v10287)
  t345 = (v10291 * v10287)
  t346 = (v10302 >> 0x3c)
  t347 = (v10311 >> 0x20)
  t348 = (v10313 >> (zext<64>(extract<7:0>(v10304)) & 0x3f))
  t349 = (v10320 ^ v10298)
  t350 = (v10327 * v10287)
  t351 = (v10334 ^ v10092)
  t352 = concat(0x0, ((v10353 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v10359)
  t354 = (v10263 * v10367)
  t355 = zext<?>(v10571)
  t356 = concat(extract<63:8>(v10572), ((((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7806)))
  t357 = (v10581 - v10567)
  t358 = zext<?>(v10592)
  t359 = (v10583 * v10593)
  t360 = (v10606 + v10567)
  t361 = (v10813 - v10805)
  t362 = (v10823 + v10815)
  t363 = zext<?>(v11032)
  t364 = concat(extract<63:8>(v11033), ((((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7806)))
  t365 = (v11053 - v10845)
  t366 = zext<?>(v11064)
  t367 = (v11055 * v11065)
  t368 = concat(extract<63:8>(v11033), 0x0)
  t369 = (v11268 - v10845)
  t370 = (v11281 - v11078)
  t371 = (v11348 + v11300)
  t372 = zext<?>(v11424)
  t373 = concat(extract<63:8>(v11425), (extract<7:0>(v7806) & (((~(v9827) & ~(v9831)) == 1) ? 0x1 : 0x0)))
  t374 = (v11436 + v10845)
  t375 = (v11446 - v11438)
  t376 = zext<?>(v11457)
  t377 = (v11448 * v11458)
  t378 = (v11786 - v10845)
  t379 = (v11788 - v11078)
  t380 = (v11804 - v11471)
  t381 = (v11820 + v11812)
  t382 = (v11438 + v7936)
  t383 = (v11830 + v11471)
  t384 = (v11846 + v11838)
  t385 = (v11899 ^ v11901)
  t386 = (v11914 + v11922)
  t387 = (v11924 - v11903)
  t388 = (v11926 * v10593)
  t389 = (v11938 * v11922)
  t390 = (v11940 + v11914)
  t391 = (v11944 - v11903)
  t392 = (v11952 - v11934)
  t393 = (v11974 ^ v11901)
  t394 = (v11903 + v11934)
  t395 = (v11976 - v11983)
  t396 = (v12001 + v11993)
  t397 = (v12011 * v11922)
  t398 = (v12013 + v11914)
  t399 = (v12017 - v11903)
  t400 = (v12025 - v11934)
  t401 = (v11983 + v11912)
  t402 = (v12003 * v12069)
  t403 = (v12041 - v12076)
  t404 = (v12059 + v12076)
  t405 = (v12098 + v12090)
  t406 = (v12082 * v12110)
  t407 = (v12100 + v12117)
  t408 = zext<?>(v12184)
  t409 = zext<?>(v12187)
  t410 = (v12287 ^ v11901)
  t411 = (v12298 - v12291)
  t412 = (v12300 + v12319)
  t413 = (v12321 * v12312)
  t414 = (v12327 ^ v12289)
  t415 = (v12291 + v12323)
  t416 = (v12329 - v12336)
  t417 = (v12352 + v12344)
  t418 = (v12362 * v12319)
  t419 = (v12364 + v12300)
  t420 = (v12368 - v12323)
  t421 = (v12354 * v12080)
  t422 = (v12376 - v12395)
  t423 = (v12395 + v12336)
  t424 = (v12415 + v12407)
  t425 = (v12399 * v12121)
  t426 = (v12417 + v12436)
  t427 = (v12459 - v9165)
  t428 = (v12312 | v12080)
  t429 = (v12461 + v12476)
  t430 = (v12469 * v12478)
  t431 = (v12484 * v12476)
  t432 = (v12486 + v12461)
  t433 = (v12490 - v12480)
  t434 = (v12498 * v12121)
  t435 = (v12480 + v9185)
  t436 = (v12510 + v12506)
  t437 = (v12630 * v12628)
  t438 = (v12632 + v12624)
  t439 = (v12644 + v12636)
  t440 = (v12664 * v12662)
  t441 = (v12666 + v12658)
  t442 = (v12678 + v12670)
  t443 = (v12654 * v12310)
  t444 = (v12680 * v12310)
  t445 = (v12461 + v12730)
  t446 = (v12745 * v12698)
  t447 = (v12751 - v10243)
  t448 = (v12753 * v12698)
  t449 = (v12765 * v10360)
  t450 = (v12771 + v12767)
  t451 = (v12773 * v12698)
  t452 = (v12868 ^ v12870)
  t453 = concat(extract<63:8>(v12870), ~(extract<7:0>(v12870)))
  t454 = zext<?>(v12882)
  t455 = zext<?>(v12885)
  t456 = (v12886 | v7865)
  t457 = (v12900 + v12747)
  t458 = (v12872 - v12902)
  t459 = (v12918 * v12730)
  t460 = (v12920 + v12732)
  t461 = (v12924 - v12747)
  t462 = (v12954 + v12946)
  t463 = (v12893 | v11458)
  t464 = (v12971 | v12978)
  t465 = (v12956 * v12978)
  t466 = (v12978 | v12121)
  t467 = (v13029 + v7917)
  t468 = (v13039 * v13031)
  t469 = (v13052 + v13046)
  t470 = (v13079 * v8053)
  t471 = (v13090 + v13092)
  t472 = (v13086 - v13092)
  t473 = (v13102 * v13110)
  t474 = (v13117 + v13094)
  t475 = (v13140 * v13142)
  t476 = (v13148 * v13142)
  t477 = (v13144 + v13159)
  t478 = (v13155 - v13159)
  t479 = (v13169 * v13110)
  t480 = (v13177 + v13161)
  t481 = (v13200 * v8068)
  t482 = (v13202 + v12461)
  t483 = (v13206 - v12747)
  t484 = (v12747 + v9185)
  t485 = (v13230 - v12987)
  t486 = (v13238 + v12987)
  t487 = (v13246 * v13262)
  t488 = (v13254 + v13264)
  t489 = (v12761 + v10243)
  t490 = (v13295 - v13287)
  t491 = (v13305 + v13297)
  t492 = (v13327 - v13319)
  t493 = (v13337 + v13329)
  t494 = (v13355 - v13353)
  t495 = (v13357 * v11458)
  t496 = (v13369 - v13319)
  t497 = (v13379 - v13365)
  t498 = (v13395 + v13387)
  t499 = (v13353 + v7936)
  t500 = (v13409 + v13365)
  t501 = (v13425 + v13417)
  t502 = (v13454 * v10360)
  t503 = (v12767 - v13460)
  t504 = (v13470 + v13462)
  t505 = (v13492 + v13484)
  t506 = (v13494 * v11065)
  t507 = (v13484 - v13502)
  t508 = (v13514 + v13506)
  t509 = (v13536 + v13528)
  t510 = (v13538 * v13262)
  t511 = (v13456 + v8027)
  t512 = (v13550 + v13460)
  t513 = (v13566 + v13502)
  t514 = (v13582 + v13546)
  t515 = (v13598 + v13590)
  t516 = (v13600 + v11880)
  t517 = zext<?>(v13725)
  t518 = (v13726 * v13728)
  t519 = zext<?>(v13734)
  t520 = zext<?>(v13737)
  t521 = concat(extract<63:8>(v13650), 0x0)
  t522 = concat(extract<63:8>(v13650), 0x8)
  t523 = extract<63:56>(v2048)
  t524 = extract<55:48>(v2048)
  t525 = extract<47:40>(v2048)
  t526 = extract<39:32>(v2048)
  t527 = extract<31:24>(v2048)
  t528 = extract<23:16>(v2048)
  t529 = extract<15:8>(v2048)
  t530 = extract<63:56>(v2050)
  t531 = extract<55:48>(v2050)
  t532 = extract<47:40>(v2050)
  t533 = extract<39:32>(v2050)
  t534 = extract<31:24>(v2050)
  t535 = extract<23:16>(v2050)
  t536 = extract<15:8>(v2050)
  t537 = extract<63:56>(v2054)
  t538 = extract<55:48>(v2054)
  t539 = extract<47:40>(v2054)
  t540 = extract<39:32>(v2054)
  t541 = extract<31:24>(v2054)
  t542 = extract<23:16>(v2054)
  t543 = extract<15:8>(v2054)
  t544 = extract<63:56>(v2058)
  t545 = extract<55:48>(v2058)
  t546 = extract<47:40>(v2058)
  t547 = extract<39:32>(v2058)
  t548 = extract<31:24>(v2058)
  t549 = extract<23:16>(v2058)
  t550 = extract<15:8>(v2058)
  t551 = extract<63:56>(v2056)
  t552 = extract<55:48>(v2056)
  t553 = extract<47:40>(v2056)
  t554 = extract<39:32>(v2056)
  t555 = extract<31:24>(v2056)
  t556 = extract<23:16>(v2056)
  t557 = extract<15:8>(v2056)
  t558 = extract<63:56>(v2051)
  t559 = extract<55:48>(v2051)
  t560 = extract<47:40>(v2051)
  t561 = extract<39:32>(v2051)
  t562 = extract<31:24>(v2051)
  t563 = extract<23:16>(v2051)
  t564 = extract<15:8>(v2051)
  t565 = extract<63:56>(v2053)
  t566 = extract<55:48>(v2053)
  t567 = extract<47:40>(v2053)
  t568 = extract<39:32>(v2053)
  t569 = extract<31:24>(v2053)
  t570 = extract<23:16>(v2053)
  t571 = extract<15:8>(v2053)
  t572 = extract<63:56>(v2055)
  t573 = extract<55:48>(v2055)
  t574 = extract<47:40>(v2055)
  t575 = extract<39:32>(v2055)
  t576 = extract<31:24>(v2055)
  t577 = extract<23:16>(v2055)
  t578 = extract<15:8>(v2055)
  t579 = extract<63:56>(v2057)
  t580 = extract<55:48>(v2057)
  t581 = extract<47:40>(v2057)
  t582 = extract<39:32>(v2057)
  t583 = extract<31:24>(v2057)
  t584 = extract<23:16>(v2057)
  t585 = extract<15:8>(v2057)
  t586 = extract<63:56>(v2403)
  t587 = extract<55:48>(v2403)
  t588 = extract<47:40>(v2403)
  t589 = extract<39:32>(v2403)
  t590 = extract<31:24>(v2403)
  t591 = extract<23:16>(v2403)
  t592 = extract<15:8>(v2403)
  t593 = extract<63:56>(v2059)
  t594 = extract<55:48>(v2059)
  t595 = extract<47:40>(v2059)
  t596 = extract<39:32>(v2059)
  t597 = extract<31:24>(v2059)
  t598 = extract<23:16>(v2059)
  t599 = extract<15:8>(v2059)
  t600 = extract<63:56>(v2049)
  t601 = extract<55:48>(v2049)
  t602 = extract<47:40>(v2049)
  t603 = extract<39:32>(v2049)
  t604 = extract<31:24>(v2049)
  t605 = extract<23:16>(v2049)
  t606 = extract<15:8>(v2049)
  t607 = extract<63:56>(v3296)
  t608 = extract<55:48>(v3296)
  t609 = extract<47:40>(v3296)
  t610 = extract<39:32>(v3296)
  t611 = extract<31:24>(v3296)
  t612 = extract<23:16>(v3296)
  t613 = extract<15:8>(v3296)
  t614 = extract<63:56>(v3309)
  t615 = extract<55:48>(v3309)
  t616 = extract<47:40>(v3309)
  t617 = extract<39:32>(v3309)
  t618 = extract<31:24>(v3309)
  t619 = extract<23:16>(v3309)
  t620 = extract<15:8>(v3309)
  t621 = extract<63:56>(v3348)
  t622 = extract<55:48>(v3348)
  t623 = extract<47:40>(v3348)
  t624 = extract<39:32>(v3348)
  t625 = extract<31:24>(v3348)
  t626 = extract<23:16>(v3348)
  t627 = extract<15:8>(v3348)
  t628 = extract<63:56>(v3361)
  t629 = extract<55:48>(v3361)
  t630 = extract<47:40>(v3361)
  t631 = extract<39:32>(v3361)
  t632 = extract<31:24>(v3361)
  t633 = extract<23:16>(v3361)
  t634 = extract<15:8>(v3361)
  t635 = extract<63:56>(v3374)
  t636 = extract<55:48>(v3374)
  t637 = extract<47:40>(v3374)
  t638 = extract<39:32>(v3374)
  t639 = extract<31:24>(v3374)
  t640 = extract<23:16>(v3374)
  t641 = extract<15:8>(v3374)
  t642 = extract<63:56>(v3387)
  t643 = extract<55:48>(v3387)
  t644 = extract<47:40>(v3387)
  t645 = extract<39:32>(v3387)
  t646 = extract<31:24>(v3387)
  t647 = extract<23:16>(v3387)
  t648 = extract<15:8>(v3387)
  t649 = extract<31:0>((0xfffffffffe3ffe02 + v4008))
  t650 = (v4010 >> 0x1f)
  t651 = extract<31:0>(v4008)
  t652 = (v4021 >> 0x1f)
  t653 = (((extract<7:0>(v4024) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013))))) & extract<7:0>(v4024)) ^ (((v4320 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4024) ^ extract<7:0>(v4013)) & extract<7:0>(v4024)) ^ extract<7:0>(v4013)))))
  t654 = zext<?>(v4386)
  t655 = extract<63:56>(v4388)
  t656 = extract<55:48>(v4388)
  t657 = extract<47:40>(v4388)
  t658 = extract<39:32>(v4388)
  t659 = extract<31:24>(v4387)
  t660 = extract<23:16>(v4387)
  t661 = extract<15:8>(v4387)
  t662 = (v4386 & 0x1)
  t663 = zext<?>(v6331)
  t664 = extract<63:56>(v6341)
  t665 = extract<55:48>(v6341)
  t666 = extract<47:40>(v6341)
  t667 = extract<39:32>(v6341)
  t668 = extract<31:24>(v6341)
  t669 = extract<23:16>(v6341)
  t670 = extract<15:8>(v6341)
  t671 = extract<63:56>(v6424)
  t672 = extract<55:48>(v6424)
  t673 = extract<47:40>(v6424)
  t674 = extract<39:32>(v6424)
  t675 = extract<31:24>(v6424)
  t676 = extract<23:16>(v6424)
  t677 = extract<15:8>(v6424)
  t678 = extract<63:56>(v6339)
  t679 = extract<55:48>(v6339)
  t680 = extract<47:40>(v6339)
  t681 = extract<39:32>(v6339)
  t682 = extract<31:24>(v6332)
  t683 = extract<23:16>(v6332)
  t684 = extract<15:8>(v6332)
  t685 = extract<63:56>(v6735)
  t686 = extract<55:48>(v6735)
  t687 = extract<47:40>(v6735)
  t688 = extract<39:32>(v6735)
  t689 = extract<31:24>(v6735)
  t690 = extract<23:16>(v6735)
  t691 = extract<15:8>(v6735)
  t692 = extract<63:56>(v6459)
  t693 = extract<55:48>(v6459)
  t694 = extract<47:40>(v6459)
  t695 = extract<39:32>(v6459)
  t696 = extract<31:24>(v6459)
  t697 = extract<23:16>(v6459)
  t698 = extract<15:8>(v6459)
  t699 = extract<63:56>(v6615)
  t700 = extract<55:48>(v6615)
  t701 = extract<47:40>(v6615)
  t702 = extract<39:32>(v6615)
  t703 = extract<31:24>(v6615)
  t704 = extract<23:16>(v6615)
  t705 = extract<15:8>(v6615)
  t706 = extract<63:56>(v6635)
  t707 = extract<55:48>(v6635)
  t708 = extract<47:40>(v6635)
  t709 = extract<39:32>(v6635)
  t710 = extract<31:24>(v6635)
  t711 = extract<23:16>(v6635)
  t712 = extract<15:8>(v6635)
  t713 = extract<31:0>((v6936 + v6731))
  t714 = (v6956 + 0xd82d6338)
  t715 = (v6959 & 0xfffff)
  t716 = extract<31:0>((v6731 + v7011))
  t717 = (v7018 + 0xb10ea132)
  t718 = (extract<31:0>(v6731) >> 0x14)
  t719 = (v6968 - 0x1)
  t720 = (extract<31:0>(v7135) << 0x14)
  t721 = (v7143 | v6968)
  t722 = extract<63:56>(v7241)
  t723 = extract<55:48>(v7241)
  t724 = extract<47:40>(v7241)
  t725 = extract<39:32>(v7241)
  t726 = extract<31:24>(v7241)
  t727 = extract<23:16>(v7241)
  t728 = extract<15:8>(v7241)
  t729 = extract<63:56>(v7361)
  t730 = extract<55:48>(v7361)
  t731 = extract<47:40>(v7361)
  t732 = extract<39:32>(v7361)
  t733 = extract<31:24>(v7361)
  t734 = extract<23:16>(v7361)
  t735 = extract<15:8>(v7361)
  t736 = extract<63:56>(v7396)
  t737 = extract<55:48>(v7396)
  t738 = extract<47:40>(v7396)
  t739 = extract<39:32>(v7396)
  t740 = extract<31:24>(v7396)
  t741 = extract<23:16>(v7396)
  t742 = extract<15:8>(v7396)
  t743 = extract<63:56>(v7562)
  t744 = extract<55:48>(v7562)
  t745 = extract<47:40>(v7562)
  t746 = extract<39:32>(v7562)
  t747 = extract<31:24>(v7562)
  t748 = extract<23:16>(v7562)
  t749 = extract<15:8>(v7562)
  t750 = extract<63:56>(v7763)
  t751 = extract<55:48>(v7763)
  t752 = extract<47:40>(v7763)
  t753 = extract<39:32>(v7763)
  t754 = extract<31:24>(v7763)
  t755 = extract<23:16>(v7763)
  t756 = extract<15:8>(v7763)
  t757 = (v7806 - v7808)
  t758 = (v7806 - v7827)
  t759 = (v7806 - v7848)
  t760 = extract<31:0>(v7806)
  t761 = (v7891 ^ 0xffffcec5)
  t762 = (v7894 + 0x7885)
  t763 = extract<63:56>(v7917)
  t764 = extract<55:48>(v7917)
  t765 = extract<47:40>(v7917)
  t766 = extract<39:32>(v7917)
  t767 = extract<31:24>(v7917)
  t768 = extract<23:16>(v7917)
  t769 = extract<15:8>(v7917)
  t770 = extract<63:56>(v7936)
  t771 = extract<55:48>(v7936)
  t772 = extract<47:40>(v7936)
  t773 = extract<39:32>(v7936)
  t774 = extract<31:24>(v7936)
  t775 = extract<23:16>(v7936)
  t776 = extract<15:8>(v7936)
  t777 = extract<63:56>(v7949)
  t778 = extract<55:48>(v7949)
  t779 = extract<47:40>(v7949)
  t780 = extract<39:32>(v7949)
  t781 = extract<31:24>(v7949)
  t782 = extract<23:16>(v7949)
  t783 = extract<15:8>(v7949)
  t784 = extract<63:56>(v7988)
  t785 = extract<55:48>(v7988)
  t786 = extract<47:40>(v7988)
  t787 = extract<39:32>(v7988)
  t788 = extract<31:24>(v7988)
  t789 = extract<23:16>(v7988)
  t790 = extract<15:8>(v7988)
  t791 = extract<63:56>(v8055)
  t792 = extract<55:48>(v8055)
  t793 = extract<47:40>(v8055)
  t794 = extract<39:32>(v8055)
  t795 = extract<31:24>(v8055)
  t796 = extract<23:16>(v8055)
  t797 = extract<15:8>(v8055)
  t798 = extract<63:56>(v8068)
  t799 = extract<55:48>(v8068)
  t800 = extract<47:40>(v8068)
  t801 = extract<39:32>(v8068)
  t802 = extract<31:24>(v8068)
  t803 = extract<23:16>(v8068)
  t804 = extract<15:8>(v8068)
  t805 = extract<15:8>(v7902)
  t806 = extract<15:0>(v7902)
  t807 = extract<63:56>(v8081)
  t808 = extract<55:48>(v8081)
  t809 = extract<47:40>(v8081)
  t810 = extract<39:32>(v8081)
  t811 = extract<31:24>(v8081)
  t812 = extract<23:16>(v8081)
  t813 = extract<15:8>(v8081)
  t814 = (v8148 ^ 0x1bebc6bf)
  t815 = (v8151 + 0xccac7103)
  t816 = extract<31:24>(v8159)
  t817 = extract<23:16>(v8159)
  t818 = extract<15:8>(v8159)
  t819 = extract<63:56>(v8053)
  t820 = extract<55:48>(v8053)
  t821 = extract<47:40>(v8053)
  t822 = extract<39:32>(v8053)
  t823 = extract<31:24>(v8053)
  t824 = extract<23:16>(v8053)
  t825 = extract<15:8>(v8053)
  t826 = (v8298 ^ 0x3ea8)
  t827 = (v8301 + 0xffff88ef)
  t828 = extract<15:8>(v8309)
  t829 = extract<15:0>(v8309)
  t830 = (v9085 ^ 0x172dcff5)
  t831 = (v9088 + 0xab8d3d28)
  t832 = extract<31:24>(v9096)
  t833 = extract<23:16>(v9096)
  t834 = extract<15:8>(v9096)
  t835 = extract<7:0>(v9096)
  t836 = extract<63:56>(v9165)
  t837 = extract<55:48>(v9165)
  t838 = extract<47:40>(v9165)
  t839 = extract<39:32>(v9165)
  t840 = extract<31:24>(v9165)
  t841 = extract<23:16>(v9165)
  t842 = extract<15:8>(v9165)
  t843 = extract<63:56>(v9185)
  t844 = extract<55:48>(v9185)
  t845 = extract<47:40>(v9185)
  t846 = extract<39:32>(v9185)
  t847 = extract<31:24>(v9185)
  t848 = extract<23:16>(v9185)
  t849 = extract<15:8>(v9185)
  t850 = extract<63:56>(v9725)
  t851 = extract<55:48>(v9725)
  t852 = extract<47:40>(v9725)
  t853 = extract<39:32>(v9725)
  t854 = extract<31:24>(v9725)
  t855 = extract<23:16>(v9725)
  t856 = extract<15:8>(v9725)
  t857 = (v7806 - v9816)
  t858 = extract<63:56>(v9890)
  t859 = extract<55:48>(v9890)
  t860 = extract<47:40>(v9890)
  t861 = extract<39:32>(v9890)
  t862 = extract<31:24>(v9890)
  t863 = extract<23:16>(v9890)
  t864 = extract<15:8>(v9890)
  t865 = extract<63:56>(v9967)
  t866 = extract<55:48>(v9967)
  t867 = extract<47:40>(v9967)
  t868 = extract<39:32>(v9967)
  t869 = extract<31:24>(v9967)
  t870 = extract<23:16>(v9967)
  t871 = extract<15:8>(v9967)
  t872 = extract<63:56>(v9996)
  t873 = extract<55:48>(v9996)
  t874 = extract<47:40>(v9996)
  t875 = extract<39:32>(v9996)
  t876 = extract<31:24>(v9996)
  t877 = extract<23:16>(v9996)
  t878 = extract<15:8>(v9996)
  t879 = extract<63:56>(v10243)
  t880 = extract<55:48>(v10243)
  t881 = extract<47:40>(v10243)
  t882 = extract<39:32>(v10243)
  t883 = extract<31:24>(v10243)
  t884 = extract<23:16>(v10243)
  t885 = extract<15:8>(v10243)
  t886 = (v10338 - v10345)
  t887 = (extract<31:0>(v10357) & extract<31:0>(v10285))
  t888 = extract<63:56>(v10360)
  t889 = extract<55:48>(v10360)
  t890 = extract<47:40>(v10360)
  t891 = extract<39:32>(v10360)
  t892 = extract<31:24>(v10359)
  t893 = extract<23:16>(v10359)
  t894 = extract<15:8>(v10359)
  t895 = extract<31:0>(v7844)
  t896 = ((((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7806))
  t897 = zext<?>(v10591)
  t898 = extract<63:56>(v10593)
  t899 = extract<55:48>(v10593)
  t900 = extract<47:40>(v10593)
  t901 = extract<39:32>(v10593)
  t902 = extract<31:24>(v10592)
  t903 = extract<23:16>(v10592)
  t904 = extract<15:8>(v10592)
  t905 = extract<31:0>(v9723)
  t906 = extract<63:56>(v7806)
  t907 = extract<55:48>(v7806)
  t908 = extract<47:40>(v7806)
  t909 = extract<39:32>(v7806)
  t910 = extract<31:24>(v7806)
  t911 = extract<23:16>(v7806)
  t912 = extract<15:8>(v7806)
  t913 = ((((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7806))
  t914 = zext<?>(v11063)
  t915 = extract<63:56>(v11065)
  t916 = extract<55:48>(v11065)
  t917 = extract<47:40>(v11065)
  t918 = extract<39:32>(v11065)
  t919 = extract<31:24>(v11064)
  t920 = extract<23:16>(v11064)
  t921 = extract<15:8>(v11064)
  t922 = extract<63:56>(v10845)
  t923 = extract<55:48>(v10845)
  t924 = extract<47:40>(v10845)
  t925 = extract<39:32>(v10845)
  t926 = extract<31:24>(v10845)
  t927 = extract<23:16>(v10845)
  t928 = extract<15:8>(v10845)
  t929 = extract<63:56>(v11078)
  t930 = extract<55:48>(v11078)
  t931 = extract<47:40>(v11078)
  t932 = extract<39:32>(v11078)
  t933 = extract<31:24>(v11078)
  t934 = extract<23:16>(v11078)
  t935 = extract<15:8>(v11078)
  t936 = (extract<7:0>(v7806) & (((~(v9827) & ~(v9831)) == 1) ? 0x1 : 0x0))
  t937 = zext<?>(v11456)
  t938 = extract<63:56>(v11458)
  t939 = extract<55:48>(v11458)
  t940 = extract<47:40>(v11458)
  t941 = extract<39:32>(v11458)
  t942 = extract<31:24>(v11457)
  t943 = extract<23:16>(v11457)
  t944 = extract<15:8>(v11457)
  t945 = extract<63:56>(v11655)
  t946 = extract<55:48>(v11655)
  t947 = extract<47:40>(v11655)
  t948 = extract<39:32>(v11655)
  t949 = extract<31:24>(v11655)
  t950 = extract<23:16>(v11655)
  t951 = extract<15:8>(v11655)
  t952 = extract<63:56>(v11880)
  t953 = extract<55:48>(v11880)
  t954 = extract<47:40>(v11880)
  t955 = extract<39:32>(v11880)
  t956 = extract<31:24>(v11880)
  t957 = extract<23:16>(v11880)
  t958 = extract<15:8>(v11880)
  t959 = extract<63:56>(v12131)
  t960 = extract<55:48>(v12131)
  t961 = extract<47:40>(v12131)
  t962 = extract<39:32>(v12131)
  t963 = extract<31:24>(v12131)
  t964 = extract<23:16>(v12131)
  t965 = extract<15:8>(v12131)
  t966 = extract<63:56>(v12123)
  t967 = extract<55:48>(v12123)
  t968 = extract<47:40>(v12123)
  t969 = extract<39:32>(v12123)
  t970 = extract<31:24>(v12123)
  t971 = extract<23:16>(v12123)
  t972 = extract<15:8>(v12123)
  t973 = extract<31:0>(v12164)
  t974 = (v12184 & extract<31:0>(v11901))
  t975 = extract<63:56>(v12080)
  t976 = extract<55:48>(v12080)
  t977 = extract<47:40>(v12080)
  t978 = extract<39:32>(v12080)
  t979 = extract<63:56>(v12121)
  t980 = extract<55:48>(v12121)
  t981 = extract<47:40>(v12121)
  t982 = extract<39:32>(v12121)
  t983 = extract<63:56>(v12440)
  t984 = extract<55:48>(v12440)
  t985 = extract<47:40>(v12440)
  t986 = extract<39:32>(v12440)
  t987 = extract<31:24>(v12440)
  t988 = extract<23:16>(v12440)
  t989 = extract<15:8>(v12440)
  t990 = extract<63:56>(v12518)
  t991 = extract<55:48>(v12518)
  t992 = extract<47:40>(v12518)
  t993 = extract<39:32>(v12518)
  t994 = extract<31:24>(v12518)
  t995 = extract<23:16>(v12518)
  t996 = extract<15:8>(v12518)
  t997 = extract<63:56>(v12700)
  t998 = extract<55:48>(v12700)
  t999 = extract<47:40>(v12700)
  t1000 = extract<39:32>(v12700)
  t1001 = extract<31:24>(v12700)
  t1002 = extract<23:16>(v12700)
  t1003 = extract<15:8>(v12700)
  t1004 = extract<63:56>(v12715)
  t1005 = extract<55:48>(v12715)
  t1006 = extract<47:40>(v12715)
  t1007 = extract<39:32>(v12715)
  t1008 = extract<31:24>(v12715)
  t1009 = extract<23:16>(v12715)
  t1010 = extract<15:8>(v12715)
  t1011 = extract<63:56>(v12461)
  t1012 = extract<55:48>(v12461)
  t1013 = extract<47:40>(v12461)
  t1014 = extract<39:32>(v12461)
  t1015 = extract<31:24>(v12461)
  t1016 = extract<23:16>(v12461)
  t1017 = extract<15:8>(v12461)
  t1018 = extract<63:56>(v12781)
  t1019 = extract<55:48>(v12781)
  t1020 = extract<47:40>(v12781)
  t1021 = extract<39:32>(v12781)
  t1022 = extract<31:24>(v12781)
  t1023 = extract<23:16>(v12781)
  t1024 = extract<15:8>(v12781)
  t1025 = ~(extract<7:0>(v12870))
  t1026 = zext<?>(v12881)
  t1027 = (v12882 & 0x1)
  t1028 = extract<63:56>(v13060)
  t1029 = extract<55:48>(v13060)
  t1030 = extract<47:40>(v13060)
  t1031 = extract<39:32>(v13060)
  t1032 = extract<31:24>(v13060)
  t1033 = extract<23:16>(v13060)
  t1034 = extract<15:8>(v13060)
  t1035 = extract<63:56>(v13121)
  t1036 = extract<55:48>(v13121)
  t1037 = extract<47:40>(v13121)
  t1038 = extract<39:32>(v13121)
  t1039 = extract<31:24>(v13121)
  t1040 = extract<23:16>(v13121)
  t1041 = extract<15:8>(v13121)
  t1042 = extract<63:56>(v13181)
  t1043 = extract<55:48>(v13181)
  t1044 = extract<47:40>(v13181)
  t1045 = extract<39:32>(v13181)
  t1046 = extract<31:24>(v13181)
  t1047 = extract<23:16>(v13181)
  t1048 = extract<15:8>(v13181)
  t1049 = extract<63:56>(v13268)
  t1050 = extract<55:48>(v13268)
  t1051 = extract<47:40>(v13268)
  t1052 = extract<39:32>(v13268)
  t1053 = extract<31:24>(v13268)
  t1054 = extract<23:16>(v13268)
  t1055 = extract<15:8>(v13268)
  t1056 = extract<63:56>(v13435)
  t1057 = extract<55:48>(v13435)
  t1058 = extract<47:40>(v13435)
  t1059 = extract<39:32>(v13435)
  t1060 = extract<31:24>(v13435)
  t1061 = extract<23:16>(v13435)
  t1062 = extract<15:8>(v13435)
  t1063 = extract<7:0>(v13700)
  t1064 = zext<?>(v13724)
  t1065 = zext<?>(v13730)
  t1066 = concat(v13730, v13730)
  t1067 = (v13650 - 0x40)
  t1068 = (v13650 - 0x320)
  t1069 = extract<63:56>(v13696)
  t1070 = extract<55:48>(v13696)
  t1071 = extract<47:40>(v13696)
  t1072 = extract<39:32>(v13696)
  t1073 = extract<31:24>(v13696)
  t1074 = extract<23:16>(v13696)
  t1075 = extract<15:8>(v13696)
  t1076 = extract<63:56>(v13650)
  t1077 = extract<55:48>(v13650)
  t1078 = extract<47:40>(v13650)
  t1079 = extract<39:32>(v13650)
  t1080 = extract<31:24>(v13650)
  t1081 = extract<23:16>(v13650)
  t1082 = extract<15:8>(v13650)
  t1083 = extract<63:56>(v13730)
  t1084 = extract<55:48>(v13730)
  t1085 = extract<47:40>(v13730)
  t1086 = extract<39:32>(v13730)
  t1087 = extract<31:24>(v13730)
  t1088 = extract<23:16>(v13730)
  t1089 = extract<15:8>(v13730)
  t1090 = extract<63:56>(v13644)
  t1091 = extract<55:48>(v13644)
  t1092 = extract<47:40>(v13644)
  t1093 = extract<39:32>(v13644)
  t1094 = extract<31:24>(v13644)
  t1095 = extract<23:16>(v13644)
  t1096 = extract<15:8>(v13644)
  t1097 = extract<63:56>(v13722)
  t1098 = extract<55:48>(v13722)
  t1099 = extract<47:40>(v13722)
  t1100 = extract<39:32>(v13722)
  t1101 = extract<31:24>(v13722)
  t1102 = extract<23:16>(v13722)
  t1103 = extract<15:8>(v13722)
  t1104 = extract<63:56>(v13694)
  t1105 = extract<55:48>(v13694)
  t1106 = extract<47:40>(v13694)
  t1107 = extract<39:32>(v13694)
  t1108 = extract<31:24>(v13694)
  t1109 = extract<23:16>(v13694)
  t1110 = extract<15:8>(v13694)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14124d4fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418f78b1: mov rbp, rsp
    rbp = v2770;

    // 0x1418f78bb: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1418f78c7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1418f78d3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1418f790e: mov r9, rdi
    r9 = v2857;

    // 0x1418f7911: xor r9, r8
    r9 = v2859;

    // 0x1418f7918: mov rcx, r9
    rcx = v2870;

    // 0x1418f791f: mov rax, r9
    rax = v2870;

    // 0x1418f7926: shr rax, cl
    rax = v2885;

    // 0x1418f7933: mov rbx, rdi
    rbx = v2857;

    // 0x1418f7936: xor rbx, r11
    rbx = v2899;

    // 0x1418f793d: mov rcx, rbx
    rcx = v2910;

    // 0x1418f7944: mov r14, rbx
    r14 = v2910;

    // 0x1418f7976: mov r11, rdi
    r11 = v2857;

    // 0x1418f7979: xor r11, r8
    r11 = v2977;

    // 0x1418f7980: mov rcx, r11
    rcx = v2988;

    // 0x1418f7987: mov rbx, r11
    rbx = v2988;

    // 0x1418f79b2: mov rbx, rdi
    rbx = v2857;

    // 0x1418f79b5: xor rbx, rdx
    rbx = v3044;

    // 0x1418f79bc: mov rcx, rbx
    rcx = v3055;

    // 0x1418f79c3: mov r14, rbx
    r14 = v3055;

    // 0x1418f79f9: or r11, r9
    r11 = v2970;

    // 0x1418f7a02: mov r11, rdx
    r11 = v3159;

    // 0x1418f7a12: imul rsi, rbx
    rsi = v2849;

    // 0x1418f7a20: mov rdx, r15
    rdx = v2818;

    // 0x1418f7a52: imul rcx, r9
    rcx = v3252;

    // 0x1418f7a5a: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1418f7a62: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1418f7a6e: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1418f7a83: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1418f7a8f: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1418f7a9e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1418f7aaa: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1418f7ab9: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1418f7ad6: mov r14, rcx
    r14 = v3400;

    // 0x1418f7ad9: mov r9, rcx
    r9 = v3400;

    // 0x1418f7adc: xor r14, rbx
    r14 = v3402;

    // 0x1418f7ae3: mov rcx, r14
    rcx = v3415;

    // 0x1418f7aea: mov rsi, r14
    rsi = v3415;

    // 0x1418f7afe: mov r12, r9
    r12 = v3406;

    // 0x1418f7b01: mov r13, r9
    r13 = v3406;

    // 0x1418f7b04: xor r12, r15
    r12 = v3444;

    // 0x1418f7b0b: mov rcx, r12
    rcx = v3457;

    // 0x1418f7b12: mov r9, r12
    r9 = v3457;

    // 0x1418f7b44: mov rbx, r13
    rbx = v3448;

    // 0x1418f7b47: mov r12, r13
    r12 = v3448;

    // 0x1418f7b4e: xor rbx, rsi
    rbx = v3524;

    // 0x1418f7b55: mov rcx, rbx
    rcx = v3548;

    // 0x1418f7b5c: mov r15, rbx
    r15 = v3548;

    // 0x1418f7b8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x1418f7ba1: or rcx, r14
    rcx = v3517;

    // 0x1418f7bb2: xor r12, r14
    r12 = v3649;

    // 0x1418f7bb9: mov rcx, r12
    rcx = v3658;

    // 0x1418f7bc0: mov r13, r12
    r13 = v3658;

    // 0x1418f7be9: or r11, qword ptr [rbp - 0x30]
    r11 = v3119;

    // 0x1418f7bf1: or rcx, r11
    rcx = v3724;

    // 0x1418f7bf8: imul r9, rcx
    r9 = v3756;

    // 0x1418f7c12: mov r11, qword ptr [rbp - 0x18]
    r11 = v3229;

    // 0x1418f7c16: imul rbx, r11
    rbx = v3780;

    // 0x1418f7c4f: imul r10, rcx
    r10 = v3852;

    // 0x1418f7c5f: imul r9, r11
    r9 = v3880;

    // 0x1418f7c70: mov r8, rdx
    r8 = v3198;

    // 0x1418f7c84: mov r11, qword ptr [rbp - 0x70]
    r11 = v3335;

    // 0x1418f7cc7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3361;

    // 0x1418f7ccb: lea ecx, [r9 - 0x1c001fe]
    rcx = t1;

    // 0x1418f7cd2: shr ecx, 0x1f
    rcx = t2;

    // 0x1418f7cd5: mov ebx, r9d
    rbx = t3;

    // 0x1418f7cd8: shr ebx, 0x1f
    rbx = t4;

    // 0x1418f7cdb: mov r10d, ebx
    r10 = t4;

    // 0x1418f7cde: xor r10b, cl
    r10 = t5;

    // 0x1418f7ce1: and r10b, bl
    r10 = t6;

    // 0x1418f7ce4: xor r10b, cl
    r10 = t7;

    // 0x1418f7ce7: mov r9d, r9d
    r9 = t8;

    // 0x1418f7cf4: mov r15, r9
    r15 = v4056;

    // 0x1418f7cf7: xor r15, r12
    r15 = t9;

    // 0x1418f7cfa: imul r15, r12
    r15 = t10;

    // 0x1418f7cfe: mov rcx, r15
    rcx = v4069;

    // 0x1418f7d01: shr rcx, 0x3c
    rcx = t11;

    // 0x1418f7d05: mov r14, r15
    r14 = v4069;

    // 0x1418f7d08: shr r14, 0x20
    r14 = t12;

    // 0x1418f7d0c: shr r14, cl
    r14 = t13;

    // 0x1418f7d0f: xor r14, r15
    r14 = t14;

    // 0x1418f7d12: mov r13, r9
    r13 = v4056;

    // 0x1418f7d1f: xor r13, r8
    r13 = t15;

    // 0x1418f7d22: imul r13, r8
    r13 = t16;

    // 0x1418f7d26: mov rcx, r13
    rcx = v4116;

    // 0x1418f7d29: shr rcx, 0x3c
    rcx = t17;

    // 0x1418f7d2d: mov r15, r13
    r15 = v4116;

    // 0x1418f7d30: shr r15, 0x20
    r15 = t18;

    // 0x1418f7d34: shr r15, cl
    r15 = t19;

    // 0x1418f7d37: imul r14, r12
    r14 = t20;

    // 0x1418f7d3b: xor r15, r13
    r15 = t21;

    // 0x1418f7d3e: imul r15, r8
    r15 = t22;

    // 0x1418f7d42: xor r15, r14
    r15 = t23;

    // 0x1418f7d4f: mov r12, r9
    r12 = v4056;

    // 0x1418f7d52: xor r12, r8
    r12 = t24;

    // 0x1418f7d55: imul r12, r8
    r12 = t25;

    // 0x1418f7d59: mov rcx, r12
    rcx = v4178;

    // 0x1418f7d5c: shr rcx, 0x3c
    rcx = t26;

    // 0x1418f7d60: mov r13, r12
    r13 = v4178;

    // 0x1418f7d63: shr r13, 0x20
    r13 = t27;

    // 0x1418f7d67: shr r13, cl
    r13 = t28;

    // 0x1418f7d74: xor rcx, r15
    rcx = t29;

    // 0x1418f7d77: xor r13, r12
    r13 = t30;

    // 0x1418f7d7a: imul r13, r8
    r13 = t31;

    // 0x1418f7d7e: xor r13, r14
    r13 = t32;

    // 0x1418f7d8b: xor r8, r13
    r8 = t33;

    // 0x1418f7d8e: or r8, rcx
    r8 = t34;

    // 0x1418f7d9b: xor r9, r15
    r9 = t35;

    // 0x1418f7d9e: imul r9, r15
    r9 = t36;

    // 0x1418f7da2: mov rcx, r9
    rcx = v4259;

    // 0x1418f7da5: shr rcx, 0x3c
    rcx = t37;

    // 0x1418f7da9: mov r12, r9
    r12 = v4259;

    // 0x1418f7dac: shr r12, 0x20
    r12 = t38;

    // 0x1418f7db0: shr r12, cl
    r12 = t39;

    // 0x1418f7db3: xor r12, r9
    r12 = t40;

    // 0x1418f7db6: imul r12, r15
    r12 = t41;

    // 0x1418f7dba: xor r12, r14
    r12 = t42;

    // 0x1418f7dc7: xor rcx, r12
    rcx = t43;

    // 0x1418f7dca: or rcx, r8
    rcx = t44;

    // 0x1418f7dcd: not r10b
    r10 = t45;

    // 0x1418f7dd0: setne cl
    rcx = t46;

    // 0x1418f7dd3: and cl, r10b
    rcx = t47;

    // 0x1418f7dd6: mov r8d, ebx
    r8 = t4;

    // 0x1418f7dd9: xor r8b, cl
    r8 = t48;

    // 0x1418f7ddc: and r8b, bl
    r8 = t49;

    // 0x1418f7ddf: mov r9, r11
    r9 = v3932;

    // 0x1418f7dfc: xor r8b, cl
    r8 = t50;

    // 0x1418f7dff: movzx ecx, r8b
    rcx = t51;

    // 0x1418f7e07: imul rdx, rcx
    rdx = t52;

    // 0x1418f7e0b: add rsi, rdx
    rsi = t53;

    // 0x1418f7e18: mov r8, rdi
    r8 = v2857;

    // 0x1418f7e1b: xor r8, rdx
    r8 = v4413;

    // 0x1418f7e22: mov rcx, r8
    rcx = v4424;

    // 0x1418f7e29: mov r10, r8
    r10 = v4424;

    // 0x1418f7e4e: add rdi, qword ptr [rbp - 0x50]
    rdi = v3448;

    // 0x1418f7e5c: mov rax, rdi
    rax = v4488;

    // 0x1418f7e5f: xor rax, r8
    rax = v4496;

    // 0x1418f7e66: mov rcx, rax
    rcx = v4507;

    // 0x1418f7e6d: mov rdx, rax
    rdx = v4507;

    // 0x1418f7e84: mov rbx, rdi
    rbx = v4488;

    // 0x1418f7e87: xor rbx, r10
    rbx = v4543;

    // 0x1418f7e8e: mov rcx, rbx
    rcx = v4554;

    // 0x1418f7e95: mov rax, rbx
    rax = v4554;

    // 0x1418f7e9c: shr rax, cl
    rax = v4569;

    // 0x1418f7eb7: mov r10, rdi
    r10 = v4488;

    // 0x1418f7eba: xor r10, r8
    r10 = v4605;

    // 0x1418f7ec1: mov rcx, r10
    rcx = v4616;

    // 0x1418f7ec8: mov rbx, r10
    rbx = v4616;

    // 0x1418f7ef6: mov r13, qword ptr [rbp - 0x18]
    r13 = v3229;

    // 0x1418f7efa: imul rsi, r13
    rsi = v4405;

    // 0x1418f7efe: imul r12, qword ptr [rbp - 0x38]
    r12 = v4473;

    // 0x1418f7f05: or r8, rcx
    r8 = v4647;

    // 0x1418f7f1c: mov r10, rdi
    r10 = v4488;

    // 0x1418f7f1f: xor r10, r8
    r10 = v4718;

    // 0x1418f7f26: mov rcx, r10
    rcx = v4729;

    // 0x1418f7f2d: mov rbx, r10
    rbx = v4729;

    // 0x1418f7f64: mov r10, rcx
    r10 = v4802;

    // 0x1418f7f78: xor rdi, rdx
    rdi = v4822;

    // 0x1418f7f7f: mov rcx, rdi
    rcx = v4831;

    // 0x1418f7f86: mov rsi, rdi
    rsi = v4831;

    // 0x1418f7fa1: mov rax, rsi
    rax = v4871;

    // 0x1418f7fb4: mov r11, rcx
    r11 = v4901;

    // 0x1418f7fc1: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x1418f7fc5: mov rsi, r9
    rsi = v4913;

    // 0x1418f7fc8: xor rsi, rdx
    rsi = v4911;

    // 0x1418f7fcf: mov rcx, rsi
    rcx = v4924;

    // 0x1418f7fd6: mov rax, rsi
    rax = v4924;

    // 0x1418f7fed: mov r8, r9
    r8 = v4913;

    // 0x1418f7ff0: xor r8, rdi
    r8 = v4960;

    // 0x1418f7ff7: mov rcx, r8
    rcx = v4971;

    // 0x1418f7ffe: mov rsi, r8
    rsi = v4971;

    // 0x1418f8020: mov rdi, r9
    rdi = v4913;

    // 0x1418f8023: xor rdi, rdx
    rdi = v5022;

    // 0x1418f802a: mov rcx, rdi
    rcx = v5033;

    // 0x1418f8031: mov r8, rdi
    r8 = v5033;

    // 0x1418f805f: imul r11, r10
    r11 = v4909;

    // 0x1418f8083: mov rdi, r9
    rdi = v4913;

    // 0x1418f8086: xor rdi, rsi
    rdi = v5140;

    // 0x1418f808d: mov rcx, rdi
    rcx = v5151;

    // 0x1418f8094: mov r8, rdi
    r8 = v5151;

    // 0x1418f80c6: mov r10, rcx
    r10 = v5222;

    // 0x1418f80d7: mov rdi, r9
    rdi = v4913;

    // 0x1418f80da: xor rdi, rdx
    rdi = v5242;

    // 0x1418f80e1: mov rcx, rdi
    rcx = v5253;

    // 0x1418f80e8: mov rsi, rdi
    rsi = v5253;

    // 0x1418f80ff: sub rsi, r11
    rsi = v5293;

    // 0x1418f810c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3322;

    // 0x1418f8110: mov rdi, r9
    rdi = v5318;

    // 0x1418f811a: mov rcx, rdi
    rcx = v5329;

    // 0x1418f8121: mov rdx, rdi
    rdx = v5329;

    // 0x1418f8149: mov rdi, r9
    rdi = v5318;

    // 0x1418f8153: mov rcx, rdi
    rcx = v5390;

    // 0x1418f815a: mov rax, rdi
    rax = v5390;

    // 0x1418f8178: mov r8, r9
    r8 = v5318;

    // 0x1418f8182: mov rcx, r8
    rcx = v5448;

    // 0x1418f8189: mov rsi, r8
    rsi = v5448;

    // 0x1418f81a0: mov r15, rcx
    r15 = v5479;

    // 0x1418f81be: mov rdi, r9
    rdi = v5318;

    // 0x1418f81c8: mov rcx, rdi
    rcx = v5528;

    // 0x1418f81cf: mov r8, rdi
    r8 = v5528;

    // 0x1418f81d6: shr r8, cl
    r8 = v5543;

    // 0x1418f81e6: mov rsi, rcx
    rsi = v5559;

    // 0x1418f8207: mov rdi, rcx
    rdi = v5599;

    // 0x1418f821c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3198;

    // 0x1418f8227: mov rdx, r11
    rdx = v5300;

    // 0x1418f822a: add rdx, rbx
    rdx = v5619;

    // 0x1418f822d: mov r10, rdx
    r10 = v5656;

    // 0x1418f8230: mov r8, rdx
    r8 = v5656;

    // 0x1418f823d: mov rdx, r10
    rdx = v5679;

    // 0x1418f8244: mov rbx, rdx
    rbx = v5689;

    // 0x1418f824e: mov rcx, rsi
    rcx = v5566;

    // 0x1418f8268: mov rsi, r9
    rsi = v5318;

    // 0x1418f8272: mov rcx, rsi
    rcx = v5742;

    // 0x1418f8279: mov rdi, rsi
    rdi = v5742;

    // 0x1418f8294: mov rax, rdi
    rax = v5782;

    // 0x1418f8297: sub rax, r8
    rax = v5800;

    // 0x1418f829a: sub rax, rbx
    rax = v5802;

    // 0x1418f82b4: mov rax, r14
    rax = v4758;

    // 0x1418f82b7: xor rax, rdi
    rax = v5828;

    // 0x1418f82be: mov rcx, rax
    rcx = v5839;

    // 0x1418f82c5: mov rsi, rax
    rsi = v5839;

    // 0x1418f82dc: mov rax, r14
    rax = v4758;

    // 0x1418f82df: xor r14, r8
    r14 = v5875;

    // 0x1418f82e6: mov rcx, r14
    rcx = v5886;

    // 0x1418f82ed: mov rdx, r14
    rdx = v5886;

    // 0x1418f830f: mov r8, rax
    r8 = v5877;

    // 0x1418f8312: xor r8, rdi
    r8 = v5937;

    // 0x1418f8319: mov rcx, r8
    rcx = v5948;

    // 0x1418f8320: mov r15, r8
    r15 = v5948;

    // 0x1418f8359: mov rcx, r14
    rcx = v5979;

    // 0x1418f835c: or rcx, rbx
    rcx = v6006;

    // 0x1418f836d: mov rsi, rax
    rsi = v5877;

    // 0x1418f8377: xor rax, r8
    rax = v6046;

    // 0x1418f837e: mov rcx, rax
    rcx = v6068;

    // 0x1418f8385: mov r15, rax
    r15 = v6068;

    // 0x1418f8399: mov r11, r13
    r11 = v4681;

    // 0x1418f83ba: mov r15, rcx
    r15 = v6139;

    // 0x1418f83c7: xor rsi, rax
    rsi = v6148;

    // 0x1418f83ce: mov rcx, rsi
    rcx = v6157;

    // 0x1418f83d5: mov r13, rsi
    r13 = v6157;

    // 0x1418f83dc: shr r13, cl
    r13 = v6172;

    // 0x1418f83e9: mov rcx, r13
    rcx = v6197;

    // 0x1418f83ec: sub rcx, qword ptr [rbp - 0x98]
    rcx = v6204;

    // 0x1418f83f3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5689;

    // 0x1418f83fa: sub rcx, rdx
    rcx = v6206;

    // 0x1418f83fd: sub rcx, r9
    rcx = v6216;

    // 0x1418f840d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4388;

    // 0x1418f8411: and cl, r11b
    rcx = t54;

    // 0x1418f8414: add r9, rdx
    r9 = v6214;

    // 0x1418f8422: add r12, qword ptr [rbp - 0xa8]
    r12 = v6267;

    // 0x1418f8429: sub r10, r9
    r10 = v5679;

    // 0x1418f842c: add r12, r9
    r12 = v6275;

    // 0x1418f842f: mov rdx, r15
    rdx = v6146;

    // 0x1418f8432: imul rax, r15
    rax = v6234;

    // 0x1418f8449: movzx ecx, cl
    rcx = t55;

    // 0x1418f844c: imul r10, rcx
    r10 = t56;

    // 0x1418f8450: mov r12, rcx
    r12 = v6333;

    // 0x1418f8453: add r15, r10
    r15 = t57;

    // 0x1418f845a: mov rax, qword ptr [rbp - 0x118]
    rax = v3159;

    // 0x1418f8461: mov r9, qword ptr [rbp - 0x58]
    r9 = v5636;

    // 0x1418f8465: or rax, r9
    rax = v6362;

    // 0x1418f8468: or rax, qword ptr [rbp - 0x20]
    rax = v6364;

    // 0x1418f846c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3119;

    // 0x1418f8470: or rdi, qword ptr [rbp - 0x10]
    rdi = v5222;

    // 0x1418f8474: or rdi, rax
    rdi = v6371;

    // 0x1418f8477: mov r11, qword ptr [rbp - 0x120]
    r11 = v3296;

    // 0x1418f847e: mov rax, qword ptr [rbp - 0x110]
    rax = v3820;

    // 0x1418f8485: sub r11, rax
    r11 = v6394;

    // 0x1418f8488: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4802;

    // 0x1418f8492: mov rcx, rdi
    rcx = v6408;

    // 0x1418f8495: or rcx, r12
    rcx = t58;

    // 0x1418f8498: or rcx, rdx
    rcx = t59;

    // 0x1418f849f: mov rsi, rdx
    rsi = v6299;

    // 0x1418f84a9: imul r11, rcx
    r11 = t60;

    // 0x1418f84ad: add r11, rax
    r11 = v6455;

    // 0x1418f84b0: mov rax, qword ptr [rbp - 0xb8]
    rax = v5599;

    // 0x1418f84c8: or r8, rbx
    r8 = v6006;

    // 0x1418f84d0: or r8, r14
    r8 = v5979;

    // 0x1418f84d3: setne cl
    rcx = t61;

    // 0x1418f84d6: or cl, dl
    rcx = t61;

    // 0x1418f84d8: and cl, al
    rcx = t61;

    // 0x1418f84dc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5200;

    // 0x1418f84ed: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3731;

    // 0x1418f84f1: or rdx, r10
    rdx = v6406;

    // 0x1418f8506: or rdx, r12
    rdx = v6339;

    // 0x1418f8513: mov rax, qword ptr [rbp - 0x128]
    rax = v3309;

    // 0x1418f851a: imul rcx, rax
    rcx = t62;

    // 0x1418f851e: imul rcx, rdx
    rcx = t63;

    // 0x1418f8522: add rcx, rax
    rcx = t64;

    // 0x1418f852f: mov rax, qword ptr [rbp - 0x130]
    rax = v3348;

    // 0x1418f8536: imul r9, rax
    r9 = t65;

    // 0x1418f853a: imul r9, rdx
    r9 = t66;

    // 0x1418f853e: add r9, rax
    r9 = t67;

    // 0x1418f854b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x1418f8553: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3448;

    // 0x1418f8557: sub r8, rdx
    r8 = v6645;

    // 0x1418f855e: sub rax, rdx
    rax = v6647;

    // 0x1418f8561: sub rax, rdi
    rax = v6665;

    // 0x1418f8564: sub r8, rdi
    r8 = v6653;

    // 0x1418f8567: add rdx, rdi
    rdx = v6661;

    // 0x1418f856e: add rdx, rax
    rdx = v6697;

    // 0x1418f8571: sub r8, rax
    r8 = v6681;

    // 0x1418f8578: add r8, rdx
    r8 = v6701;

    // 0x1418f8585: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3361;

    // 0x1418f8589: mov rax, rbx
    rax = v6731;

    // 0x1418f858c: imul rax, rsi
    rax = t68;

    // 0x1418f8597: mov rax, qword ptr [rbp - 0xf8]
    rax = v4780;

    // 0x1418f859e: or rax, qword ptr [rbp - 0x100]
    rax = v4698;

    // 0x1418f85a5: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1418f85cd: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5877;

    // 0x1418f85d4: mov rax, r10
    rax = v6816;

    // 0x1418f85d7: xor rax, r9
    rax = v6814;

    // 0x1418f85de: mov rcx, rax
    rcx = v6827;

    // 0x1418f85e5: mov rdi, rax
    rdi = v6827;

    // 0x1418f8601: mov r8, r10
    r8 = v6816;

    // 0x1418f8604: xor r8, rdx
    r8 = v6867;

    // 0x1418f860b: mov rcx, r8
    rcx = v6878;

    // 0x1418f860e: mov r10, r8
    r10 = v6878;

    // 0x1418f8643: lea ecx, [rdx + rbx]
    rcx = t69;

    // 0x1418f8646: add ecx, 0xd82d6338
    rcx = t70;

    // 0x1418f864c: and ecx, eax
    rcx = t71;

    // 0x1418f864e: mov r8, qword ptr [rbp - 0x38]
    r8 = v3174;

    // 0x1418f8661: mov rax, qword ptr [rbp - 0x68]
    rax = v3198;

    // 0x1418f866d: lea r9d, [rbx + rax]
    r9 = t72;

    // 0x1418f8671: add r9d, 0xb10ea132
    r9 = t73;

    // 0x1418f8678: imul r9, rsi
    r9 = t74;

    // 0x1418f8691: mov rax, rbx
    rax = v6731;

    // 0x1418f8694: imul rax, rdx
    rax = t75;

    // 0x1418f869b: imul rdx, rbx
    rdx = t76;

    // 0x1418f869f: add r9, rdx
    r9 = t77;

    // 0x1418f86a2: add r9, rsi
    r9 = v7068;

    // 0x1418f86a5: mov r12, qword ptr [rbp - 0x58]
    r12 = v5636;

    // 0x1418f86a9: imul r9, r12
    r9 = v7076;

    // 0x1418f86ad: sub rsi, r9
    rsi = t78;

    // 0x1418f86b0: add rax, rsi
    rax = t79;

    // 0x1418f86b3: mov r15, qword ptr [rbp - 0x20]
    r15 = v6013;

    // 0x1418f86bb: shr ebx, 0x14
    rbx = t80;

    // 0x1418f86c4: adc r11w, bx
    r11 = t81;

    // 0x1418f86c8: shl r11d, 0x14
    r11 = t82;

    // 0x1418f86cc: or r11d, ecx
    r11 = t83;

    // 0x1418f86d9: imul rcx, r11
    rcx = t84;

    // 0x1418f86dd: add rcx, rdx
    rcx = t85;

    // 0x1418f86e0: add r8, qword ptr [rbp - 0x28]
    r8 = v6735;

    // 0x1418f86e4: add r8, r9
    r8 = t86;

    // 0x1418f86e7: sub rsi, rax
    rsi = v7090;

    // 0x1418f86ea: add r8, rax
    r8 = v7181;

    // 0x1418f86ed: add rcx, rsi
    rcx = t87;

    // 0x1418f86f0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6299;

    // 0x1418f86f7: imul rcx, r11
    rcx = v7205;

    // 0x1418f86fb: sub rsi, rcx
    rsi = t88;

    // 0x1418f86fe: add r8, rcx
    r8 = t89;

    // 0x1418f8701: mov r9, qword ptr [rbp - 0x40]
    r9 = v6339;

    // 0x1418f8705: imul rsi, r9
    rsi = t90;

    // 0x1418f8709: add r8, rsi
    r8 = t91;

    // 0x1418f870c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x1418f8733: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3374;

    // 0x1418f873a: imul rdx, rdi
    rdx = t92;

    // 0x1418f873e: mov r8, r15
    r8 = v7106;

    // 0x1418f8756: add rsi, rdx
    rsi = v7286;

    // 0x1418f8763: imul rdx, rdi
    rdx = t93;

    // 0x1418f876b: add rdx, rax
    rdx = v7319;

    // 0x1418f876e: imul rdx, r11
    rdx = v7327;

    // 0x1418f8772: add rsi, rdx
    rsi = t94;

    // 0x1418f8775: sub rax, rdx
    rax = t95;

    // 0x1418f8778: imul rax, r9
    rax = t96;

    // 0x1418f877c: mov r10, r9
    r10 = v7235;

    // 0x1418f877f: add rax, rsi
    rax = t97;

    // 0x1418f8789: mov rax, qword ptr [rbp - 0x140]
    rax = v3387;

    // 0x1418f8790: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3448;

    // 0x1418f8794: sub rax, rcx
    rax = v7380;

    // 0x1418f8797: imul rax, qword ptr [rbp - 0x30]
    rax = t98;

    // 0x1418f879c: add rax, rcx
    rax = v7392;

    // 0x1418f87b0: mov rcx, rax
    rcx = v7415;

    // 0x1418f87b3: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4871;

    // 0x1418f87bd: or r14, r12
    r14 = v7084;

    // 0x1418f87c4: lea rcx, [rdi + r14]
    rcx = v7419;

    // 0x1418f87c8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5782;

    // 0x1418f87e3: add rcx, rdx
    rcx = v7440;

    // 0x1418f87f6: imul rsi, r11
    rsi = v7484;

    // 0x1418f8800: mov rcx, rdi
    rcx = v7419;

    // 0x1418f8807: add rcx, r14
    rcx = v7514;

    // 0x1418f880a: add rcx, rdx
    rcx = v7522;

    // 0x1418f880d: imul rax, r9
    rax = t99;

    // 0x1418f8814: mov rdx, rcx
    rdx = v7542;

    // 0x1418f8824: add rcx, rax
    rcx = t100;

    // 0x1418f8842: mov r9, qword ptr [rbp - 0x48]
    r9 = v6544;

    // 0x1418f8846: imul rax, r9
    rax = v7583;

    // 0x1418f885c: sub rax, rdx
    rax = v7587;

    // 0x1418f8867: sub rax, rsi
    rax = v7605;

    // 0x1418f887b: sub rax, rdi
    rax = v7619;

    // 0x1418f888b: imul r8, r11
    r8 = v7651;

    // 0x1418f888f: imul r9, rcx
    r9 = v7581;

    // 0x1418f8899: imul rax, r10
    rax = t101;

    // 0x1418f88a1: add r9, rdx
    r9 = v7687;

    // 0x1418f88a4: add r9, rsi
    r9 = v7695;

    // 0x1418f88a7: add r9, rdi
    r9 = v7703;

    // 0x1418f88ad: add r9, rax
    r9 = t102;

    // 0x1418f88b0: add r9, qword ptr [rbp - 0x18]
    r9 = t103;

    // 0x1418f88be: add rax, r9
    rax = t104;

    // 0x1418f88c1: mov r12, rbx
    r12 = v7249;

    // 0x1418f88cb: pop rbp
    rbp = v2057;

    // 0x14214ddf5: mov rbp, rsp
    rbp = v7768;

    // 0x14214ddff: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14214de04: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14214de13: mov rdx, rcx
    rdx = v7794;

    // 0x14214de16: sub rdx, r10
    rdx = t105;

    // 0x14214de19: mov r11, qword ptr [r12 + 0x198]
    r11 = v7562;

    // 0x14214de31: seta r14b
    r14 = t106;

    // 0x14214de45: seta r8b
    r8 = t107;

    // 0x14214de61: setb sil
    rsi = t108;

    // 0x14214de6c: or rsi, r14
    rsi = t109;

    // 0x14214de6f: mov rdi, rsi
    rdi = v7878;

    // 0x14214de72: imul rdi, rdx
    rdi = t110;

    // 0x14214de76: mov ebx, r11d
    rbx = t111;

    // 0x14214de79: xor ebx, 0xffffcec5
    rbx = t112;

    // 0x14214de7f: add ebx, 0x7885
    rbx = t113;

    // 0x14214de93: add r9, qword ptr [r12 + 0xf8]
    r9 = t114;

    // 0x14214dea2: mov r9, qword ptr [r12]
    r9 = v6341;

    // 0x14214dead: mov rax, qword ptr [r12 + 8]
    rax = v6459;

    // 0x14214dece: mov rax, qword ptr [r12 + 0x30]
    rax = v6615;

    // 0x14214dee9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14214def8: mov rax, qword ptr [r12 + 0xf0]
    rax = v6721;

    // 0x14214df07: mov r13, qword ptr [r12 + 0x120]
    r13 = v7241;

    // 0x14214df0f: mov r9, qword ptr [r12 + 0x158]
    r9 = v7361;

    // 0x14214df1e: mov r9, qword ptr [r12 + 0x170]
    r9 = v7396;

    // 0x14214df2d: mov rax, r10
    rax = v7790;

    // 0x14214df3f: xor rdi, r11
    rdi = t115;

    // 0x14214df42: mov r9, rdx
    r9 = v7798;

    // 0x14214df45: sub r9, rdi
    r9 = t116;

    // 0x14214df52: add r10, r9
    r10 = t117;

    // 0x14214df55: imul r10, rsi
    r10 = t118;

    // 0x14214df59: add rdi, rax
    rdi = t119;

    // 0x14214df63: add rdi, r10
    rdi = t120;

    // 0x14214df66: mov ebx, r11d
    rbx = t121;

    // 0x14214df69: xor ebx, 0x1bebc6bf
    rbx = t122;

    // 0x14214df6f: add ebx, 0xccac7103
    rbx = t123;

    // 0x14214df8d: xor rdi, r11
    rdi = t124;

    // 0x14214df90: sub rdx, rdi
    rdx = t125;

    // 0x14214df9d: add r9, rdx
    r9 = t126;

    // 0x14214dfa0: imul r9, rsi
    r9 = t127;

    // 0x14214dfa4: add rdi, rax
    rdi = t128;

    // 0x14214dfa7: add rdi, r9
    rdi = t129;

    // 0x14214dfc9: xor rdi, r11
    rdi = t130;

    // 0x14214dfcf: mov rdx, rcx
    rdx = v8250;

    // 0x14214dfd2: sub rdx, rdi
    rdx = t131;

    // 0x14214dfdf: add r9, rdx
    r9 = t132;

    // 0x14214dfe2: imul r9, rsi
    r9 = t133;

    // 0x14214dfe6: add rdi, r15
    rdi = t134;

    // 0x14214dfe9: add rdi, r9
    rdi = t135;

    // 0x14214dfec: mov edx, r11d
    rdx = t136;

    // 0x14214dfef: xor edx, 0x3ea8
    rdx = t137;

    // 0x14214dff5: add edx, 0xffff88ef
    rdx = t138;

    // 0x14214e014: xor rdi, r11
    rdi = t139;

    // 0x14214e017: mov r9, rcx
    r9 = v8250;

    // 0x14214e01a: sub r9, rdi
    r9 = t140;

    // 0x14214e027: add r10, r9
    r10 = t141;

    // 0x14214e02a: imul r10, rsi
    r10 = t142;

    // 0x14214e02e: add rdi, r15
    rdi = t143;

    // 0x14214e031: add rdi, r10
    rdi = t144;

    // 0x14214e04d: xor rdi, r11
    rdi = t145;

    // 0x14214e05a: xor r9, r11
    r9 = t146;

    // 0x14214e05d: sub r9, rdi
    r9 = t147;

    // 0x14214e06a: add r10, r9
    r10 = t148;

    // 0x14214e06d: imul r10, r8
    r10 = t149;

    // 0x14214e071: mov r9, rcx
    r9 = v8250;

    // 0x14214e074: sub r9, rdi
    r9 = t150;

    // 0x14214e077: sub r9, r10
    r9 = t151;

    // 0x14214e084: add rbx, r9
    rbx = t152;

    // 0x14214e087: add rdi, r15
    rdi = t153;

    // 0x14214e08a: add rdi, r10
    rdi = t154;

    // 0x14214e08d: imul rbx, r14
    rbx = t155;

    // 0x14214e091: add rdi, rbx
    rdi = t156;

    // 0x14214e0ad: xor rdi, r11
    rdi = t157;

    // 0x14214e0ba: xor r9, r11
    r9 = t158;

    // 0x14214e0bd: sub r9, rdi
    r9 = t159;

    // 0x14214e0ca: add r10, r9
    r10 = t160;

    // 0x14214e0cd: imul r10, r8
    r10 = t161;

    // 0x14214e0d1: mov r9, rcx
    r9 = v8250;

    // 0x14214e0d4: sub r9, rdi
    r9 = t162;

    // 0x14214e0d7: sub r9, r10
    r9 = t163;

    // 0x14214e0e4: add rbx, r9
    rbx = t164;

    // 0x14214e0e7: add rdi, r15
    rdi = t165;

    // 0x14214e0ea: add rdi, r10
    rdi = t166;

    // 0x14214e0ed: imul rbx, r14
    rbx = t167;

    // 0x14214e0f1: add rdi, rbx
    rdi = t168;

    // 0x14214e10d: xor rdi, r11
    rdi = t169;

    // 0x14214e11a: xor r9, r11
    r9 = t170;

    // 0x14214e11d: sub r9, rdi
    r9 = t171;

    // 0x14214e12a: add r10, r9
    r10 = t172;

    // 0x14214e12d: imul r10, r8
    r10 = t173;

    // 0x14214e131: mov r9, rcx
    r9 = v8250;

    // 0x14214e134: sub r9, rdi
    r9 = t174;

    // 0x14214e137: sub r9, r10
    r9 = t175;

    // 0x14214e144: add rbx, r9
    rbx = t176;

    // 0x14214e147: add rdi, r15
    rdi = t177;

    // 0x14214e14a: add rdi, r10
    rdi = t178;

    // 0x14214e14d: imul rbx, r14
    rbx = t179;

    // 0x14214e151: add rdi, rbx
    rdi = t180;

    // 0x14214e16d: xor rdi, r11
    rdi = t181;

    // 0x14214e170: mov r9, rcx
    r9 = v8250;

    // 0x14214e173: sub r9, rdi
    r9 = t182;

    // 0x14214e180: add r10, r9
    r10 = t183;

    // 0x14214e183: imul r10, rsi
    r10 = t184;

    // 0x14214e187: add rdi, r15
    rdi = t185;

    // 0x14214e18a: add rdi, r10
    rdi = t186;

    // 0x14214e1a6: xor rdi, r11
    rdi = t187;

    // 0x14214e1b3: xor r9, r11
    r9 = t188;

    // 0x14214e1b6: sub r9, rdi
    r9 = t189;

    // 0x14214e1c3: add r10, r9
    r10 = t190;

    // 0x14214e1c6: imul r10, r8
    r10 = t191;

    // 0x14214e1ca: mov r9, rcx
    r9 = v8250;

    // 0x14214e1cd: sub r9, rdi
    r9 = t192;

    // 0x14214e1d0: sub r9, r10
    r9 = t193;

    // 0x14214e1dd: add rbx, r9
    rbx = t194;

    // 0x14214e1e0: add rdi, r15
    rdi = t195;

    // 0x14214e1e3: add rdi, r10
    rdi = t196;

    // 0x14214e1e6: imul rbx, r14
    rbx = t197;

    // 0x14214e1ea: add rdi, rbx
    rdi = t198;

    // 0x14214e206: xor rdi, r11
    rdi = t199;

    // 0x14214e213: xor r9, r11
    r9 = t200;

    // 0x14214e216: sub r9, rdi
    r9 = t201;

    // 0x14214e223: add r10, r9
    r10 = t202;

    // 0x14214e226: imul r10, r8
    r10 = t203;

    // 0x14214e22a: mov r9, rcx
    r9 = v8250;

    // 0x14214e22d: sub r9, rdi
    r9 = t204;

    // 0x14214e230: sub r9, r10
    r9 = t205;

    // 0x14214e23d: add rbx, r9
    rbx = t206;

    // 0x14214e240: add rdi, r15
    rdi = t207;

    // 0x14214e243: add rdi, r10
    rdi = t208;

    // 0x14214e246: imul rbx, r14
    rbx = t209;

    // 0x14214e24a: add rdi, rbx
    rdi = t210;

    // 0x14214e266: xor rdi, r11
    rdi = t211;

    // 0x14214e269: mov r9, rcx
    r9 = v8250;

    // 0x14214e26c: sub r9, rdi
    r9 = t212;

    // 0x14214e279: add r10, r9
    r10 = t213;

    // 0x14214e27c: imul r10, r8
    r10 = t214;

    // 0x14214e280: add rdi, r15
    rdi = t215;

    // 0x14214e283: add rdi, r10
    rdi = t216;

    // 0x14214e286: mov ebx, r11d
    rbx = t217;

    // 0x14214e289: xor ebx, 0x172dcff5
    rbx = t218;

    // 0x14214e28f: add ebx, 0xab8d3d28
    rbx = t219;

    // 0x14214e2ad: xor rdi, r11
    rdi = t220;

    // 0x14214e2b0: mov r9, rcx
    r9 = v8250;

    // 0x14214e2b3: sub r9, rdi
    r9 = t221;

    // 0x14214e2c0: add r10, r9
    r10 = t222;

    // 0x14214e2c3: imul r10, r8
    r10 = t223;

    // 0x14214e2c7: add rdi, r15
    rdi = t224;

    // 0x14214e2ca: add rdi, r10
    rdi = t225;

    // 0x14214e2d7: xor rax, r11
    rax = t226;

    // 0x14214e2eb: add r10, rax
    r10 = t227;

    // 0x14214e30d: xor rdi, r11
    rdi = t228;

    // 0x14214e31a: xor r9, r11
    r9 = t229;

    // 0x14214e31d: sub r9, rdi
    r9 = t230;

    // 0x14214e32a: add r10, r9
    r10 = t231;

    // 0x14214e32d: imul r10, r8
    r10 = t232;

    // 0x14214e331: mov r9, rcx
    r9 = v8250;

    // 0x14214e334: sub r9, rdi
    r9 = t233;

    // 0x14214e337: sub r9, r10
    r9 = t234;

    // 0x14214e344: add rbx, r9
    rbx = t235;

    // 0x14214e347: add rdi, r15
    rdi = t236;

    // 0x14214e34a: add rdi, r10
    rdi = t237;

    // 0x14214e34d: imul rbx, r14
    rbx = t238;

    // 0x14214e351: add rdi, rbx
    rdi = t239;

    // 0x14214e36d: xor rdi, r11
    rdi = t240;

    // 0x14214e37a: xor r9, r11
    r9 = t241;

    // 0x14214e37d: sub r9, rdi
    r9 = t242;

    // 0x14214e38a: add r10, r9
    r10 = t243;

    // 0x14214e38d: imul r10, r8
    r10 = t244;

    // 0x14214e391: mov r9, rcx
    r9 = v8250;

    // 0x14214e394: sub r9, rdi
    r9 = t245;

    // 0x14214e397: sub r9, r10
    r9 = t246;

    // 0x14214e3a4: add rbx, r9
    rbx = t247;

    // 0x14214e3a7: add rdi, r15
    rdi = t248;

    // 0x14214e3aa: add rdi, r10
    rdi = t249;

    // 0x14214e3ad: imul rbx, r14
    rbx = t250;

    // 0x14214e3b1: add rdi, rbx
    rdi = t251;

    // 0x14214e3cd: xor rdi, r11
    rdi = t252;

    // 0x14214e3d0: mov r9, rcx
    r9 = v8250;

    // 0x14214e3d3: sub r9, rdi
    r9 = t253;

    // 0x14214e3e0: add r10, r9
    r10 = t254;

    // 0x14214e3e3: imul r10, rsi
    r10 = t255;

    // 0x14214e3e7: add rdi, r15
    rdi = t256;

    // 0x14214e3ea: add rdi, r10
    rdi = t257;

    // 0x14214e405: xor rax, r11
    rax = t258;

    // 0x14214e412: xor rdx, r11
    rdx = t259;

    // 0x14214e415: sub rdx, rax
    rdx = t260;

    // 0x14214e422: add rdi, rdx
    rdi = t261;

    // 0x14214e425: imul rdi, r8
    rdi = t262;

    // 0x14214e429: mov rdx, rcx
    rdx = v8250;

    // 0x14214e42c: sub rdx, rax
    rdx = t263;

    // 0x14214e42f: sub rdx, rdi
    rdx = t264;

    // 0x14214e43c: add r9, rdx
    r9 = t265;

    // 0x14214e43f: add rax, r15
    rax = t266;

    // 0x14214e442: add rax, rdi
    rax = t267;

    // 0x14214e445: imul r9, r14
    r9 = t268;

    // 0x14214e449: add rax, r9
    rax = t269;

    // 0x14214e464: xor rax, r11
    rax = t270;

    // 0x14214e471: xor rdx, r11
    rdx = t271;

    // 0x14214e474: sub rdx, rax
    rdx = t272;

    // 0x14214e481: add rdi, rdx
    rdi = t273;

    // 0x14214e484: imul rdi, r8
    rdi = t274;

    // 0x14214e488: mov rdx, rcx
    rdx = v8250;

    // 0x14214e48b: sub rdx, rax
    rdx = t275;

    // 0x14214e48e: sub rdx, rdi
    rdx = t276;

    // 0x14214e49b: add r9, rdx
    r9 = t277;

    // 0x14214e49e: add rax, r15
    rax = t278;

    // 0x14214e4a5: add rax, rdi
    rax = t279;

    // 0x14214e4a8: imul r9, r14
    r9 = t280;

    // 0x14214e4ac: mov rdx, r14
    rdx = v7825;

    // 0x14214e4af: add rax, r9
    rax = t281;

    // 0x14214e4c0: xor rax, r11
    rax = t282;

    // 0x14214e4c3: sub rcx, rax
    rcx = t283;

    // 0x14214e4d0: add rdi, rcx
    rdi = t284;

    // 0x14214e4d3: mov rcx, rdi
    rcx = v9763;

    // 0x14214e4d6: imul rcx, r8
    rcx = t285;

    // 0x14214e4e4: xor r9, r11
    r9 = t286;

    // 0x14214e4e7: sub r9, rax
    r9 = t287;

    // 0x14214e4ea: sub r9, rcx
    r9 = t288;

    // 0x14214e4f7: add r10, r9
    r10 = t289;

    // 0x14214e4fa: imul r10, r14
    r10 = t290;

    // 0x14214e50d: seta sil
    rsi = t291;

    // 0x14214e515: sub rdi, rcx
    rdi = t292;

    // 0x14214e518: add rax, r15
    rax = t293;

    // 0x14214e51b: add rax, rcx
    rax = t294;

    // 0x14214e51e: sub rdi, r10
    rdi = t295;

    // 0x14214e521: add rax, r10
    rax = t296;

    // 0x14214e524: imul rdi, rsi
    rdi = t297;

    // 0x14214e528: add rax, rdi
    rax = t298;

    // 0x14214e539: xor rcx, r11
    rcx = t299;

    // 0x14214e546: xor rdi, r11
    rdi = t300;

    // 0x14214e549: sub rdi, rcx
    rdi = t301;

    // 0x14214e556: add r9, rdi
    r9 = t302;

    // 0x14214e559: add rcx, qword ptr [rbp - 0xb8]
    rcx = t303;

    // 0x14214e56a: add rax, rcx
    rax = t304;

    // 0x14214e56d: imul r9, r14
    r9 = t305;

    // 0x14214e571: add rax, r9
    rax = t306;

    // 0x14214e582: imul rcx, r13
    rcx = t307;

    // 0x14214e590: mov r9, rcx
    r9 = v9988;

    // 0x14214e593: mov r14, rcx
    r14 = v9988;

    // 0x14214e596: xor r9, rdi
    r9 = t308;

    // 0x14214e599: imul r9, rdi
    r9 = t309;

    // 0x14214e59d: mov rcx, r9
    rcx = v10005;

    // 0x14214e5a0: shr rcx, 0x3c
    rcx = t310;

    // 0x14214e5a4: mov rsi, r9
    rsi = v10005;

    // 0x14214e5a7: shr rsi, 0x20
    rsi = t311;

    // 0x14214e5ab: shr rsi, cl
    rsi = t312;

    // 0x14214e5ae: xor rsi, r9
    rsi = t313;

    // 0x14214e5bb: mov rbx, r14
    rbx = v9996;

    // 0x14214e5be: xor rbx, r10
    rbx = t314;

    // 0x14214e5c1: imul rbx, r10
    rbx = t315;

    // 0x14214e5c5: mov rcx, rbx
    rcx = v10052;

    // 0x14214e5c8: shr rcx, 0x3c
    rcx = t316;

    // 0x14214e5cc: mov r9, rbx
    r9 = v10052;

    // 0x14214e5cf: shr r9, 0x20
    r9 = t317;

    // 0x14214e5d3: shr r9, cl
    r9 = t318;

    // 0x14214e5d6: imul rsi, rdi
    rsi = t319;

    // 0x14214e5da: xor r9, rbx
    r9 = t320;

    // 0x14214e5dd: imul r9, r10
    r9 = t321;

    // 0x14214e5eb: mov r10, r14
    r10 = v9996;

    // 0x14214e5ee: xor r10, rdi
    r10 = t322;

    // 0x14214e5f1: imul r10, rdi
    r10 = t323;

    // 0x14214e5f5: mov rcx, r10
    rcx = v10107;

    // 0x14214e5f8: shr rcx, 0x3c
    rcx = t324;

    // 0x14214e5fc: mov rbx, r10
    rbx = v10107;

    // 0x14214e5ff: shr rbx, 0x20
    rbx = t325;

    // 0x14214e603: shr rbx, cl
    rbx = t326;

    // 0x14214e606: xor rbx, r10
    rbx = t327;

    // 0x14214e609: imul rbx, rdi
    rbx = t328;

    // 0x14214e60d: xor rbx, r9
    rbx = t329;

    // 0x14214e61a: xor r10, rbx
    r10 = t330;

    // 0x14214e627: mov rbx, r14
    rbx = v9996;

    // 0x14214e62a: mov r15, r14
    r15 = v9996;

    // 0x14214e634: xor rbx, rdi
    rbx = t331;

    // 0x14214e637: imul rbx, rdi
    rbx = t332;

    // 0x14214e63b: mov rcx, rbx
    rcx = v10187;

    // 0x14214e63e: shr rcx, 0x3c
    rcx = t333;

    // 0x14214e642: mov r14, rbx
    r14 = v10187;

    // 0x14214e645: shr r14, 0x20
    r14 = t334;

    // 0x14214e649: shr r14, cl
    r14 = t335;

    // 0x14214e64c: xor r14, rbx
    r14 = t336;

    // 0x14214e64f: imul r14, rdi
    r14 = t337;

    // 0x14214e653: xor r14, r9
    r14 = t338;

    // 0x14214e660: xor rcx, r14
    rcx = t339;

    // 0x14214e663: xor rsi, r9
    rsi = t340;

    // 0x14214e677: add rdi, rsi
    rdi = t341;

    // 0x14214e67c: or rcx, r10
    rcx = t342;

    // 0x14214e67f: sete bl
    rbx = t343;

    // 0x14214e68c: mov r14, r15
    r14 = v10167;

    // 0x14214e68f: xor r14, r10
    r14 = t344;

    // 0x14214e692: imul r14, r10
    r14 = t345;

    // 0x14214e696: mov rcx, r14
    rcx = v10298;

    // 0x14214e699: shr rcx, 0x3c
    rcx = t346;

    // 0x14214e69d: mov r15, r14
    r15 = v10298;

    // 0x14214e6a0: shr r15, 0x20
    r15 = t347;

    // 0x14214e6a4: shr r15, cl
    r15 = t348;

    // 0x14214e6a7: xor r15, r14
    r15 = t349;

    // 0x14214e6aa: imul r15, r10
    r15 = t350;

    // 0x14214e6ae: xor r15, r9
    r15 = t351;

    // 0x14214e6c3: sete cl
    rcx = t352;

    // 0x14214e6c6: and ecx, ebx
    rcx = t353;

    // 0x14214e6c8: mov rsi, rcx
    rsi = v10360;

    // 0x14214e6dc: mov r13, qword ptr [rbp - 0x88]
    r13 = v8040;

    // 0x14214e6e3: mov rbx, r13
    rbx = v10382;

    // 0x14214e6e6: xor rbx, r10
    rbx = v10380;

    // 0x14214e6ed: mov rcx, rbx
    rcx = v10393;

    // 0x14214e6f4: mov r9, rbx
    r9 = v10393;

    // 0x14214e70b: mov r15, r13
    r15 = v10382;

    // 0x14214e70e: xor r15, r14
    r15 = v10429;

    // 0x14214e715: mov rcx, r15
    rcx = v10440;

    // 0x14214e71c: mov rbx, r15
    rbx = v10440;

    // 0x14214e73e: mov r14, r13
    r14 = v10382;

    // 0x14214e741: xor r14, r10
    r14 = v10491;

    // 0x14214e748: mov rcx, r14
    rcx = v10502;

    // 0x14214e74f: mov r15, r14
    r15 = v10502;

    // 0x14214e77d: imul rdi, rsi
    rdi = t354;

    // 0x14214e781: mov r14d, r8d
    r14 = t355;

    // 0x14214e784: and r14b, r11b
    r14 = t356;

    // 0x14214e791: sub r10, rdi
    r10 = t357;

    // 0x14214e794: movzx eax, r14b
    rax = t358;

    // 0x14214e79c: imul r10, rax
    r10 = t359;

    // 0x14214e7b0: mov r15, r13
    r15 = v10382;

    // 0x14214e7b3: xor r15, r14
    r15 = v10619;

    // 0x14214e7ba: mov rcx, r15
    rcx = v10630;

    // 0x14214e7c5: mov r12, r15
    r12 = v10630;

    // 0x14214e7ef: mov rax, rsi
    rax = v10712;

    // 0x14214e7fc: mov r14, r13
    r14 = v10382;

    // 0x14214e7ff: xor r14, rsi
    r14 = v10716;

    // 0x14214e806: mov rcx, r14
    rcx = v10727;

    // 0x14214e80d: mov r8, r14
    r8 = v10727;

    // 0x14214e831: add r10, rdi
    r10 = t360;

    // 0x14214e834: mov rcx, r8
    rcx = v10787;

    // 0x14214e837: sub rcx, r10
    rcx = t361;

    // 0x14214e844: add rsi, rcx
    rsi = t362;

    // 0x14214e84b: add rsi, r10
    rsi = v10805;

    // 0x14214e84e: mov rax, rsi
    rax = v10837;

    // 0x14214e85b: mov rbx, r13
    rbx = v10382;

    // 0x14214e85e: xor rbx, r10
    rbx = v10847;

    // 0x14214e865: mov rcx, rbx
    rcx = v10858;

    // 0x14214e86c: mov r9, rbx
    r9 = v10858;

    // 0x14214e880: mov r15, r13
    r15 = v10382;

    // 0x14214e883: xor r15, r14
    r15 = v10887;

    // 0x14214e88a: mov rcx, r15
    rcx = v10898;

    // 0x14214e891: mov rsi, r15
    rsi = v10898;

    // 0x14214e8c3: mov rbx, r13
    rbx = v10382;

    // 0x14214e8c6: xor rbx, r9
    rbx = v10965;

    // 0x14214e8cd: mov rcx, rbx
    rcx = v10976;

    // 0x14214e8d4: mov r14, rbx
    r14 = v10976;

    // 0x14214e8f5: mov ebx, edx
    rbx = t363;

    // 0x14214e8f7: and bl, r11b
    rbx = t364;

    // 0x14214e908: sub rdi, rax
    rdi = t365;

    // 0x14214e90b: movzx r8d, bl
    r8 = t366;

    // 0x14214e916: imul rdi, r8
    rdi = t367;

    // 0x14214e91d: sete bl
    rbx = t368;

    // 0x14214e92a: mov r10, r13
    r10 = v10382;

    // 0x14214e92d: xor r10, r9
    r10 = v11091;

    // 0x14214e934: mov rcx, r10
    rcx = v11102;

    // 0x14214e93b: mov r15, r10
    r15 = v11102;

    // 0x14214e945: and bl, dl
    rbx = t368;

    // 0x14214e965: mov r10, r8
    r10 = v11173;

    // 0x14214e972: mov r9, r13
    r9 = v10382;

    // 0x14214e975: xor r9, r8
    r9 = v11177;

    // 0x14214e97c: mov rcx, r9
    rcx = v11188;

    // 0x14214e983: mov r15, r9
    r15 = v11188;

    // 0x14214e993: mov r12, r10
    r12 = v11219;

    // 0x14214e9ae: mov rsi, r15
    rsi = v11250;

    // 0x14214e9b8: sub rsi, rax
    rsi = t369;

    // 0x14214e9bf: sub rsi, rdi
    rsi = t370;

    // 0x14214e9cc: mov rbx, r13
    rbx = v10382;

    // 0x14214e9cf: xor rbx, r10
    rbx = v11308;

    // 0x14214e9d6: mov rcx, rbx
    rcx = v11319;

    // 0x14214e9dd: mov r9, rbx
    r9 = v11319;

    // 0x14214e9f1: add r8, rsi
    r8 = t371;

    // 0x14214ea05: mov r10, r13
    r10 = v10382;

    // 0x14214ea08: xor r10, rsi
    r10 = v11369;

    // 0x14214ea0f: mov rcx, r10
    rcx = v11380;

    // 0x14214ea16: mov rbx, r10
    rbx = v11380;

    // 0x14214ea1d: shr rbx, cl
    rbx = v11395;

    // 0x14214ea2b: mov ecx, r11d
    rcx = t372;

    // 0x14214ea2e: mov r10, qword ptr [rbp - 0x20]
    r10 = v9833;

    // 0x14214ea32: and cl, r10b
    rcx = t373;

    // 0x14214ea35: lea r15, [rdi + r8]
    r15 = v11078;

    // 0x14214ea39: add r15, rax
    r15 = t374;

    // 0x14214ea46: sub r12, r15
    r12 = t375;

    // 0x14214ea49: movzx ecx, cl
    rcx = t376;

    // 0x14214ea50: imul r12, rcx
    r12 = t377;

    // 0x14214ea76: mov rbx, r13
    rbx = v10382;

    // 0x14214ea79: mov rdi, r13
    rdi = v10382;

    // 0x14214ea7c: xor rbx, rsi
    rbx = v11498;

    // 0x14214ea83: mov rcx, rbx
    rcx = v11511;

    // 0x14214ea8a: mov r13, rbx
    r13 = v11511;

    // 0x14214ea9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9725;

    // 0x14214ead4: mov rbx, rdi
    rbx = v11502;

    // 0x14214ead7: xor rbx, rdx
    rbx = v11611;

    // 0x14214eade: mov rcx, rbx
    rcx = v11622;

    // 0x14214eae5: mov r13, rbx
    r13 = v11622;

    // 0x14214eaf9: mov rax, qword ptr [rbp - 0x10]
    rax = v9890;

    // 0x14214eafd: mov r11, qword ptr [rbp - 0x28]
    r11 = v9967;

    // 0x14214eb31: xor rdi, rbx
    rdi = v11719;

    // 0x14214eb38: mov rcx, rdi
    rcx = v11728;

    // 0x14214eb3f: mov r10, rdi
    r10 = v11728;

    // 0x14214eb46: shr r10, cl
    r10 = v11743;

    // 0x14214eb57: mov rcx, r10
    rcx = v11768;

    // 0x14214eb5a: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t378;

    // 0x14214eb61: sub rcx, qword ptr [rbp - 0x30]
    rcx = t379;

    // 0x14214eb65: sub rcx, r8
    rcx = v11796;

    // 0x14214eb68: sub rcx, r12
    rcx = t380;

    // 0x14214eb75: add rdi, rcx
    rdi = t381;

    // 0x14214eb78: add r15, qword ptr [rbp - 0xe0]
    r15 = t382;

    // 0x14214eb7f: add r15, r12
    r15 = t383;

    // 0x14214eb8c: add rcx, r15
    rcx = t384;

    // 0x14214eb9d: add rcx, rdi
    rcx = v11848;

    // 0x14214ebae: mov r10, qword ptr [rbp - 0x60]
    r10 = v7806;

    // 0x14214ebb2: xor rdx, r10
    rdx = t385;

    // 0x14214ebbf: mov r13, qword ptr [rbp - 0x80]
    r13 = v7792;

    // 0x14214ebc6: mov r12, qword ptr [rbp - 0x18]
    r12 = v7949;

    // 0x14214ebca: lea rdi, [r8 + r12]
    rdi = t386;

    // 0x14214ebce: sub rdi, rdx
    rdi = t387;

    // 0x14214ebd1: imul rdi, qword ptr [rbp - 0x78]
    rdi = t388;

    // 0x14214ebe0: imul rcx, r12
    rcx = t389;

    // 0x14214ebe4: add rcx, r8
    rcx = t390;

    // 0x14214ebe7: sub rcx, rdx
    rcx = t391;

    // 0x14214ebea: sub rcx, rdi
    rcx = t392;

    // 0x14214ebed: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10758;

    // 0x14214ebff: xor rbx, r10
    rbx = t393;

    // 0x14214ec02: lea r9, [rdx + rdi]
    r9 = t394;

    // 0x14214ec06: sub rbx, r9
    rbx = t395;

    // 0x14214ec09: sub rbx, rcx
    rbx = v11985;

    // 0x14214ec16: add r15, rbx
    r15 = t396;

    // 0x14214ec23: imul r14, r12
    r14 = t397;

    // 0x14214ec27: add r14, r8
    r14 = t398;

    // 0x14214ec2a: sub r14, rdx
    r14 = t399;

    // 0x14214ec2d: sub r14, rdi
    r14 = t400;

    // 0x14214ec30: sub r14, rcx
    r14 = v12033;

    // 0x14214ec33: add r9, r13
    r9 = t401;

    // 0x14214ec36: mov rbx, r13
    rbx = v11912;

    // 0x14214ec39: add r9, rcx
    r9 = v12049;

    // 0x14214ec3c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11219;

    // 0x14214ec43: or rcx, qword ptr [rbp - 0x98]
    rcx = v11065;

    // 0x14214ec4a: imul r15, rcx
    r15 = t402;

    // 0x14214ec4e: mov r13, rcx
    r13 = v12069;

    // 0x14214ec51: sub r14, r15
    r14 = t403;

    // 0x14214ec54: add r9, r15
    r9 = t404;

    // 0x14214ec61: add rcx, r9
    rcx = t405;

    // 0x14214ec64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11858;

    // 0x14214ec68: or rdx, qword ptr [rbp - 0x58]
    rdx = v11458;

    // 0x14214ec6c: imul r14, rdx
    r14 = t406;

    // 0x14214ec70: mov r12, rdx
    r12 = v12110;

    // 0x14214ec73: add rcx, r14
    rcx = t407;

    // 0x14214ec76: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11880;

    // 0x14214ec7a: mov r14, qword ptr [rbp - 0x70]
    r14 = v7753;

    // 0x14214ec88: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9833;

    // 0x14214ec91: mov r11, qword ptr [rbp - 0xf0]
    r11 = v11598;

    // 0x14214ec9b: mov eax, ecx
    rax = t408;

    // 0x14214ec9d: and eax, r10d
    rax = t409;

    // 0x14214eca0: or r11d, eax
    r11 = t409;

    // 0x14214eca3: mov r9, qword ptr [rbp - 0x110]
    r9 = v7962;

    // 0x14214ecaa: mov rax, r9
    rax = v12202;

    // 0x14214eccc: mov r8, qword ptr [rbp - 0x118]
    r8 = v7975;

    // 0x14214ecdb: add rdi, rdx
    rdi = v12219;

    // 0x14214ecde: add rdi, rcx
    rdi = v12212;

    // 0x14214ece1: add rax, r9
    rax = v12202;

    // 0x14214ecf9: mov r9, r10
    r9 = v11901;

    // 0x14214ecfc: xor rax, r10
    rax = t410;

    // 0x14214ed09: sub rdx, rax
    rdx = t411;

    // 0x14214ed0c: mov rcx, rsi
    rcx = v11968;

    // 0x14214ed0f: mov r15, qword ptr [rbp - 0x78]
    r15 = v10593;

    // 0x14214ed13: or rcx, r15
    rcx = v12310;

    // 0x14214ed16: mov r10, qword ptr [rbp - 0x40]
    r10 = v7988;

    // 0x14214ed1a: lea rdi, [rdx + r10]
    rdi = t412;

    // 0x14214ed1e: imul rdi, rcx
    rdi = t413;

    // 0x14214ed2c: xor r8, r9
    r8 = t414;

    // 0x14214ed2f: add rax, rdi
    rax = t415;

    // 0x14214ed32: sub r8, rax
    r8 = t416;

    // 0x14214ed3f: add r9, r8
    r9 = t417;

    // 0x14214ed4c: imul r8, r10
    r8 = t418;

    // 0x14214ed50: add r8, rdx
    r8 = t419;

    // 0x14214ed53: sub r8, rdi
    r8 = t420;

    // 0x14214ed5a: imul r9, r13
    r9 = t421;

    // 0x14214ed5e: sub r8, r9
    r8 = t422;

    // 0x14214ed61: add r9, rax
    r9 = t423;

    // 0x14214ed6e: add rax, r9
    rax = t424;

    // 0x14214ed75: imul r8, r12
    r8 = t425;

    // 0x14214ed79: add rax, r8
    rax = t426;

    // 0x14214ed8a: sub rsi, qword ptr [rbp - 0xc0]
    rsi = t427;

    // 0x14214ed91: or rcx, r13
    rcx = t428;

    // 0x14214ed94: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8081;

    // 0x14214ed9b: lea rax, [rsi + rdx]
    rax = t429;

    // 0x14214ed9f: imul rcx, rax
    rcx = t430;

    // 0x14214edad: imul rax, rdx
    rax = t431;

    // 0x14214edb1: add rax, rsi
    rax = t432;

    // 0x14214edb4: sub rax, rcx
    rax = t433;

    // 0x14214edb7: imul rax, r12
    rax = t434;

    // 0x14214edbb: add rcx, qword ptr [rbp - 0xc8]
    rcx = t435;

    // 0x14214edc2: add rcx, rax
    rcx = t436;

    // 0x14214edc5: mov r10, qword ptr [rbp - 0x48]
    r10 = v8001;

    // 0x14214edc9: mov rax, r10
    rax = v12526;

    // 0x14214edeb: mov r9, qword ptr [rbp - 0x50]
    r9 = v8014;

    // 0x14214edf7: add r8, rdx
    r8 = v12543;

    // 0x14214edfa: add r8, rdi
    r8 = v12536;

    // 0x14214edfd: add rax, r10
    rax = v12526;

    // 0x14214ee27: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8053;

    // 0x14214ee2e: imul rcx, r10
    rcx = t437;

    // 0x14214ee32: add rcx, rax
    rcx = t438;

    // 0x14214ee3f: add rax, rcx
    rax = t439;

    // 0x14214ee42: mov rdi, rax
    rdi = v12646;

    // 0x14214ee5d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8055;

    // 0x14214ee64: imul rcx, r8
    rcx = t440;

    // 0x14214ee68: add rcx, rax
    rcx = t441;

    // 0x14214ee75: add rdx, rcx
    rdx = t442;

    // 0x14214ee86: mov r12, qword ptr [rbp - 0x88]
    r12 = v8040;

    // 0x14214ee91: mov rax, r15
    rax = v12310;

    // 0x14214ee94: imul rdi, r15
    rdi = t443;

    // 0x14214ee9c: imul rdx, r15
    rdx = t444;

    // 0x14214eea4: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8068;

    // 0x14214eeab: mov r15, rsi
    r15 = v12461;

    // 0x14214eeb2: lea rdi, [rsi + r13]
    rdi = t445;

    // 0x14214eeb6: imul rdi, rax
    rdi = t446;

    // 0x14214eec4: sub r9, qword ptr [rbp - 0xa8]
    r9 = t447;

    // 0x14214eecb: imul r9, rax
    r9 = t448;

    // 0x14214eed9: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t449;

    // 0x14214eeeb: add rcx, rsi
    rcx = t450;

    // 0x14214eeee: imul rcx, rax
    rcx = t451;

    // 0x14214ef04: mov rdx, rax
    rdx = v12796;

    // 0x14214ef0b: add rdx, r14
    rdx = v12694;

    // 0x14214ef24: add r14, rax
    r14 = v12816;

    // 0x14214ef27: add r12, rax
    r12 = v12816;

    // 0x14214ef2a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10758;

    // 0x14214ef32: add rdx, r14
    rdx = v12848;

    // 0x14214ef35: sub r12, r14
    r12 = v12838;

    // 0x14214ef42: mov rax, qword ptr [rbp - 0x60]
    rax = v7806;

    // 0x14214ef46: xor rcx, rax
    rcx = t452;

    // 0x14214ef49: not al
    rax = t453;

    // 0x14214ef4b: movzx eax, al
    rax = t454;

    // 0x14214ef4e: and eax, 1
    rax = t455;

    // 0x14214ef51: or rax, qword ptr [rbp - 0x128]
    rax = t456;

    // 0x14214ef58: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9165;

    // 0x14214ef5f: add r11, rdi
    r11 = t457;

    // 0x14214ef62: sub rcx, r11
    rcx = t458;

    // 0x14214ef6f: imul r11, r13
    r11 = t459;

    // 0x14214ef73: add r11, r15
    r11 = t460;

    // 0x14214ef76: sub r11, rdi
    r11 = t461;

    // 0x14214ef7d: mov r15, rbx
    r15 = v12846;

    // 0x14214ef80: sub rcx, r11
    rcx = v12910;

    // 0x14214ef8d: add r14, rcx
    r14 = t462;

    // 0x14214ef90: or rax, qword ptr [rbp - 0x58]
    rax = t463;

    // 0x14214ef94: or rax, qword ptr [rbp - 0x10]
    rax = v12964;

    // 0x14214ef98: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12080;

    // 0x14214ef9c: or rax, rcx
    rax = t464;

    // 0x14214ef9f: imul r14, rcx
    r14 = t465;

    // 0x14214efa3: or rcx, qword ptr [rbp - 0x18]
    rcx = t466;

    // 0x14214efab: add r12, rdx
    r12 = v12852;

    // 0x14214efae: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7753;

    // 0x14214efd2: add r13, qword ptr [rbp - 0x130]
    r13 = t467;

    // 0x14214efd9: or rax, r15
    rax = v12980;

    // 0x14214efdc: imul rax, r13
    rax = t468;

    // 0x14214efed: add r13, rax
    r13 = t469;

    // 0x14214effa: imul r10, qword ptr [rbp - 0xb0]
    r10 = t470;

    // 0x14214f002: mov rax, qword ptr [rbp - 0x108]
    rax = v9996;

    // 0x14214f009: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12700;

    // 0x14214f00d: add rax, rdx
    rax = t471;

    // 0x14214f010: sub r10, rdx
    r10 = t472;

    // 0x14214f013: or rcx, r15
    rcx = v12991;

    // 0x14214f016: imul r10, rcx
    r10 = t473;

    // 0x14214f01a: add r10, rax
    r10 = t474;

    // 0x14214f02e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8055;

    // 0x14214f035: imul rax, rdx
    rax = t475;

    // 0x14214f03c: imul r8, rdx
    r8 = t476;

    // 0x14214f040: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12715;

    // 0x14214f044: add rax, rdx
    rax = t477;

    // 0x14214f047: sub r8, rdx
    r8 = t478;

    // 0x14214f04a: imul r8, rcx
    r8 = t479;

    // 0x14214f04e: add r8, rax
    r8 = t480;

    // 0x14214f062: imul rax, qword ptr [rbp - 0xd0]
    rax = t481;

    // 0x14214f06a: add rax, qword ptr [rbp - 0x40]
    rax = t482;

    // 0x14214f06e: sub rax, rdi
    rax = t483;

    // 0x14214f071: add rdi, qword ptr [rbp - 0xc8]
    rdi = t484;

    // 0x14214f078: sub rax, r11
    rax = v13214;

    // 0x14214f07b: add rdi, r11
    rdi = v13222;

    // 0x14214f07e: sub rax, r14
    rax = t485;

    // 0x14214f081: add rdi, r14
    rdi = t486;

    // 0x14214f084: mov r10, qword ptr [rbp - 0x18]
    r10 = v12121;

    // 0x14214f088: imul rax, r10
    rax = t487;

    // 0x14214f08c: add rdi, rax
    rdi = t488;

    // 0x14214f096: add r9, qword ptr [rbp - 0xa8]
    r9 = t489;

    // 0x14214f09d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10787;

    // 0x14214f0a4: sub rcx, r9
    rcx = t490;

    // 0x14214f0b1: add rax, rcx
    rax = t491;

    // 0x14214f0b8: add rax, r9
    rax = v13287;

    // 0x14214f0bb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11250;

    // 0x14214f0c2: sub rdx, rax
    rdx = t492;

    // 0x14214f0cf: add rcx, rdx
    rcx = t493;

    // 0x14214f0d2: mov r8, qword ptr [rbp - 0x90]
    r8 = v11219;

    // 0x14214f0dd: lea rdx, [rax + rcx]
    rdx = v13319;

    // 0x14214f0eb: sub rdi, rdx
    rdi = t494;

    // 0x14214f0ee: imul rdi, qword ptr [rbp - 0x58]
    rdi = t495;

    // 0x14214f0f3: mov r9, qword ptr [rbp - 0x38]
    r9 = v11768;

    // 0x14214f0f7: sub r9, rax
    r9 = t496;

    // 0x14214f0fa: sub r9, rcx
    r9 = v13371;

    // 0x14214f0fd: sub r9, rdi
    r9 = t497;

    // 0x14214f10a: add rax, r9
    rax = t498;

    // 0x14214f112: add rdx, qword ptr [rbp - 0xe0]
    rdx = t499;

    // 0x14214f119: add rdx, rdi
    rdx = t500;

    // 0x14214f126: add rcx, rdx
    rcx = t501;

    // 0x14214f129: add rcx, rax
    rcx = v13427;

    // 0x14214f13d: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t502;

    // 0x14214f145: mov r9, qword ptr [rbp - 0x48]
    r9 = v12781;

    // 0x14214f149: sub rsi, r9
    rsi = t503;

    // 0x14214f156: add rax, rsi
    rax = t504;

    // 0x14214f15d: sub rsi, rax
    rsi = v13462;

    // 0x14214f16a: add rdx, rsi
    rdx = t505;

    // 0x14214f16d: imul rdx, qword ptr [rbp - 0x98]
    rdx = t506;

    // 0x14214f175: sub rsi, rdx
    rsi = t507;

    // 0x14214f182: add rdi, rsi
    rdi = t508;

    // 0x14214f189: sub rsi, rdi
    rsi = v13506;

    // 0x14214f196: add r8, rsi
    r8 = t509;

    // 0x14214f199: imul r8, r10
    r8 = t510;

    // 0x14214f19d: add rcx, qword ptr [rbp - 0xb8]
    rcx = t511;

    // 0x14214f1a4: add rcx, r9
    rcx = t512;

    // 0x14214f1a7: add rcx, rax
    rcx = v13558;

    // 0x14214f1aa: add rcx, rdx
    rcx = t513;

    // 0x14214f1ad: add rcx, rdi
    rcx = v13574;

    // 0x14214f1b0: add rcx, r8
    rcx = t514;

    // 0x14214f1bd: add rax, rcx
    rax = t515;

    // 0x14214f1c0: add rax, qword ptr [rbp - 0x28]
    rax = t516;

    // 0x14214f1c4: mov r12, rbx
    r12 = v13010;

    // 0x14214f1ce: pop rbp
    rbp = v7763;

    // 0x1403928ee: mov rsp, r12
    rsp = v13616;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12123;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12440;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12518;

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
    r9 = v6635;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13002;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13060;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13121;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13181;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13268;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v13644;

    // 0x14027c203: movzx edx, dl
    rdx = t517;

    // 0x14027c210: imul rdx, r9
    rdx = t518;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t519;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t520;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t521;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t522;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t530;
    *(uint8_t*)0x7fff001fee76 = t531;
    *(uint8_t*)0x7fff001fee75 = t532;
    *(uint8_t*)0x7fff001fee74 = t533;
    *(uint8_t*)0x7fff001fee73 = t534;
    *(uint8_t*)0x7fff001fee72 = t535;
    *(uint8_t*)0x7fff001fee71 = t536;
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
    *(uint8_t*)0x7fff001fee97 = t537;
    *(uint8_t*)0x7fff001fee96 = t538;
    *(uint8_t*)0x7fff001fee95 = t539;
    *(uint8_t*)0x7fff001fee94 = t540;
    *(uint8_t*)0x7fff001fee93 = t541;
    *(uint8_t*)0x7fff001fee92 = t542;
    *(uint8_t*)0x7fff001fee91 = t543;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t544;
    *(uint8_t*)0x7fff001feece = t545;
    *(uint8_t*)0x7fff001feecd = t546;
    *(uint8_t*)0x7fff001feecc = t547;
    *(uint8_t*)0x7fff001feecb = t548;
    *(uint8_t*)0x7fff001feeca = t549;
    *(uint8_t*)0x7fff001feec9 = t550;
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
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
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
    *(uint8_t*)0x7fff001fef2f = t558;
    *(uint8_t*)0x7fff001fef2e = t559;
    *(uint8_t*)0x7fff001fef2d = t560;
    *(uint8_t*)0x7fff001fef2c = t561;
    *(uint8_t*)0x7fff001fef2b = t562;
    *(uint8_t*)0x7fff001fef2a = t563;
    *(uint8_t*)0x7fff001fef29 = t564;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t565;
    *(uint8_t*)0x7fff001fef3e = t566;
    *(uint8_t*)0x7fff001fef3d = t567;
    *(uint8_t*)0x7fff001fef3c = t568;
    *(uint8_t*)0x7fff001fef3b = t569;
    *(uint8_t*)0x7fff001fef3a = t570;
    *(uint8_t*)0x7fff001fef39 = t571;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t572;
    *(uint8_t*)0x7fff001fef46 = t573;
    *(uint8_t*)0x7fff001fef45 = t574;
    *(uint8_t*)0x7fff001fef44 = t575;
    *(uint8_t*)0x7fff001fef43 = t576;
    *(uint8_t*)0x7fff001fef42 = t577;
    *(uint8_t*)0x7fff001fef41 = t578;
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
    *(uint8_t*)0x7fff001fef67 = t579;
    *(uint8_t*)0x7fff001fef66 = t580;
    *(uint8_t*)0x7fff001fef65 = t581;
    *(uint8_t*)0x7fff001fef64 = t582;
    *(uint8_t*)0x7fff001fef63 = t583;
    *(uint8_t*)0x7fff001fef62 = t584;
    *(uint8_t*)0x7fff001fef61 = t585;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t586;
    *(uint8_t*)0x7fff001fef96 = t587;
    *(uint8_t*)0x7fff001fef95 = t588;
    *(uint8_t*)0x7fff001fef94 = t589;
    *(uint8_t*)0x7fff001fef93 = t590;
    *(uint8_t*)0x7fff001fef92 = t591;
    *(uint8_t*)0x7fff001fef91 = t592;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t593;
    *(uint8_t*)0x7fff001fef9e = t594;
    *(uint8_t*)0x7fff001fef9d = t595;
    *(uint8_t*)0x7fff001fef9c = t596;
    *(uint8_t*)0x7fff001fef9b = t597;
    *(uint8_t*)0x7fff001fef9a = t598;
    *(uint8_t*)0x7fff001fef99 = t599;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140497cc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14124d50b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14124d51c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418f78b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418f78c3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1418f78cf: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1418f79e3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f79e9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x1418f7a05: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3159;

    // 0x1418f7a0e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3174;

    // 0x1418f7a23: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4bd86f28a15ff9bb;

    // 0x1418f7a37: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4bd86f28a15ff9bc;

    // 0x1418f7a3e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3229;

    // 0x1418f7a56: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1418f7a5e: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3283;

    // 0x1418f7a67: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t607;
    *(uint8_t*)0x7fff001fed16 = t608;
    *(uint8_t*)0x7fff001fed15 = t609;
    *(uint8_t*)0x7fff001fed14 = t610;
    *(uint8_t*)0x7fff001fed13 = t611;
    *(uint8_t*)0x7fff001fed12 = t612;
    *(uint8_t*)0x7fff001fed11 = t613;
    *(uint64_t*)0x7fff001fed10 = v3296;

    // 0x1418f7a73: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t614;
    *(uint8_t*)0x7fff001fed0e = t615;
    *(uint8_t*)0x7fff001fed0d = t616;
    *(uint8_t*)0x7fff001fed0c = t617;
    *(uint8_t*)0x7fff001fed0b = t618;
    *(uint8_t*)0x7fff001fed0a = t619;
    *(uint8_t*)0x7fff001fed09 = t620;
    *(uint64_t*)0x7fff001fed08 = v3309;

    // 0x1418f7a7f: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3322;

    // 0x1418f7a8b: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3335;

    // 0x1418f7a97: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t621;
    *(uint8_t*)0x7fff001fed06 = t622;
    *(uint8_t*)0x7fff001fed05 = t623;
    *(uint8_t*)0x7fff001fed04 = t624;
    *(uint8_t*)0x7fff001fed03 = t625;
    *(uint8_t*)0x7fff001fed02 = t626;
    *(uint8_t*)0x7fff001fed01 = t627;
    *(uint64_t*)0x7fff001fed00 = v3348;

    // 0x1418f7aa6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t628;
    *(uint8_t*)0x7fff001fedd6 = t629;
    *(uint8_t*)0x7fff001fedd5 = t630;
    *(uint8_t*)0x7fff001fedd4 = t631;
    *(uint8_t*)0x7fff001fedd3 = t632;
    *(uint8_t*)0x7fff001fedd2 = t633;
    *(uint8_t*)0x7fff001fedd1 = t634;
    *(uint64_t*)0x7fff001fedd0 = v3361;

    // 0x1418f7ab2: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t635;
    *(uint8_t*)0x7fff001fecfe = t636;
    *(uint8_t*)0x7fff001fecfd = t637;
    *(uint8_t*)0x7fff001fecfc = t638;
    *(uint8_t*)0x7fff001fecfb = t639;
    *(uint8_t*)0x7fff001fecfa = t640;
    *(uint8_t*)0x7fff001fecf9 = t641;
    *(uint64_t*)0x7fff001fecf8 = v3374;

    // 0x1418f7ac1: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t642;
    *(uint8_t*)0x7fff001fecf6 = t643;
    *(uint8_t*)0x7fff001fecf5 = t644;
    *(uint8_t*)0x7fff001fecf4 = t645;
    *(uint8_t*)0x7fff001fecf3 = t646;
    *(uint8_t*)0x7fff001fecf2 = t647;
    *(uint8_t*)0x7fff001fecf1 = t648;
    *(uint64_t*)0x7fff001fecf0 = v3387;

    // 0x1418f7b4a: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3448;

    // 0x1418f7be0: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f7bed: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3731;

    // 0x1418f7c2b: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3820;

    // 0x1418f7c73: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3198;

    // 0x1418f7c98: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001feda8 = v3942;

    // 0x1418f7ccb: lea ecx, [r9 - 0x1c001fe]
    *(bytes<0>*)<sym> = t649;

    // 0x1418f7cd2: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t650;

    // 0x1418f7cd5: mov ebx, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x1418f7cd8: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t652;

    // 0x1418f7ce7: mov r9d, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x1418f7dff: movzx ecx, r8b
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x1418f7e03: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t655;
    *(uint8_t*)0x7fff001fedf6 = t656;
    *(uint8_t*)0x7fff001fedf5 = t657;
    *(uint8_t*)0x7fff001fedf4 = t658;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v4388;

    // 0x1418f7f08: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4698;

    // 0x1418f7f53: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4780;

    // 0x1418f7f67: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4802;

    // 0x1418f7f9a: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v4871;

    // 0x1418f8063: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5098;

    // 0x1418f806f: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5120;

    // 0x1418f80b5: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5200;

    // 0x1418f80c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5222;

    // 0x1418f81a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5479;

    // 0x1418f81e9: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5559;

    // 0x1418f820a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5599;

    // 0x1418f8215: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5619;

    // 0x1418f8223: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5636;

    // 0x1418f8233: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5656;

    // 0x1418f8247: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5689;

    // 0x1418f828d: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5782;

    // 0x1418f8351: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6013;

    // 0x1418f8370: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5877;

    // 0x1418f8449: movzx ecx, cl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1418f8456: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t664;
    *(uint8_t*)0x7fff001fee1e = t665;
    *(uint8_t*)0x7fff001fee1d = t666;
    *(uint8_t*)0x7fff001fee1c = t667;
    *(uint8_t*)0x7fff001fee1b = t668;
    *(uint8_t*)0x7fff001fee1a = t669;
    *(uint8_t*)0x7fff001fee19 = t670;
    *(uint64_t*)0x7fff001fee18 = v6341;

    // 0x1418f849b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t671;
    *(uint8_t*)0x7fff001fee06 = t672;
    *(uint8_t*)0x7fff001fee05 = t673;
    *(uint8_t*)0x7fff001fee04 = t674;
    *(uint8_t*)0x7fff001fee03 = t675;
    *(uint8_t*)0x7fff001fee02 = t676;
    *(uint8_t*)0x7fff001fee01 = t677;
    *(uint64_t*)0x7fff001fee00 = v6424;

    // 0x1418f84a2: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6299;

    // 0x1418f84f4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6544;

    // 0x1418f8502: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t678;
    *(uint8_t*)0x7fff001fedf6 = t679;
    *(uint8_t*)0x7fff001fedf5 = t680;
    *(uint8_t*)0x7fff001fedf4 = t681;
    *(uint8_t*)0x7fff001fedf3 = t682;
    *(uint8_t*)0x7fff001fedf2 = t683;
    *(uint8_t*)0x7fff001fedf1 = t684;
    *(uint64_t*)0x7fff001fedf0 = v6339;

    // 0x1418f8590: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t685;
    *(uint8_t*)0x7fff001fee0e = t686;
    *(uint8_t*)0x7fff001fee0d = t687;
    *(uint8_t*)0x7fff001fee0c = t688;
    *(uint8_t*)0x7fff001fee0b = t689;
    *(uint8_t*)0x7fff001fee0a = t690;
    *(uint8_t*)0x7fff001fee09 = t691;
    *(uint64_t*)0x7fff001fee08 = v6735;

    // 0x1418f85a9: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t664;
    *(uint8_t*)0x7fff001fee46 = t665;
    *(uint8_t*)0x7fff001fee45 = t666;
    *(uint8_t*)0x7fff001fee44 = t667;
    *(uint8_t*)0x7fff001fee43 = t668;
    *(uint8_t*)0x7fff001fee42 = t669;
    *(uint8_t*)0x7fff001fee41 = t670;
    *(uint64_t*)0x7fff001fee40 = v6341;

    // 0x1418f85ad: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t692;
    *(uint8_t*)0x7fff001fee4e = t693;
    *(uint8_t*)0x7fff001fee4d = t694;
    *(uint8_t*)0x7fff001fee4c = t695;
    *(uint8_t*)0x7fff001fee4b = t696;
    *(uint8_t*)0x7fff001fee4a = t697;
    *(uint8_t*)0x7fff001fee49 = t698;
    *(uint64_t*)0x7fff001fee48 = v6459;

    // 0x1418f85b2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t699;
    *(uint8_t*)0x7fff001fee76 = t700;
    *(uint8_t*)0x7fff001fee75 = t701;
    *(uint8_t*)0x7fff001fee74 = t702;
    *(uint8_t*)0x7fff001fee73 = t703;
    *(uint8_t*)0x7fff001fee72 = t704;
    *(uint8_t*)0x7fff001fee71 = t705;
    *(uint64_t*)0x7fff001fee70 = v6615;

    // 0x1418f85b7: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t706;
    *(uint8_t*)0x7fff001fef2e = t707;
    *(uint8_t*)0x7fff001fef2d = t708;
    *(uint8_t*)0x7fff001fef2c = t709;
    *(uint8_t*)0x7fff001fef2b = t710;
    *(uint8_t*)0x7fff001fef2a = t711;
    *(uint8_t*)0x7fff001fef29 = t712;
    *(uint64_t*)0x7fff001fef28 = v6635;

    // 0x1418f85ef: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6721;

    // 0x1418f8643: lea ecx, [rdx + rbx]
    *(bytes<0>*)<sym> = t713;

    // 0x1418f8646: add ecx, 0xd82d6338
    *(bytes<0>*)<sym> = t714;

    // 0x1418f864c: and ecx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1418f8659: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6985;

    // 0x1418f866d: lea r9d, [rbx + rax]
    *(bytes<0>*)<sym> = t716;

    // 0x1418f8671: add r9d, 0xb10ea132
    *(bytes<0>*)<sym> = t717;

    // 0x1418f86bb: shr ebx, 0x14
    *(bytes<0>*)<sym> = t718;

    // 0x1418f86c2: cmp ecx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x1418f86c8: shl r11d, 0x14
    *(bytes<0>*)<sym> = t720;

    // 0x1418f86cc: or r11d, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x1418f8710: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v7241;

    // 0x1418f8782: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t729;
    *(uint8_t*)0x7fff001fef9e = t730;
    *(uint8_t*)0x7fff001fef9d = t731;
    *(uint8_t*)0x7fff001fef9c = t732;
    *(uint8_t*)0x7fff001fef9b = t733;
    *(uint8_t*)0x7fff001fef9a = t734;
    *(uint8_t*)0x7fff001fef99 = t735;
    *(uint64_t*)0x7fff001fef98 = v7361;

    // 0x1418f879f: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v7396;

    // 0x1418f8827: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v7562;

    // 0x14214ddf4: push rbp
    *(uint8_t*)0x7fff001fee37 = t750;
    *(uint8_t*)0x7fff001fee36 = t751;
    *(uint8_t*)0x7fff001fee35 = t752;
    *(uint8_t*)0x7fff001fee34 = t753;
    *(uint8_t*)0x7fff001fee33 = t754;
    *(uint8_t*)0x7fff001fee32 = t755;
    *(uint8_t*)0x7fff001fee31 = t756;
    *(uint64_t*)0x7fff001fee30 = v7763;

    // 0x14214de2e: cmp r11, rax
    *(bytes<0>*)<sym> = t757;

    // 0x14214de42: cmp r11, rax
    *(bytes<0>*)<sym> = t758;

    // 0x14214de5e: cmp r11, rax
    *(bytes<0>*)<sym> = t759;

    // 0x14214de65: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7865;

    // 0x14214de76: mov ebx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x14214de79: xor ebx, 0xffffcec5
    *(bytes<0>*)<sym> = t761;

    // 0x14214de7f: add ebx, 0x7885
    *(bytes<0>*)<sym> = t762;

    // 0x14214de9b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t763;
    *(uint8_t*)0x7fff001fed06 = t764;
    *(uint8_t*)0x7fff001fed05 = t765;
    *(uint8_t*)0x7fff001fed04 = t766;
    *(uint8_t*)0x7fff001fed03 = t767;
    *(uint8_t*)0x7fff001fed02 = t768;
    *(uint8_t*)0x7fff001fed01 = t769;
    *(uint64_t*)0x7fff001fed00 = v7917;

    // 0x14214dea6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t770;
    *(uint8_t*)0x7fff001fed56 = t771;
    *(uint8_t*)0x7fff001fed55 = t772;
    *(uint8_t*)0x7fff001fed54 = t773;
    *(uint8_t*)0x7fff001fed53 = t774;
    *(uint8_t*)0x7fff001fed52 = t775;
    *(uint8_t*)0x7fff001fed51 = t776;
    *(uint64_t*)0x7fff001fed50 = v7936;

    // 0x14214deb2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t777;
    *(uint8_t*)0x7fff001fee1e = t778;
    *(uint8_t*)0x7fff001fee1d = t779;
    *(uint8_t*)0x7fff001fee1c = t780;
    *(uint8_t*)0x7fff001fee1b = t781;
    *(uint8_t*)0x7fff001fee1a = t782;
    *(uint8_t*)0x7fff001fee19 = t783;
    *(uint64_t*)0x7fff001fee18 = v7949;

    // 0x14214debb: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7962;

    // 0x14214dec7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7975;

    // 0x14214ded3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t784;
    *(uint8_t*)0x7fff001fedf6 = t785;
    *(uint8_t*)0x7fff001fedf5 = t786;
    *(uint8_t*)0x7fff001fedf4 = t787;
    *(uint8_t*)0x7fff001fedf3 = t788;
    *(uint8_t*)0x7fff001fedf2 = t789;
    *(uint8_t*)0x7fff001fedf1 = t790;
    *(uint64_t*)0x7fff001fedf0 = v7988;

    // 0x14214dedc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8001;

    // 0x14214dee5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8014;

    // 0x14214def1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v8027;

    // 0x14214df00: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8040;

    // 0x14214df17: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t791;
    *(uint8_t*)0x7fff001fed5e = t792;
    *(uint8_t*)0x7fff001fed5d = t793;
    *(uint8_t*)0x7fff001fed5c = t794;
    *(uint8_t*)0x7fff001fed5b = t795;
    *(uint8_t*)0x7fff001fed5a = t796;
    *(uint8_t*)0x7fff001fed59 = t797;
    *(uint64_t*)0x7fff001fed58 = v8055;

    // 0x14214df26: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t798;
    *(uint8_t*)0x7fff001fed66 = t799;
    *(uint8_t*)0x7fff001fed65 = t800;
    *(uint8_t*)0x7fff001fed64 = t801;
    *(uint8_t*)0x7fff001fed63 = t802;
    *(uint8_t*)0x7fff001fed62 = t803;
    *(uint8_t*)0x7fff001fed61 = t804;
    *(uint64_t*)0x7fff001fed60 = v8068;

    // 0x14214df30: mov word ptr [rdi + r10], bx
    *(uint8_t*)0x7fff001fecf1 = t805;
    *(uint16_t*)0x7fff001fecf0 = t806;

    // 0x14214df5c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t807;
    *(uint8_t*)0x7fff001fed16 = t808;
    *(uint8_t*)0x7fff001fed15 = t809;
    *(uint8_t*)0x7fff001fed14 = t810;
    *(uint8_t*)0x7fff001fed13 = t811;
    *(uint8_t*)0x7fff001fed12 = t812;
    *(uint8_t*)0x7fff001fed11 = t813;
    *(uint64_t*)0x7fff001fed10 = v8081;

    // 0x14214df66: mov ebx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x14214df69: xor ebx, 0x1bebc6bf
    *(bytes<0>*)<sym> = t814;

    // 0x14214df6f: add ebx, 0xccac7103
    *(bytes<0>*)<sym> = t815;

    // 0x14214df7f: mov dword ptr [r9 + rdi], ebx
    *(uint8_t*)0x7fff001fecf3 = t816;
    *(uint8_t*)0x7fff001fecf2 = t817;
    *(uint8_t*)0x7fff001fecf1 = t818;
    *(uint32_t*)0x7fff001fecf0 = v8159;

    // 0x14214dfb8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t819;
    *(uint8_t*)0x7fff001fed86 = t820;
    *(uint8_t*)0x7fff001fed85 = t821;
    *(uint8_t*)0x7fff001fed84 = t822;
    *(uint8_t*)0x7fff001fed83 = t823;
    *(uint8_t*)0x7fff001fed82 = t824;
    *(uint8_t*)0x7fff001fed81 = t825;
    *(uint64_t*)0x7fff001fed80 = v8053;

    // 0x14214dfec: mov edx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x14214dfef: xor edx, 0x3ea8
    *(bytes<0>*)<sym> = t826;

    // 0x14214dff5: add edx, 0xffff88ef
    *(bytes<0>*)<sym> = t827;

    // 0x14214e005: mov word ptr [r9 + rdi], dx
    *(uint8_t*)0x7fff001fecf1 = t828;
    *(uint16_t*)0x7fff001fecf0 = t829;

    // 0x14214e03e: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14214e09e: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff87f = 0x0;
    *(uint8_t*)0x7fff001ff87e = 0x0;
    *(uint8_t*)0x7fff001ff87d = 0x0;
    *(uint8_t*)0x7fff001ff87c = 0x0;
    *(uint8_t*)0x7fff001ff87b = 0x0;
    *(uint8_t*)0x7fff001ff87a = 0x0;
    *(uint8_t*)0x7fff001ff879 = 0x0;
    *(uint8_t*)0x7fff001ff878 = 0x0;
    *(uint8_t*)0x7fff001ff877 = 0x0;
    *(uint8_t*)0x7fff001ff876 = 0x0;
    *(uint8_t*)0x7fff001ff875 = 0x0;
    *(uint8_t*)0x7fff001ff874 = 0x0;
    *(uint8_t*)0x7fff001ff873 = 0x0;
    *(uint8_t*)0x7fff001ff872 = 0x0;
    *(uint8_t*)0x7fff001ff871 = 0x0;
    *(uint128_t*)0x7fff001ff870 = 0x0;

    // 0x14214e0fe: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff86f = 0x0;
    *(uint8_t*)0x7fff001ff86e = 0x0;
    *(uint8_t*)0x7fff001ff86d = 0x0;
    *(uint8_t*)0x7fff001ff86c = 0x0;
    *(uint8_t*)0x7fff001ff86b = 0x0;
    *(uint8_t*)0x7fff001ff86a = 0x0;
    *(uint8_t*)0x7fff001ff869 = 0x0;
    *(uint8_t*)0x7fff001ff868 = 0x0;
    *(uint8_t*)0x7fff001ff867 = 0x0;
    *(uint8_t*)0x7fff001ff866 = 0x0;
    *(uint8_t*)0x7fff001ff865 = 0x0;
    *(uint8_t*)0x7fff001ff864 = 0x0;
    *(uint8_t*)0x7fff001ff863 = 0x0;
    *(uint8_t*)0x7fff001ff862 = 0x0;
    *(uint8_t*)0x7fff001ff861 = 0x0;
    *(uint128_t*)0x7fff001ff860 = 0x0;

    // 0x14214e15e: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff85f = 0x0;
    *(uint8_t*)0x7fff001ff85e = 0x0;
    *(uint8_t*)0x7fff001ff85d = 0x0;
    *(uint8_t*)0x7fff001ff85c = 0x0;
    *(uint8_t*)0x7fff001ff85b = 0x0;
    *(uint8_t*)0x7fff001ff85a = 0x0;
    *(uint8_t*)0x7fff001ff859 = 0x0;
    *(uint8_t*)0x7fff001ff858 = 0x0;
    *(uint8_t*)0x7fff001ff857 = 0x0;
    *(uint8_t*)0x7fff001ff856 = 0x0;
    *(uint8_t*)0x7fff001ff855 = 0x0;
    *(uint8_t*)0x7fff001ff854 = 0x0;
    *(uint8_t*)0x7fff001ff853 = 0x0;
    *(uint8_t*)0x7fff001ff852 = 0x0;
    *(uint8_t*)0x7fff001ff851 = 0x0;
    *(uint128_t*)0x7fff001ff850 = 0x0;

    // 0x14214e197: mov word ptr [r9 + rdi], dx
    *(uint8_t*)0x7fff001fecf1 = t828;
    *(uint16_t*)0x7fff001fecf0 = t829;

    // 0x14214e1f7: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff84f = 0x0;
    *(uint8_t*)0x7fff001ff84e = 0x0;
    *(uint8_t*)0x7fff001ff84d = 0x0;
    *(uint8_t*)0x7fff001ff84c = 0x0;
    *(uint8_t*)0x7fff001ff84b = 0x0;
    *(uint8_t*)0x7fff001ff84a = 0x0;
    *(uint8_t*)0x7fff001ff849 = 0x0;
    *(uint8_t*)0x7fff001ff848 = 0x0;
    *(uint8_t*)0x7fff001ff847 = 0x0;
    *(uint8_t*)0x7fff001ff846 = 0x0;
    *(uint8_t*)0x7fff001ff845 = 0x0;
    *(uint8_t*)0x7fff001ff844 = 0x0;
    *(uint8_t*)0x7fff001ff843 = 0x0;
    *(uint8_t*)0x7fff001ff842 = 0x0;
    *(uint8_t*)0x7fff001ff841 = 0x0;
    *(uint128_t*)0x7fff001ff840 = 0x0;

    // 0x14214e257: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff83f = 0x0;
    *(uint8_t*)0x7fff001ff83e = 0x0;
    *(uint8_t*)0x7fff001ff83d = 0x0;
    *(uint8_t*)0x7fff001ff83c = 0x0;
    *(uint8_t*)0x7fff001ff83b = 0x0;
    *(uint8_t*)0x7fff001ff83a = 0x0;
    *(uint8_t*)0x7fff001ff839 = 0x0;
    *(uint8_t*)0x7fff001ff838 = 0x0;
    *(uint8_t*)0x7fff001ff837 = 0x0;
    *(uint8_t*)0x7fff001ff836 = 0x0;
    *(uint8_t*)0x7fff001ff835 = 0x0;
    *(uint8_t*)0x7fff001ff834 = 0x0;
    *(uint8_t*)0x7fff001ff833 = 0x0;
    *(uint8_t*)0x7fff001ff832 = 0x0;
    *(uint8_t*)0x7fff001ff831 = 0x0;
    *(uint128_t*)0x7fff001ff830 = 0x0;

    // 0x14214e286: mov ebx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x14214e289: xor ebx, 0x172dcff5
    *(bytes<0>*)<sym> = t830;

    // 0x14214e28f: add ebx, 0xab8d3d28
    *(bytes<0>*)<sym> = t831;

    // 0x14214e29f: mov dword ptr [r9 + rdi], ebx
    *(uint8_t*)0x7fff001ff883 = t832;
    *(uint8_t*)0x7fff001ff882 = t833;
    *(uint8_t*)0x7fff001ff881 = t834;
    *(uint8_t*)0x7fff001ff880 = t835;
    *(uint32_t*)0x7fff001ff880 = v9096;

    // 0x14214e2da: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t836;
    *(uint8_t*)0x7fff001fed76 = t837;
    *(uint8_t*)0x7fff001fed75 = t838;
    *(uint8_t*)0x7fff001fed74 = t839;
    *(uint8_t*)0x7fff001fed73 = t840;
    *(uint8_t*)0x7fff001fed72 = t841;
    *(uint8_t*)0x7fff001fed71 = t842;
    *(uint64_t*)0x7fff001fed70 = v9165;

    // 0x14214e2ee: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t843;
    *(uint8_t*)0x7fff001fed6e = t844;
    *(uint8_t*)0x7fff001fed6d = t845;
    *(uint8_t*)0x7fff001fed6c = t846;
    *(uint8_t*)0x7fff001fed6b = t847;
    *(uint8_t*)0x7fff001fed6a = t848;
    *(uint8_t*)0x7fff001fed69 = t849;
    *(uint64_t*)0x7fff001fed68 = v9185;

    // 0x14214e2ff: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001ff225 = t843;
    *(uint8_t*)0x7fff001ff224 = t844;
    *(uint8_t*)0x7fff001ff223 = t845;
    *(uint8_t*)0x7fff001ff222 = t846;
    *(uint8_t*)0x7fff001ff221 = t847;
    *(uint8_t*)0x7fff001ff220 = t848;
    *(uint8_t*)0x7fff001ff21f = t849;
    *(uint64_t*)0x7fff001ff21e = v9185;

    // 0x14214e35e: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x14214e3be: movups xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x14214e3f7: mov word ptr [rax + rdi], dx
    *(uint8_t*)0x7fff001fecf1 = t828;
    *(uint16_t*)0x7fff001fecf0 = t829;

    // 0x14214e456: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x14214e4a1: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7792;

    // 0x14214e4b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t850;
    *(uint8_t*)0x7fff001fedfe = t851;
    *(uint8_t*)0x7fff001fedfd = t852;
    *(uint8_t*)0x7fff001fedfc = t853;
    *(uint8_t*)0x7fff001fedfb = t854;
    *(uint8_t*)0x7fff001fedfa = t855;
    *(uint8_t*)0x7fff001fedf9 = t856;
    *(uint64_t*)0x7fff001fedf8 = v9725;

    // 0x14214e50a: cmp r11, r9
    *(bytes<0>*)<sym> = t857;

    // 0x14214e511: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9833;

    // 0x14214e52b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t858;
    *(uint8_t*)0x7fff001fee26 = t859;
    *(uint8_t*)0x7fff001fee25 = t860;
    *(uint8_t*)0x7fff001fee24 = t861;
    *(uint8_t*)0x7fff001fee23 = t862;
    *(uint8_t*)0x7fff001fee22 = t863;
    *(uint8_t*)0x7fff001fee21 = t864;
    *(uint64_t*)0x7fff001fee20 = v9890;

    // 0x14214e574: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t865;
    *(uint8_t*)0x7fff001fee0e = t866;
    *(uint8_t*)0x7fff001fee0d = t867;
    *(uint8_t*)0x7fff001fee0c = t868;
    *(uint8_t*)0x7fff001fee0b = t869;
    *(uint8_t*)0x7fff001fee0a = t870;
    *(uint8_t*)0x7fff001fee09 = t871;
    *(uint64_t*)0x7fff001fee08 = v9967;

    // 0x14214e62d: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t872;
    *(uint8_t*)0x7fff001fed2e = t873;
    *(uint8_t*)0x7fff001fed2d = t874;
    *(uint8_t*)0x7fff001fed2c = t875;
    *(uint8_t*)0x7fff001fed2b = t876;
    *(uint8_t*)0x7fff001fed2a = t877;
    *(uint8_t*)0x7fff001fed29 = t878;
    *(uint64_t*)0x7fff001fed28 = v9996;

    // 0x14214e666: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t879;
    *(uint8_t*)0x7fff001fed8e = t880;
    *(uint8_t*)0x7fff001fed8d = t881;
    *(uint8_t*)0x7fff001fed8c = t882;
    *(uint8_t*)0x7fff001fed8b = t883;
    *(uint8_t*)0x7fff001fed8a = t884;
    *(uint8_t*)0x7fff001fed89 = t885;
    *(uint64_t*)0x7fff001fed88 = v10243;

    // 0x14214e6bb: cmp r15, rcx
    *(bytes<0>*)<sym> = t886;

    // 0x14214e6c6: and ecx, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x14214e6cb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t888;
    *(uint8_t*)0x7fff001fed96 = t889;
    *(uint8_t*)0x7fff001fed95 = t890;
    *(uint8_t*)0x7fff001fed94 = t891;
    *(uint8_t*)0x7fff001fed93 = t892;
    *(uint8_t*)0x7fff001fed92 = t893;
    *(uint8_t*)0x7fff001fed91 = t894;
    *(uint64_t*)0x7fff001fed90 = v10360;

    // 0x14214e781: mov r14d, r8d
    *(bytes<0>*)<sym> = t895;

    // 0x14214e794: movzx eax, r14b
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x14214e798: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t898;
    *(uint8_t*)0x7fff001fedbe = t899;
    *(uint8_t*)0x7fff001fedbd = t900;
    *(uint8_t*)0x7fff001fedbc = t901;
    *(uint8_t*)0x7fff001fedbb = t902;
    *(uint8_t*)0x7fff001fedba = t903;
    *(uint8_t*)0x7fff001fedb9 = t904;
    *(uint64_t*)0x7fff001fedb8 = v10593;

    // 0x14214e7c1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7753;

    // 0x14214e7e8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe37d0a43ce3ab799;

    // 0x14214e81c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10758;

    // 0x14214e82a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x22;
    *(uint8_t*)0x7fff001fed36 = 0xdb;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0x3e;
    *(uint8_t*)0x7fff001fed33 = 0xbe;
    *(uint8_t*)0x7fff001fed32 = 0xfd;
    *(uint8_t*)0x7fff001fed31 = 0x49;
    *(uint64_t*)0x7fff001fed30 = v10787;

    // 0x14214e8f5: mov ebx, edx
    *(bytes<0>*)<sym> = t905;

    // 0x14214e8fa: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t906;
    *(uint8_t*)0x7fff001fedd6 = t907;
    *(uint8_t*)0x7fff001fedd5 = t908;
    *(uint8_t*)0x7fff001fedd4 = t909;
    *(uint8_t*)0x7fff001fedd3 = t910;
    *(uint8_t*)0x7fff001fedd2 = t911;
    *(uint8_t*)0x7fff001fedd1 = t912;
    *(uint64_t*)0x7fff001fedd0 = v7806;

    // 0x14214e90b: movzx r8d, bl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x14214e90f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t915;
    *(uint8_t*)0x7fff001fed9e = t916;
    *(uint8_t*)0x7fff001fed9d = t917;
    *(uint8_t*)0x7fff001fed9c = t918;
    *(uint8_t*)0x7fff001fed9b = t919;
    *(uint8_t*)0x7fff001fed9a = t920;
    *(uint8_t*)0x7fff001fed99 = t921;
    *(uint64_t*)0x7fff001fed98 = v11065;

    // 0x14214e95e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaec2f8d580676a54;

    // 0x14214e996: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11219;

    // 0x14214e9a7: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x5f;
    *(uint8_t*)0x7fff001fed3e = 0x84;
    *(uint8_t*)0x7fff001fed3d = 0xc5;
    *(uint8_t*)0x7fff001fed3c = 0x1f;
    *(uint8_t*)0x7fff001fed3b = 0x15;
    *(uint8_t*)0x7fff001fed3a = 0x38;
    *(uint8_t*)0x7fff001fed39 = 0x19;
    *(uint64_t*)0x7fff001fed38 = v11250;

    // 0x14214e9b1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t922;
    *(uint8_t*)0x7fff001fed4e = t923;
    *(uint8_t*)0x7fff001fed4d = t924;
    *(uint8_t*)0x7fff001fed4c = t925;
    *(uint8_t*)0x7fff001fed4b = t926;
    *(uint8_t*)0x7fff001fed4a = t927;
    *(uint8_t*)0x7fff001fed49 = t928;
    *(uint64_t*)0x7fff001fed48 = v10845;

    // 0x14214e9bb: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t929;
    *(uint8_t*)0x7fff001fee06 = t930;
    *(uint8_t*)0x7fff001fee05 = t931;
    *(uint8_t*)0x7fff001fee04 = t932;
    *(uint8_t*)0x7fff001fee03 = t933;
    *(uint8_t*)0x7fff001fee02 = t934;
    *(uint8_t*)0x7fff001fee01 = t935;
    *(uint64_t*)0x7fff001fee00 = v11078;

    // 0x14214ea2b: mov ecx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x14214ea49: movzx ecx, cl
    *(bytes<0>*)<sym> = t936;
    *(bytes<0>*)<sym> = t937;

    // 0x14214ea4c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t938;
    *(uint8_t*)0x7fff001fedde = t939;
    *(uint8_t*)0x7fff001feddd = t940;
    *(uint8_t*)0x7fff001feddc = t941;
    *(uint8_t*)0x7fff001feddb = t942;
    *(uint8_t*)0x7fff001fedda = t943;
    *(uint8_t*)0x7fff001fedd9 = t944;
    *(uint64_t*)0x7fff001fedd8 = v11458;

    // 0x14214ea61: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15960d5abb99f018;

    // 0x14214ea68: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14214eaa2: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x14214eabc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c690e7540683456;

    // 0x14214eac3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11598;

    // 0x14214eb01: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = t945;
    *(uint8_t*)0x7fff001ff00e = t946;
    *(uint8_t*)0x7fff001ff00d = t947;
    *(uint8_t*)0x7fff001ff00c = t948;
    *(uint8_t*)0x7fff001ff00b = t949;
    *(uint8_t*)0x7fff001ff00a = t950;
    *(uint8_t*)0x7fff001ff009 = t951;
    *(uint64_t*)0x7fff001ff008 = v11655;

    // 0x14214eb21: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x799d56f1d148321a;

    // 0x14214eb53: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x34;
    *(uint8_t*)0x7fff001fedfe = 0x5a;
    *(uint8_t*)0x7fff001fedfd = 0x34;
    *(uint8_t*)0x7fff001fedfc = 0xc3;
    *(uint8_t*)0x7fff001fedfb = 0xb9;
    *(uint8_t*)0x7fff001fedfa = 0xee;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v11768;

    // 0x14214eb95: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11858;

    // 0x14214eba0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t952;
    *(uint8_t*)0x7fff001fee0e = t953;
    *(uint8_t*)0x7fff001fee0d = t954;
    *(uint8_t*)0x7fff001fee0c = t955;
    *(uint8_t*)0x7fff001fee0b = t956;
    *(uint8_t*)0x7fff001fee0a = t957;
    *(uint8_t*)0x7fff001fee09 = t958;
    *(uint64_t*)0x7fff001fee08 = v11880;

    // 0x14214ec7e: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t959;
    *(uint8_t*)0x7fff001fee46 = t960;
    *(uint8_t*)0x7fff001fee45 = t961;
    *(uint8_t*)0x7fff001fee44 = t962;
    *(uint8_t*)0x7fff001fee43 = t963;
    *(uint8_t*)0x7fff001fee42 = t964;
    *(uint8_t*)0x7fff001fee41 = t965;
    *(uint64_t*)0x7fff001fee40 = v12131;

    // 0x14214ec81: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t966;
    *(uint8_t*)0x7fff001fee4e = t967;
    *(uint8_t*)0x7fff001fee4d = t968;
    *(uint8_t*)0x7fff001fee4c = t969;
    *(uint8_t*)0x7fff001fee4b = t970;
    *(uint8_t*)0x7fff001fee4a = t971;
    *(uint8_t*)0x7fff001fee49 = t972;
    *(uint64_t*)0x7fff001fee48 = v12123;

    // 0x14214ec9b: mov eax, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x14214ec9d: and eax, r10d
    *(bytes<0>*)<sym> = t974;

    // 0x14214ece7: mov qword ptr [r14 + 0x18], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v12257;

    // 0x14214eceb: mov qword ptr [r14 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12249;

    // 0x14214ed56: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t975;
    *(uint8_t*)0x7fff001fee06 = t976;
    *(uint8_t*)0x7fff001fee05 = t977;
    *(uint8_t*)0x7fff001fee04 = t978;
    *(uint8_t*)0x7fff001fee03 = t919;
    *(uint8_t*)0x7fff001fee02 = t920;
    *(uint8_t*)0x7fff001fee01 = t921;
    *(uint64_t*)0x7fff001fee00 = v12080;

    // 0x14214ed71: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t979;
    *(uint8_t*)0x7fff001fee1e = t980;
    *(uint8_t*)0x7fff001fee1d = t981;
    *(uint8_t*)0x7fff001fee1c = t982;
    *(uint8_t*)0x7fff001fee1b = t942;
    *(uint8_t*)0x7fff001fee1a = t943;
    *(uint8_t*)0x7fff001fee19 = t944;
    *(uint64_t*)0x7fff001fee18 = v12121;

    // 0x14214ed7c: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t983;
    *(uint8_t*)0x7fff001fee76 = t984;
    *(uint8_t*)0x7fff001fee75 = t985;
    *(uint8_t*)0x7fff001fee74 = t986;
    *(uint8_t*)0x7fff001fee73 = t987;
    *(uint8_t*)0x7fff001fee72 = t988;
    *(uint8_t*)0x7fff001fee71 = t989;
    *(uint64_t*)0x7fff001fee70 = v12440;

    // 0x14214ee03: mov qword ptr [r14 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t990;
    *(uint8_t*)0x7fff001fee96 = t991;
    *(uint8_t*)0x7fff001fee95 = t992;
    *(uint8_t*)0x7fff001fee94 = t993;
    *(uint8_t*)0x7fff001fee93 = t994;
    *(uint8_t*)0x7fff001fee92 = t995;
    *(uint8_t*)0x7fff001fee91 = t996;
    *(uint64_t*)0x7fff001fee90 = v12518;

    // 0x14214ee07: mov qword ptr [r14 + 0x60], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v12581;

    // 0x14214ee0b: mov qword ptr [r14 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v12573;

    // 0x14214ee98: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t997;
    *(uint8_t*)0x7fff001fede6 = t998;
    *(uint8_t*)0x7fff001fede5 = t999;
    *(uint8_t*)0x7fff001fede4 = t1000;
    *(uint8_t*)0x7fff001fede3 = t1001;
    *(uint8_t*)0x7fff001fede2 = t1002;
    *(uint8_t*)0x7fff001fede1 = t1003;
    *(uint64_t*)0x7fff001fede0 = v12700;

    // 0x14214eea0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t1004;
    *(uint8_t*)0x7fff001fee16 = t1005;
    *(uint8_t*)0x7fff001fee15 = t1006;
    *(uint8_t*)0x7fff001fee14 = t1007;
    *(uint8_t*)0x7fff001fee13 = t1008;
    *(uint8_t*)0x7fff001fee12 = t1009;
    *(uint8_t*)0x7fff001fee11 = t1010;
    *(uint64_t*)0x7fff001fee10 = v12715;

    // 0x14214eeae: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1011;
    *(uint8_t*)0x7fff001fedf6 = t1012;
    *(uint8_t*)0x7fff001fedf5 = t1013;
    *(uint8_t*)0x7fff001fedf4 = t1014;
    *(uint8_t*)0x7fff001fedf3 = t1015;
    *(uint8_t*)0x7fff001fedf2 = t1016;
    *(uint8_t*)0x7fff001fedf1 = t1017;
    *(uint64_t*)0x7fff001fedf0 = v12461;

    // 0x14214eef2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1018;
    *(uint8_t*)0x7fff001fedee = t1019;
    *(uint8_t*)0x7fff001feded = t1020;
    *(uint8_t*)0x7fff001fedec = t1021;
    *(uint8_t*)0x7fff001fedeb = t1022;
    *(uint8_t*)0x7fff001fedea = t1023;
    *(uint8_t*)0x7fff001fede9 = t1024;
    *(uint64_t*)0x7fff001fede8 = v12781;

    // 0x14214ef4b: movzx eax, al
    *(bytes<0>*)<sym> = t1025;
    *(bytes<0>*)<sym> = t1026;

    // 0x14214ef4e: and eax, 1
    *(bytes<0>*)<sym> = t1027;

    // 0x14214efb2: mov qword ptr [rbx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13002;

    // 0x14214eff0: mov qword ptr [rbx + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t1028;
    *(uint8_t*)0x7fff001fef3e = t1029;
    *(uint8_t*)0x7fff001fef3d = t1030;
    *(uint8_t*)0x7fff001fef3c = t1031;
    *(uint8_t*)0x7fff001fef3b = t1032;
    *(uint8_t*)0x7fff001fef3a = t1033;
    *(uint8_t*)0x7fff001fef39 = t1034;
    *(uint64_t*)0x7fff001fef38 = v13060;

    // 0x14214f01d: mov qword ptr [rbx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t1035;
    *(uint8_t*)0x7fff001fef66 = t1036;
    *(uint8_t*)0x7fff001fef65 = t1037;
    *(uint8_t*)0x7fff001fef64 = t1038;
    *(uint8_t*)0x7fff001fef63 = t1039;
    *(uint8_t*)0x7fff001fef62 = t1040;
    *(uint8_t*)0x7fff001fef61 = t1041;
    *(uint64_t*)0x7fff001fef60 = v13121;

    // 0x14214f051: mov qword ptr [rbx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t1042;
    *(uint8_t*)0x7fff001fef9e = t1043;
    *(uint8_t*)0x7fff001fef9d = t1044;
    *(uint8_t*)0x7fff001fef9c = t1045;
    *(uint8_t*)0x7fff001fef9b = t1046;
    *(uint8_t*)0x7fff001fef9a = t1047;
    *(uint8_t*)0x7fff001fef99 = t1048;
    *(uint64_t*)0x7fff001fef98 = v13181;

    // 0x14214f08f: mov qword ptr [rbx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1049;
    *(uint8_t*)0x7fff001fefb6 = t1050;
    *(uint8_t*)0x7fff001fefb5 = t1051;
    *(uint8_t*)0x7fff001fefb4 = t1052;
    *(uint8_t*)0x7fff001fefb3 = t1053;
    *(uint8_t*)0x7fff001fefb2 = t1054;
    *(uint8_t*)0x7fff001fefb1 = t1055;
    *(uint64_t*)0x7fff001fefb0 = v13268;

    // 0x14214f12c: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1056;
    *(uint8_t*)0x7fff001fefde = t1057;
    *(uint8_t*)0x7fff001fefdd = t1058;
    *(uint8_t*)0x7fff001fefdc = t1059;
    *(uint8_t*)0x7fff001fefdb = t1060;
    *(uint8_t*)0x7fff001fefda = t1061;
    *(uint8_t*)0x7fff001fefd9 = t1062;
    *(uint64_t*)0x7fff001fefd8 = v13435;

    // 0x1403928f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1403928f6;

    // 0x1403928fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x140392902;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t1063;
    *(bytes<0>*)<sym> = t1064;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t1065;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t1066;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1067;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1068;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t1069;
    *(uint8_t*)0x7fff001feff6 = t1070;
    *(uint8_t*)0x7fff001feff5 = t1071;
    *(uint8_t*)0x7fff001feff4 = t1072;
    *(uint8_t*)0x7fff001feff3 = t1073;
    *(uint8_t*)0x7fff001feff2 = t1074;
    *(uint8_t*)0x7fff001feff1 = t1075;
    *(uint64_t*)0x7fff001feff0 = v13696;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v13728;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdc = t1079;
    *(uint8_t*)0x7fff001fefdb = t1080;
    *(uint8_t*)0x7fff001fefda = t1081;
    *(uint8_t*)0x7fff001fefd9 = t1082;
    *(uint64_t*)0x7fff001fefd8 = v13650;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t1083;
    *(uint8_t*)0x7fff001fefd6 = t1084;
    *(uint8_t*)0x7fff001fefd5 = t1085;
    *(uint8_t*)0x7fff001fefd4 = t1086;
    *(uint8_t*)0x7fff001fefd3 = t1087;
    *(uint8_t*)0x7fff001fefd2 = t1088;
    *(uint8_t*)0x7fff001fefd1 = t1089;
    *(uint64_t*)0x7fff001fefd0 = v13730;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t1090;
    *(uint8_t*)0x7fff001fefce = t1091;
    *(uint8_t*)0x7fff001fefcd = t1092;
    *(uint8_t*)0x7fff001fefcc = t1093;
    *(uint8_t*)0x7fff001fefcb = t1094;
    *(uint8_t*)0x7fff001fefca = t1095;
    *(uint8_t*)0x7fff001fefc9 = t1096;
    *(uint64_t*)0x7fff001fefc8 = v13644;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t1097;
    *(uint8_t*)0x7fff001fefc6 = t1098;
    *(uint8_t*)0x7fff001fefc5 = t1099;
    *(uint8_t*)0x7fff001fefc4 = t1100;
    *(uint8_t*)0x7fff001fefc3 = t1101;
    *(uint8_t*)0x7fff001fefc2 = t1102;
    *(uint8_t*)0x7fff001fefc1 = t1103;
    *(uint64_t*)0x7fff001fefc0 = v13722;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t1083;
    *(uint8_t*)0x7fff001fefbe = t1084;
    *(uint8_t*)0x7fff001fefbd = t1085;
    *(uint8_t*)0x7fff001fefbc = t1086;
    *(uint8_t*)0x7fff001fefbb = t1087;
    *(uint8_t*)0x7fff001fefba = t1088;
    *(uint8_t*)0x7fff001fefb9 = t1089;
    *(uint8_t*)0x7fff001fefb7 = t1083;
    *(uint8_t*)0x7fff001fefb6 = t1084;
    *(uint8_t*)0x7fff001fefb5 = t1085;
    *(uint8_t*)0x7fff001fefb4 = t1086;
    *(uint8_t*)0x7fff001fefb3 = t1087;
    *(uint8_t*)0x7fff001fefb2 = t1088;
    *(uint8_t*)0x7fff001fefb1 = t1089;
    *(uint128_t*)0x7fff001fefb0 = v13737;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t1104;
    *(uint8_t*)0x7fff001fef86 = t1105;
    *(uint8_t*)0x7fff001fef85 = t1106;
    *(uint8_t*)0x7fff001fef84 = t1107;
    *(uint8_t*)0x7fff001fef83 = t1108;
    *(uint8_t*)0x7fff001fef82 = t1109;
    *(uint8_t*)0x7fff001fef81 = t1110;
    *(uint64_t*)0x7fff001fef80 = v13694;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
