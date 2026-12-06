# Devirtualized pseudocode — chain driver_140434fe5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434fe5` |
| seed | `0xc0a2b1d415a3da50` |
| insns_emulated | `4000` |
| expected_insns | `1413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x245c30b624a037e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1378 |
| raw mem_writes | 6448 |
| stmts after lifting | 2966 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 798 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x778706f789c97369
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001ff038
   r13 = 0x1d409d64e4915af1
   rsp = 0x7fff001fef88
   rip = 0x245c30b624a0380
```

## CSE common sub-expressions

```
    t1 = (v4035 ^ v4033)
    t2 = (v4039 * v4033)
    t3 = (v4050 >> 0x3c)
    t4 = (v4059 >> 0x20)
    t5 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
    t6 = (v4068 ^ v4046)
    t7 = (v4075 * v4033)
    t8 = (v4088 ^ v4086)
    t9 = (v4090 * v4086)
   t10 = (v4101 >> 0x3c)
   t11 = (v4110 >> 0x20)
   t12 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t13 = (v4119 ^ v4097)
   t14 = (v4126 * v4086)
   t15 = (v4133 ^ v4082)
   t16 = (v4146 ^ v4144)
   t17 = (v4161 * v4144)
   t18 = (v4172 >> 0x3c)
   t19 = (v4181 >> 0x20)
   t20 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t21 = (v4197 ^ v4137)
   t22 = (v4190 ^ v4168)
   t23 = (v4206 * v4144)
   t24 = (v4213 ^ v4082)
   t25 = (v4235 ^ v4217)
   t26 = (v4237 | v4199)
   t27 = concat(0x0, ((v4287 == 1) ? 0x1 : 0x0))
   t28 = (v4148 ^ v4302)
   t29 = (v4304 * v4302)
   t30 = (v4315 >> 0x3c)
   t31 = (v4324 >> 0x20)
   t32 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t33 = (v4333 ^ v4311)
   t34 = (v4340 * v4302)
   t35 = (v4347 ^ v4082)
   t36 = (v4358 ^ v4351)
   t37 = concat(0x0, ((v4365 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4382)
   t39 = (v4390 * v4383)
   t40 = (v4398 - v4392)
   t41 = (v4414 + v4392)
   t42 = (v4422 + v4430)
   t43 = (v4472 * v4383)
   t44 = (v4455 + v4480)
   t45 = (v4499 - v4497)
   t46 = (v4501 + v4470)
   t47 = (v4519 - v4497)
   t48 = (v4526 - v4536)
   t49 = (v4559 + v4551)
   t50 = (v4569 + v4480)
   t51 = (v4585 - v4536)
   t52 = (v4577 + v4536)
   t53 = (v4587 - v4605)
   t54 = (v4595 + v4605)
   t55 = (v4728 * v4484)
   t56 = (v4742 - v4736)
   t57 = (v4757 + v4749)
   t58 = (v4767 + v4736)
   t59 = (v4781 - v4771)
   t60 = (v4807 + v4799)
   t61 = (v4821 - v4771)
   t62 = (v4823 - v4817)
   t63 = (v4831 + v4726)
   t64 = (v4771 + v4724)
   t65 = (v4849 + v4817)
   t66 = (v5669 ^ v5667)
   t67 = (v5671 * v5667)
   t68 = (v5682 >> 0x3c)
   t69 = (v5691 >> 0x20)
   t70 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t71 = (v5700 ^ v5678)
   t72 = (v5720 ^ v5716)
   t73 = (v5722 * v5716)
   t74 = (v5733 >> 0x3c)
   t75 = (v5742 >> 0x20)
   t76 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
   t77 = (v5714 * v5667)
   t78 = (v5758 ^ v4082)
   t79 = (v5751 ^ v5729)
   t80 = (v5780 * v5716)
   t81 = (v5793 ^ v5791)
   t82 = (v5795 * v5791)
   t83 = (v5806 >> 0x3c)
   t84 = (v5815 >> 0x20)
   t85 = (v5817 >> (zext<64>(extract<7:0>(v5808)) & 0x3f))
   t86 = (v5824 ^ v5802)
   t87 = (v5831 * v5791)
   t88 = (v5838 ^ v5787)
   t89 = (v5851 ^ v5849)
   t90 = (v5855 * v5849)
   t91 = (v5866 >> 0x3c)
   t92 = (v5875 >> 0x20)
   t93 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
   t94 = (v5891 ^ v5842)
   t95 = (v5884 ^ v5862)
   t96 = (v5900 * v5849)
   t97 = (v5907 ^ v5787)
   t98 = (v5918 ^ v5911)
   t99 = (v5927 + v5762)
  t100 = (v5920 | v5893)
  t101 = concat(0x0, ((v5949 == 1) ? 0x1 : 0x0))
  t102 = (v5966 ^ v5964)
  t103 = (v5968 * v5964)
  t104 = (v5979 >> 0x3c)
  t105 = (v5988 >> 0x20)
  t106 = (v5990 >> (zext<64>(extract<7:0>(v5981)) & 0x3f))
  t107 = (v5997 ^ v5975)
  t108 = (v6004 * v5964)
  t109 = (v6011 ^ v5787)
  t110 = (v6022 ^ v6015)
  t111 = concat(0x0, ((v6029 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6046)
  t113 = zext<?>(v6054)
  t114 = (v6079 ^ v6075)
  t115 = (v6081 * v6075)
  t116 = (v6092 >> 0x3c)
  t117 = (v6101 >> 0x20)
  t118 = (v6103 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
  t119 = (v6119 ^ v6117)
  t120 = (v6121 * v6117)
  t121 = (v6132 >> 0x3c)
  t122 = (v6141 >> 0x20)
  t123 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t124 = (v6110 ^ v6088)
  t125 = (v6157 * v6075)
  t126 = (v6150 ^ v6128)
  t127 = (v6168 * v6117)
  t128 = (v6164 ^ v6175)
  t129 = (v6186 ^ v6179)
  t130 = (v6197 ^ v6195)
  t131 = (v6199 * v6195)
  t132 = (v6210 >> 0x3c)
  t133 = (v6219 >> 0x20)
  t134 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t135 = (v6228 ^ v6206)
  t136 = (v6235 * v6195)
  t137 = (v6242 ^ v6175)
  t138 = (v6253 ^ v6246)
  t139 = (v6264 ^ v6262)
  t140 = (v6266 * v6262)
  t141 = (v6277 >> 0x3c)
  t142 = (v6286 >> 0x20)
  t143 = (v6288 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
  t144 = (v6255 | v6188)
  t145 = (v6295 ^ v6273)
  t146 = (v6309 * v6262)
  t147 = (v6316 ^ v6175)
  t148 = (v6327 ^ v6320)
  t149 = (v5929 * v6062)
  t150 = (v6364 - v6336)
  t151 = (v6329 | v6302)
  t152 = concat(0x0, ((v6383 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6389)
  t154 = (v6412 ^ v6410)
  t155 = (v6414 * v6410)
  t156 = (v6425 >> 0x3c)
  t157 = (v6434 >> 0x20)
  t158 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t159 = (v6443 ^ v6421)
  t160 = (v6450 * v6410)
  t161 = (v6457 ^ v6175)
  t162 = (v6374 + v6336)
  t163 = (v6487 - v6479)
  t164 = (v6497 + v6489)
  t165 = (v6499 * v6397)
  t166 = (v6549 + v6479)
  t167 = (v6715 - v6553)
  t168 = (v6919 - v6553)
  t169 = (v6921 - v6738)
  t170 = (v6937 + v6929)
  t171 = (v6951 ^ v6947)
  t172 = (v6953 * v6947)
  t173 = (v6964 >> 0x3c)
  t174 = (v6973 >> 0x20)
  t175 = (v6975 >> (zext<64>(extract<7:0>(v6966)) & 0x3f))
  t176 = (v6991 ^ v6989)
  t177 = (v6993 * v6989)
  t178 = (v7004 >> 0x3c)
  t179 = (v7013 >> 0x20)
  t180 = (v7015 >> (zext<64>(extract<7:0>(v7006)) & 0x3f))
  t181 = (v6982 ^ v6960)
  t182 = (v7029 * v6947)
  t183 = (v7022 ^ v7000)
  t184 = (v7040 * v6989)
  t185 = (v7036 ^ v7047)
  t186 = (v7058 ^ v7051)
  t187 = (v7069 ^ v7067)
  t188 = (v7071 * v7067)
  t189 = (v7082 >> 0x3c)
  t190 = (v7091 >> 0x20)
  t191 = (v7093 >> (zext<64>(extract<7:0>(v7084)) & 0x3f))
  t192 = (v7100 ^ v7078)
  t193 = (v7107 * v7067)
  t194 = (v7114 ^ v7047)
  t195 = (v7125 ^ v7118)
  t196 = (v7136 ^ v7134)
  t197 = (v7138 * v7134)
  t198 = (v7149 >> 0x3c)
  t199 = (v7158 >> 0x20)
  t200 = (v7160 >> (zext<64>(extract<7:0>(v7151)) & 0x3f))
  t201 = (v7127 | v7060)
  t202 = (v7167 ^ v7145)
  t203 = (v7181 * v7134)
  t204 = (v7188 ^ v7047)
  t205 = (v7199 ^ v7192)
  t206 = (v7225 + v6553)
  t207 = (v7235 - v7227)
  t208 = (v7201 | v7174)
  t209 = concat(0x0, ((v7267 == 1) ? 0x1 : 0x0))
  t210 = (v6949 ^ v7282)
  t211 = (v7284 * v7282)
  t212 = (v7295 >> 0x3c)
  t213 = (v7304 >> 0x20)
  t214 = (v7306 >> (zext<64>(extract<7:0>(v7297)) & 0x3f))
  t215 = (v7313 ^ v7291)
  t216 = (v7320 * v7282)
  t217 = (v7327 ^ v7047)
  t218 = (v7331 - v6553)
  t219 = (v7338 - v6738)
  t220 = (v7370 + v7362)
  t221 = (v7227 + v2818)
  t222 = (v7396 + v7388)
  t223 = (v7425 >> 0x3c)
  t224 = (v7459 * v7461)
  t225 = (v7463 - v7427)
  t226 = (v7467 * v6055)
  t227 = (v7475 + v7427)
  t228 = (v7491 & v7487)
  t229 = (v7493 + v7493)
  t230 = (v7489 + v7487)
  t231 = (v7508 - v7500)
  t232 = (v7512 & v7522)
  t233 = (v7514 & v7522)
  t234 = (v7538 - v7479)
  t235 = (v7461 - v7479)
  t236 = (v7552 - v7548)
  t237 = (v7568 * v6390)
  t238 = (v7576 >> 0x26)
  t239 = (v7574 >> 0x25)
  t240 = zext<?>(v7592)
  t241 = concat(0x0, (((~(v7609) & ~(v7613)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7617)
  t243 = zext<?>(v7633)
  t244 = zext<?>(v7642)
  t245 = zext<?>(v7651)
  t246 = (v7652 << 0x26)
  t247 = (v7531 - v7479)
  t248 = (v7667 + v7660)
  t249 = (v7675 - v7548)
  t250 = (v7548 + v7479)
  t251 = (v7683 - v7570)
  t252 = (v7560 - v7570)
  t253 = (v7691 + v7570)
  t254 = (v7707 - v7725)
  t255 = (v7715 + v7725)
  t256 = (v7812 & v7814)
  t257 = (v7816 + v7816)
  t258 = (v7814 + v7831)
  t259 = (v7833 - v7823)
  t260 = (v7835 & v7845)
  t261 = (v7854 >> 0x27)
  t262 = (v7863 >> 0x26)
  t263 = zext<?>(v7872)
  t264 = zext<?>(v7888)
  t265 = (v7837 & v7845)
  t266 = zext<?>(v7912)
  t267 = zext<?>(v7921)
  t268 = (v7922 << 0x27)
  t269 = (v7930 | v7897)
  t270 = (v7965 * v7967)
  t271 = (v7969 - v7937)
  t272 = (v7973 * v7981)
  t273 = (v7946 - v7937)
  t274 = (v7987 - v7983)
  t275 = (v7983 + v7937)
  t276 = (v7967 - v8003)
  t277 = (v8025 - v8003)
  t278 = (v8003 + v8013)
  t279 = (v8017 - v8013)
  t280 = (v8027 - v8013)
  t281 = (v8059 * v8061)
  t282 = (v8051 - v8063)
  t283 = (v8075 + v8067)
  t284 = (v8035 + v8063)
  t285 = (v8093 - v8063)
  t286 = (v8085 + v8103)
  t287 = (v8095 - v8103)
  t288 = (v8146 - v7937)
  t289 = (v8174 | v8061)
  t290 = (v8181 | v7981)
  t291 = (v8148 * v8195)
  t292 = (v8223 ^ v8219)
  t293 = (v8225 * v8219)
  t294 = (v8236 >> 0x3c)
  t295 = (v8245 >> 0x20)
  t296 = (v8247 >> (zext<64>(extract<7:0>(v8238)) & 0x3f))
  t297 = (v8202 + v7937)
  t298 = (v8221 ^ v8269)
  t299 = (v8271 * v8269)
  t300 = (v8282 >> 0x3c)
  t301 = (v8291 >> 0x20)
  t302 = (v8293 >> (zext<64>(extract<7:0>(v8284)) & 0x3f))
  t303 = (v8254 ^ v8232)
  t304 = (v8307 * v8219)
  t305 = (v8300 ^ v8278)
  t306 = (v8318 * v8269)
  t307 = (v8325 ^ v8314)
  t308 = (v8336 ^ v8329)
  t309 = (v8345 + v8338)
  t310 = (v8355 - v8357)
  t311 = (v8359 * v8206)
  t312 = (v8367 + v8357)
  t313 = (v8347 + v8379)
  t314 = (v8392 & v8383)
  t315 = (v8347 >> 0x27)
  t316 = zext<?>(v8425)
  t317 = (v8426 << 0x27)
  t318 = (v8434 | v8394)
  t319 = (v8448 * v8441)
  t320 = (v8461 | v4282)
  t321 = concat(0x0, ((v8468 == 0) ? 0x1 : 0x0))
  t322 = (v8479 | v5944)
  t323 = concat(0x0, ((v8486 == 0) ? 0x1 : 0x0))
  t324 = zext<?>(v8553)
  t325 = (v8165 | v8561)
  t326 = (v8563 | v8554)
  t327 = (v8584 * v8441)
  t328 = (v8586 + v8379)
  t329 = (v8590 * v8577)
  t330 = (v8598 + v8450)
  t331 = (v8623 >> 0x27)
  t332 = zext<?>(v8634)
  t333 = zext<?>(v8637)
  t334 = (0xffffffffffffffff + v8621)
  t335 = (v8645 & v8383)
  t336 = concat(0x0, ((v8667 == 0) ? 0x1 : 0x0))
  t337 = zext<?>(v8671)
  t338 = (v8680 & v8383)
  t339 = zext<?>(v8697)
  t340 = zext<?>(v8706)
  t341 = (v8707 << 0x27)
  t342 = (v8715 | v8682)
  t343 = (v8729 - v8722)
  t344 = (v8739 * v8741)
  t345 = (v8747 - v8722)
  t346 = (v8743 + v8722)
  t347 = (v8749 - v8743)
  t348 = (v8743 + v8769)
  t349 = (v8731 - v8773)
  t350 = (v8789 - v8757)
  t351 = (v8757 + v8769)
  t352 = (v8791 - v8769)
  t353 = (v8809 * v8561)
  t354 = (v8801 - v8811)
  t355 = (v8823 + v8815)
  t356 = (v8799 + v8811)
  t357 = (v8781 - v8811)
  t358 = (v8833 + v8851)
  t359 = (v8863 - v8851)
  t360 = (v8898 ^ v8329)
  t361 = (v8907 + v8900)
  t362 = (v8917 & v8919)
  t363 = (v8909 + v8379)
  t364 = (v8928 & v8919)
  t365 = (v8909 >> 0x27)
  t366 = zext<?>(v8952)
  t367 = (v8953 << 0x27)
  t368 = (v8961 | v8930)
  t369 = (v8975 * v8968)
  t370 = (v8977 + v8983)
  t371 = (v8991 * v8741)
  t372 = (v9003 - v8999)
  t373 = (v9007 + v5521)
  t374 = (v9031 - v8999)
  t375 = (v9041 - v8999)
  t376 = (v9043 - v8999)
  t377 = (v8999 + v3515)
  t378 = (v9051 - v9083)
  t379 = (v9059 - v9083)
  t380 = (v9067 - v9083)
  t381 = (v9075 + v9083)
  t382 = (v9089 * v9121)
  t383 = (v9097 - v9123)
  t384 = (v9105 - v9123)
  t385 = (v9113 + v9123)
  t386 = (v9135 - v9151)
  t387 = (v9143 + v9151)
  t388 = (v9194 * v9196)
  t389 = (v9196 - v9202)
  t390 = (v9212 * v3045)
  t391 = (v9218 * v8741)
  t392 = (v9241 * v8741)
  t393 = (v9247 * v8741)
  t394 = (v8741 | v8767)
  t395 = (v9260 * v9204)
  t396 = (v9202 + v9262)
  t397 = (v9198 - v9266)
  t398 = (v9274 * v9121)
  t399 = (v9262 + v9284)
  t400 = (v9204 - v9288)
  t401 = (v9243 + v9304)
  t402 = (v9304 - v9314)
  t403 = (v9316 + v6901)
  t404 = (v9332 + v9314)
  t405 = (v9353 - v9334)
  t406 = (v9355 * v9282)
  t407 = (v9324 - v9363)
  t408 = (v9375 + v9367)
  t409 = (v9402 + v9249)
  t410 = (v9249 - v9412)
  t411 = (v9435 + v9427)
  t412 = (v9437 * v9282)
  t413 = (v9427 - v9445)
  t414 = (v9470 + v9462)
  t415 = (v9462 - v9482)
  t416 = (v9494 + v9486)
  t417 = (v9539 - v9266)
  t418 = (v9266 + v9284)
  t419 = (v9541 - v9284)
  t420 = (v9549 + v9515)
  t421 = (v9551 - v9515)
  t422 = (v9611 - v9604)
  t423 = (v9621 + v9613)
  t424 = (v9253 | v9460)
  t425 = (v9631 * v9623)
  t426 = (v9644 - v9638)
  t427 = (v9660 + v9652)
  t428 = (v9623 - v9638)
  t429 = (v9638 + v9604)
  t430 = (v9670 - v9688)
  t431 = (v9678 + v9688)
  t432 = (v9708 + v9700)
  t433 = (v9752 - v9754)
  t434 = (v9756 - v9745)
  t435 = (v9774 + v9772)
  t436 = (v9776 * v8195)
  t437 = (v9798 + v9784)
  t438 = (v9837 - v9829)
  t439 = (v9851 * v9853)
  t440 = (v9855 - v9829)
  t441 = (v9859 - v9847)
  t442 = (v9869 * v6390)
  t443 = (v9900 & 0xffffffffffffff00)
  t444 = (v9902 - v9867)
  t445 = (v9911 + v9909)
  t446 = (v9919 - v9847)
  t447 = (v9927 - v9877)
  t448 = (v9853 - v9867)
  t449 = (v9947 - v9847)
  t450 = (v9955 - v9877)
  t451 = (v9963 - v9943)
  t452 = (v9847 + v9867)
  t453 = (v9983 + v9877)
  t454 = (v9991 + v9943)
  t455 = (v9363 + v9334)
  t456 = (v10034 + v10026)
  t457 = (v10091 + v6461)
  t458 = (v10126 + v10118)
  t459 = (v9306 + v9412)
  t460 = (v10140 + v9445)
  t461 = (v10148 + v9482)
  t462 = (v10180 + v10172)
  t463 = (v10182 + v7440)
  t464 = zext<?>(v10412)
  t465 = (v10425 * v10423)
  t466 = (v10431 >> 0x20)
  t467 = (v10440 >> 0x3c)
  t468 = (v10433 >> (zext<64>(extract<7:0>(v10442)) & 0x3f))
  t469 = (v10449 ^ v10427)
  t470 = (v10460 * v10423)
  t471 = (v10467 ^ v10415)
  t472 = (v10489 * v10471)
  t473 = -(v10491)
  t474 = (v10507 * v10471)
  t475 = -(v10509)
  t476 = (v10525 * v10456)
  t477 = (v10531 ^ v10419)
  t478 = (v10533 ^ v10527)
  t479 = (v10563 * v10421)
  t480 = (v10569 - v10565)
  t481 = extract<63:56>(v2048)
  t482 = extract<55:48>(v2048)
  t483 = extract<47:40>(v2048)
  t484 = extract<39:32>(v2048)
  t485 = extract<31:24>(v2048)
  t486 = extract<23:16>(v2048)
  t487 = extract<15:8>(v2048)
  t488 = extract<63:56>(v2050)
  t489 = extract<55:48>(v2050)
  t490 = extract<47:40>(v2050)
  t491 = extract<39:32>(v2050)
  t492 = extract<31:24>(v2050)
  t493 = extract<23:16>(v2050)
  t494 = extract<15:8>(v2050)
  t495 = extract<63:56>(v2054)
  t496 = extract<55:48>(v2054)
  t497 = extract<47:40>(v2054)
  t498 = extract<39:32>(v2054)
  t499 = extract<31:24>(v2054)
  t500 = extract<23:16>(v2054)
  t501 = extract<15:8>(v2054)
  t502 = extract<63:56>(v2058)
  t503 = extract<55:48>(v2058)
  t504 = extract<47:40>(v2058)
  t505 = extract<39:32>(v2058)
  t506 = extract<31:24>(v2058)
  t507 = extract<23:16>(v2058)
  t508 = extract<15:8>(v2058)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2051)
  t517 = extract<55:48>(v2051)
  t518 = extract<47:40>(v2051)
  t519 = extract<39:32>(v2051)
  t520 = extract<31:24>(v2051)
  t521 = extract<23:16>(v2051)
  t522 = extract<15:8>(v2051)
  t523 = extract<63:56>(v2053)
  t524 = extract<55:48>(v2053)
  t525 = extract<47:40>(v2053)
  t526 = extract<39:32>(v2053)
  t527 = extract<31:24>(v2053)
  t528 = extract<23:16>(v2053)
  t529 = extract<15:8>(v2053)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2057)
  t538 = extract<55:48>(v2057)
  t539 = extract<47:40>(v2057)
  t540 = extract<39:32>(v2057)
  t541 = extract<31:24>(v2057)
  t542 = extract<23:16>(v2057)
  t543 = extract<15:8>(v2057)
  t544 = extract<63:56>(v2403)
  t545 = extract<55:48>(v2403)
  t546 = extract<47:40>(v2403)
  t547 = extract<39:32>(v2403)
  t548 = extract<31:24>(v2403)
  t549 = extract<23:16>(v2403)
  t550 = extract<15:8>(v2403)
  t551 = extract<63:56>(v2059)
  t552 = extract<55:48>(v2059)
  t553 = extract<47:40>(v2059)
  t554 = extract<39:32>(v2059)
  t555 = extract<31:24>(v2059)
  t556 = extract<23:16>(v2059)
  t557 = extract<15:8>(v2059)
  t558 = extract<63:56>(v2049)
  t559 = extract<55:48>(v2049)
  t560 = extract<47:40>(v2049)
  t561 = extract<39:32>(v2049)
  t562 = extract<31:24>(v2049)
  t563 = extract<23:16>(v2049)
  t564 = extract<15:8>(v2049)
  t565 = extract<63:56>(v2831)
  t566 = extract<55:48>(v2831)
  t567 = extract<47:40>(v2831)
  t568 = extract<39:32>(v2831)
  t569 = extract<31:24>(v2831)
  t570 = extract<23:16>(v2831)
  t571 = extract<15:8>(v2831)
  t572 = extract<63:56>(v2844)
  t573 = extract<55:48>(v2844)
  t574 = extract<47:40>(v2844)
  t575 = extract<39:32>(v2844)
  t576 = extract<31:24>(v2844)
  t577 = extract<23:16>(v2844)
  t578 = extract<15:8>(v2844)
  t579 = extract<63:56>(v2857)
  t580 = extract<55:48>(v2857)
  t581 = extract<47:40>(v2857)
  t582 = extract<39:32>(v2857)
  t583 = extract<31:24>(v2857)
  t584 = extract<23:16>(v2857)
  t585 = extract<15:8>(v2857)
  t586 = extract<63:56>(v2934)
  t587 = extract<55:48>(v2934)
  t588 = extract<47:40>(v2934)
  t589 = extract<39:32>(v2934)
  t590 = extract<31:24>(v2934)
  t591 = extract<23:16>(v2934)
  t592 = extract<15:8>(v2934)
  t593 = extract<63:56>(v2980)
  t594 = extract<55:48>(v2980)
  t595 = extract<47:40>(v2980)
  t596 = extract<39:32>(v2980)
  t597 = extract<31:24>(v2980)
  t598 = extract<23:16>(v2980)
  t599 = extract<15:8>(v2980)
  t600 = extract<63:56>(v3006)
  t601 = extract<55:48>(v3006)
  t602 = extract<47:40>(v3006)
  t603 = extract<39:32>(v3006)
  t604 = extract<31:24>(v3006)
  t605 = extract<23:16>(v3006)
  t606 = extract<15:8>(v3006)
  t607 = extract<63:56>(v3019)
  t608 = extract<55:48>(v3019)
  t609 = extract<47:40>(v3019)
  t610 = extract<39:32>(v3019)
  t611 = extract<31:24>(v3019)
  t612 = extract<23:16>(v3019)
  t613 = extract<15:8>(v3019)
  t614 = extract<63:56>(v3032)
  t615 = extract<55:48>(v3032)
  t616 = extract<47:40>(v3032)
  t617 = extract<39:32>(v3032)
  t618 = extract<31:24>(v3032)
  t619 = extract<23:16>(v3032)
  t620 = extract<15:8>(v3032)
  t621 = extract<63:56>(v3045)
  t622 = extract<55:48>(v3045)
  t623 = extract<47:40>(v3045)
  t624 = extract<39:32>(v3045)
  t625 = extract<31:24>(v3045)
  t626 = extract<23:16>(v3045)
  t627 = extract<15:8>(v3045)
  t628 = extract<63:56>(v4037)
  t629 = extract<55:48>(v4037)
  t630 = extract<47:40>(v4037)
  t631 = extract<39:32>(v4037)
  t632 = extract<31:24>(v4037)
  t633 = extract<23:16>(v4037)
  t634 = extract<15:8>(v4037)
  t635 = extract<63:56>(v4082)
  t636 = extract<55:48>(v4082)
  t637 = extract<47:40>(v4082)
  t638 = extract<39:32>(v4082)
  t639 = extract<31:24>(v4082)
  t640 = extract<23:16>(v4082)
  t641 = extract<15:8>(v4082)
  t642 = extract<63:56>(v4282)
  t643 = extract<55:48>(v4282)
  t644 = extract<47:40>(v4282)
  t645 = extract<39:32>(v4282)
  t646 = extract<31:24>(v4282)
  t647 = extract<23:16>(v4282)
  t648 = extract<15:8>(v4282)
  t649 = extract<63:56>(v4360)
  t650 = extract<55:48>(v4360)
  t651 = extract<47:40>(v4360)
  t652 = extract<39:32>(v4360)
  t653 = extract<31:24>(v4360)
  t654 = extract<23:16>(v4360)
  t655 = extract<15:8>(v4360)
  t656 = (extract<31:0>(v4380) & extract<31:0>(v4300))
  t657 = extract<63:56>(v4434)
  t658 = extract<55:48>(v4434)
  t659 = extract<47:40>(v4434)
  t660 = extract<39:32>(v4434)
  t661 = extract<31:24>(v4434)
  t662 = extract<23:16>(v4434)
  t663 = extract<15:8>(v4434)
  t664 = extract<63:56>(v4383)
  t665 = extract<55:48>(v4383)
  t666 = extract<47:40>(v4383)
  t667 = extract<39:32>(v4383)
  t668 = extract<31:24>(v4382)
  t669 = extract<23:16>(v4382)
  t670 = extract<15:8>(v4382)
  t671 = extract<63:56>(v5324)
  t672 = extract<55:48>(v5324)
  t673 = extract<47:40>(v5324)
  t674 = extract<39:32>(v5324)
  t675 = extract<31:24>(v5324)
  t676 = extract<23:16>(v5324)
  t677 = extract<15:8>(v5324)
  t678 = extract<63:56>(v5762)
  t679 = extract<55:48>(v5762)
  t680 = extract<47:40>(v5762)
  t681 = extract<39:32>(v5762)
  t682 = extract<31:24>(v5762)
  t683 = extract<23:16>(v5762)
  t684 = extract<15:8>(v5762)
  t685 = extract<63:56>(v5944)
  t686 = extract<55:48>(v5944)
  t687 = extract<47:40>(v5944)
  t688 = extract<39:32>(v5944)
  t689 = extract<31:24>(v5944)
  t690 = extract<23:16>(v5944)
  t691 = extract<15:8>(v5944)
  t692 = extract<63:56>(v6024)
  t693 = extract<55:48>(v6024)
  t694 = extract<47:40>(v6024)
  t695 = extract<39:32>(v6024)
  t696 = extract<31:24>(v6024)
  t697 = extract<23:16>(v6024)
  t698 = extract<15:8>(v6024)
  t699 = (extract<31:0>(v6044) & extract<31:0>(v5962))
  t700 = (v6046 | v4382)
  t701 = extract<63:56>(v6055)
  t702 = extract<55:48>(v6055)
  t703 = extract<47:40>(v6055)
  t704 = extract<39:32>(v6055)
  t705 = extract<31:24>(v6054)
  t706 = extract<23:16>(v6054)
  t707 = extract<15:8>(v6054)
  t708 = (extract<31:0>(v6387) & 0x1)
  t709 = extract<63:56>(v6390)
  t710 = extract<55:48>(v6390)
  t711 = extract<47:40>(v6390)
  t712 = extract<39:32>(v6390)
  t713 = extract<31:24>(v6389)
  t714 = extract<23:16>(v6389)
  t715 = extract<15:8>(v6389)
  t716 = extract<63:56>(v6461)
  t717 = extract<55:48>(v6461)
  t718 = extract<47:40>(v6461)
  t719 = extract<39:32>(v6461)
  t720 = extract<31:24>(v6461)
  t721 = extract<23:16>(v6461)
  t722 = extract<15:8>(v6461)
  t723 = extract<63:56>(v7440)
  t724 = extract<55:48>(v7440)
  t725 = extract<47:40>(v7440)
  t726 = extract<39:32>(v7440)
  t727 = extract<31:24>(v7440)
  t728 = extract<23:16>(v7440)
  t729 = extract<15:8>(v7440)
  t730 = (extract<31:0>(v7585) & 0x3bd05da)
  t731 = (v7531 - v7524)
  t732 = (extract<31:0>(v7615) | v7592)
  t733 = (v7524 - v7487)
  t734 = (extract<31:0>(v7578) + zext<?>(v7627))
  t735 = (v7633 - v7617)
  t736 = (v7642 + 0x1de82ed)
  t737 = (extract<31:0>(v7865) & 0x73f0c1)
  t738 = (v7847 - v7831)
  t739 = (extract<31:0>(v7856) + zext<?>(v7882))
  t740 = (v7847 - v7897)
  t741 = (v7888 - (v7872 + zext<?>(v7906)))
  t742 = (v7912 + 0x139f860)
  t743 = extract<63:56>(v8127)
  t744 = extract<55:48>(v8127)
  t745 = extract<47:40>(v8127)
  t746 = extract<39:32>(v8127)
  t747 = extract<31:24>(v8127)
  t748 = extract<23:16>(v8127)
  t749 = extract<15:8>(v8127)
  t750 = extract<63:56>(v8195)
  t751 = extract<55:48>(v8195)
  t752 = extract<47:40>(v8195)
  t753 = extract<39:32>(v8195)
  t754 = extract<31:24>(v8195)
  t755 = extract<23:16>(v8195)
  t756 = extract<15:8>(v8195)
  t757 = (v8394 - v8385)
  t758 = ((extract<31:0>(v8410) + 0xff) + zext<?>(v8419))
  t759 = extract<63:56>(v8490)
  t760 = extract<55:48>(v8490)
  t761 = extract<47:40>(v8490)
  t762 = extract<39:32>(v8490)
  t763 = extract<31:24>(v8490)
  t764 = extract<23:16>(v8490)
  t765 = extract<15:8>(v8490)
  t766 = extract<63:56>(v7804)
  t767 = extract<55:48>(v7804)
  t768 = extract<47:40>(v7804)
  t769 = extract<39:32>(v7804)
  t770 = extract<31:24>(v7804)
  t771 = extract<23:16>(v7804)
  t772 = extract<15:8>(v7804)
  t773 = extract<63:56>(v8514)
  t774 = extract<55:48>(v8514)
  t775 = extract<47:40>(v8514)
  t776 = extract<39:32>(v8514)
  t777 = extract<31:24>(v8514)
  t778 = extract<23:16>(v8514)
  t779 = extract<15:8>(v8514)
  t780 = extract<63:56>(v8261)
  t781 = extract<55:48>(v8261)
  t782 = extract<47:40>(v8261)
  t783 = extract<39:32>(v8261)
  t784 = extract<31:24>(v8261)
  t785 = extract<23:16>(v8261)
  t786 = extract<15:8>(v8261)
  t787 = extract<63:56>(v8371)
  t788 = extract<55:48>(v8371)
  t789 = extract<47:40>(v8371)
  t790 = extract<39:32>(v8371)
  t791 = extract<31:24>(v8371)
  t792 = extract<23:16>(v8371)
  t793 = extract<15:8>(v8371)
  t794 = (extract<31:0>(v8551) & extract<31:0>(v8470))
  t795 = extract<63:56>(v8602)
  t796 = extract<55:48>(v8602)
  t797 = extract<47:40>(v8602)
  t798 = extract<39:32>(v8602)
  t799 = extract<31:24>(v8602)
  t800 = extract<23:16>(v8602)
  t801 = extract<15:8>(v8602)
  t802 = extract<31:0>(v8625)
  t803 = (v8634 | 0x1ff)
  t804 = (v8647 - v8383)
  t805 = (extract<31:0>(v8669) + extract<31:0>(v8625))
  t806 = (v8647 - v8682)
  t807 = (v8671 - (v8637 + zext<?>(v8691)))
  t808 = (v8697 + 0x1ff)
  t809 = extract<63:56>(v8879)
  t810 = extract<55:48>(v8879)
  t811 = extract<47:40>(v8879)
  t812 = extract<39:32>(v8879)
  t813 = extract<31:24>(v8879)
  t814 = extract<23:16>(v8879)
  t815 = extract<15:8>(v8879)
  t816 = (v8930 - v8921)
  t817 = ((extract<31:0>(v8937) + 0xff) + zext<?>(v8946))
  t818 = extract<63:56>(v9175)
  t819 = extract<55:48>(v9175)
  t820 = extract<47:40>(v9175)
  t821 = extract<39:32>(v9175)
  t822 = extract<31:24>(v9175)
  t823 = extract<23:16>(v9175)
  t824 = extract<15:8>(v9175)
  t825 = extract<63:56>(v9226)
  t826 = extract<55:48>(v9226)
  t827 = extract<47:40>(v9226)
  t828 = extract<39:32>(v9226)
  t829 = extract<31:24>(v9226)
  t830 = extract<23:16>(v9226)
  t831 = extract<15:8>(v9226)
  t832 = extract<63:56>(v9334)
  t833 = extract<55:48>(v9334)
  t834 = extract<47:40>(v9334)
  t835 = extract<39:32>(v9334)
  t836 = extract<31:24>(v9334)
  t837 = extract<23:16>(v9334)
  t838 = extract<15:8>(v9334)
  t839 = extract<63:56>(v9412)
  t840 = extract<55:48>(v9412)
  t841 = extract<47:40>(v9412)
  t842 = extract<39:32>(v9412)
  t843 = extract<31:24>(v9412)
  t844 = extract<23:16>(v9412)
  t845 = extract<15:8>(v9412)
  t846 = extract<63:56>(v9445)
  t847 = extract<55:48>(v9445)
  t848 = extract<47:40>(v9445)
  t849 = extract<39:32>(v9445)
  t850 = extract<31:24>(v9445)
  t851 = extract<23:16>(v9445)
  t852 = extract<15:8>(v9445)
  t853 = extract<63:56>(v9579)
  t854 = extract<55:48>(v9579)
  t855 = extract<47:40>(v9579)
  t856 = extract<39:32>(v9579)
  t857 = extract<31:24>(v9579)
  t858 = extract<23:16>(v9579)
  t859 = extract<15:8>(v9579)
  t860 = extract<63:56>(v9722)
  t861 = extract<55:48>(v9722)
  t862 = extract<47:40>(v9722)
  t863 = extract<39:32>(v9722)
  t864 = extract<31:24>(v9722)
  t865 = extract<23:16>(v9722)
  t866 = extract<15:8>(v9722)
  t867 = extract<63:56>(v9806)
  t868 = extract<55:48>(v9806)
  t869 = extract<47:40>(v9806)
  t870 = extract<39:32>(v9806)
  t871 = extract<31:24>(v9806)
  t872 = extract<23:16>(v9806)
  t873 = extract<15:8>(v9806)
  t874 = extract<63:56>(v10007)
  t875 = extract<55:48>(v10007)
  t876 = extract<47:40>(v10007)
  t877 = extract<39:32>(v10007)
  t878 = extract<31:24>(v10007)
  t879 = extract<23:16>(v10007)
  t880 = extract<15:8>(v10007)
  t881 = extract<63:56>(v10044)
  t882 = extract<55:48>(v10044)
  t883 = extract<47:40>(v10044)
  t884 = extract<39:32>(v10044)
  t885 = extract<31:24>(v10044)
  t886 = extract<23:16>(v10044)
  t887 = extract<15:8>(v10044)
  t888 = extract<63:56>(v10099)
  t889 = extract<55:48>(v10099)
  t890 = extract<47:40>(v10099)
  t891 = extract<39:32>(v10099)
  t892 = extract<31:24>(v10099)
  t893 = extract<23:16>(v10099)
  t894 = extract<15:8>(v10099)
  t895 = extract<63:56>(v10262)
  t896 = extract<55:48>(v10262)
  t897 = extract<47:40>(v10262)
  t898 = extract<39:32>(v10262)
  t899 = extract<31:24>(v10262)
  t900 = extract<23:16>(v10262)
  t901 = extract<15:8>(v10262)
  t902 = extract<63:56>(v10238)
  t903 = extract<55:48>(v10238)
  t904 = extract<47:40>(v10238)
  t905 = extract<39:32>(v10238)
  t906 = extract<31:24>(v10238)
  t907 = extract<23:16>(v10238)
  t908 = extract<15:8>(v10238)
  t909 = extract<63:56>(v10260)
  t910 = extract<55:48>(v10260)
  t911 = extract<47:40>(v10260)
  t912 = extract<39:32>(v10260)
  t913 = extract<31:24>(v10260)
  t914 = extract<23:16>(v10260)
  t915 = extract<15:8>(v10260)
  t916 = extract<63:56>(v10246)
  t917 = extract<55:48>(v10246)
  t918 = extract<47:40>(v10246)
  t919 = extract<39:32>(v10246)
  t920 = extract<31:24>(v10246)
  t921 = extract<23:16>(v10246)
  t922 = extract<15:8>(v10246)
  t923 = extract<63:56>(v10278)
  t924 = extract<55:48>(v10278)
  t925 = extract<47:40>(v10278)
  t926 = extract<39:32>(v10278)
  t927 = extract<31:24>(v10278)
  t928 = extract<23:16>(v10278)
  t929 = extract<15:8>(v10278)
  t930 = extract<63:56>(v10268)
  t931 = extract<55:48>(v10268)
  t932 = extract<47:40>(v10268)
  t933 = extract<39:32>(v10268)
  t934 = extract<31:24>(v10268)
  t935 = extract<23:16>(v10268)
  t936 = extract<15:8>(v10268)
  t937 = extract<63:56>(v10276)
  t938 = extract<55:48>(v10276)
  t939 = extract<47:40>(v10276)
  t940 = extract<39:32>(v10276)
  t941 = extract<31:24>(v10276)
  t942 = extract<23:16>(v10276)
  t943 = extract<15:8>(v10276)
  t944 = extract<31:0>(v10282)
  t945 = extract<7:0>(v10565)
  t946 = (0x2 * extract<7:0>(v10565))
  t947 = (0x3 * extract<7:0>(v10565))
  t948 = (0x4 * extract<7:0>(v10565))
  t949 = (0x5 * extract<7:0>(v10565))
  t950 = (0x6 * extract<7:0>(v10565))
  t951 = (0x7 * extract<7:0>(v10565))
  t952 = (0x8 * extract<7:0>(v10565))
  t953 = (0x9 * extract<7:0>(v10565))
  t954 = (0xa * extract<7:0>(v10565))
  t955 = (0xb * extract<7:0>(v10565))
  t956 = (0xc * extract<7:0>(v10565))
  t957 = (0xd * extract<7:0>(v10565))
  t958 = (0xe * extract<7:0>(v10565))
  t959 = (0xf * extract<7:0>(v10565))
  t960 = (0x10 * extract<7:0>(v10565))
  t961 = (0x11 * extract<7:0>(v10565))
  t962 = (0x12 * extract<7:0>(v10565))
  t963 = (0x13 * extract<7:0>(v10565))
  t964 = (0x14 * extract<7:0>(v10565))
  t965 = (0x15 * extract<7:0>(v10565))
  t966 = (0x16 * extract<7:0>(v10565))
  t967 = (0x17 * extract<7:0>(v10565))
  t968 = (0x18 * extract<7:0>(v10565))
  t969 = (0x19 * extract<7:0>(v10565))
  t970 = (0x1a * extract<7:0>(v10565))
  t971 = (0x1b * extract<7:0>(v10565))
  t972 = (0x1c * extract<7:0>(v10565))
  t973 = (0x1d * extract<7:0>(v10565))
  t974 = (0x1e * extract<7:0>(v10565))
  t975 = (0x1f * extract<7:0>(v10565))
  t976 = (0x20 * extract<7:0>(v10565))
  t977 = (0x21 * extract<7:0>(v10565))
  t978 = (0x22 * extract<7:0>(v10565))
  t979 = (0x23 * extract<7:0>(v10565))
  t980 = (0x24 * extract<7:0>(v10565))
  t981 = (0x25 * extract<7:0>(v10565))
  t982 = (0x26 * extract<7:0>(v10565))
  t983 = (0x27 * extract<7:0>(v10565))
  t984 = (0x28 * extract<7:0>(v10565))
  t985 = (0x29 * extract<7:0>(v10565))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a80784: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a77e02: mov rbp, rsp
    rbp = v2783;

    // 0x141a77e0c: mov r10, r12
    r10 = v2673;

    // 0x141a77e16: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a77e21: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a77e2a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a77e33: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141a77e3c: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141a77e44: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141a77e77: mov rcx, rdx
    rcx = v2904;

    // 0x141a77e7a: mov r15, rdx
    r15 = v2904;

    // 0x141a77e8d: mov rdi, qword ptr [r10 + 0x88]
    rdi = v2058;

    // 0x141a77e9b: imul rdx, r12
    rdx = v2926;

    // 0x141a77ea5: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x141a77eb0: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x141a77ebe: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v2406;

    // 0x141a77ec9: mov rdx, qword ptr [r10 + 0x100]
    rdx = v2055;

    // 0x141a77ed7: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x141a77ee5: mov rsi, qword ptr [r10 + 0x158]
    rsi = v2059;

    // 0x141a77ef3: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x141a77f01: mov rcx, qword ptr [r10 + 0x198]
    rcx = v2729;

    // 0x141a77f2a: mov rcx, r15
    rcx = v2914;

    // 0x141a77f3d: imul rdx, r12
    rdx = v3105;

    // 0x141a77f62: mov rcx, r15
    rcx = v2914;

    // 0x141a77f75: imul rdx, r12
    rdx = v3167;

    // 0x141a77f9a: mov rcx, r15
    rcx = v2914;

    // 0x141a77fad: imul rdx, r12
    rdx = v3229;

    // 0x141a77fb4: mov r10, r13
    r10 = v2870;

    // 0x141a77fd5: mov rsi, r15
    rsi = v2914;

    // 0x141a77fdc: mov rax, r15
    rax = v2914;

    // 0x141a77fef: imul rdx, r12
    rdx = v3306;

    // 0x141a78016: mov rdi, rsi
    rdi = v3353;

    // 0x141a78019: imul rdi, r12
    rdi = v3361;

    // 0x141a78077: imul r8, r13
    r8 = v3451;

    // 0x141a78093: mov r9, r10
    r9 = v3249;

    // 0x141a780d8: mov rax, r9
    rax = v3498;

    // 0x141a780e2: mov r9, r10
    r9 = v3568;

    // 0x141a780e5: mov r15, r10
    r15 = v3568;

    // 0x141a7810c: imul r10, r13
    r10 = v3614;

    // 0x141a78113: mov r10, rbx
    r10 = v3480;

    // 0x141a7813c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2967;

    // 0x141a78140: mov r9, rbx
    r9 = v3690;

    // 0x141a78160: imul rsi, r12
    rsi = v3739;

    // 0x141a7817e: imul r8, r13
    r8 = v3769;

    // 0x141a7818c: mov rdi, rdx
    rdi = v3802;

    // 0x141a781a9: mov r15, rbx
    r15 = v3690;

    // 0x141a781b3: add rsi, r9
    rsi = v3859;

    // 0x141a781de: imul r8, r12
    r8 = v3909;

    // 0x141a781f2: imul rax, r13
    rax = v3939;

    // 0x141a7821b: mov r13, r11
    r13 = v2872;

    // 0x141a7822e: imul rsi, r12
    rsi = v4001;

    // 0x141a78242: mov rcx, qword ptr [rcx + rax]
    rcx = v3019;

    // 0x141a78250: mov rsi, rcx
    rsi = v4031;

    // 0x141a78253: mov rdx, rcx
    rdx = v4031;

    // 0x141a78256: xor rsi, rax
    rsi = t1;

    // 0x141a78259: imul rsi, rax
    rsi = t2;

    // 0x141a7825d: mov rcx, rsi
    rcx = v4046;

    // 0x141a78260: shr rcx, 0x3c
    rcx = t3;

    // 0x141a78264: mov r11, rsi
    r11 = v4046;

    // 0x141a78267: shr r11, 0x20
    r11 = t4;

    // 0x141a7826b: shr r11, cl
    r11 = t5;

    // 0x141a7826e: xor r11, rsi
    r11 = t6;

    // 0x141a78271: imul r11, rax
    r11 = t7;

    // 0x141a7827f: mov rdi, rdx
    rdi = v4037;

    // 0x141a78282: xor rdi, rsi
    rdi = t8;

    // 0x141a78285: imul rdi, rsi
    rdi = t9;

    // 0x141a78289: mov rcx, rdi
    rcx = v4097;

    // 0x141a7828c: shr rcx, 0x3c
    rcx = t10;

    // 0x141a78290: mov rax, rdi
    rax = v4097;

    // 0x141a78293: shr rax, 0x20
    rax = t11;

    // 0x141a78297: shr rax, cl
    rax = t12;

    // 0x141a7829a: xor rax, rdi
    rax = t13;

    // 0x141a7829d: imul rax, rsi
    rax = t14;

    // 0x141a782a1: xor rax, r11
    rax = t15;

    // 0x141a782ae: mov rdi, rdx
    rdi = v4037;

    // 0x141a782b1: mov r9, rdx
    r9 = v4037;

    // 0x141a782bb: xor rdi, rsi
    rdi = t16;

    // 0x141a782be: imul rdi, rsi
    rdi = t17;

    // 0x141a782c2: mov rcx, rdi
    rcx = v4168;

    // 0x141a782c5: shr rcx, 0x3c
    rcx = t18;

    // 0x141a782c9: mov r8, rdi
    r8 = v4168;

    // 0x141a782cc: shr r8, 0x20
    r8 = t19;

    // 0x141a782d0: shr r8, cl
    r8 = t20;

    // 0x141a782dd: xor rcx, rax
    rcx = t21;

    // 0x141a782e0: xor r8, rdi
    r8 = t22;

    // 0x141a782e3: imul r8, rsi
    r8 = t23;

    // 0x141a782e7: xor r8, r11
    r8 = t24;

    // 0x141a782f8: xor rdx, r8
    rdx = t25;

    // 0x141a7830f: mov rdi, rax
    rdi = v4253;

    // 0x141a78324: or rdx, rcx
    rdx = t26;

    // 0x141a7832e: sete bl
    rbx = t27;

    // 0x141a7833b: xor r9, r8
    r9 = t28;

    // 0x141a7833e: imul r9, r8
    r9 = t29;

    // 0x141a78342: mov rcx, r9
    rcx = v4311;

    // 0x141a78345: shr rcx, 0x3c
    rcx = t30;

    // 0x141a78349: mov r10, r9
    r10 = v4311;

    // 0x141a7834c: shr r10, 0x20
    r10 = t31;

    // 0x141a78350: shr r10, cl
    r10 = t32;

    // 0x141a78353: xor r10, r9
    r10 = t33;

    // 0x141a78356: imul r10, r8
    r10 = t34;

    // 0x141a7835a: xor r10, r11
    r10 = t35;

    // 0x141a78367: xor rcx, r10
    rcx = t36;

    // 0x141a78376: sete dl
    rdx = t37;

    // 0x141a78379: and edx, ebx
    rdx = t38;

    // 0x141a7837f: imul rcx, rdx
    rcx = t39;

    // 0x141a78383: mov r8, qword ptr [rbp - 0x28]
    r8 = v3802;

    // 0x141a7838a: sub rsi, rcx
    rsi = t40;

    // 0x141a78390: add r14, rcx
    r14 = t41;

    // 0x141a78393: imul rsi, r12
    rsi = v4406;

    // 0x141a78397: add r14, rsi
    r14 = t42;

    // 0x141a783be: imul rdi, rdx
    rdi = t43;

    // 0x141a783c2: mov r9, rdx
    r9 = v4383;

    // 0x141a783c9: lea rsi, [r10 + rdi]
    rsi = t44;

    // 0x141a783cd: mov rdx, r8
    rdx = v4396;

    // 0x141a783d0: sub rdx, rsi
    rdx = t45;

    // 0x141a783d3: add rdx, rcx
    rdx = t46;

    // 0x141a783e3: sub rcx, rsi
    rcx = t47;

    // 0x141a783e6: mov rsi, rdx
    rsi = v4509;

    // 0x141a783e9: imul rsi, r12
    rsi = v4534;

    // 0x141a783f1: sub rcx, rsi
    rcx = t48;

    // 0x141a783fe: add r8, rcx
    r8 = t49;

    // 0x141a78404: add r10, rdi
    r10 = t50;

    // 0x141a78407: mov rcx, rdx
    rcx = v4509;

    // 0x141a7840a: sub rcx, rsi
    rcx = t51;

    // 0x141a7840d: add r10, rsi
    r10 = t52;

    // 0x141a78410: mov r15, qword ptr [rbp - 0x30]
    r15 = v3398;

    // 0x141a78414: imul r8, r15
    r8 = v4561;

    // 0x141a78418: sub rcx, r8
    rcx = t53;

    // 0x141a7841b: add r10, r8
    r10 = t54;

    // 0x141a7841e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3480;

    // 0x141a78426: add r10, rcx
    r10 = v4617;

    // 0x141a78436: mov rbx, qword ptr [rbp - 8]
    rbx = v2914;

    // 0x141a7843a: mov rcx, rbx
    rcx = v4648;

    // 0x141a78452: mov r8, rdx
    r8 = v4625;

    // 0x141a7845c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3498;

    // 0x141a78466: add rdi, rcx
    rdi = v4689;

    // 0x141a78470: mov rdi, rdx
    rdi = v4687;

    // 0x141a7847b: imul rax, r9
    rax = t55;

    // 0x141a7848c: sub rdx, rax
    rdx = t56;

    // 0x141a78499: add r14, rdx
    r14 = t57;

    // 0x141a7849c: imul r14, r12
    r14 = v4759;

    // 0x141a784a0: add r14, rax
    r14 = t58;

    // 0x141a784b7: sub rax, r14
    rax = t59;

    // 0x141a784c4: add rdx, rax
    rdx = t60;

    // 0x141a784c7: imul rdx, r15
    rdx = v4809;

    // 0x141a784cb: mov rax, rbx
    rax = v4648;

    // 0x141a784ce: sub rax, r14
    rax = t61;

    // 0x141a784d1: sub rax, rdx
    rax = t62;

    // 0x141a784d4: add rax, rcx
    rax = t63;

    // 0x141a784d7: mov rcx, rax
    rcx = v4839;

    // 0x141a784da: add r14, rdi
    r14 = t64;

    // 0x141a784dd: add r14, rdx
    r14 = t65;

    // 0x141a784e5: mov r11, qword ptr [rbp - 0x58]
    r11 = v2993;

    // 0x141a784e9: mov rdi, r11
    rdi = v4867;

    // 0x141a78516: mov rcx, r12
    rcx = v4927;

    // 0x141a78528: add rcx, rax
    rcx = v4940;

    // 0x141a78532: mov rax, r9
    rax = v4963;

    // 0x141a78539: add rax, rcx
    rax = v4955;

    // 0x141a7857e: mov r8, rax
    r8 = v4976;

    // 0x141a78590: mov rcx, rax
    rcx = v4976;

    // 0x141a785d5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2993;

    // 0x141a785fc: mov rsi, r15
    rsi = v5004;

    // 0x141a78605: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4986;

    // 0x141a78621: mov r9, qword ptr [rbp - 0x88]
    r9 = v4434;

    // 0x141a78628: mov rdx, qword ptr [rdx + r9]
    rdx = v3019;

    // 0x141a7867b: mov r11, qword ptr [rbp - 0x28]
    r11 = v4697;

    // 0x141a786b6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3694;

    // 0x141a786ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4909;

    // 0x141a786d1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2900;

    // 0x141a786d5: imul rax, rbx
    rax = v5561;

    // 0x141a786e3: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3989;

    // 0x141a78700: mov rcx, rsi
    rcx = v5541;

    // 0x141a78717: mov r15, qword ptr [rbp - 0x30]
    r15 = v3398;

    // 0x141a7871b: imul rdx, r15
    rdx = v5604;

    // 0x141a78722: mov rcx, qword ptr [rbp - 8]
    rcx = v4892;

    // 0x141a78738: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4037;

    // 0x141a7873f: xor rdx, rax
    rdx = t66;

    // 0x141a78742: imul rdx, rax
    rdx = t67;

    // 0x141a78746: mov rcx, rdx
    rcx = v5678;

    // 0x141a78749: shr rcx, 0x3c
    rcx = t68;

    // 0x141a7874d: mov rsi, rdx
    rsi = v5678;

    // 0x141a78750: shr rsi, 0x20
    rsi = t69;

    // 0x141a78754: shr rsi, cl
    rsi = t70;

    // 0x141a78757: xor rsi, rdx
    rsi = t71;

    // 0x141a7875a: mov r9, rsi
    r9 = v5707;

    // 0x141a78767: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x141a7876b: mov rdi, r8
    rdi = v5718;

    // 0x141a7876e: xor rdi, rsi
    rdi = t72;

    // 0x141a78771: imul rdi, rsi
    rdi = t73;

    // 0x141a78775: mov rcx, rdi
    rcx = v5729;

    // 0x141a78778: shr rcx, 0x3c
    rcx = t74;

    // 0x141a7877c: mov rdx, rdi
    rdx = v5729;

    // 0x141a7877f: shr rdx, 0x20
    rdx = t75;

    // 0x141a78783: shr rdx, cl
    rdx = t76;

    // 0x141a78786: imul r9, rax
    r9 = t77;

    // 0x141a7878a: xor r9, qword ptr [rbp - 0x10]
    r9 = t78;

    // 0x141a78795: xor rdx, rdi
    rdx = t79;

    // 0x141a78798: imul rdx, rsi
    rdx = t80;

    // 0x141a787a6: mov rdi, r8
    rdi = v5718;

    // 0x141a787a9: xor rdi, rsi
    rdi = t81;

    // 0x141a787ac: imul rdi, rsi
    rdi = t82;

    // 0x141a787b0: mov rcx, rdi
    rcx = v5802;

    // 0x141a787b3: shr rcx, 0x3c
    rcx = t83;

    // 0x141a787b7: mov rax, rdi
    rax = v5802;

    // 0x141a787ba: shr rax, 0x20
    rax = t84;

    // 0x141a787be: shr rax, cl
    rax = t85;

    // 0x141a787c1: xor rax, rdi
    rax = t86;

    // 0x141a787c4: imul rax, rsi
    rax = t87;

    // 0x141a787c8: xor rax, rdx
    rax = t88;

    // 0x141a787d5: mov rdi, r8
    rdi = v5718;

    // 0x141a787d8: mov r10, r8
    r10 = v5718;

    // 0x141a787db: xor rdi, rsi
    rdi = t89;

    // 0x141a787de: imul rdi, rsi
    rdi = t90;

    // 0x141a787e2: mov rcx, rdi
    rcx = v5862;

    // 0x141a787e5: shr rcx, 0x3c
    rcx = t91;

    // 0x141a787e9: mov r8, rdi
    r8 = v5862;

    // 0x141a787ec: shr r8, 0x20
    r8 = t92;

    // 0x141a787f0: shr r8, cl
    r8 = t93;

    // 0x141a787fd: xor rcx, rax
    rcx = t94;

    // 0x141a78800: xor r8, rdi
    r8 = t95;

    // 0x141a78803: imul r8, rsi
    r8 = t96;

    // 0x141a78807: xor r8, rdx
    r8 = t97;

    // 0x141a78814: xor rdi, r8
    rdi = t98;

    // 0x141a78821: add rax, r9
    rax = t99;

    // 0x141a78826: or rdi, rcx
    rdi = t100;

    // 0x141a78830: sete sil
    rsi = t101;

    // 0x141a7883e: mov r8, r10
    r8 = v5853;

    // 0x141a78841: xor r8, rdi
    r8 = t102;

    // 0x141a78844: imul r8, rdi
    r8 = t103;

    // 0x141a78848: mov rcx, r8
    rcx = v5975;

    // 0x141a7884b: shr rcx, 0x3c
    rcx = t104;

    // 0x141a7884f: mov r10, r8
    r10 = v5975;

    // 0x141a78852: shr r10, 0x20
    r10 = t105;

    // 0x141a78856: shr r10, cl
    r10 = t106;

    // 0x141a78859: xor r10, r8
    r10 = t107;

    // 0x141a7885c: imul r10, rdi
    r10 = t108;

    // 0x141a78860: xor r10, rdx
    r10 = t109;

    // 0x141a7886d: xor rcx, r10
    rcx = t110;

    // 0x141a7887c: sete cl
    rcx = t111;

    // 0x141a7887f: and ecx, esi
    rcx = t112;

    // 0x141a78881: or ecx, dword ptr [rbp - 0x48]
    rcx = t113;

    // 0x141a78884: mov r9, rcx
    r9 = v6055;

    // 0x141a78895: mov r12, qword ptr [rbp - 0x78]
    r12 = v2857;

    // 0x141a78899: mov r8, r12
    r8 = v6077;

    // 0x141a7889c: xor r8, rsi
    r8 = t114;

    // 0x141a7889f: imul r8, rsi
    r8 = t115;

    // 0x141a788a3: mov rcx, r8
    rcx = v6088;

    // 0x141a788a6: shr rcx, 0x3c
    rcx = t116;

    // 0x141a788aa: mov rdi, r8
    rdi = v6088;

    // 0x141a788ad: shr rdi, 0x20
    rdi = t117;

    // 0x141a788b1: shr rdi, cl
    rdi = t118;

    // 0x141a788be: mov r11, r12
    r11 = v6077;

    // 0x141a788c1: xor r11, r10
    r11 = t119;

    // 0x141a788c4: imul r11, r10
    r11 = t120;

    // 0x141a788c8: mov rcx, r11
    rcx = v6128;

    // 0x141a788cb: shr rcx, 0x3c
    rcx = t121;

    // 0x141a788cf: mov rdx, r11
    rdx = v6128;

    // 0x141a788d2: shr rdx, 0x20
    rdx = t122;

    // 0x141a788d6: shr rdx, cl
    rdx = t123;

    // 0x141a788d9: xor rdi, r8
    rdi = t124;

    // 0x141a788dc: imul rdi, rsi
    rdi = t125;

    // 0x141a788e0: xor rdx, r11
    rdx = t126;

    // 0x141a788e3: imul rdx, r10
    rdx = t127;

    // 0x141a788e7: xor rdi, rdx
    rdi = t128;

    // 0x141a788f4: xor rsi, rdi
    rsi = t129;

    // 0x141a78901: mov r8, r12
    r8 = v6077;

    // 0x141a78904: xor r8, rdi
    r8 = t130;

    // 0x141a78907: imul r8, rdi
    r8 = t131;

    // 0x141a7890b: mov rcx, r8
    rcx = v6206;

    // 0x141a7890e: shr rcx, 0x3c
    rcx = t132;

    // 0x141a78912: mov r10, r8
    r10 = v6206;

    // 0x141a78915: shr r10, 0x20
    r10 = t133;

    // 0x141a78919: shr r10, cl
    r10 = t134;

    // 0x141a7891c: xor r10, r8
    r10 = t135;

    // 0x141a7891f: imul r10, rdi
    r10 = t136;

    // 0x141a78923: xor r10, rdx
    r10 = t137;

    // 0x141a78930: xor r8, r10
    r8 = t138;

    // 0x141a7893d: mov r10, r12
    r10 = v6077;

    // 0x141a78940: xor r10, rdi
    r10 = t139;

    // 0x141a78943: imul r10, rdi
    r10 = t140;

    // 0x141a78947: mov rcx, r10
    rcx = v6273;

    // 0x141a7894a: shr rcx, 0x3c
    rcx = t141;

    // 0x141a7894e: mov r11, r10
    r11 = v6273;

    // 0x141a78951: shr r11, 0x20
    r11 = t142;

    // 0x141a78955: shr r11, cl
    r11 = t143;

    // 0x141a78958: or r8, rsi
    r8 = t144;

    // 0x141a7895b: xor r11, r10
    r11 = t145;

    // 0x141a7895e: imul r11, rdi
    r11 = t146;

    // 0x141a78962: xor r11, rdx
    r11 = t147;

    // 0x141a7896f: xor rcx, r11
    rcx = t148;

    // 0x141a78972: imul rax, r9
    rax = t149;

    // 0x141a78976: mov r11, r13
    r11 = v5577;

    // 0x141a7897c: mov r9, rbx
    r9 = v5569;

    // 0x141a78990: sub rdi, rax
    rdi = t150;

    // 0x141a78993: imul rdi, rsi
    rdi = v6366;

    // 0x141a78997: or rcx, r8
    rcx = t151;

    // 0x141a7899f: sete cl
    rcx = t152;

    // 0x141a789a2: and ecx, r9d
    rcx = t153;

    // 0x141a789a5: mov r10, rcx
    r10 = v6390;

    // 0x141a789b6: mov r8, r12
    r8 = v6077;

    // 0x141a789b9: xor r8, rsi
    r8 = t154;

    // 0x141a789bc: imul r8, rsi
    r8 = t155;

    // 0x141a789c0: mov rcx, r8
    rcx = v6421;

    // 0x141a789c3: shr rcx, 0x3c
    rcx = t156;

    // 0x141a789c7: mov r9, r8
    r9 = v6421;

    // 0x141a789ca: shr r9, 0x20
    r9 = t157;

    // 0x141a789ce: shr r9, cl
    r9 = t158;

    // 0x141a789d1: xor r9, r8
    r9 = t159;

    // 0x141a789d4: imul r9, rsi
    r9 = t160;

    // 0x141a789d8: xor r9, rdx
    r9 = t161;

    // 0x141a789e2: add rdi, rax
    rdi = t162;

    // 0x141a789e5: mov rcx, r9
    rcx = v6461;

    // 0x141a789e8: sub rcx, rdi
    rcx = t163;

    // 0x141a789f5: add r12, rcx
    r12 = t164;

    // 0x141a78a02: mov r9, qword ptr [rbp - 0x18]
    r9 = v5339;

    // 0x141a78a06: mov r8, r9
    r8 = v6509;

    // 0x141a78a09: xor r8, rdx
    r8 = v6507;

    // 0x141a78a10: mov rcx, r8
    rcx = v6520;

    // 0x141a78a17: mov rsi, r8
    rsi = v6520;

    // 0x141a78a21: imul r12, r10
    r12 = t165;

    // 0x141a78a25: add r12, rdi
    r12 = t166;

    // 0x141a78a39: mov r8, r9
    r8 = v6509;

    // 0x141a78a3c: xor r8, rdi
    r8 = v6572;

    // 0x141a78a43: mov rcx, r8
    rcx = v6583;

    // 0x141a78a4a: mov rdx, r8
    rdx = v6583;

    // 0x141a78a51: shr rdx, cl
    rdx = v6598;

    // 0x141a78a68: mov r8, r9
    r8 = v6509;

    // 0x141a78a6b: xor r8, rdi
    r8 = v6630;

    // 0x141a78a72: mov rcx, r8
    rcx = v6641;

    // 0x141a78a79: mov r10, r8
    r10 = v6641;

    // 0x141a78ab7: sub rdx, r12
    rdx = t167;

    // 0x141a78ac2: imul rdx, r8
    rdx = v6717;

    // 0x141a78ad9: mov r8, r9
    r8 = v6509;

    // 0x141a78adc: xor r8, rdi
    r8 = v6758;

    // 0x141a78ae3: mov rcx, r8
    rcx = v6769;

    // 0x141a78aea: mov r10, r8
    r10 = v6769;

    // 0x141a78b29: mov r8, r9
    r8 = v6509;

    // 0x141a78b2c: xor r8, rdi
    r8 = v6850;

    // 0x141a78b33: mov rcx, r8
    rcx = v6861;

    // 0x141a78b3a: mov r9, r8
    r9 = v6861;

    // 0x141a78b55: mov rcx, r9
    rcx = v6901;

    // 0x141a78b58: sub rcx, r12
    rcx = t168;

    // 0x141a78b5b: sub rcx, rdx
    rcx = t169;

    // 0x141a78b68: add rsi, rcx
    rsi = t170;

    // 0x141a78b75: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x141a78b79: mov rbx, rax
    rbx = v6949;

    // 0x141a78b7c: xor rbx, r8
    rbx = t171;

    // 0x141a78b7f: imul rbx, r8
    rbx = t172;

    // 0x141a78b83: mov rcx, rbx
    rcx = v6960;

    // 0x141a78b86: shr rcx, 0x3c
    rcx = t173;

    // 0x141a78b8a: mov r11, rbx
    r11 = v6960;

    // 0x141a78b8d: shr r11, 0x20
    r11 = t174;

    // 0x141a78b91: shr r11, cl
    r11 = t175;

    // 0x141a78b9e: mov r15, rax
    r15 = v6949;

    // 0x141a78ba1: xor r15, r14
    r15 = t176;

    // 0x141a78ba4: imul r15, r14
    r15 = t177;

    // 0x141a78ba8: mov rcx, r15
    rcx = v7000;

    // 0x141a78bab: shr rcx, 0x3c
    rcx = t178;

    // 0x141a78baf: mov rdi, r15
    rdi = v7000;

    // 0x141a78bb2: shr rdi, 0x20
    rdi = t179;

    // 0x141a78bb6: shr rdi, cl
    rdi = t180;

    // 0x141a78bb9: xor r11, rbx
    r11 = t181;

    // 0x141a78bbc: imul r11, r8
    r11 = t182;

    // 0x141a78bc0: xor rdi, r15
    rdi = t183;

    // 0x141a78bc3: imul rdi, r14
    rdi = t184;

    // 0x141a78bc7: xor r11, rdi
    r11 = t185;

    // 0x141a78bd4: xor r8, r11
    r8 = t186;

    // 0x141a78be1: mov rbx, rax
    rbx = v6949;

    // 0x141a78be4: xor rbx, r11
    rbx = t187;

    // 0x141a78be7: imul rbx, r11
    rbx = t188;

    // 0x141a78beb: mov rcx, rbx
    rcx = v7078;

    // 0x141a78bee: shr rcx, 0x3c
    rcx = t189;

    // 0x141a78bf2: mov r14, rbx
    r14 = v7078;

    // 0x141a78bf5: shr r14, 0x20
    r14 = t190;

    // 0x141a78bf9: shr r14, cl
    r14 = t191;

    // 0x141a78bfc: xor r14, rbx
    r14 = t192;

    // 0x141a78bff: imul r14, r11
    r14 = t193;

    // 0x141a78c03: xor r14, rdi
    r14 = t194;

    // 0x141a78c10: xor rbx, r14
    rbx = t195;

    // 0x141a78c1d: mov r14, rax
    r14 = v6949;

    // 0x141a78c20: xor r14, r11
    r14 = t196;

    // 0x141a78c23: imul r14, r11
    r14 = t197;

    // 0x141a78c27: mov rcx, r14
    rcx = v7145;

    // 0x141a78c2a: shr rcx, 0x3c
    rcx = t198;

    // 0x141a78c2e: mov r15, r14
    r15 = v7145;

    // 0x141a78c31: shr r15, 0x20
    r15 = t199;

    // 0x141a78c35: shr r15, cl
    r15 = t200;

    // 0x141a78c38: or rbx, r8
    rbx = t201;

    // 0x141a78c3b: xor r15, r14
    r15 = t202;

    // 0x141a78c3e: imul r15, r11
    r15 = t203;

    // 0x141a78c42: xor r15, rdi
    r15 = t204;

    // 0x141a78c4f: xor rcx, r15
    rcx = t205;

    // 0x141a78c56: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3989;

    // 0x141a78c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v3480;

    // 0x141a78c67: lea r8, [rdx + rsi]
    r8 = v6738;

    // 0x141a78c6b: add r8, r12
    r8 = t206;

    // 0x141a78c78: sub r11, r8
    r11 = t207;

    // 0x141a78c87: or rcx, rbx
    rcx = t208;

    // 0x141a78c8f: sete cl
    rcx = t209;

    // 0x141a78c95: mov r10, rcx
    r10 = v7273;

    // 0x141a78ca2: xor rax, rbx
    rax = t210;

    // 0x141a78ca5: imul rax, rbx
    rax = t211;

    // 0x141a78ca9: mov rcx, rax
    rcx = v7291;

    // 0x141a78cac: shr rcx, 0x3c
    rcx = t212;

    // 0x141a78cb0: mov r15, rax
    r15 = v7291;

    // 0x141a78cb3: shr r15, 0x20
    r15 = t213;

    // 0x141a78cb7: shr r15, cl
    r15 = t214;

    // 0x141a78cba: xor r15, rax
    r15 = t215;

    // 0x141a78cbd: imul r15, rbx
    r15 = t216;

    // 0x141a78cc1: xor r15, rdi
    r15 = t217;

    // 0x141a78cc4: sub r15, r12
    r15 = t218;

    // 0x141a78cc7: sub r15, rdx
    r15 = t219;

    // 0x141a78cca: sub r15, rsi
    r15 = v7346;

    // 0x141a78ccd: sub r15, r11
    r15 = v7354;

    // 0x141a78cda: add rax, r15
    rax = t220;

    // 0x141a78cdd: add r8, qword ptr [rbp - 0xc0]
    r8 = t221;

    // 0x141a78ce4: add r8, r11
    r8 = v7380;

    // 0x141a78cf1: add rcx, r8
    rcx = t222;

    // 0x141a78cf4: mov rsi, rcx
    rsi = v7398;

    // 0x141a78d00: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5324;

    // 0x141a78d07: shr rdx, cl
    rdx = t223;

    // 0x141a78d0e: mov r12, r10
    r12 = v7280;

    // 0x141a78d11: add rsi, rax
    rsi = v7406;

    // 0x141a78d22: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x141a78d26: imul rcx, rsi
    rcx = t224;

    // 0x141a78d2a: sub rcx, rdx
    rcx = t225;

    // 0x141a78d2d: imul rcx, qword ptr [rbp - 0x10]
    rcx = t226;

    // 0x141a78d32: add rcx, rdx
    rcx = t227;

    // 0x141a78d3f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2934;

    // 0x141a78d46: mov rax, r9
    rax = v7489;

    // 0x141a78d49: and rax, r8
    rax = t228;

    // 0x141a78d4c: add rax, rax
    rax = t229;

    // 0x141a78d4f: lea rdx, [r9 + r8]
    rdx = t230;

    // 0x141a78d53: mov r10, r9
    r10 = v7489;

    // 0x141a78d56: mov r11, rdx
    r11 = v7508;

    // 0x141a78d59: sub rdx, rax
    rdx = t231;

    // 0x141a78d66: and r11, rax
    r11 = t232;

    // 0x141a78d69: and rdx, rax
    rdx = t233;

    // 0x141a78d6c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3006;

    // 0x141a78d73: sub r9, rcx
    r9 = t234;

    // 0x141a78d76: imul r9, qword ptr [rbp - 0x38]
    r9 = v7540;

    // 0x141a78d7b: sub rsi, rcx
    rsi = t235;

    // 0x141a78d7e: sub rsi, r9
    rsi = t236;

    // 0x141a78d81: mov rdi, rsi
    rdi = v7560;

    // 0x141a78d84: imul rdi, qword ptr [rbp - 8]
    rdi = t237;

    // 0x141a78d89: mov r14, r10
    r14 = v7510;

    // 0x141a78d8c: mov rbx, r10
    rbx = v7510;

    // 0x141a78d8f: shr rbx, 0x26
    rbx = t238;

    // 0x141a78d93: shr r14, 0x25
    r14 = t239;

    // 0x141a78d97: and r14d, 0x3bd05da
    r14 = t240;

    // 0x141a78da4: seta r15b
    r15 = t241;

    // 0x141a78da8: or r15d, r14d
    r15 = t242;

    // 0x141a78dae: adc ebx, 0
    rbx = t243;

    // 0x141a78db1: sub ebx, r15d
    rbx = t244;

    // 0x141a78db4: add ebx, 0x1de82ed
    rbx = t245;

    // 0x141a78dba: shl rbx, 0x26
    rbx = t246;

    // 0x141a78dbe: sub rdx, rcx
    rdx = t247;

    // 0x141a78dc1: add rdx, rbx
    rdx = t248;

    // 0x141a78dc4: sub rdx, r9
    rdx = t249;

    // 0x141a78dc7: add r9, rcx
    r9 = t250;

    // 0x141a78dca: sub rdx, rdi
    rdx = t251;

    // 0x141a78dcd: sub rsi, rdi
    rsi = t252;

    // 0x141a78dd0: add r9, rdi
    r9 = t253;

    // 0x141a78dd3: mov r13, qword ptr [rbp - 0x48]
    r13 = v6725;

    // 0x141a78dd7: imul rdx, r13
    rdx = v7699;

    // 0x141a78ddb: sub rsi, rdx
    rsi = t254;

    // 0x141a78dde: add r9, rdx
    r9 = t255;

    // 0x141a78de1: mov r15, qword ptr [rbp - 0x68]
    r15 = v6832;

    // 0x141a78de5: mov rax, r15
    rax = v7745;

    // 0x141a78de8: mov r10, r12
    r10 = v7438;

    // 0x141a78def: or rax, r12
    rax = v7438;

    // 0x141a78df9: mov r12, qword ptr [rbp - 0x28]
    r12 = v7245;

    // 0x141a78dfd: or rax, r12
    rax = v7780;

    // 0x141a78e08: add r9, rsi
    r9 = v7737;

    // 0x141a78e15: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3045;

    // 0x141a78e1c: and rdx, rdi
    rdx = t256;

    // 0x141a78e1f: add rdx, rdx
    rdx = t257;

    // 0x141a78e2c: lea rcx, [rdi + rsi]
    rcx = t258;

    // 0x141a78e30: mov r8, rcx
    r8 = v7833;

    // 0x141a78e33: sub rcx, rdx
    rcx = t259;

    // 0x141a78e40: and r8, rax
    r8 = t260;

    // 0x141a78e43: mov rbx, rdi
    rbx = v7814;

    // 0x141a78e46: shr rbx, 0x27
    rbx = t261;

    // 0x141a78e4a: mov rdx, rdi
    rdx = v7814;

    // 0x141a78e4d: shr rdx, 0x26
    rdx = t262;

    // 0x141a78e51: and edx, 0x73f0c1
    rdx = t263;

    // 0x141a78e5a: adc ebx, 0
    rbx = t264;

    // 0x141a78e5d: and rcx, rax
    rcx = t265;

    // 0x141a78e63: sbb ebx, edx
    rbx = t266;

    // 0x141a78e65: add ebx, 0x139f860
    rbx = t267;

    // 0x141a78e6b: shl rbx, 0x27
    rbx = t268;

    // 0x141a78e6f: or rbx, rcx
    rbx = t269;

    // 0x141a78e8e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2844;

    // 0x141a78e92: imul rcx, rdi
    rcx = t270;

    // 0x141a78e96: sub rcx, rbx
    rcx = t271;

    // 0x141a78e99: mov r14, qword ptr [rbp - 0x10]
    r14 = v6055;

    // 0x141a78e9d: imul rcx, r14
    rcx = t272;

    // 0x141a78ea1: sub rdx, rbx
    rdx = t273;

    // 0x141a78ea4: sub rdx, rcx
    rdx = t274;

    // 0x141a78ea7: add rcx, rbx
    rcx = t275;

    // 0x141a78eaa: mov r8, qword ptr [rbp - 0x38]
    r8 = v6346;

    // 0x141a78eae: imul rdx, r8
    rdx = v7995;

    // 0x141a78eb2: sub rdi, rcx
    rdi = t276;

    // 0x141a78eb5: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3568;

    // 0x141a78ebc: sub rsi, rcx
    rsi = t277;

    // 0x141a78ebf: add rcx, rdx
    rcx = t278;

    // 0x141a78ec2: sub rdi, rdx
    rdi = t279;

    // 0x141a78ec5: sub rsi, rdx
    rsi = t280;

    // 0x141a78ec8: mov rdx, rdi
    rdx = v8043;

    // 0x141a78ecb: mov rax, qword ptr [rbp - 8]
    rax = v6390;

    // 0x141a78ecf: imul rdx, rax
    rdx = t281;

    // 0x141a78ed3: sub rsi, rdx
    rsi = t282;

    // 0x141a78ee0: add r11, rsi
    r11 = t283;

    // 0x141a78ee3: add rcx, rdx
    rcx = t284;

    // 0x141a78ee6: mov rsi, rdi
    rsi = v8043;

    // 0x141a78ee9: sub rsi, rdx
    rsi = t285;

    // 0x141a78eec: imul r11, r13
    r11 = v8077;

    // 0x141a78ef0: add rcx, r11
    rcx = t286;

    // 0x141a78ef3: sub rsi, r11
    rsi = t287;

    // 0x141a78efb: add rsi, rcx
    rsi = v8107;

    // 0x141a78f02: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2857;

    // 0x141a78f06: sub rdi, rbx
    rdi = t288;

    // 0x141a78f09: mov r11, r12
    r11 = v7780;

    // 0x141a78f0c: or r11, r8
    r11 = v8011;

    // 0x141a78f12: mov rcx, r11
    rcx = v8165;

    // 0x141a78f15: or rcx, r10
    rcx = v8172;

    // 0x141a78f18: or rcx, rax
    rcx = t289;

    // 0x141a78f1b: or rcx, r14
    rcx = t290;

    // 0x141a78f1e: or rcx, r15
    rcx = v8188;

    // 0x141a78f21: imul rdi, rcx
    rdi = t291;

    // 0x141a78f25: mov r10, rcx
    r10 = v8195;

    // 0x141a78f36: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4037;

    // 0x141a78f3d: mov r14, r8
    r14 = v8221;

    // 0x141a78f40: xor r14, rdx
    r14 = t292;

    // 0x141a78f43: imul r14, rdx
    r14 = t293;

    // 0x141a78f47: mov rcx, r14
    rcx = v8232;

    // 0x141a78f4a: shr rcx, 0x3c
    rcx = t294;

    // 0x141a78f4e: mov rsi, r14
    rsi = v8232;

    // 0x141a78f51: shr rsi, 0x20
    rsi = t295;

    // 0x141a78f55: shr rsi, cl
    rsi = t296;

    // 0x141a78f58: add rdi, rbx
    rdi = t297;

    // 0x141a78f65: xor r8, r12
    r8 = t298;

    // 0x141a78f68: imul r8, r12
    r8 = t299;

    // 0x141a78f6c: mov rcx, r8
    rcx = v8278;

    // 0x141a78f6f: shr rcx, 0x3c
    rcx = t300;

    // 0x141a78f73: mov rbx, r8
    rbx = v8278;

    // 0x141a78f76: shr rbx, 0x20
    rbx = t301;

    // 0x141a78f7a: shr rbx, cl
    rbx = t302;

    // 0x141a78f7d: xor rsi, r14
    rsi = t303;

    // 0x141a78f80: imul rsi, rdx
    rsi = t304;

    // 0x141a78f84: xor rbx, r8
    rbx = t305;

    // 0x141a78f87: imul rbx, r12
    rbx = t306;

    // 0x141a78f8b: xor rbx, rsi
    rbx = t307;

    // 0x141a78f98: xor rcx, rbx
    rcx = t308;

    // 0x141a78fa5: add rdx, rcx
    rdx = t309;

    // 0x141a78fa8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2934;

    // 0x141a78faf: mov rax, qword ptr [rbp - 0x90]
    rax = v3045;

    // 0x141a78fb6: sub rcx, rax
    rcx = t310;

    // 0x141a78fb9: imul rcx, r10
    rcx = t311;

    // 0x141a78fbd: add rcx, rax
    rcx = t312;

    // 0x141a78fc0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3498;

    // 0x141a78fc7: mov rsi, r15
    rsi = v8379;

    // 0x141a78fd7: lea r14, [rdx + r15]
    r14 = t313;

    // 0x141a78fdb: and r14, r13
    r14 = t314;

    // 0x141a78fde: mov r10, r15
    r10 = v8379;

    // 0x141a78fe5: shr rdx, 0x27
    rdx = t315;

    // 0x141a78fec: adc edx, r10d
    rdx = t316;

    // 0x141a78fef: shl rdx, 0x27
    rdx = t317;

    // 0x141a78ff3: or rdx, r14
    rdx = t318;

    // 0x141a79000: imul rsi, rdx
    rsi = t319;

    // 0x141a79007: mov r8, qword ptr [rbp - 0x120]
    r8 = v4360;

    // 0x141a7900e: or r8, qword ptr [rbp - 0x128]
    r8 = t320;

    // 0x141a79015: setne r14b
    r14 = t321;

    // 0x141a7901c: mov rax, qword ptr [rbp - 0x108]
    rax = v6024;

    // 0x141a79023: or rax, qword ptr [rbp - 0x110]
    rax = t322;

    // 0x141a7902a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x141a79031: mov rax, qword ptr [rbp - 0x80]
    rax = v7440;

    // 0x141a7903c: mov rax, qword ptr [rbp - 0x40]
    rax = v8127;

    // 0x141a7904f: mov r9, r8
    r9 = v8488;

    // 0x141a79052: setne r12b
    r12 = t323;

    // 0x141a79056: and r12d, r14d
    r12 = t324;

    // 0x141a79059: mov rdi, qword ptr [rbp - 8]
    rdi = v6390;

    // 0x141a7905d: or r11, rdi
    r11 = t325;

    // 0x141a79060: or r11, r12
    r11 = t326;

    // 0x141a79063: or r11, qword ptr [rbp - 0x100]
    r11 = v8570;

    // 0x141a79074: imul rax, rdx
    rax = t327;

    // 0x141a79078: add rax, r15
    rax = t328;

    // 0x141a7907b: imul rax, r11
    rax = t329;

    // 0x141a7907f: add rax, rsi
    rax = t330;

    // 0x141a79089: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5324;

    // 0x141a79090: mov rax, rcx
    rax = v8621;

    // 0x141a79093: shr rax, 0x27
    rax = t331;

    // 0x141a7909c: mov esi, eax
    rsi = t332;

    // 0x141a7909e: or esi, edx
    rsi = t333;

    // 0x141a790a0: lea r11, [rcx - 1]
    r11 = t334;

    // 0x141a790a4: and r11, r13
    r11 = t335;

    // 0x141a790ad: setne r14b
    r14 = t336;

    // 0x141a790b1: add r14d, eax
    r14 = t337;

    // 0x141a790b4: mov rax, rcx
    rax = v8621;

    // 0x141a790b7: and rax, r13
    rax = t338;

    // 0x141a790bd: sbb r14d, esi
    r14 = t339;

    // 0x141a790c0: add r14d, edx
    r14 = t340;

    // 0x141a790c3: shl r14, 0x27
    r14 = t341;

    // 0x141a790c7: or r14, rax
    r14 = t342;

    // 0x141a790ca: mov r8, qword ptr [rbp - 0x138]
    r8 = v2980;

    // 0x141a790d1: sub r8, r14
    r8 = t343;

    // 0x141a790d4: mov rax, r8
    rax = v8731;

    // 0x141a790d7: mov r13, qword ptr [rbp - 0x10]
    r13 = v6055;

    // 0x141a790db: imul rax, r13
    rax = t344;

    // 0x141a790df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7946;

    // 0x141a790e3: sub rdx, r14
    rdx = t345;

    // 0x141a790e6: lea rsi, [rax + r14]
    rsi = t346;

    // 0x141a790ea: sub rdx, rax
    rdx = t347;

    // 0x141a790ed: mov r14, qword ptr [rbp - 0x38]
    r14 = v6346;

    // 0x141a790f1: imul rdx, r14
    rdx = v8759;

    // 0x141a790f5: add rax, rdx
    rax = t348;

    // 0x141a790f8: sub r8, rax
    r8 = t349;

    // 0x141a790fb: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3415;

    // 0x141a79102: sub rcx, rsi
    rcx = t350;

    // 0x141a79105: lea rax, [rsi + rdx]
    rax = t351;

    // 0x141a79109: sub rcx, rdx
    rcx = t352;

    // 0x141a7910c: mov rdx, r8
    rdx = v8781;

    // 0x141a7910f: imul rdx, rdi
    rdx = t353;

    // 0x141a79113: sub rcx, rdx
    rcx = t354;

    // 0x141a79120: add rsi, rcx
    rsi = t355;

    // 0x141a79123: add rax, rdx
    rax = t356;

    // 0x141a79126: sub r8, rdx
    r8 = t357;

    // 0x141a79129: mov r12, qword ptr [rbp - 0x48]
    r12 = v6725;

    // 0x141a7912d: imul rsi, r12
    rsi = v8825;

    // 0x141a79131: add rax, rsi
    rax = t358;

    // 0x141a79134: mov rdx, r8
    rdx = v8841;

    // 0x141a79137: sub rdx, rsi
    rdx = t359;

    // 0x141a7913a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7782;

    // 0x141a79142: add rdx, rax
    rdx = v8855;

    // 0x141a79156: xor rax, rbx
    rax = t360;

    // 0x141a79163: add rdx, rax
    rdx = t361;

    // 0x141a79166: mov rax, rdx
    rax = v8909;

    // 0x141a79173: and rax, rcx
    rax = t362;

    // 0x141a79176: lea rsi, [rdx + r15]
    rsi = t363;

    // 0x141a7917a: and rsi, rcx
    rsi = t364;

    // 0x141a7917d: shr rdx, 0x27
    rdx = t365;

    // 0x141a79184: adc edx, r10d
    rdx = t366;

    // 0x141a79187: shl rdx, 0x27
    rdx = t367;

    // 0x141a7918b: or rdx, rsi
    rdx = t368;

    // 0x141a79198: imul rax, rdx
    rax = t369;

    // 0x141a791ad: add rax, rdx
    rax = t370;

    // 0x141a791b0: imul rax, r13
    rax = t371;

    // 0x141a791b4: mov rcx, rdx
    rcx = v8983;

    // 0x141a791b7: mov rdi, rdx
    rdi = v8983;

    // 0x141a791ba: sub rcx, rax
    rcx = t372;

    // 0x141a791bd: add rcx, qword ptr [rbp - 0x98]
    rcx = t373;

    // 0x141a791ce: mov r8, qword ptr [rbp - 0x58]
    r8 = v2993;

    // 0x141a791d6: add rdx, rdi
    rdx = v9005;

    // 0x141a791d9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5339;

    // 0x141a791dd: lea rsi, [rdi + rbx]
    rsi = v9005;

    // 0x141a791e1: add rdi, r8
    rdi = v9005;

    // 0x141a791e4: sub rdx, rax
    rdx = t374;

    // 0x141a791e7: sub rsi, rax
    rsi = t375;

    // 0x141a791ea: sub rdi, rax
    rdi = t376;

    // 0x141a791ed: add rax, qword ptr [rbp - 0xe8]
    rax = t377;

    // 0x141a791f4: imul rcx, r14
    rcx = v9015;

    // 0x141a791f8: mov r10, r14
    r10 = v8767;

    // 0x141a791fb: sub rdx, rcx
    rdx = t378;

    // 0x141a791fe: sub rsi, rcx
    rsi = t379;

    // 0x141a79201: sub rdi, rcx
    rdi = t380;

    // 0x141a79204: add rax, rcx
    rax = t381;

    // 0x141a79207: mov rcx, qword ptr [rbp - 8]
    rcx = v6390;

    // 0x141a7920b: imul rdx, rcx
    rdx = t382;

    // 0x141a7920f: sub rsi, rdx
    rsi = t383;

    // 0x141a79212: sub rdi, rdx
    rdi = t384;

    // 0x141a79215: add rax, rdx
    rax = t385;

    // 0x141a79218: imul rsi, r12
    rsi = v9127;

    // 0x141a7921c: sub rdi, rsi
    rdi = t386;

    // 0x141a7921f: add rax, rsi
    rax = t387;

    // 0x141a79226: add rax, rdi
    rax = v9163;

    // 0x141a7923a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3006;

    // 0x141a79241: imul rsi, rdx
    rsi = t388;

    // 0x141a79245: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x141a79249: sub rdx, r8
    rdx = t389;

    // 0x141a79256: imul rax, qword ptr [rbp - 0x90]
    rax = t390;

    // 0x141a7925e: sub rax, rbx
    rax = v9214;

    // 0x141a79261: imul rax, r13
    rax = t391;

    // 0x141a79273: imul rbx, r13
    rbx = t392;

    // 0x141a79281: imul r15, r13
    r15 = t393;

    // 0x141a79285: or r13, r14
    r13 = t394;

    // 0x141a79288: mov rax, r13
    rax = v9253;

    // 0x141a7928b: imul rax, rdx
    rax = t395;

    // 0x141a7928f: add r8, rax
    r8 = t396;

    // 0x141a79292: sub rsi, r8
    rsi = t397;

    // 0x141a79295: mov r11, rcx
    r11 = v9121;

    // 0x141a79298: imul rsi, rcx
    rsi = t398;

    // 0x141a7929c: add rax, rsi
    rax = t399;

    // 0x141a7929f: sub rdx, rax
    rdx = t400;

    // 0x141a792a2: mov r9, qword ptr [rbp - 0x60]
    r9 = v2967;

    // 0x141a792a6: add rbx, r9
    rbx = t401;

    // 0x141a792a9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5762;

    // 0x141a792b0: sub r9, rcx
    r9 = t402;

    // 0x141a792b3: add r9, qword ptr [rbp - 0x118]
    r9 = t403;

    // 0x141a792ba: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x141a792c1: add rax, rcx
    rax = t404;

    // 0x141a792d2: sub rdi, rax
    rdi = t405;

    // 0x141a792d5: imul rdi, r11
    rdi = t406;

    // 0x141a792d9: sub r9, rdi
    r9 = t407;

    // 0x141a792e6: add rcx, r9
    rcx = t408;

    // 0x141a792e9: mov r14, qword ptr [rbp - 0x68]
    r14 = v6832;

    // 0x141a792ff: add rcx, r15
    rcx = t409;

    // 0x141a79302: imul rcx, r10
    rcx = v9404;

    // 0x141a7930a: sub r15, rcx
    r15 = t410;

    // 0x141a79317: add rcx, r15
    rcx = t411;

    // 0x141a7931a: imul rcx, r11
    rcx = t412;

    // 0x141a79322: mov r10, r11
    r10 = v9282;

    // 0x141a79325: sub r15, rcx
    r15 = t413;

    // 0x141a79332: add r11, r15
    r11 = t414;

    // 0x141a79335: mov rax, r12
    rax = v8849;

    // 0x141a79338: imul r11, r12
    r11 = v9472;

    // 0x141a7933c: sub r15, r11
    r15 = t415;

    // 0x141a79349: add r12, r15
    r12 = t416;

    // 0x141a79350: or r14, rax
    r14 = v9480;

    // 0x141a79353: imul rdx, r14
    rdx = v9296;

    // 0x141a79357: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7438;

    // 0x141a7935b: or rcx, qword ptr [rbp - 0x28]
    rcx = v7245;

    // 0x141a79363: mov rax, qword ptr [rbp - 0x150]
    rax = v3058;

    // 0x141a7936a: sub rax, r8
    rax = t417;

    // 0x141a7936d: lea r14, [r8 + rsi]
    r14 = t418;

    // 0x141a79371: sub rax, rsi
    rax = t419;

    // 0x141a79374: add r14, rdx
    r14 = t420;

    // 0x141a79377: sub rax, rdx
    rax = t421;

    // 0x141a7937e: add rax, r14
    rax = v9559;

    // 0x141a79381: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x141a79399: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3989;

    // 0x141a793a3: mov r8, qword ptr [rbp - 0x140]
    r8 = v3019;

    // 0x141a793aa: sub r8, rdx
    r8 = t422;

    // 0x141a793b7: add rsi, r8
    rsi = t423;

    // 0x141a793ba: or r13, r10
    r13 = t424;

    // 0x141a793bd: imul r13, rsi
    r13 = t425;

    // 0x141a793c1: mov rax, qword ptr [rbp - 0xf8]
    rax = v3568;

    // 0x141a793cb: sub rax, r13
    rax = t426;

    // 0x141a793d8: add r14, rax
    r14 = t427;

    // 0x141a793db: sub rsi, r13
    rsi = t428;

    // 0x141a793de: add r13, rdx
    r13 = t429;

    // 0x141a793e1: mov r10, qword ptr [rbp - 0x48]
    r10 = v6725;

    // 0x141a793e5: imul r14, r10
    r14 = v9662;

    // 0x141a793e9: sub rsi, r14
    rsi = t430;

    // 0x141a793ec: add r13, r14
    r13 = t431;

    // 0x141a793f9: add rdx, r13
    rdx = t432;

    // 0x141a79401: add rdx, rsi
    rdx = v9710;

    // 0x141a79415: mov rax, rcx
    rax = v9602;

    // 0x141a7941b: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3032;

    // 0x141a79422: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3498;

    // 0x141a79429: sub rsi, rcx
    rsi = t433;

    // 0x141a7942c: sub rsi, rdx
    rsi = t434;

    // 0x141a7942f: mov r8, rsi
    r8 = v9764;

    // 0x141a7943c: add rsi, r8
    rsi = t435;

    // 0x141a7943f: imul rsi, qword ptr [rbp - 0x78]
    rsi = t436;

    // 0x141a79454: add r14, rsi
    r14 = t437;

    // 0x141a7945e: mov r8, r9
    r8 = v9587;

    // 0x141a79461: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9226;

    // 0x141a79465: add rsi, qword ptr [rbp - 0x18]
    rsi = v9827;

    // 0x141a79469: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7946;

    // 0x141a7946d: sub rcx, rsi
    rcx = t438;

    // 0x141a79470: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9839;

    // 0x141a7947f: mov r13, qword ptr [rbp - 0x90]
    r13 = v3045;

    // 0x141a79486: imul rdx, r13
    rdx = t439;

    // 0x141a7948a: sub rdx, rsi
    rdx = t440;

    // 0x141a7948d: mov r9, rsi
    r9 = v9829;

    // 0x141a79490: sub rdx, rcx
    rdx = t441;

    // 0x141a79493: imul rdx, qword ptr [rbp - 8]
    rdx = t442;

    // 0x141a79498: mov rsi, rax
    rsi = v9743;

    // 0x141a794a3: mov r14, rsi
    r14 = v9890;

    // 0x141a794a6: mov rsi, r13
    rsi = v9853;

    // 0x141a794a9: and rsi, 0xffffffffffffff00
    rsi = t443;

    // 0x141a794b4: sub rsi, r9
    rsi = t444;

    // 0x141a794b7: add rsi, r14
    rsi = t445;

    // 0x141a794ba: sub rsi, rcx
    rsi = t446;

    // 0x141a794bd: sub rsi, rdx
    rsi = t447;

    // 0x141a794c0: imul rsi, r10
    rsi = v9935;

    // 0x141a794c4: sub r13, r9
    r13 = t448;

    // 0x141a794c7: sub r13, rcx
    r13 = t449;

    // 0x141a794ca: sub r13, rdx
    r13 = t450;

    // 0x141a794cd: sub r13, rsi
    r13 = t451;

    // 0x141a794d5: add rcx, r9
    rcx = t452;

    // 0x141a794d8: add rcx, rdx
    rcx = t453;

    // 0x141a794db: add rcx, rsi
    rcx = t454;

    // 0x141a794de: add rcx, r13
    rcx = v9999;

    // 0x141a794e8: add rdi, qword ptr [rbp - 0x58]
    rdi = t455;

    // 0x141a794f6: add rdx, rdi
    rdx = t456;

    // 0x141a794f9: add rdx, qword ptr [rbp - 0x50]
    rdx = v10036;

    // 0x141a79537: add rax, qword ptr [rbp - 0xa0]
    rax = t457;

    // 0x141a79545: sub r15, r12
    r15 = v9486;

    // 0x141a79552: add rax, r15
    rax = t458;

    // 0x141a7955a: add rbx, qword ptr [rbp - 0x60]
    rbx = t459;

    // 0x141a7955e: add rbx, qword ptr [rbp - 0x10]
    rbx = t460;

    // 0x141a79562: add rbx, r11
    rbx = t461;

    // 0x141a79565: add rbx, r12
    rbx = v10156;

    // 0x141a79568: add rbx, rax
    rbx = v10164;

    // 0x141a79575: add rax, rbx
    rax = t462;

    // 0x141a79578: add rax, qword ptr [rbp - 0x80]
    rax = t463;

    // 0x141a7957c: mov r12, r8
    r12 = v9825;

    // 0x141a79586: pop rbp
    rbp = v2057;

    // 0x1404233d0: mov rsp, r12
    rsp = v10198;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7804;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8514;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8261;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8371;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8879;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9175;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9579;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9722;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9806;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10007;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004f02e: mov r15, r9
    r15 = v10256;

    // 0x14004f031: mov r14, r8
    r14 = v10232;

    // 0x14004f034: mov ebx, edx
    rbx = t464;

    // 0x14004f036: mov rdi, rcx
    rdi = v10226;

    // 0x14004f039: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5339;

    // 0x14004f05f: mov rdx, rcx
    rdx = v10226;

    // 0x14004f062: imul rdx, rax
    rdx = t465;

    // 0x14004f066: mov r13, rdx
    r13 = v10427;

    // 0x14004f069: shr r13, 0x20
    r13 = t466;

    // 0x14004f06d: mov rcx, rdx
    rcx = v10427;

    // 0x14004f070: shr rcx, 0x3c
    rcx = t467;

    // 0x14004f074: shr r13, cl
    r13 = t468;

    // 0x14004f077: movabs rbp, 0x35240ca0d0e0dfab
    rbp = 0x35240ca0d0e0dfab;

    // 0x14004f081: movabs r11, 0xffffffffffff
    r11 = 0xffffffffffff;

    // 0x14004f08b: xor r13, rdx
    r13 = t469;

    // 0x14004f08e: imul r13, rax
    r13 = t470;

    // 0x14004f092: xor r13, rdi
    r13 = t471;

    // 0x14004f095: mov r12, qword ptr [r8 + 8]
    r12 = v3636;

    // 0x14004f170: imul rax, r13
    rax = t472;

    // 0x14004f17b: neg rax
    rax = t473;

    // 0x14004f18c: imul rax, r13
    rax = t474;

    // 0x14004f197: neg rax
    rax = t475;

    // 0x14004f19a: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x14004f19e: mov rax, r13
    rax = v10471;

    // 0x14004f1a1: imul rax, rbp
    rax = t476;

    // 0x14004f1a5: mov r8, rdi
    r8 = v10415;

    // 0x14004f1a8: xor r8, r9
    r8 = t477;

    // 0x14004f1ab: xor r8, rax
    r8 = t478;

    // 0x14004f1ae: mov r9, rcx
    r9 = v10505;

    // 0x14004f1b1: and r9, r11
    r9 = 0x0;

    // 0x14004f1b4: shr rcx, 0x30
    rcx = 0x0;

    // 0x14004f1b8: mov rax, r13
    rax = v10471;

    // 0x14004f1bb: imul rax, r10
    rax = t479;

    // 0x14004f1c6: sub r10, rax
    r10 = t480;

    // 0x14004f1c9: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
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
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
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
    *(uint8_t*)0x7fff001fee97 = t495;
    *(uint8_t*)0x7fff001fee96 = t496;
    *(uint8_t*)0x7fff001fee95 = t497;
    *(uint8_t*)0x7fff001fee94 = t498;
    *(uint8_t*)0x7fff001fee93 = t499;
    *(uint8_t*)0x7fff001fee92 = t500;
    *(uint8_t*)0x7fff001fee91 = t501;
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
    *(uint8_t*)0x7fff001feecf = t502;
    *(uint8_t*)0x7fff001feece = t503;
    *(uint8_t*)0x7fff001feecd = t504;
    *(uint8_t*)0x7fff001feecc = t505;
    *(uint8_t*)0x7fff001feecb = t506;
    *(uint8_t*)0x7fff001feeca = t507;
    *(uint8_t*)0x7fff001feec9 = t508;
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
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001fef2f = t516;
    *(uint8_t*)0x7fff001fef2e = t517;
    *(uint8_t*)0x7fff001fef2d = t518;
    *(uint8_t*)0x7fff001fef2c = t519;
    *(uint8_t*)0x7fff001fef2b = t520;
    *(uint8_t*)0x7fff001fef2a = t521;
    *(uint8_t*)0x7fff001fef29 = t522;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t523;
    *(uint8_t*)0x7fff001fef3e = t524;
    *(uint8_t*)0x7fff001fef3d = t525;
    *(uint8_t*)0x7fff001fef3c = t526;
    *(uint8_t*)0x7fff001fef3b = t527;
    *(uint8_t*)0x7fff001fef3a = t528;
    *(uint8_t*)0x7fff001fef39 = t529;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t530;
    *(uint8_t*)0x7fff001fef46 = t531;
    *(uint8_t*)0x7fff001fef45 = t532;
    *(uint8_t*)0x7fff001fef44 = t533;
    *(uint8_t*)0x7fff001fef43 = t534;
    *(uint8_t*)0x7fff001fef42 = t535;
    *(uint8_t*)0x7fff001fef41 = t536;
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
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t551;
    *(uint8_t*)0x7fff001fef9e = t552;
    *(uint8_t*)0x7fff001fef9d = t553;
    *(uint8_t*)0x7fff001fef9c = t554;
    *(uint8_t*)0x7fff001fef9b = t555;
    *(uint8_t*)0x7fff001fef9a = t556;
    *(uint8_t*)0x7fff001fef99 = t557;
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
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140434ffc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a80795: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a807a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142a807b8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a77e01: push rbp
    *(uint8_t*)0x7fff001fee37 = t537;
    *(uint8_t*)0x7fff001fee36 = t538;
    *(uint8_t*)0x7fff001fee35 = t539;
    *(uint8_t*)0x7fff001fee34 = t540;
    *(uint8_t*)0x7fff001fee33 = t541;
    *(uint8_t*)0x7fff001fee32 = t542;
    *(uint8_t*)0x7fff001fee31 = t543;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a77e0f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141a77e1a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x38;
    *(uint8_t*)0x7fff001fed76 = 0xd4;
    *(uint8_t*)0x7fff001fed75 = 0x16;
    *(uint8_t*)0x7fff001fed74 = 0x18;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0x68;
    *(uint8_t*)0x7fff001fed71 = 0x79;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141a77e26: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t565;
    *(uint8_t*)0x7fff001fede6 = t566;
    *(uint8_t*)0x7fff001fede5 = t567;
    *(uint8_t*)0x7fff001fede4 = t568;
    *(uint8_t*)0x7fff001fede3 = t569;
    *(uint8_t*)0x7fff001fede2 = t570;
    *(uint8_t*)0x7fff001fede1 = t571;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x141a77e2f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x141a77e38: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t579;
    *(uint8_t*)0x7fff001fedbe = t580;
    *(uint8_t*)0x7fff001fedbd = t581;
    *(uint8_t*)0x7fff001fedbc = t582;
    *(uint8_t*)0x7fff001fedbb = t583;
    *(uint8_t*)0x7fff001fedba = t584;
    *(uint8_t*)0x7fff001fedb9 = t585;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141a77e66: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x58e2966a8dab0aa2;

    // 0x141a77e94: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t586;
    *(uint8_t*)0x7fff001fed5e = t587;
    *(uint8_t*)0x7fff001fed5d = t588;
    *(uint8_t*)0x7fff001fed5c = t589;
    *(uint8_t*)0x7fff001fed5b = t590;
    *(uint8_t*)0x7fff001fed5a = t591;
    *(uint8_t*)0x7fff001fed59 = t592;
    *(uint64_t*)0x7fff001fed58 = v2934;

    // 0x141a77eac: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2967;

    // 0x141a77eb7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t593;
    *(uint8_t*)0x7fff001fecfe = t594;
    *(uint8_t*)0x7fff001fecfd = t595;
    *(uint8_t*)0x7fff001fecfc = t596;
    *(uint8_t*)0x7fff001fecfb = t597;
    *(uint8_t*)0x7fff001fecfa = t598;
    *(uint8_t*)0x7fff001fecf9 = t599;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x141a77ec5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2993;

    // 0x141a77ed0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t600;
    *(uint8_t*)0x7fff001fed46 = t601;
    *(uint8_t*)0x7fff001fed45 = t602;
    *(uint8_t*)0x7fff001fed44 = t603;
    *(uint8_t*)0x7fff001fed43 = t604;
    *(uint8_t*)0x7fff001fed42 = t605;
    *(uint8_t*)0x7fff001fed41 = t606;
    *(uint64_t*)0x7fff001fed40 = v3006;

    // 0x141a77ede: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t607;
    *(uint8_t*)0x7fff001fecf6 = t608;
    *(uint8_t*)0x7fff001fecf5 = t609;
    *(uint8_t*)0x7fff001fecf4 = t610;
    *(uint8_t*)0x7fff001fecf3 = t611;
    *(uint8_t*)0x7fff001fecf2 = t612;
    *(uint8_t*)0x7fff001fecf1 = t613;
    *(uint64_t*)0x7fff001fecf0 = v3019;

    // 0x141a77eec: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t614;
    *(uint8_t*)0x7fff001fecee = t615;
    *(uint8_t*)0x7fff001feced = t616;
    *(uint8_t*)0x7fff001fecec = t617;
    *(uint8_t*)0x7fff001feceb = t618;
    *(uint8_t*)0x7fff001fecea = t619;
    *(uint8_t*)0x7fff001fece9 = t620;
    *(uint64_t*)0x7fff001fece8 = v3032;

    // 0x141a77efa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t621;
    *(uint8_t*)0x7fff001feda6 = t622;
    *(uint8_t*)0x7fff001feda5 = t623;
    *(uint8_t*)0x7fff001feda4 = t624;
    *(uint8_t*)0x7fff001feda3 = t625;
    *(uint8_t*)0x7fff001feda2 = t626;
    *(uint8_t*)0x7fff001feda1 = t627;
    *(uint64_t*)0x7fff001feda0 = v3045;

    // 0x141a77f08: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xc5;
    *(uint8_t*)0x7fff001fece6 = 0x2c;
    *(uint8_t*)0x7fff001fece5 = 0x21;
    *(uint8_t*)0x7fff001fece4 = 0xec;
    *(uint8_t*)0x7fff001fece3 = 0xf2;
    *(uint8_t*)0x7fff001fece2 = 0x66;
    *(uint8_t*)0x7fff001fece1 = 0x14;
    *(uint64_t*)0x7fff001fece0 = v3058;

    // 0x141a77f19: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecdf = t600;
    *(uint8_t*)0x7fff001fecde = t601;
    *(uint8_t*)0x7fff001fecdd = t602;
    *(uint8_t*)0x7fff001fecdc = t603;
    *(uint8_t*)0x7fff001fecdb = t604;
    *(uint8_t*)0x7fff001fecda = t605;
    *(uint8_t*)0x7fff001fecd9 = t606;
    *(uint64_t*)0x7fff001fecd8 = v3006;

    // 0x141a77f51: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v2857;

    // 0x141a77f89: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fecdf = t586;
    *(uint8_t*)0x7fff001fecde = t587;
    *(uint8_t*)0x7fff001fecdd = t588;
    *(uint8_t*)0x7fff001fecdc = t589;
    *(uint8_t*)0x7fff001fecdb = t590;
    *(uint8_t*)0x7fff001fecda = t591;
    *(uint8_t*)0x7fff001fecd9 = t592;
    *(uint64_t*)0x7fff001fecd8 = v2934;

    // 0x141a77fc4: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecdf = t614;
    *(uint8_t*)0x7fff001fecde = t615;
    *(uint8_t*)0x7fff001fecdd = t616;
    *(uint8_t*)0x7fff001fecdc = t617;
    *(uint8_t*)0x7fff001fecdb = t618;
    *(uint8_t*)0x7fff001fecda = t619;
    *(uint8_t*)0x7fff001fecd9 = t620;
    *(uint64_t*)0x7fff001fecd8 = v3032;

    // 0x141a77fd8: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x141a78027: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x33f3dbad6ddeac85;

    // 0x141a7803b: cmp r11, r8
    *(bytes<0>*)<sym> = 0x33f3dbad6ddeac86;

    // 0x141a7804c: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001fecdf = t607;
    *(uint8_t*)0x7fff001fecde = t608;
    *(uint8_t*)0x7fff001fecdd = t609;
    *(uint8_t*)0x7fff001fecdc = t610;
    *(uint8_t*)0x7fff001fecdb = t611;
    *(uint8_t*)0x7fff001fecda = t612;
    *(uint8_t*)0x7fff001fecd9 = t613;
    *(uint64_t*)0x7fff001fecd8 = v3019;

    // 0x141a7805d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x4e;
    *(uint8_t*)0x7fff001fed06 = 0xd5;
    *(uint8_t*)0x7fff001fed05 = 0x8b;
    *(uint8_t*)0x7fff001fed04 = 0x80;
    *(uint8_t*)0x7fff001fed03 = 0x1e;
    *(uint8_t*)0x7fff001fed02 = 0xfb;
    *(uint8_t*)0x7fff001fed01 = 0x67;
    *(uint64_t*)0x7fff001fed00 = v3415;

    // 0x141a78087: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf09881113b7c7cba;

    // 0x141a7809a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x78;
    *(uint8_t*)0x7fff001fed56 = 0x1a;
    *(uint8_t*)0x7fff001fed55 = 0x23;
    *(uint8_t*)0x7fff001fed54 = 0x15;
    *(uint8_t*)0x7fff001fed53 = 0xee;
    *(uint8_t*)0x7fff001fed52 = 0x18;
    *(uint8_t*)0x7fff001fed51 = 0x38;
    *(uint64_t*)0x7fff001fed50 = v3500;

    // 0x141a780ae: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x9b;
    *(uint8_t*)0x7fff001fed4e = 0xfa;
    *(uint8_t*)0x7fff001fed4d = 0x8b;
    *(uint8_t*)0x7fff001fed4c = 0x9a;
    *(uint8_t*)0x7fff001fed4b = 0xc1;
    *(uint8_t*)0x7fff001fed4a = 0xfb;
    *(uint8_t*)0x7fff001fed49 = 0x5;
    *(uint64_t*)0x7fff001fed48 = v3515;

    // 0x141a780db: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3498;

    // 0x141a780e8: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xeb;
    *(uint8_t*)0x7fff001fed3e = 0x1f;
    *(uint8_t*)0x7fff001fed3d = 0x3b;
    *(uint8_t*)0x7fff001fed3c = 0xa0;
    *(uint8_t*)0x7fff001fed3b = 0x3f;
    *(uint8_t*)0x7fff001fed3a = 0x71;
    *(uint8_t*)0x7fff001fed39 = 0xe2;
    *(uint64_t*)0x7fff001fed38 = v3568;

    // 0x141a78116: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x141a7811e: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint64_t*)0x7fff001ff040 = v3636;

    // 0x141a78146: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3694;

    // 0x141a7817a: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3398;

    // 0x141a7818f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3802;

    // 0x141a781c3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3881;

    // 0x141a7820a: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v3959;

    // 0x141a782b4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t628;
    *(uint8_t*)0x7fff001fed66 = t629;
    *(uint8_t*)0x7fff001fed65 = t630;
    *(uint8_t*)0x7fff001fed64 = t631;
    *(uint8_t*)0x7fff001fed63 = t632;
    *(uint8_t*)0x7fff001fed62 = t633;
    *(uint8_t*)0x7fff001fed61 = t634;
    *(uint64_t*)0x7fff001fed60 = v4037;

    // 0x141a782ea: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v4082;

    // 0x141a78327: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t642;
    *(uint8_t*)0x7fff001fed0e = t643;
    *(uint8_t*)0x7fff001fed0d = t644;
    *(uint8_t*)0x7fff001fed0c = t645;
    *(uint8_t*)0x7fff001fed0b = t646;
    *(uint8_t*)0x7fff001fed0a = t647;
    *(uint8_t*)0x7fff001fed09 = t648;
    *(uint64_t*)0x7fff001fed08 = v4282;

    // 0x141a7836a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t649;
    *(uint8_t*)0x7fff001fed16 = t650;
    *(uint8_t*)0x7fff001fed15 = t651;
    *(uint8_t*)0x7fff001fed14 = t652;
    *(uint8_t*)0x7fff001fed13 = t653;
    *(uint8_t*)0x7fff001fed12 = t654;
    *(uint8_t*)0x7fff001fed11 = t655;
    *(uint64_t*)0x7fff001fed10 = v4360;

    // 0x141a78379: and edx, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x141a7839a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t657;
    *(uint8_t*)0x7fff001fedae = t658;
    *(uint8_t*)0x7fff001fedad = t659;
    *(uint8_t*)0x7fff001fedac = t660;
    *(uint8_t*)0x7fff001fedab = t661;
    *(uint8_t*)0x7fff001fedaa = t662;
    *(uint8_t*)0x7fff001feda9 = t663;
    *(uint64_t*)0x7fff001feda8 = v4434;

    // 0x141a783c5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t664;
    *(uint8_t*)0x7fff001fedee = t665;
    *(uint8_t*)0x7fff001feded = t666;
    *(uint8_t*)0x7fff001fedec = t667;
    *(uint8_t*)0x7fff001fedeb = t668;
    *(uint8_t*)0x7fff001fedea = t669;
    *(uint8_t*)0x7fff001fede9 = t670;
    *(uint64_t*)0x7fff001fede8 = v4383;

    // 0x141a783ed: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2900;

    // 0x141a78469: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4697;

    // 0x141a784b0: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xad;
    *(uint8_t*)0x7fff001fed86 = 0x89;
    *(uint8_t*)0x7fff001fed85 = 0x21;
    *(uint8_t*)0x7fff001fed84 = 0x31;
    *(uint8_t*)0x7fff001fed83 = 0xa7;
    *(uint8_t*)0x7fff001fed82 = 0x32;
    *(uint8_t*)0x7fff001fed81 = 0x8e;
    *(uint64_t*)0x7fff001fed80 = v3989;

    // 0x141a784fa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4892;

    // 0x141a7850b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4909;

    // 0x141a78524: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4940;

    // 0x141a78549: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4986;

    // 0x141a7858a: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141a7859f: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a785a5: cmp edx, esi
    *(bytes<0>*)<sym> = 0x52424a;

    // 0x141a785c5: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x2a3c71;

    // 0x141a7860c: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = v4940;

    // 0x141a78614: cmp r15, rdx
    *(bytes<0>*)<sym> = v5004;

    // 0x141a7862c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t671;
    *(uint8_t*)0x7fff001fedae = t672;
    *(uint8_t*)0x7fff001fedad = t673;
    *(uint8_t*)0x7fff001fedac = t674;
    *(uint8_t*)0x7fff001fedab = t675;
    *(uint8_t*)0x7fff001fedaa = t676;
    *(uint8_t*)0x7fff001feda9 = t677;
    *(uint64_t*)0x7fff001feda8 = v5324;

    // 0x141a78641: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5339;

    // 0x141a7865a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a78667: cmp dword ptr [rbp - 0x98], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a7867f: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5339;

    // 0x141a78689: cmp r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x2a3c71;

    // 0x141a786af: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0xd7;
    *(uint8_t*)0x7fff001fed9d = 0x55;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0x38;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0x42;
    *(uint64_t*)0x7fff001fed98 = v5521;

    // 0x141a78726: mov qword ptr [rcx + r14 - 0x1c0], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v5646;

    // 0x141a7878e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t678;
    *(uint8_t*)0x7fff001fed8e = t679;
    *(uint8_t*)0x7fff001fed8d = t680;
    *(uint8_t*)0x7fff001fed8c = t681;
    *(uint8_t*)0x7fff001fed8b = t682;
    *(uint8_t*)0x7fff001fed8a = t683;
    *(uint8_t*)0x7fff001fed89 = t684;
    *(uint64_t*)0x7fff001fed88 = v5762;

    // 0x141a78829: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t685;
    *(uint8_t*)0x7fff001fed26 = t686;
    *(uint8_t*)0x7fff001fed25 = t687;
    *(uint8_t*)0x7fff001fed24 = t688;
    *(uint8_t*)0x7fff001fed23 = t689;
    *(uint8_t*)0x7fff001fed22 = t690;
    *(uint8_t*)0x7fff001fed21 = t691;
    *(uint64_t*)0x7fff001fed20 = v5944;

    // 0x141a78870: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t692;
    *(uint8_t*)0x7fff001fed2e = t693;
    *(uint8_t*)0x7fff001fed2d = t694;
    *(uint8_t*)0x7fff001fed2c = t695;
    *(uint8_t*)0x7fff001fed2b = t696;
    *(uint8_t*)0x7fff001fed2a = t697;
    *(uint8_t*)0x7fff001fed29 = t698;
    *(uint64_t*)0x7fff001fed28 = v6024;

    // 0x141a7887f: and ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x141a78881: or ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t700;

    // 0x141a78887: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v6055;

    // 0x141a78982: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6346;

    // 0x141a789a2: and ecx, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x141a789a8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t709;
    *(uint8_t*)0x7fff001fee2e = t710;
    *(uint8_t*)0x7fff001fee2d = t711;
    *(uint8_t*)0x7fff001fee2c = t712;
    *(uint8_t*)0x7fff001fee2b = t713;
    *(uint8_t*)0x7fff001fee2a = t714;
    *(uint8_t*)0x7fff001fee29 = t715;
    *(uint64_t*)0x7fff001fee28 = v6390;

    // 0x141a789db: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t716;
    *(uint8_t*)0x7fff001fed96 = t717;
    *(uint8_t*)0x7fff001fed95 = t718;
    *(uint8_t*)0x7fff001fed94 = t719;
    *(uint8_t*)0x7fff001fed93 = t720;
    *(uint8_t*)0x7fff001fed92 = t721;
    *(uint8_t*)0x7fff001fed91 = t722;
    *(uint64_t*)0x7fff001fed90 = v6461;

    // 0x141a78abe: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6725;

    // 0x141a78b08: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29ea4369032ab6f1;

    // 0x141a78b1b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6832;

    // 0x141a78b4e: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x3a;
    *(uint8_t*)0x7fff001fed1e = 0xb1;
    *(uint8_t*)0x7fff001fed1d = 0x5;
    *(uint8_t*)0x7fff001fed1c = 0xe7;
    *(uint8_t*)0x7fff001fed1b = 0xc0;
    *(uint8_t*)0x7fff001fed1a = 0x68;
    *(uint8_t*)0x7fff001fed19 = 0xaf;
    *(uint64_t*)0x7fff001fed18 = v6901;

    // 0x141a78c7f: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7245;

    // 0x141a78d14: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t723;
    *(uint8_t*)0x7fff001fedb6 = t724;
    *(uint8_t*)0x7fff001fedb5 = t725;
    *(uint8_t*)0x7fff001fedb4 = t726;
    *(uint8_t*)0x7fff001fedb3 = t727;
    *(uint8_t*)0x7fff001fedb2 = t728;
    *(uint8_t*)0x7fff001fedb1 = t729;
    *(uint64_t*)0x7fff001fedb0 = v7440;

    // 0x141a78d97: and r14d, 0x3bd05da
    *(bytes<0>*)<sym> = t730;

    // 0x141a78da1: cmp rdx, r11
    *(bytes<0>*)<sym> = t731;

    // 0x141a78da8: or r15d, r14d
    *(bytes<0>*)<sym> = t732;

    // 0x141a78dab: cmp r11, r8
    *(bytes<0>*)<sym> = t733;

    // 0x141a78dae: adc ebx, 0
    *(bytes<0>*)<sym> = t734;

    // 0x141a78db1: sub ebx, r15d
    *(bytes<0>*)<sym> = t735;

    // 0x141a78db4: add ebx, 0x1de82ed
    *(bytes<0>*)<sym> = t736;

    // 0x141a78deb: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7438;

    // 0x141a78df2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7762;

    // 0x141a78e00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7782;

    // 0x141a78e51: and edx, 0x73f0c1
    *(bytes<0>*)<sym> = t737;

    // 0x141a78e57: cmp r8, rsi
    *(bytes<0>*)<sym> = t738;

    // 0x141a78e5a: adc ebx, 0
    *(bytes<0>*)<sym> = t739;

    // 0x141a78e60: cmp r8, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x141a78e63: sbb ebx, edx
    *(bytes<0>*)<sym> = t741;

    // 0x141a78e65: add ebx, 0x139f860
    *(bytes<0>*)<sym> = t742;

    // 0x141a78e80: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x11;
    *(uint8_t*)0x7fff001fedc6 = 0x2e;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0x43;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0xeb;
    *(uint64_t*)0x7fff001fedc0 = v7946;

    // 0x141a78efe: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v8127;

    // 0x141a78f28: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t750;
    *(uint8_t*)0x7fff001fedbe = t751;
    *(uint8_t*)0x7fff001fedbd = t752;
    *(uint8_t*)0x7fff001fedbc = t753;
    *(uint8_t*)0x7fff001fedbb = t754;
    *(uint8_t*)0x7fff001fedba = t755;
    *(uint8_t*)0x7fff001fedb9 = t756;
    *(uint64_t*)0x7fff001fedb8 = v8195;

    // 0x141a78fe9: cmp r14, rsi
    *(bytes<0>*)<sym> = t757;

    // 0x141a78fec: adc edx, r10d
    *(bytes<0>*)<sym> = t758;

    // 0x141a79035: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t759;
    *(uint8_t*)0x7fff001fee46 = t760;
    *(uint8_t*)0x7fff001fee45 = t761;
    *(uint8_t*)0x7fff001fee44 = t762;
    *(uint8_t*)0x7fff001fee43 = t763;
    *(uint8_t*)0x7fff001fee42 = t764;
    *(uint8_t*)0x7fff001fee41 = t765;
    *(uint64_t*)0x7fff001fee40 = v8490;

    // 0x141a79038: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t766;
    *(uint8_t*)0x7fff001fee4e = t767;
    *(uint8_t*)0x7fff001fee4d = t768;
    *(uint8_t*)0x7fff001fee4c = t769;
    *(uint8_t*)0x7fff001fee4b = t770;
    *(uint8_t*)0x7fff001fee4a = t771;
    *(uint8_t*)0x7fff001fee49 = t772;
    *(uint64_t*)0x7fff001fee48 = v7804;

    // 0x141a79040: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t773;
    *(uint8_t*)0x7fff001fee76 = t774;
    *(uint8_t*)0x7fff001fee75 = t775;
    *(uint8_t*)0x7fff001fee74 = t776;
    *(uint8_t*)0x7fff001fee73 = t777;
    *(uint8_t*)0x7fff001fee72 = t778;
    *(uint8_t*)0x7fff001fee71 = t779;
    *(uint64_t*)0x7fff001fee70 = v8514;

    // 0x141a79044: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t780;
    *(uint8_t*)0x7fff001fee96 = t781;
    *(uint8_t*)0x7fff001fee95 = t782;
    *(uint8_t*)0x7fff001fee94 = t783;
    *(uint8_t*)0x7fff001fee93 = t784;
    *(uint8_t*)0x7fff001fee92 = t785;
    *(uint8_t*)0x7fff001fee91 = t786;
    *(uint64_t*)0x7fff001fee90 = v8261;

    // 0x141a79048: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t787;
    *(uint8_t*)0x7fff001feece = t788;
    *(uint8_t*)0x7fff001feecd = t789;
    *(uint8_t*)0x7fff001feecc = t790;
    *(uint8_t*)0x7fff001feecb = t791;
    *(uint8_t*)0x7fff001feeca = t792;
    *(uint8_t*)0x7fff001feec9 = t793;
    *(uint64_t*)0x7fff001feec8 = v8371;

    // 0x141a79056: and r12d, r14d
    *(bytes<0>*)<sym> = t794;

    // 0x141a79082: mov qword ptr [r8 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t795;
    *(uint8_t*)0x7fff001feeee = t796;
    *(uint8_t*)0x7fff001feeed = t797;
    *(uint8_t*)0x7fff001feeec = t798;
    *(uint8_t*)0x7fff001feeeb = t799;
    *(uint8_t*)0x7fff001feeea = t800;
    *(uint8_t*)0x7fff001feee9 = t801;
    *(uint64_t*)0x7fff001feee8 = v8602;

    // 0x141a7909c: mov esi, eax
    *(bytes<0>*)<sym> = t802;

    // 0x141a7909e: or esi, edx
    *(bytes<0>*)<sym> = t803;

    // 0x141a790aa: cmp r11, r13
    *(bytes<0>*)<sym> = t804;

    // 0x141a790b1: add r14d, eax
    *(bytes<0>*)<sym> = t805;

    // 0x141a790ba: cmp r11, rax
    *(bytes<0>*)<sym> = t806;

    // 0x141a790bd: sbb r14d, esi
    *(bytes<0>*)<sym> = t807;

    // 0x141a790c0: add r14d, edx
    *(bytes<0>*)<sym> = t808;

    // 0x141a79145: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t809;
    *(uint8_t*)0x7fff001fef2e = t810;
    *(uint8_t*)0x7fff001fef2d = t811;
    *(uint8_t*)0x7fff001fef2c = t812;
    *(uint8_t*)0x7fff001fef2b = t813;
    *(uint8_t*)0x7fff001fef2a = t814;
    *(uint8_t*)0x7fff001fef29 = t815;
    *(uint64_t*)0x7fff001fef28 = v8879;

    // 0x141a79181: cmp rsi, rax
    *(bytes<0>*)<sym> = t816;

    // 0x141a79184: adc edx, r10d
    *(bytes<0>*)<sym> = t817;

    // 0x141a79229: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t818;
    *(uint8_t*)0x7fff001fef36 = t819;
    *(uint8_t*)0x7fff001fef35 = t820;
    *(uint8_t*)0x7fff001fef34 = t821;
    *(uint8_t*)0x7fff001fef33 = t822;
    *(uint8_t*)0x7fff001fef32 = t823;
    *(uint8_t*)0x7fff001fef31 = t824;
    *(uint64_t*)0x7fff001fef30 = v9175;

    // 0x141a79265: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t825;
    *(uint8_t*)0x7fff001fedf6 = t826;
    *(uint8_t*)0x7fff001fedf5 = t827;
    *(uint8_t*)0x7fff001fedf4 = t828;
    *(uint8_t*)0x7fff001fedf3 = t829;
    *(uint8_t*)0x7fff001fedf2 = t830;
    *(uint8_t*)0x7fff001fedf1 = t831;
    *(uint64_t*)0x7fff001fedf0 = v9226;

    // 0x141a792c4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t832;
    *(uint8_t*)0x7fff001fedde = t833;
    *(uint8_t*)0x7fff001feddd = t834;
    *(uint8_t*)0x7fff001feddc = t835;
    *(uint8_t*)0x7fff001feddb = t836;
    *(uint8_t*)0x7fff001fedda = t837;
    *(uint8_t*)0x7fff001fedd9 = t838;
    *(uint64_t*)0x7fff001fedd8 = v9334;

    // 0x141a792f1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9387;

    // 0x141a79306: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t839;
    *(uint8_t*)0x7fff001fedd6 = t840;
    *(uint8_t*)0x7fff001fedd5 = t841;
    *(uint8_t*)0x7fff001fedd4 = t842;
    *(uint8_t*)0x7fff001fedd3 = t843;
    *(uint8_t*)0x7fff001fedd2 = t844;
    *(uint8_t*)0x7fff001fedd1 = t845;
    *(uint64_t*)0x7fff001fedd0 = v9412;

    // 0x141a7931e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t846;
    *(uint8_t*)0x7fff001fee26 = t847;
    *(uint8_t*)0x7fff001fee25 = t848;
    *(uint8_t*)0x7fff001fee24 = t849;
    *(uint8_t*)0x7fff001fee23 = t850;
    *(uint8_t*)0x7fff001fee22 = t851;
    *(uint8_t*)0x7fff001fee21 = t852;
    *(uint64_t*)0x7fff001fee20 = v9445;

    // 0x141a7935f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9521;

    // 0x141a79388: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t853;
    *(uint8_t*)0x7fff001fef46 = t854;
    *(uint8_t*)0x7fff001fef45 = t855;
    *(uint8_t*)0x7fff001fef44 = t856;
    *(uint8_t*)0x7fff001fef43 = t857;
    *(uint8_t*)0x7fff001fef42 = t858;
    *(uint8_t*)0x7fff001fef41 = t859;
    *(uint64_t*)0x7fff001fef40 = v9579;

    // 0x141a79404: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t860;
    *(uint8_t*)0x7fff001fef96 = t861;
    *(uint8_t*)0x7fff001fef95 = t862;
    *(uint8_t*)0x7fff001fef94 = t863;
    *(uint8_t*)0x7fff001fef93 = t864;
    *(uint8_t*)0x7fff001fef92 = t865;
    *(uint8_t*)0x7fff001fef91 = t866;
    *(uint64_t*)0x7fff001fef90 = v9722;

    // 0x141a79457: mov qword ptr [r9 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t867;
    *(uint8_t*)0x7fff001fef9e = t868;
    *(uint8_t*)0x7fff001fef9d = t869;
    *(uint8_t*)0x7fff001fef9c = t870;
    *(uint8_t*)0x7fff001fef9b = t871;
    *(uint8_t*)0x7fff001fef9a = t872;
    *(uint8_t*)0x7fff001fef99 = t873;
    *(uint64_t*)0x7fff001fef98 = v9806;

    // 0x141a794e1: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t874;
    *(uint8_t*)0x7fff001fefb6 = t875;
    *(uint8_t*)0x7fff001fefb5 = t876;
    *(uint8_t*)0x7fff001fefb4 = t877;
    *(uint8_t*)0x7fff001fefb3 = t878;
    *(uint8_t*)0x7fff001fefb2 = t879;
    *(uint8_t*)0x7fff001fefb1 = t880;
    *(uint64_t*)0x7fff001fefb0 = v10007;

    // 0x141a794fd: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t881;
    *(uint8_t*)0x7fff001fefde = t882;
    *(uint8_t*)0x7fff001fefdd = t883;
    *(uint8_t*)0x7fff001fefdc = t884;
    *(uint8_t*)0x7fff001fefdb = t885;
    *(uint8_t*)0x7fff001fefda = t886;
    *(uint8_t*)0x7fff001fefd9 = t887;
    *(uint64_t*)0x7fff001fefd8 = v10044;

    // 0x141a7950e: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10063;

    // 0x141a7951f: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10076;

    // 0x141a7953e: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t888;
    *(uint8_t*)0x7fff001feff6 = t889;
    *(uint8_t*)0x7fff001feff5 = t890;
    *(uint8_t*)0x7fff001feff4 = t891;
    *(uint8_t*)0x7fff001feff3 = t892;
    *(uint8_t*)0x7fff001feff2 = t893;
    *(uint8_t*)0x7fff001feff1 = t894;
    *(uint64_t*)0x7fff001feff0 = v10099;

    // 0x1404233d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1404233d8;

    // 0x1404233e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1404233e4;

    // 0x14004f01e: push r15
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v10262;

    // 0x14004f020: push r14
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v10238;

    // 0x14004f022: push r13
    *(uint8_t*)0x7fff001fefe7 = t909;
    *(uint8_t*)0x7fff001fefe6 = t910;
    *(uint8_t*)0x7fff001fefe5 = t911;
    *(uint8_t*)0x7fff001fefe4 = t912;
    *(uint8_t*)0x7fff001fefe3 = t913;
    *(uint8_t*)0x7fff001fefe2 = t914;
    *(uint8_t*)0x7fff001fefe1 = t915;
    *(uint64_t*)0x7fff001fefe0 = v10260;

    // 0x14004f024: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10236;

    // 0x14004f026: push rsi
    *(uint8_t*)0x7fff001fefd7 = t916;
    *(uint8_t*)0x7fff001fefd6 = t917;
    *(uint8_t*)0x7fff001fefd5 = t918;
    *(uint8_t*)0x7fff001fefd4 = t919;
    *(uint8_t*)0x7fff001fefd3 = t920;
    *(uint8_t*)0x7fff001fefd2 = t921;
    *(uint8_t*)0x7fff001fefd1 = t922;
    *(uint64_t*)0x7fff001fefd0 = v10246;

    // 0x14004f027: push rdi
    *(uint8_t*)0x7fff001fefcf = t923;
    *(uint8_t*)0x7fff001fefce = t924;
    *(uint8_t*)0x7fff001fefcd = t925;
    *(uint8_t*)0x7fff001fefcc = t926;
    *(uint8_t*)0x7fff001fefcb = t927;
    *(uint8_t*)0x7fff001fefca = t928;
    *(uint8_t*)0x7fff001fefc9 = t929;
    *(uint64_t*)0x7fff001fefc8 = v10278;

    // 0x14004f028: push rbp
    *(uint8_t*)0x7fff001fefc7 = t930;
    *(uint8_t*)0x7fff001fefc6 = t931;
    *(uint8_t*)0x7fff001fefc5 = t932;
    *(uint8_t*)0x7fff001fefc4 = t933;
    *(uint8_t*)0x7fff001fefc3 = t934;
    *(uint8_t*)0x7fff001fefc2 = t935;
    *(uint8_t*)0x7fff001fefc1 = t936;
    *(uint64_t*)0x7fff001fefc0 = v10268;

    // 0x14004f029: push rbx
    *(uint8_t*)0x7fff001fefbf = t937;
    *(uint8_t*)0x7fff001fefbe = t938;
    *(uint8_t*)0x7fff001fefbd = t939;
    *(uint8_t*)0x7fff001fefbc = t940;
    *(uint8_t*)0x7fff001fefbb = t941;
    *(uint8_t*)0x7fff001fefba = t942;
    *(uint8_t*)0x7fff001fefb9 = t943;
    *(uint64_t*)0x7fff001fefb8 = v10276;

    // 0x14004f034: mov ebx, edx
    *(bytes<0>*)<sym> = t944;

    // 0x14004f099: cmp byte ptr [rsi + 0x3d], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004f1c9: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0xf1;
    *(uint64_t*)0x7fff001fef88 = 0x14004f1cc;

    // 0x245c30b6249f032: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t945;
    *(uint8_t*)0x778706f789c97369 = t945;

    // 0x245c30b6249f034: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t946;
    *(uint8_t*)0x778706f789c97369 = t946;

    // 0x245c30b6249f036: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t947;
    *(uint8_t*)0x778706f789c97369 = t947;

    // 0x245c30b6249f038: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t948;
    *(uint8_t*)0x778706f789c97369 = t948;

    // 0x245c30b6249f03a: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t949;
    *(uint8_t*)0x778706f789c97369 = t949;

    // 0x245c30b6249f03c: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t950;
    *(uint8_t*)0x778706f789c97369 = t950;

    // 0x245c30b6249f03e: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t951;
    *(uint8_t*)0x778706f789c97369 = t951;

    // 0x245c30b6249f040: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t952;
    *(uint8_t*)0x778706f789c97369 = t952;

    // 0x245c30b6249f042: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t953;
    *(uint8_t*)0x778706f789c97369 = t953;

    // 0x245c30b6249f044: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t954;
    *(uint8_t*)0x778706f789c97369 = t954;

    // 0x245c30b6249f046: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t955;
    *(uint8_t*)0x778706f789c97369 = t955;

    // 0x245c30b6249f048: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t956;
    *(uint8_t*)0x778706f789c97369 = t956;

    // 0x245c30b6249f04a: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t957;
    *(uint8_t*)0x778706f789c97369 = t957;

    // 0x245c30b6249f04c: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t958;
    *(uint8_t*)0x778706f789c97369 = t958;

    // 0x245c30b6249f04e: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t959;
    *(uint8_t*)0x778706f789c97369 = t959;

    // 0x245c30b6249f050: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t960;
    *(uint8_t*)0x778706f789c97369 = t960;

    // 0x245c30b6249f052: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t961;
    *(uint8_t*)0x778706f789c97369 = t961;

    // 0x245c30b6249f054: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t962;
    *(uint8_t*)0x778706f789c97369 = t962;

    // 0x245c30b6249f056: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t963;
    *(uint8_t*)0x778706f789c97369 = t963;

    // 0x245c30b6249f058: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t964;
    *(uint8_t*)0x778706f789c97369 = t964;

    // 0x245c30b6249f05a: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t965;
    *(uint8_t*)0x778706f789c97369 = t965;

    // 0x245c30b6249f05c: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t966;
    *(uint8_t*)0x778706f789c97369 = t966;

    // 0x245c30b6249f05e: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t967;
    *(uint8_t*)0x778706f789c97369 = t967;

    // 0x245c30b6249f060: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t968;
    *(uint8_t*)0x778706f789c97369 = t968;

    // 0x245c30b6249f062: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t969;
    *(uint8_t*)0x778706f789c97369 = t969;

    // 0x245c30b6249f064: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t970;
    *(uint8_t*)0x778706f789c97369 = t970;

    // 0x245c30b6249f066: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t971;
    *(uint8_t*)0x778706f789c97369 = t971;

    // 0x245c30b6249f068: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t972;
    *(uint8_t*)0x778706f789c97369 = t972;

    // 0x245c30b6249f06a: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t973;
    *(uint8_t*)0x778706f789c97369 = t973;

    // 0x245c30b6249f06c: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t974;
    *(uint8_t*)0x778706f789c97369 = t974;

    // 0x245c30b6249f06e: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t975;
    *(uint8_t*)0x778706f789c97369 = t975;

    // 0x245c30b6249f070: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t976;
    *(uint8_t*)0x778706f789c97369 = t976;

    // 0x245c30b6249f072: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t977;
    *(uint8_t*)0x778706f789c97369 = t977;

    // 0x245c30b6249f074: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t978;
    *(uint8_t*)0x778706f789c97369 = t978;

    // 0x245c30b6249f076: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t979;
    *(uint8_t*)0x778706f789c97369 = t979;

    // 0x245c30b6249f078: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t980;
    *(uint8_t*)0x778706f789c97369 = t980;

    // 0x245c30b6249f07a: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t981;
    *(uint8_t*)0x778706f789c97369 = t981;

    // 0x245c30b6249f07c: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t982;
    *(uint8_t*)0x778706f789c97369 = t982;

    // 0x245c30b6249f07e: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t983;
    *(uint8_t*)0x778706f789c97369 = t983;

    // 0x245c30b6249f080: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t984;
    *(uint8_t*)0x778706f789c97369 = t984;

    // 0x245c30b6249f082: add byte ptr [rax], al
    *(uint8_t*)0x778706f789c97369 = t985;
    *(uint8_t*)0x778706f789c97369 = t985;
```
