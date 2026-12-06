# Devirtualized pseudocode — chain bdll_18040375d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040375d` |
| seed | `0x13c31f395d4d18ed` |
| insns_emulated | `4000` |
| expected_insns | `2080` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4fed43` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1952 |
| raw mem_writes | 5728 |
| stmts after lifting | 7680 |
| constant-only writes before fold | 5568 |
| constant-only writes after fold  | 5568 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 5023 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4fed45
```

## CSE common sub-expressions

```
    t1 = (v4326 ^ v4324)
    t2 = (v4328 * v4324)
    t3 = (v4339 >> 0x3c)
    t4 = (v4365 >> 0xc)
    t5 = zext<?>(v4376)
    t6 = (v4369 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
    t7 = (v4379 ^ v4335)
    t8 = (v4386 * v4324)
    t9 = (v4399 ^ v4397)
   t10 = (v4401 * v4397)
   t11 = (v4412 >> 0x3c)
   t12 = (v4421 >> 0xc)
   t13 = zext<?>(v4432)
   t14 = (v4425 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t15 = (v4435 ^ v4408)
   t16 = (v4442 * v4397)
   t17 = (v4393 ^ v4449)
   t18 = (v4460 + v4453)
   t19 = (v4472 ^ v4470)
   t20 = (v4474 * v4470)
   t21 = (v4485 >> 0x3c)
   t22 = (v4494 >> 0xc)
   t23 = zext<?>(v4505)
   t24 = (v4498 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t25 = (v4508 ^ v4481)
   t26 = (v4515 * v4470)
   t27 = (v4522 ^ v4449)
   t28 = (v4533 ^ v4526)
   t29 = (v4544 ^ v4542)
   t30 = (v4546 * v4542)
   t31 = (v4557 >> 0x3c)
   t32 = (v4566 >> 0xc)
   t33 = zext<?>(v4577)
   t34 = (v4570 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t35 = (v4580 ^ v4553)
   t36 = (v4587 * v4542)
   t37 = (v4594 ^ v4449)
   t38 = (v4605 ^ v4598)
   t39 = (v4607 | v4535)
   t40 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t41 = (v3812 ^ v4662)
   t42 = (v4664 * v4662)
   t43 = (v4675 >> 0x3c)
   t44 = (v4684 >> 0xc)
   t45 = zext<?>(v4695)
   t46 = (v4688 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t47 = (v4698 ^ v4671)
   t48 = (v4705 * v4662)
   t49 = (v4712 ^ v4449)
   t50 = concat(0x0, ((v4738 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4742)
   t52 = (v4743 * v4462)
   t53 = (v4833 - v4750)
   t54 = (v4835 + 0x27c18)
   t55 = (v4851 + v4750)
   t56 = (v4820 - v4855)
   t57 = (v4871 + v4863)
   t58 = (v4885 ^ v4881)
   t59 = (v4887 * v4881)
   t60 = (v4898 >> 0x3c)
   t61 = (v4907 >> 0x18)
   t62 = zext<?>(v4918)
   t63 = (v4911 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t64 = (v4921 ^ v4894)
   t65 = (v4928 * v4881)
   t66 = (v4941 ^ v4939)
   t67 = (v4945 * v4939)
   t68 = (v4956 >> 0x3c)
   t69 = (v4965 >> 0x18)
   t70 = zext<?>(v4976)
   t71 = (v4969 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t72 = (v4979 ^ v4952)
   t73 = (v4986 * v4939)
   t74 = (v4993 ^ v4935)
   t75 = (v5004 ^ v4997)
   t76 = (v5015 ^ v5013)
   t77 = (v5019 * v5013)
   t78 = (v5030 >> 0x3c)
   t79 = (v5039 >> 0x18)
   t80 = zext<?>(v5050)
   t81 = (v5043 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t82 = (v5053 ^ v5026)
   t83 = (v5060 * v5013)
   t84 = (v5067 ^ v4935)
   t85 = (v5078 ^ v5071)
   t86 = (v5080 | v5006)
   t87 = concat(extract<63:8>(v5006), ((v5116 == 1) ? 0x1 : 0x0))
   t88 = (v5122 ^ v5120)
   t89 = (v5124 * v5120)
   t90 = (v5135 >> 0x3c)
   t91 = (v5144 >> 0x18)
   t92 = zext<?>(v5155)
   t93 = (v5148 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t94 = (v5158 ^ v5131)
   t95 = (v5165 * v5120)
   t96 = concat(0x0, (0x1 & ((v5116 == 1) ? 0x1 : 0x0)))
   t97 = (v5172 ^ v4935)
   t98 = concat(0x0, ((v5207 == 1) ? 0x1 : 0x0))
   t99 = (v5213 ^ v5211)
  t100 = (v5215 * v5211)
  t101 = (v5226 >> 0x3c)
  t102 = (v5235 >> 0x18)
  t103 = zext<?>(v5246)
  t104 = (v5239 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t105 = zext<?>(v5257)
  t106 = zext<?>(v5260)
  t107 = (v5249 ^ v5222)
  t108 = (v5279 * v5211)
  t109 = (v5286 ^ v4935)
  t110 = (v5307 - v5299)
  t111 = (v5376 + v5309)
  t112 = (v5378 * v5261)
  t113 = (v5299 + v5539)
  t114 = (v5567 - v5565)
  t115 = concat(extract<63:8>(v5261), 0x0)
  t116 = (v5878 + v5290)
  t117 = (v5888 + v5860)
  t118 = (v5880 + v5925)
  t119 = (v5851 - v5949)
  t120 = (v5951 - v5959)
  t121 = (v5961 - v5590)
  t122 = (v6025 + v5971)
  t123 = (v6046 - v5949)
  t124 = (v6074 - v5959)
  t125 = (v6082 - v5969)
  t126 = (v6110 + v6102)
  t127 = (v5890 + v5969)
  t128 = (v6128 + v6140)
  t129 = (v6142 + v6136)
  t130 = zext<?>(v6190)
  t131 = (v6198 - v6191)
  t132 = (v6221 | v6223)
  t133 = (v6232 * v6200)
  t134 = (v6265 - v6191)
  t135 = (v6273 - v6250)
  t136 = (v6289 + v6281)
  t137 = (v5933 * v6219)
  t138 = (v5941 - v6299)
  t139 = (v6313 + v6305)
  t140 = (v6400 - v6358)
  t141 = (v6440 >> 0x35)
  t142 = (v6358 ^ v6462)
  t143 = zext<?>(v6480)
  t144 = zext<?>(v6489)
  t145 = (v6509 * v6490)
  t146 = (v6511 - v6464)
  t147 = (v6529 * v6188)
  t148 = (v6531 - v6449)
  t149 = (v6590 * v6303)
  t150 = (v6580 - v6598)
  t151 = (v6621 + v6613)
  t152 = (v6613 - v6633)
  t153 = (v6656 + v6648)
  t154 = (v6658 + 0x39f85)
  t155 = (v6691 + v6699)
  t156 = (v6711 - v6337)
  t157 = (v6191 + v6250)
  t158 = (v6787 - v6250)
  t159 = (v6779 + v6797)
  t160 = (v6789 - v6797)
  t161 = (v6817 + v6801)
  t162 = (v6866 - v6464)
  t163 = (v6868 + v6859)
  t164 = (v6884 - v6464)
  t165 = (v6896 * v6886)
  t166 = (v6876 - v6898)
  t167 = (v6912 + v6910)
  t168 = (v6886 - v6898)
  t169 = (v6898 + v6464)
  t170 = (v6930 + v6938)
  t171 = (v6922 - v6938)
  t172 = (v6958 + v6942)
  t173 = (v6990 - v6983)
  t174 = (v6992 + v7000)
  t175 = (v7010 * v7002)
  t176 = (v6983 + v7012)
  t177 = (v6402 - v7016)
  t178 = (v7024 + v7000)
  t179 = (v7002 - v7040)
  t180 = (v7044 - v7012)
  t181 = (v7040 + v7016)
  t182 = (v7068 + v7060)
  t183 = (v7070 + v7078)
  t184 = (v7107 * v7103)
  t185 = (v7109 + v7101)
  t186 = (v7123 - v7101)
  t187 = (v7133 * v7103)
  t188 = (v7168 - v7170)
  t189 = (v7180 * v7172)
  t190 = (v7121 - v7170)
  t191 = (v7186 - v7182)
  t192 = (v7172 - v7182)
  t193 = (v7228 - v7213)
  t194 = (v7248 | v7257)
  t195 = (v7268 | v6772)
  t196 = (v6525 + v6464)
  t197 = (v7143 - v7289)
  t198 = (v7305 + v7297)
  t199 = (v7319 - v7289)
  t200 = (v7329 * v7257)
  t201 = (v7352 - v7289)
  t202 = (v7362 - v7337)
  t203 = (v7384 | v7257)
  t204 = (v7125 + v7135)
  t205 = (v7413 * v7386)
  t206 = (v7421 + v7405)
  t207 = (v7448 + v7446)
  t208 = (v7450 + v7213)
  t209 = (v7244 + v7452)
  t210 = (v7479 + v7337)
  t211 = (v7382 + v7481)
  t212 = (v7514 + v7510)
  t213 = (v7538 * v7386)
  t214 = (v7546 + v7530)
  t215 = (v7569 + v7446)
  t216 = -(v7571)
  t217 = (v7593 - v7571)
  t218 = (v7611 * v7386)
  t219 = (v7619 + v7603)
  t220 = (v7655 * v7275)
  t221 = (v7661 + v7657)
  t222 = (v7663 * v3918)
  t223 = (v7686 + v6337)
  t224 = (v7688 + v6723)
  t225 = (v7736 + v6598)
  t226 = (v7744 + v6633)
  t227 = (v7760 + v6755)
  t228 = (v7776 + v7768)
  t229 = (v7778 + v6150)
  t230 = (v8089 * v8048)
  t231 = (v8097 ^ v8095)
  t232 = (v8101 * v8095)
  t233 = (v8112 >> 0x3c)
  t234 = (v8121 >> 0x8)
  t235 = zext<?>(v8132)
  t236 = (v8125 >> (zext<64>(extract<7:0>(v8114)) & 0x3f))
  t237 = (v8135 ^ v8108)
  t238 = (v8142 * v8095)
  t239 = (v8157 ^ v8155)
  t240 = (v8161 * v8155)
  t241 = (v8172 >> 0x3c)
  t242 = (v8181 >> 0x8)
  t243 = zext<?>(v8192)
  t244 = (v8185 >> (zext<64>(extract<7:0>(v8174)) & 0x3f))
  t245 = (v8195 ^ v8168)
  t246 = (v8202 * v8155)
  t247 = (v8209 ^ v8153)
  t248 = (v8220 ^ v8213)
  t249 = (v8242 ^ v8240)
  t250 = (v8255 * v8240)
  t251 = (v8266 >> 0x3c)
  t252 = (v8275 >> 0x8)
  t253 = zext<?>(v8293)
  t254 = (v8286 >> (zext<64>(extract<7:0>(v8268)) & 0x3f))
  t255 = (v8296 ^ v8262)
  t256 = (v8303 * v8240)
  t257 = (v8310 ^ v8153)
  t258 = (v8332 ^ v8314)
  t259 = (v8354 ^ v8352)
  t260 = (v8356 * v8352)
  t261 = (v8367 >> 0x3c)
  t262 = (v8376 >> 0x8)
  t263 = zext<?>(v8387)
  t264 = (v8380 >> (zext<64>(extract<7:0>(v8369)) & 0x3f))
  t265 = (v8390 ^ v8363)
  t266 = (v8397 * v8352)
  t267 = (v8404 ^ v8153)
  t268 = (v8435 ^ v8428)
  t269 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
  t270 = (v8468 ^ v8466)
  t271 = (v8472 * v8466)
  t272 = (v8483 >> 0x3c)
  t273 = (v8509 >> 0xc)
  t274 = zext<?>(v8520)
  t275 = (v8513 >> (zext<64>(extract<7:0>(v8485)) & 0x3f))
  t276 = (v8532 ^ v8530)
  t277 = (v8534 * v8530)
  t278 = (v8545 >> 0x3c)
  t279 = (v8554 >> 0xc)
  t280 = zext<?>(v8565)
  t281 = (v8558 >> (zext<64>(extract<7:0>(v8547)) & 0x3f))
  t282 = (v8523 ^ v8479)
  t283 = (v8575 * v8466)
  t284 = (v8568 ^ v8541)
  t285 = (v8586 * v8530)
  t286 = (v8593 ^ v8582)
  t287 = (v8610 ^ v8606)
  t288 = (v8612 * v8606)
  t289 = (v8623 >> 0x3c)
  t290 = (v8632 >> 0xc)
  t291 = zext<?>(v8649)
  t292 = (v8642 >> (zext<64>(extract<7:0>(v8625)) & 0x3f))
  t293 = (v8659 ^ v8597)
  t294 = (v8652 ^ v8619)
  t295 = (v8668 * v8606)
  t296 = (v8675 ^ v8604)
  t297 = (v8699 ^ v8679)
  t298 = (v8701 | v8661)
  t299 = concat(extract<63:8>(v8604), ((v8759 == 1) ? 0x1 : 0x0))
  t300 = (v8765 ^ v8763)
  t301 = (v8780 * v8763)
  t302 = (v8791 >> 0x3c)
  t303 = (v8800 >> 0xc)
  t304 = zext<?>(v8811)
  t305 = (v8804 >> (zext<64>(extract<7:0>(v8793)) & 0x3f))
  t306 = (v8814 ^ v8787)
  t307 = (v8821 * v8763)
  t308 = concat(extract<63:8>(v8604), 0x0)
  t309 = (v8828 ^ v8686)
  t310 = concat(0x0, ((v8854 == 1) ? 0x1 : 0x0))
  t311 = (v8880 | v8222)
  t312 = (v8904 * v8902)
  t313 = (v8921 + v8906)
  t314 = (v8444 | v8882)
  t315 = concat(0x0, ((v8993 == 0) ? 0x1 : 0x0))
  t316 = concat(0x0, (((v8993 == 0) ? 0x1 : 0x0) | 0x1))
  t317 = concat(0x0, ((((v8993 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f))
  t318 = zext<?>(v9012)
  t319 = (v9033 * v9015)
  t320 = (v9039 + v9035)
  t321 = (v9041 * v7425)
  t322 = (v8767 - v9232)
  t323 = (v8902 ^ v9663)
  t324 = (v9667 * v9663)
  t325 = (v9678 >> 0x3c)
  t326 = (v9702 >> 0x3c)
  t327 = zext<?>(v9713)
  t328 = (v9706 >> (zext<64>(extract<7:0>(v9680)) & 0x3f))
  t329 = (v9716 ^ v9674)
  t330 = (v9723 * v9663)
  t331 = (v9736 ^ v9734)
  t332 = (v9738 * v9734)
  t333 = (v9749 >> 0x3c)
  t334 = (v9758 >> 0x3c)
  t335 = zext<?>(v9769)
  t336 = (v9762 >> (zext<64>(extract<7:0>(v9751)) & 0x3f))
  t337 = (v9772 ^ v9745)
  t338 = (v9779 * v9734)
  t339 = (v9730 ^ v9786)
  t340 = (v9797 + v9790)
  t341 = (v9809 ^ v9807)
  t342 = (v9811 * v9807)
  t343 = (v9822 >> 0x3c)
  t344 = (v9831 >> 0x3c)
  t345 = zext<?>(v9842)
  t346 = (v9835 >> (zext<64>(extract<7:0>(v9824)) & 0x3f))
  t347 = (v9845 ^ v9818)
  t348 = (v9852 * v9807)
  t349 = (v9859 ^ v9786)
  t350 = (v9870 ^ v9863)
  t351 = (v9881 ^ v9879)
  t352 = (v9894 * v9879)
  t353 = (v9905 >> 0x3c)
  t354 = (v9914 >> 0x3c)
  t355 = zext<?>(v9925)
  t356 = (v9918 >> (zext<64>(extract<7:0>(v9907)) & 0x3f))
  t357 = (v9928 ^ v9901)
  t358 = (v9935 * v9879)
  t359 = (v9942 ^ v9786)
  t360 = (v9953 ^ v9946)
  t361 = (v9955 | v9872)
  t362 = concat(0x0, ((v9974 == 1) ? 0x1 : 0x0))
  t363 = (v9980 ^ v9978)
  t364 = (v9982 * v9978)
  t365 = (v9993 >> 0x3c)
  t366 = (v10002 >> 0x3c)
  t367 = zext<?>(v10013)
  t368 = (v10006 >> (zext<64>(extract<7:0>(v9995)) & 0x3f))
  t369 = (v10016 ^ v9989)
  t370 = (v10023 * v9978)
  t371 = (v10030 ^ v9786)
  t372 = concat(0x0, ((v10056 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v10060)
  t374 = (v10061 * v9799)
  t375 = (v10301 - v10144)
  t376 = (v10311 + v10144)
  t377 = (v10480 - v10487)
  t378 = (v10503 + v10495)
  t379 = (v10549 - v10528)
  t380 = concat(0x0, ((v10573 == 1) ? 0x1 : 0x0))
  t381 = (v10586 ^ v10584)
  t382 = (v10588 * v10584)
  t383 = (v10599 >> 0x3c)
  t384 = (v10608 >> 0x8)
  t385 = zext<?>(v10619)
  t386 = (v10612 >> (zext<64>(extract<7:0>(v10601)) & 0x3f))
  t387 = (v10622 ^ v10595)
  t388 = (v10640 * v10584)
  t389 = (v10647 ^ v8153)
  t390 = (v10651 - v10528)
  t391 = (v10674 + v10666)
  t392 = (v10686 ^ v10684)
  t393 = (v10688 * v10684)
  t394 = (v10699 >> 0x3c)
  t395 = concat(extract<63:8>(v10695), 0x4c)
  t396 = (v10708 >> 0xc)
  t397 = zext<?>(v10721)
  t398 = (v10714 >> (zext<64>(extract<7:0>(v10701)) & 0x3f))
  t399 = (v10724 ^ v10710)
  t400 = (v10731 * v10684)
  t401 = (v10738 ^ v8604)
  t402 = (v10774 - v10528)
  t403 = (v10800 - v10766)
  t404 = (v10822 + v10814)
  t405 = (v10766 + v9089)
  t406 = (v10848 + v10840)
  t407 = (v10905 * v9665)
  t408 = (v10922 + v9167)
  t409 = (v10924 - v10901)
  t410 = (v10901 + v10907)
  t411 = concat(extract<63:8>(v10940), 0x0)
  t412 = concat(extract<63:8>(v10940), 0x7e)
  t413 = (v11142 - v11140)
  t414 = (v11162 - v11169)
  t415 = (v11185 + v11177)
  t416 = zext<?>(v11228)
  t417 = (v11229 - v11169)
  t418 = (v11300 - v11302)
  t419 = (v11359 + v11302)
  t420 = (v11382 * v11226)
  t421 = zext<?>(v11395)
  t422 = zext<?>(v11398)
  t423 = (v11407 - v11399)
  t424 = (v11431 + v11399)
  t425 = (v11454 * v11226)
  t426 = (v11456 * v11460)
  t427 = (v11462 + v11384)
  t428 = (v11485 * v11460)
  t429 = (v11491 + v11487)
  t430 = (v11501 * v8048)
  t431 = (v11503 * v11460)
  t432 = (v11511 + v8159)
  t433 = (v11493 * v9167)
  t434 = (v12272 & v12270)
  t435 = (v12612 >> 0x21)
  t436 = zext<?>(v12621)
  t437 = (v12642 * v12274)
  t438 = zext<?>(v12660)
  t439 = zext<?>(v12665)
  t440 = (v12666 << 0x21)
  t441 = (v12674 + v12649)
  t442 = zext<?>(v12689)
  t443 = zext<?>(v12692)
  t444 = (v12700 >> 0x18)
  t445 = concat(0x0, ((v12720 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v12728)
  t447 = zext<?>(v12739)
  t448 = zext<?>(v12742)
  t449 = (v12740 << 0x18)
  t450 = (v12693 | v12750)
  t451 = (v12702 >> 0x30)
  t452 = concat(0x0, ((v12783 == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v12787)
  t454 = concat(0x0, ((v12804 == 1) ? 0x1 : 0x0))
  t455 = zext<?>(v12944)
  t456 = zext<?>(v12952)
  t457 = zext<?>(v12961)
  t458 = (v12757 & v12626)
  t459 = (v12962 << 0x30)
  t460 = (v12977 + v12985)
  t461 = (v13158 - v13160)
  t462 = (v13176 - v13160)
  t463 = (v13247 + v9089)
  t464 = (v13249 + v10742)
  t465 = (v13362 + v12812)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2050)
  t474 = extract<55:48>(v2050)
  t475 = extract<47:40>(v2050)
  t476 = extract<39:32>(v2050)
  t477 = extract<31:24>(v2050)
  t478 = extract<23:16>(v2050)
  t479 = extract<15:8>(v2050)
  t480 = extract<63:56>(v2056)
  t481 = extract<55:48>(v2056)
  t482 = extract<47:40>(v2056)
  t483 = extract<39:32>(v2056)
  t484 = extract<31:24>(v2056)
  t485 = extract<23:16>(v2056)
  t486 = extract<15:8>(v2056)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2049)
  t495 = extract<55:48>(v2049)
  t496 = extract<47:40>(v2049)
  t497 = extract<39:32>(v2049)
  t498 = extract<31:24>(v2049)
  t499 = extract<23:16>(v2049)
  t500 = extract<15:8>(v2049)
  t501 = extract<63:56>(v2055)
  t502 = extract<55:48>(v2055)
  t503 = extract<47:40>(v2055)
  t504 = extract<39:32>(v2055)
  t505 = extract<31:24>(v2055)
  t506 = extract<23:16>(v2055)
  t507 = extract<15:8>(v2055)
  t508 = extract<63:56>(v2054)
  t509 = extract<55:48>(v2054)
  t510 = extract<47:40>(v2054)
  t511 = extract<39:32>(v2054)
  t512 = extract<31:24>(v2054)
  t513 = extract<23:16>(v2054)
  t514 = extract<15:8>(v2054)
  t515 = extract<63:56>(v2051)
  t516 = extract<55:48>(v2051)
  t517 = extract<47:40>(v2051)
  t518 = extract<39:32>(v2051)
  t519 = extract<31:24>(v2051)
  t520 = extract<23:16>(v2051)
  t521 = extract<15:8>(v2051)
  t522 = extract<63:56>(v2247)
  t523 = extract<55:48>(v2247)
  t524 = extract<47:40>(v2247)
  t525 = extract<39:32>(v2247)
  t526 = extract<31:24>(v2247)
  t527 = extract<23:16>(v2247)
  t528 = extract<15:8>(v2247)
  t529 = extract<63:56>(v2058)
  t530 = extract<55:48>(v2058)
  t531 = extract<47:40>(v2058)
  t532 = extract<39:32>(v2058)
  t533 = extract<31:24>(v2058)
  t534 = extract<23:16>(v2058)
  t535 = extract<15:8>(v2058)
  t536 = extract<63:56>(v2053)
  t537 = extract<55:48>(v2053)
  t538 = extract<47:40>(v2053)
  t539 = extract<39:32>(v2053)
  t540 = extract<31:24>(v2053)
  t541 = extract<23:16>(v2053)
  t542 = extract<15:8>(v2053)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v3814)
  t551 = extract<55:48>(v3814)
  t552 = extract<47:40>(v3814)
  t553 = extract<39:32>(v3814)
  t554 = extract<31:24>(v3814)
  t555 = extract<23:16>(v3814)
  t556 = extract<15:8>(v3814)
  t557 = extract<63:56>(v3827)
  t558 = extract<55:48>(v3827)
  t559 = extract<47:40>(v3827)
  t560 = extract<39:32>(v3827)
  t561 = extract<31:24>(v3827)
  t562 = extract<23:16>(v3827)
  t563 = extract<15:8>(v3827)
  t564 = extract<63:56>(v3840)
  t565 = extract<55:48>(v3840)
  t566 = extract<47:40>(v3840)
  t567 = extract<39:32>(v3840)
  t568 = extract<31:24>(v3840)
  t569 = extract<23:16>(v3840)
  t570 = extract<15:8>(v3840)
  t571 = extract<63:56>(v3853)
  t572 = extract<55:48>(v3853)
  t573 = extract<47:40>(v3853)
  t574 = extract<39:32>(v3853)
  t575 = extract<31:24>(v3853)
  t576 = extract<23:16>(v3853)
  t577 = extract<15:8>(v3853)
  t578 = extract<63:56>(v3866)
  t579 = extract<55:48>(v3866)
  t580 = extract<47:40>(v3866)
  t581 = extract<39:32>(v3866)
  t582 = extract<31:24>(v3866)
  t583 = extract<23:16>(v3866)
  t584 = extract<15:8>(v3866)
  t585 = extract<63:56>(v3879)
  t586 = extract<55:48>(v3879)
  t587 = extract<47:40>(v3879)
  t588 = extract<39:32>(v3879)
  t589 = extract<31:24>(v3879)
  t590 = extract<23:16>(v3879)
  t591 = extract<15:8>(v3879)
  t592 = extract<63:56>(v3905)
  t593 = extract<55:48>(v3905)
  t594 = extract<47:40>(v3905)
  t595 = extract<39:32>(v3905)
  t596 = extract<31:24>(v3905)
  t597 = extract<23:16>(v3905)
  t598 = extract<15:8>(v3905)
  t599 = extract<63:56>(v3918)
  t600 = extract<55:48>(v3918)
  t601 = extract<47:40>(v3918)
  t602 = extract<39:32>(v3918)
  t603 = extract<31:24>(v3918)
  t604 = extract<23:16>(v3918)
  t605 = extract<15:8>(v3918)
  t606 = extract<31:0>(v4341)
  t607 = extract<31:0>(v4414)
  t608 = extract<31:0>(v4487)
  t609 = extract<31:0>(v4559)
  t610 = extract<31:0>(v4677)
  t611 = (v4716 - v4723)
  t612 = (extract<31:0>(v4740) & extract<31:0>(v4660))
  t613 = extract<31:0>(v4900)
  t614 = extract<31:0>(v4958)
  t615 = extract<31:0>(v5032)
  t616 = extract<31:0>(v5137)
  t617 = (v5185 - v5192)
  t618 = extract<31:0>(v5228)
  t619 = (0x1 & ((v5116 == 1) ? 0x1 : 0x0))
  t620 = zext<?>(v5256)
  t621 = (extract<31:0>(v5209) & v5257)
  t622 = extract<63:56>(v5261)
  t623 = extract<55:48>(v5261)
  t624 = extract<47:40>(v5261)
  t625 = extract<39:32>(v5261)
  t626 = extract<31:24>(v5260)
  t627 = extract<23:16>(v5260)
  t628 = extract<15:8>(v5260)
  t629 = extract<63:56>(v5299)
  t630 = extract<55:48>(v5299)
  t631 = extract<47:40>(v5299)
  t632 = extract<39:32>(v5299)
  t633 = extract<31:24>(v5299)
  t634 = extract<23:16>(v5299)
  t635 = extract<15:8>(v5299)
  t636 = extract<63:56>(v5539)
  t637 = extract<55:48>(v5539)
  t638 = extract<47:40>(v5539)
  t639 = extract<39:32>(v5539)
  t640 = extract<31:24>(v5539)
  t641 = extract<23:16>(v5539)
  t642 = extract<15:8>(v5539)
  t643 = extract<63:56>(v5693)
  t644 = extract<55:48>(v5693)
  t645 = extract<47:40>(v5693)
  t646 = extract<39:32>(v5693)
  t647 = extract<31:24>(v5693)
  t648 = extract<23:16>(v5693)
  t649 = extract<15:8>(v5693)
  t650 = extract<63:56>(v5710)
  t651 = extract<55:48>(v5710)
  t652 = extract<47:40>(v5710)
  t653 = extract<39:32>(v5710)
  t654 = extract<31:24>(v5710)
  t655 = extract<23:16>(v5710)
  t656 = extract<15:8>(v5710)
  t657 = extract<63:56>(v6150)
  t658 = extract<55:48>(v6150)
  t659 = extract<47:40>(v6150)
  t660 = extract<39:32>(v6150)
  t661 = extract<31:24>(v6150)
  t662 = extract<23:16>(v6150)
  t663 = extract<15:8>(v6150)
  t664 = (0x1476cab & extract<31:0>(v6188))
  t665 = extract<63:56>(v6200)
  t666 = extract<55:48>(v6200)
  t667 = extract<47:40>(v6200)
  t668 = extract<39:32>(v6200)
  t669 = extract<31:24>(v6200)
  t670 = extract<23:16>(v6200)
  t671 = extract<15:8>(v6200)
  t672 = extract<63:56>(v6232)
  t673 = extract<55:48>(v6232)
  t674 = extract<47:40>(v6232)
  t675 = extract<39:32>(v6232)
  t676 = extract<31:24>(v6232)
  t677 = extract<23:16>(v6232)
  t678 = extract<15:8>(v6232)
  t679 = extract<63:56>(v6337)
  t680 = extract<55:48>(v6337)
  t681 = extract<47:40>(v6337)
  t682 = extract<39:32>(v6337)
  t683 = extract<31:24>(v6337)
  t684 = extract<23:16>(v6337)
  t685 = extract<15:8>(v6337)
  t686 = extract<63:56>(v6404)
  t687 = extract<55:48>(v6404)
  t688 = extract<47:40>(v6404)
  t689 = extract<39:32>(v6404)
  t690 = extract<31:24>(v6404)
  t691 = extract<23:16>(v6404)
  t692 = extract<15:8>(v6404)
  t693 = extract<63:56>(v6442)
  t694 = extract<55:48>(v6442)
  t695 = extract<47:40>(v6442)
  t696 = extract<39:32>(v6442)
  t697 = extract<31:24>(v6442)
  t698 = extract<23:16>(v6442)
  t699 = extract<15:8>(v6442)
  t700 = (0x9770809d + extract<31:0>(v6462))
  t701 = (v6480 + 0x707b69fc)
  t702 = extract<63:56>(v6490)
  t703 = extract<55:48>(v6490)
  t704 = extract<47:40>(v6490)
  t705 = extract<39:32>(v6490)
  t706 = extract<31:24>(v6489)
  t707 = extract<23:16>(v6489)
  t708 = extract<15:8>(v6489)
  t709 = extract<63:56>(v6543)
  t710 = extract<55:48>(v6543)
  t711 = extract<47:40>(v6543)
  t712 = extract<39:32>(v6543)
  t713 = extract<31:24>(v6543)
  t714 = extract<23:16>(v6543)
  t715 = extract<15:8>(v6543)
  t716 = extract<63:56>(v6598)
  t717 = extract<55:48>(v6598)
  t718 = extract<47:40>(v6598)
  t719 = extract<39:32>(v6598)
  t720 = extract<31:24>(v6598)
  t721 = extract<23:16>(v6598)
  t722 = extract<15:8>(v6598)
  t723 = extract<63:56>(v6633)
  t724 = extract<55:48>(v6633)
  t725 = extract<47:40>(v6633)
  t726 = extract<39:32>(v6633)
  t727 = extract<31:24>(v6633)
  t728 = extract<23:16>(v6633)
  t729 = extract<15:8>(v6633)
  t730 = extract<63:56>(v6723)
  t731 = extract<55:48>(v6723)
  t732 = extract<47:40>(v6723)
  t733 = extract<39:32>(v6723)
  t734 = extract<31:24>(v6723)
  t735 = extract<23:16>(v6723)
  t736 = extract<15:8>(v6723)
  t737 = extract<63:56>(v6755)
  t738 = extract<55:48>(v6755)
  t739 = extract<47:40>(v6755)
  t740 = extract<39:32>(v6755)
  t741 = extract<31:24>(v6755)
  t742 = extract<23:16>(v6755)
  t743 = extract<15:8>(v6755)
  t744 = extract<63:56>(v6831)
  t745 = extract<55:48>(v6831)
  t746 = extract<47:40>(v6831)
  t747 = extract<39:32>(v6831)
  t748 = extract<31:24>(v6831)
  t749 = extract<23:16>(v6831)
  t750 = extract<15:8>(v6831)
  t751 = extract<63:56>(v6821)
  t752 = extract<55:48>(v6821)
  t753 = extract<47:40>(v6821)
  t754 = extract<39:32>(v6821)
  t755 = extract<31:24>(v6821)
  t756 = extract<23:16>(v6821)
  t757 = extract<15:8>(v6821)
  t758 = extract<63:56>(v6962)
  t759 = extract<55:48>(v6962)
  t760 = extract<47:40>(v6962)
  t761 = extract<39:32>(v6962)
  t762 = extract<31:24>(v6962)
  t763 = extract<23:16>(v6962)
  t764 = extract<15:8>(v6962)
  t765 = extract<63:56>(v7082)
  t766 = extract<55:48>(v7082)
  t767 = extract<47:40>(v7082)
  t768 = extract<39:32>(v7082)
  t769 = extract<31:24>(v7082)
  t770 = extract<23:16>(v7082)
  t771 = extract<15:8>(v7082)
  t772 = extract<63:56>(v7182)
  t773 = extract<55:48>(v7182)
  t774 = extract<47:40>(v7182)
  t775 = extract<39:32>(v7182)
  t776 = extract<31:24>(v7182)
  t777 = extract<23:16>(v7182)
  t778 = extract<15:8>(v7182)
  t779 = extract<63:56>(v7213)
  t780 = extract<55:48>(v7213)
  t781 = extract<47:40>(v7213)
  t782 = extract<39:32>(v7213)
  t783 = extract<31:24>(v7213)
  t784 = extract<23:16>(v7213)
  t785 = extract<15:8>(v7213)
  t786 = extract<63:56>(v7337)
  t787 = extract<55:48>(v7337)
  t788 = extract<47:40>(v7337)
  t789 = extract<39:32>(v7337)
  t790 = extract<31:24>(v7337)
  t791 = extract<23:16>(v7337)
  t792 = extract<15:8>(v7337)
  t793 = extract<63:56>(v7425)
  t794 = extract<55:48>(v7425)
  t795 = extract<47:40>(v7425)
  t796 = extract<39:32>(v7425)
  t797 = extract<31:24>(v7425)
  t798 = extract<23:16>(v7425)
  t799 = extract<15:8>(v7425)
  t800 = extract<63:56>(v7460)
  t801 = extract<55:48>(v7460)
  t802 = extract<47:40>(v7460)
  t803 = extract<39:32>(v7460)
  t804 = extract<31:24>(v7460)
  t805 = extract<23:16>(v7460)
  t806 = extract<15:8>(v7460)
  t807 = extract<63:56>(v7489)
  t808 = extract<55:48>(v7489)
  t809 = extract<47:40>(v7489)
  t810 = extract<39:32>(v7489)
  t811 = extract<31:24>(v7489)
  t812 = extract<23:16>(v7489)
  t813 = extract<15:8>(v7489)
  t814 = extract<63:56>(v7550)
  t815 = extract<55:48>(v7550)
  t816 = extract<47:40>(v7550)
  t817 = extract<39:32>(v7550)
  t818 = extract<31:24>(v7550)
  t819 = extract<23:16>(v7550)
  t820 = extract<15:8>(v7550)
  t821 = extract<63:56>(v7623)
  t822 = extract<55:48>(v7623)
  t823 = extract<47:40>(v7623)
  t824 = extract<39:32>(v7623)
  t825 = extract<31:24>(v7623)
  t826 = extract<23:16>(v7623)
  t827 = extract<15:8>(v7623)
  t828 = extract<63:56>(v7671)
  t829 = extract<55:48>(v7671)
  t830 = extract<47:40>(v7671)
  t831 = extract<39:32>(v7671)
  t832 = extract<31:24>(v7671)
  t833 = extract<23:16>(v7671)
  t834 = extract<15:8>(v7671)
  t835 = extract<63:56>(v7696)
  t836 = extract<55:48>(v7696)
  t837 = extract<47:40>(v7696)
  t838 = extract<39:32>(v7696)
  t839 = extract<31:24>(v7696)
  t840 = extract<23:16>(v7696)
  t841 = extract<15:8>(v7696)
  t842 = extract<63:56>(v7802)
  t843 = extract<55:48>(v7802)
  t844 = extract<47:40>(v7802)
  t845 = extract<39:32>(v7802)
  t846 = extract<31:24>(v7802)
  t847 = extract<23:16>(v7802)
  t848 = extract<15:8>(v7802)
  t849 = extract<63:56>(v8048)
  t850 = extract<55:48>(v8048)
  t851 = extract<47:40>(v8048)
  t852 = extract<39:32>(v8048)
  t853 = extract<31:24>(v8048)
  t854 = extract<23:16>(v8048)
  t855 = extract<15:8>(v8048)
  t856 = extract<31:0>(v8114)
  t857 = extract<31:0>(v8174)
  t858 = extract<63:56>(v8222)
  t859 = extract<55:48>(v8222)
  t860 = extract<47:40>(v8222)
  t861 = extract<39:32>(v8222)
  t862 = extract<31:24>(v8222)
  t863 = extract<23:16>(v8222)
  t864 = extract<15:8>(v8222)
  t865 = extract<63:56>(v8159)
  t866 = extract<55:48>(v8159)
  t867 = extract<47:40>(v8159)
  t868 = extract<39:32>(v8159)
  t869 = extract<31:24>(v8159)
  t870 = extract<23:16>(v8159)
  t871 = extract<15:8>(v8159)
  t872 = extract<31:0>(v8268)
  t873 = extract<63:56>(v8153)
  t874 = extract<55:48>(v8153)
  t875 = extract<47:40>(v8153)
  t876 = extract<39:32>(v8153)
  t877 = extract<31:24>(v8153)
  t878 = extract<23:16>(v8153)
  t879 = extract<15:8>(v8153)
  t880 = extract<63:56>(v8334)
  t881 = extract<55:48>(v8334)
  t882 = extract<47:40>(v8334)
  t883 = extract<39:32>(v8334)
  t884 = extract<31:24>(v8334)
  t885 = extract<23:16>(v8334)
  t886 = extract<15:8>(v8334)
  t887 = extract<31:0>(v8369)
  t888 = extract<31:0>(v8485)
  t889 = extract<31:0>(v8547)
  t890 = extract<31:0>(v8625)
  t891 = extract<63:56>(v8604)
  t892 = extract<55:48>(v8604)
  t893 = extract<47:40>(v8604)
  t894 = extract<39:32>(v8604)
  t895 = extract<31:24>(v8604)
  t896 = extract<23:16>(v8604)
  t897 = extract<15:8>(v8604)
  t898 = extract<63:56>(v8608)
  t899 = extract<55:48>(v8608)
  t900 = extract<47:40>(v8608)
  t901 = extract<39:32>(v8608)
  t902 = extract<31:24>(v8608)
  t903 = extract<23:16>(v8608)
  t904 = extract<15:8>(v8608)
  t905 = extract<31:0>(v8793)
  t906 = (v8839 - v8846)
  t907 = extract<63:56>(v8882)
  t908 = extract<55:48>(v8882)
  t909 = extract<47:40>(v8882)
  t910 = extract<39:32>(v8882)
  t911 = extract<31:24>(v8882)
  t912 = extract<23:16>(v8882)
  t913 = extract<15:8>(v8882)
  t914 = extract<63:56>(v8906)
  t915 = extract<55:48>(v8906)
  t916 = extract<47:40>(v8906)
  t917 = extract<39:32>(v8906)
  t918 = extract<31:24>(v8906)
  t919 = extract<23:16>(v8906)
  t920 = extract<15:8>(v8906)
  t921 = extract<63:56>(v8923)
  t922 = extract<55:48>(v8923)
  t923 = extract<47:40>(v8923)
  t924 = extract<39:32>(v8923)
  t925 = extract<31:24>(v8923)
  t926 = extract<23:16>(v8923)
  t927 = extract<15:8>(v8923)
  t928 = ((((v8993 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f)
  t929 = zext<?>(v9011)
  t930 = extract<63:56>(v9015)
  t931 = extract<55:48>(v9015)
  t932 = extract<47:40>(v9015)
  t933 = extract<39:32>(v9015)
  t934 = extract<31:24>(v9012)
  t935 = extract<23:16>(v9012)
  t936 = extract<15:8>(v9012)
  t937 = extract<63:56>(v9049)
  t938 = extract<55:48>(v9049)
  t939 = extract<47:40>(v9049)
  t940 = extract<39:32>(v9049)
  t941 = extract<31:24>(v9049)
  t942 = extract<23:16>(v9049)
  t943 = extract<15:8>(v9049)
  t944 = extract<63:56>(v9089)
  t945 = extract<55:48>(v9089)
  t946 = extract<47:40>(v9089)
  t947 = extract<39:32>(v9089)
  t948 = extract<31:24>(v9089)
  t949 = extract<23:16>(v9089)
  t950 = extract<15:8>(v9089)
  t951 = extract<63:56>(v9102)
  t952 = extract<55:48>(v9102)
  t953 = extract<47:40>(v9102)
  t954 = extract<39:32>(v9102)
  t955 = extract<31:24>(v9102)
  t956 = extract<23:16>(v9102)
  t957 = extract<15:8>(v9102)
  t958 = extract<63:56>(v9115)
  t959 = extract<55:48>(v9115)
  t960 = extract<47:40>(v9115)
  t961 = extract<39:32>(v9115)
  t962 = extract<31:24>(v9115)
  t963 = extract<23:16>(v9115)
  t964 = extract<15:8>(v9115)
  t965 = extract<63:56>(v9128)
  t966 = extract<55:48>(v9128)
  t967 = extract<47:40>(v9128)
  t968 = extract<39:32>(v9128)
  t969 = extract<31:24>(v9128)
  t970 = extract<23:16>(v9128)
  t971 = extract<15:8>(v9128)
  t972 = extract<63:56>(v9141)
  t973 = extract<55:48>(v9141)
  t974 = extract<47:40>(v9141)
  t975 = extract<39:32>(v9141)
  t976 = extract<31:24>(v9141)
  t977 = extract<23:16>(v9141)
  t978 = extract<15:8>(v9141)
  t979 = extract<63:56>(v9154)
  t980 = extract<55:48>(v9154)
  t981 = extract<47:40>(v9154)
  t982 = extract<39:32>(v9154)
  t983 = extract<31:24>(v9154)
  t984 = extract<23:16>(v9154)
  t985 = extract<15:8>(v9154)
  t986 = extract<63:56>(v9167)
  t987 = extract<55:48>(v9167)
  t988 = extract<47:40>(v9167)
  t989 = extract<39:32>(v9167)
  t990 = extract<31:24>(v9167)
  t991 = extract<23:16>(v9167)
  t992 = extract<15:8>(v9167)
  t993 = extract<63:56>(v9180)
  t994 = extract<55:48>(v9180)
  t995 = extract<47:40>(v9180)
  t996 = extract<39:32>(v9180)
  t997 = extract<31:24>(v9180)
  t998 = extract<23:16>(v9180)
  t999 = extract<15:8>(v9180)
  t1000 = extract<63:56>(v9206)
  t1001 = extract<55:48>(v9206)
  t1002 = extract<47:40>(v9206)
  t1003 = extract<39:32>(v9206)
  t1004 = extract<31:24>(v9206)
  t1005 = extract<23:16>(v9206)
  t1006 = extract<15:8>(v9206)
  t1007 = extract<31:0>(v9680)
  t1008 = extract<31:0>(v9751)
  t1009 = extract<31:0>(v9824)
  t1010 = extract<63:56>(v9665)
  t1011 = extract<55:48>(v9665)
  t1012 = extract<47:40>(v9665)
  t1013 = extract<39:32>(v9665)
  t1014 = extract<31:24>(v9665)
  t1015 = extract<23:16>(v9665)
  t1016 = extract<15:8>(v9665)
  t1017 = extract<31:0>(v9907)
  t1018 = extract<31:0>(v9995)
  t1019 = (v10034 - v10041)
  t1020 = (extract<31:0>(v10058) & extract<31:0>(v9976))
  t1021 = extract<31:0>(v10601)
  t1022 = extract<31:0>(v10701)
  t1023 = extract<63:56>(v10742)
  t1024 = extract<55:48>(v10742)
  t1025 = extract<47:40>(v10742)
  t1026 = extract<39:32>(v10742)
  t1027 = extract<31:24>(v10742)
  t1028 = extract<23:16>(v10742)
  t1029 = extract<15:8>(v10742)
  t1030 = extract<63:56>(v10862)
  t1031 = extract<55:48>(v10862)
  t1032 = extract<47:40>(v10862)
  t1033 = extract<39:32>(v10862)
  t1034 = extract<31:24>(v10862)
  t1035 = extract<23:16>(v10862)
  t1036 = extract<15:8>(v10862)
  t1037 = extract<63:56>(v10907)
  t1038 = extract<55:48>(v10907)
  t1039 = extract<47:40>(v10907)
  t1040 = extract<39:32>(v10907)
  t1041 = extract<31:24>(v10907)
  t1042 = extract<23:16>(v10907)
  t1043 = extract<15:8>(v10907)
  t1044 = extract<63:56>(v10954)
  t1045 = extract<55:48>(v10954)
  t1046 = extract<47:40>(v10954)
  t1047 = extract<39:32>(v10954)
  t1048 = extract<31:24>(v10954)
  t1049 = extract<23:16>(v10954)
  t1050 = extract<15:8>(v10954)
  t1051 = extract<31:0>(v11226)
  t1052 = extract<63:56>(v11281)
  t1053 = extract<55:48>(v11281)
  t1054 = extract<47:40>(v11281)
  t1055 = extract<39:32>(v11281)
  t1056 = extract<31:24>(v11281)
  t1057 = extract<23:16>(v11281)
  t1058 = extract<15:8>(v11281)
  t1059 = extract<63:56>(v11363)
  t1060 = extract<55:48>(v11363)
  t1061 = extract<47:40>(v11363)
  t1062 = extract<39:32>(v11363)
  t1063 = extract<31:24>(v11363)
  t1064 = extract<23:16>(v11363)
  t1065 = extract<15:8>(v11363)
  t1066 = extract<31:0>((v11384 + v11388))
  t1067 = (v11395 + 0xedbe6bf1)
  t1068 = extract<63:56>(v11435)
  t1069 = extract<55:48>(v11435)
  t1070 = extract<47:40>(v11435)
  t1071 = extract<39:32>(v11435)
  t1072 = extract<31:24>(v11435)
  t1073 = extract<23:16>(v11435)
  t1074 = extract<15:8>(v11435)
  t1075 = extract<63:56>(v11466)
  t1076 = extract<55:48>(v11466)
  t1077 = extract<47:40>(v11466)
  t1078 = extract<39:32>(v11466)
  t1079 = extract<31:24>(v11466)
  t1080 = extract<23:16>(v11466)
  t1081 = extract<15:8>(v11466)
  t1082 = extract<63:56>(v11580)
  t1083 = extract<55:48>(v11580)
  t1084 = extract<47:40>(v11580)
  t1085 = extract<39:32>(v11580)
  t1086 = extract<31:24>(v11580)
  t1087 = extract<23:16>(v11580)
  t1088 = extract<15:8>(v11580)
  t1089 = extract<63:56>(v11599)
  t1090 = extract<55:48>(v11599)
  t1091 = extract<47:40>(v11599)
  t1092 = extract<39:32>(v11599)
  t1093 = extract<31:24>(v11599)
  t1094 = extract<23:16>(v11599)
  t1095 = extract<15:8>(v11599)
  t1096 = extract<63:56>(v12274)
  t1097 = extract<55:48>(v12274)
  t1098 = extract<47:40>(v12274)
  t1099 = extract<39:32>(v12274)
  t1100 = extract<31:24>(v12274)
  t1101 = extract<23:16>(v12274)
  t1102 = extract<15:8>(v12274)
  t1103 = extract<63:56>(v12543)
  t1104 = extract<55:48>(v12543)
  t1105 = extract<47:40>(v12543)
  t1106 = extract<39:32>(v12543)
  t1107 = extract<31:24>(v12543)
  t1108 = extract<23:16>(v12543)
  t1109 = extract<15:8>(v12543)
  t1110 = (extract<31:0>(v12614) * 0xe85a48c7)
  t1111 = (extract<31:0>(v12610) * 0xed36d60)
  t1112 = (v12660 + v12621)
  t1113 = extract<31:0>((0xffffffffffbd6ff7 + v12681))
  t1114 = (v12689 & 0xffffff)
  t1115 = (v12692 - 0xbd6ff7)
  t1116 = (extract<31:0>(v12704) + extract<31:0>(v12726))
  t1117 = extract<31:0>((v12729 + v12737))
  t1118 = (0xffffff & v12739)
  t1119 = (v12728 & 0xffffff)
  t1120 = (extract<31:0>(v12785) & extract<31:0>(v12726))
  t1121 = (v12742 - 0x96e31)
  t1122 = extract<63:56>(v12812)
  t1123 = extract<55:48>(v12812)
  t1124 = extract<47:40>(v12812)
  t1125 = extract<39:32>(v12812)
  t1126 = extract<31:24>(v12812)
  t1127 = extract<23:16>(v12812)
  t1128 = extract<15:8>(v12812)
  t1129 = extract<63:56>(v12825)
  t1130 = extract<55:48>(v12825)
  t1131 = extract<47:40>(v12825)
  t1132 = extract<39:32>(v12825)
  t1133 = extract<31:24>(v12825)
  t1134 = extract<23:16>(v12825)
  t1135 = extract<15:8>(v12825)
  t1136 = extract<63:56>(v12851)
  t1137 = extract<55:48>(v12851)
  t1138 = extract<47:40>(v12851)
  t1139 = extract<39:32>(v12851)
  t1140 = extract<31:24>(v12851)
  t1141 = extract<23:16>(v12851)
  t1142 = extract<15:8>(v12851)
  t1143 = extract<63:56>(v12864)
  t1144 = extract<55:48>(v12864)
  t1145 = extract<47:40>(v12864)
  t1146 = extract<39:32>(v12864)
  t1147 = extract<31:24>(v12864)
  t1148 = extract<23:16>(v12864)
  t1149 = extract<15:8>(v12864)
  t1150 = extract<63:56>(v12877)
  t1151 = extract<55:48>(v12877)
  t1152 = extract<47:40>(v12877)
  t1153 = extract<39:32>(v12877)
  t1154 = extract<31:24>(v12877)
  t1155 = extract<23:16>(v12877)
  t1156 = extract<15:8>(v12877)
  t1157 = extract<63:56>(v12890)
  t1158 = extract<55:48>(v12890)
  t1159 = extract<47:40>(v12890)
  t1160 = extract<39:32>(v12890)
  t1161 = extract<31:24>(v12890)
  t1162 = extract<23:16>(v12890)
  t1163 = extract<15:8>(v12890)
  t1164 = extract<63:56>(v12903)
  t1165 = extract<55:48>(v12903)
  t1166 = extract<47:40>(v12903)
  t1167 = extract<39:32>(v12903)
  t1168 = extract<31:24>(v12903)
  t1169 = extract<23:16>(v12903)
  t1170 = extract<15:8>(v12903)
  t1171 = extract<63:56>(v12916)
  t1172 = extract<55:48>(v12916)
  t1173 = extract<47:40>(v12916)
  t1174 = extract<39:32>(v12916)
  t1175 = extract<31:24>(v12916)
  t1176 = extract<23:16>(v12916)
  t1177 = extract<15:8>(v12916)
  t1178 = extract<63:56>(v12929)
  t1179 = extract<55:48>(v12929)
  t1180 = extract<47:40>(v12929)
  t1181 = extract<39:32>(v12929)
  t1182 = extract<31:24>(v12929)
  t1183 = extract<23:16>(v12929)
  t1184 = extract<15:8>(v12929)
  t1185 = (extract<31:0>(v12942) | v12787)
  t1186 = (v12944 + extract<31:0>(v12764))
  t1187 = (v12952 + 0x1517)
  t1188 = extract<63:56>(v13228)
  t1189 = extract<55:48>(v13228)
  t1190 = extract<47:40>(v13228)
  t1191 = extract<39:32>(v13228)
  t1192 = extract<31:24>(v13228)
  t1193 = extract<23:16>(v13228)
  t1194 = extract<15:8>(v13228)
  t1195 = extract<63:56>(v13257)
  t1196 = extract<55:48>(v13257)
  t1197 = extract<47:40>(v13257)
  t1198 = extract<39:32>(v13257)
  t1199 = extract<31:24>(v13257)
  t1200 = extract<23:16>(v13257)
  t1201 = extract<15:8>(v13257)
  t1202 = extract<63:56>(v13430)
  t1203 = extract<55:48>(v13430)
  t1204 = extract<47:40>(v13430)
  t1205 = extract<39:32>(v13430)
  t1206 = extract<31:24>(v13430)
  t1207 = extract<23:16>(v13430)
  t1208 = extract<15:8>(v13430)
  t1209 = extract<63:56>(v13446)
  t1210 = extract<55:48>(v13446)
  t1211 = extract<47:40>(v13446)
  t1212 = extract<39:32>(v13446)
  t1213 = extract<31:24>(v13446)
  t1214 = extract<23:16>(v13446)
  t1215 = extract<15:8>(v13446)
  t1216 = extract<63:56>(v13404)
  t1217 = extract<55:48>(v13404)
  t1218 = extract<47:40>(v13404)
  t1219 = extract<39:32>(v13404)
  t1220 = extract<31:24>(v13404)
  t1221 = extract<23:16>(v13404)
  t1222 = extract<15:8>(v13404)
  t1223 = extract<63:56>(v13460)
  t1224 = extract<55:48>(v13460)
  t1225 = extract<47:40>(v13460)
  t1226 = extract<39:32>(v13460)
  t1227 = extract<31:24>(v13460)
  t1228 = extract<23:16>(v13460)
  t1229 = extract<15:8>(v13460)
  t1230 = extract<63:56>(v13438)
  t1231 = extract<55:48>(v13438)
  t1232 = extract<47:40>(v13438)
  t1233 = extract<39:32>(v13438)
  t1234 = extract<31:24>(v13438)
  t1235 = extract<23:16>(v13438)
  t1236 = extract<15:8>(v13438)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb031: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f02bc6: mov rbp, rsp
    rbp = v2770;

    // 0x180f02bd0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180f02bd8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f02be0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180f02bef: mov rsi, rax
    rsi = v2792;

    // 0x180f02bf2: mov r8, rax
    r8 = v2792;

    // 0x180f02c22: mov r9, rcx
    r9 = v2794;

    // 0x180f02c33: mov r10, rax
    r10 = v2861;

    // 0x180f02c36: mov r14, rax
    r14 = v2861;

    // 0x180f02c39: xor r10, rdi
    r10 = v2876;

    // 0x180f02c40: mov rax, r10
    rax = v2889;

    // 0x180f02c4f: mov rsi, r10
    rsi = v2889;

    // 0x180f02c69: mov r10, r14
    r10 = v2880;

    // 0x180f02c6c: xor r14, r11
    r14 = v2946;

    // 0x180f02c73: mov rax, r14
    rax = v2957;

    // 0x180f02c7a: mov r15, r14
    r15 = v2957;

    // 0x180f02c9f: mov r11, r10
    r11 = v2948;

    // 0x180f02ca6: xor r11, rdi
    r11 = v3012;

    // 0x180f02cad: mov rax, r11
    rax = v3034;

    // 0x180f02cb4: mov r14, r11
    r14 = v3034;

    // 0x180f02d02: mov r11, r10
    r11 = v2948;

    // 0x180f02d05: xor r11, rdi
    r11 = v3134;

    // 0x180f02d0c: mov rax, r11
    rax = v3145;

    // 0x180f02d13: mov r14, r11
    r14 = v3145;

    // 0x180f02d5f: mov rsi, rcx
    rsi = v3260;

    // 0x180f02d98: or rax, rsi
    rax = v3262;

    // 0x180f02dac: sub rdi, r13
    rdi = v3341;

    // 0x180f02daf: imul rdi, rax
    rdi = v3349;

    // 0x180f02dbd: mov rbx, rdx
    rbx = v2796;

    // 0x180f02dc7: mov r13, rcx
    r13 = v3339;

    // 0x180f02dcd: mov r14, r13
    r14 = v3385;

    // 0x180f02de1: mov rsi, r9
    rsi = v3403;

    // 0x180f02de4: xor rsi, r10
    rsi = v3405;

    // 0x180f02deb: mov r15, rsi
    r15 = v3416;

    // 0x180f02dfc: mov r12, rsi
    r12 = v3416;

    // 0x180f02e21: mov r14, r9
    r14 = v3403;

    // 0x180f02e24: xor r14, r8
    r14 = v3477;

    // 0x180f02e2b: mov rdx, r14
    rdx = v3488;

    // 0x180f02e32: mov rax, r14
    rax = v3488;

    // 0x180f02e50: mov r10, rax
    r10 = v3539;

    // 0x180f02e61: mov rdx, r9
    rdx = v3403;

    // 0x180f02e64: xor rdx, rax
    rdx = v3552;

    // 0x180f02e6b: mov rsi, rdx
    rsi = v3574;

    // 0x180f02e72: mov r8, rdx
    r8 = v3574;

    // 0x180f02eaa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2796;

    // 0x180f02ebf: imul rdx, rsi
    rdx = v3678;

    // 0x180f02ec3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x180f02ed8: or rax, rcx
    rax = v3613;

    // 0x180f02ee9: xor r9, rax
    r9 = v3721;

    // 0x180f02ef0: mov rsi, r9
    rsi = v3730;

    // 0x180f02ef7: mov r8, r9
    r8 = v3730;

    // 0x180f02f22: mov rax, qword ptr [rbp - 0x28]
    rax = v3228;

    // 0x180f02f26: lea rax, [rax + rbx]
    rax = v3791;

    // 0x180f02f2a: mov r9, r14
    r9 = v3684;

    // 0x180f02f2d: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180f02f37: mov r14, qword ptr [r14 + 8]
    r14 = v2059;

    // 0x180f02f3b: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180f02f46: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180f02f51: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180f02f5f: mov rcx, qword ptr [r9 + 0xb8]
    rcx = v2054;

    // 0x180f02f6d: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180f02f7b: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180f02f94: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x180f02fa2: mov rdx, qword ptr [r9 + 0x178]
    rdx = v2057;

    // 0x180f02fc6: mov rsi, rax
    rsi = v3948;

    // 0x180f02fc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180f02fea: imul r15, rsi
    r15 = v3469;

    // 0x180f02fee: mov rdi, rsi
    rdi = v3955;

    // 0x180f02ff4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3260;

    // 0x180f02ff8: imul rax, r12
    rax = v3993;

    // 0x180f03000: mov r15, r8
    r15 = v3959;

    // 0x180f0300d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2796;

    // 0x180f03014: mov r11, qword ptr [rbp - 0x38]
    r11 = v2815;

    // 0x180f03035: mov rdx, r13
    rdx = v3385;

    // 0x180f0304c: imul rsi, rdi
    rsi = v4072;

    // 0x180f03056: mov rdx, rbx
    rdx = v3791;

    // 0x180f0305c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3210;

    // 0x180f03064: add r8, rdx
    r8 = v4113;

    // 0x180f03067: mov rsi, rdx
    rsi = v4113;

    // 0x180f0306a: mov r9, qword ptr [rbp - 0x20]
    r9 = v3292;

    // 0x180f0306e: imul r8, r9
    r8 = v4127;

    // 0x180f030a7: add rax, rsi
    rax = v4135;

    // 0x180f030ca: imul rsi, rdi
    rsi = v4230;

    // 0x180f030d1: mov rcx, r15
    rcx = v4018;

    // 0x180f030de: imul rax, r9
    rax = v4203;

    // 0x180f030e2: mov r15, r9
    r15 = v4137;

    // 0x180f030ff: mov r13, rax
    r13 = v4314;

    // 0x180f0310c: mov rdi, r14
    rdi = v3812;

    // 0x180f0310f: xor rdi, rdx
    rdi = t1;

    // 0x180f03112: imul rdi, rdx
    rdi = t2;

    // 0x180f03116: mov rsi, rdi
    rsi = v4335;

    // 0x180f03119: shr rsi, 0x3c
    rsi = t3;

    // 0x180f03126: mov rax, rdi
    rax = v4335;

    // 0x180f0312b: shr rax, cl
    rax = t4;

    // 0x180f0312e: mov ecx, esi
    rcx = t5;

    // 0x180f03130: shr rax, cl
    rax = t6;

    // 0x180f03133: xor rax, rdi
    rax = t7;

    // 0x180f03136: imul rax, rdx
    rax = t8;

    // 0x180f03144: mov r8, r14
    r8 = v3812;

    // 0x180f03147: xor r8, rdx
    r8 = t9;

    // 0x180f0314a: imul r8, rdx
    r8 = t10;

    // 0x180f0314e: mov rsi, r8
    rsi = v4408;

    // 0x180f03151: shr rsi, 0x3c
    rsi = t11;

    // 0x180f03155: mov rdi, r8
    rdi = v4408;

    // 0x180f0315a: shr rdi, cl
    rdi = t12;

    // 0x180f0315d: mov ecx, esi
    rcx = t13;

    // 0x180f0315f: shr rdi, cl
    rdi = t14;

    // 0x180f03162: xor rdi, r8
    rdi = t15;

    // 0x180f03165: imul rdi, rdx
    rdi = t16;

    // 0x180f03169: xor rax, rdi
    rax = t17;

    // 0x180f03176: add r8, rax
    r8 = t18;

    // 0x180f03183: mov rdx, r14
    rdx = v3812;

    // 0x180f03186: xor rdx, rax
    rdx = t19;

    // 0x180f03189: imul rdx, rax
    rdx = t20;

    // 0x180f0318d: mov rsi, rdx
    rsi = v4481;

    // 0x180f03190: shr rsi, 0x3c
    rsi = t21;

    // 0x180f03194: mov r9, rdx
    r9 = v4481;

    // 0x180f03199: shr r9, cl
    r9 = t22;

    // 0x180f0319c: mov ecx, esi
    rcx = t23;

    // 0x180f0319e: shr r9, cl
    r9 = t24;

    // 0x180f031a1: xor r9, rdx
    r9 = t25;

    // 0x180f031a4: imul r9, rax
    r9 = t26;

    // 0x180f031a8: xor r9, rdi
    r9 = t27;

    // 0x180f031b5: xor rdx, r9
    rdx = t28;

    // 0x180f031c2: mov r9, r14
    r9 = v3812;

    // 0x180f031c5: xor r9, rax
    r9 = t29;

    // 0x180f031c8: imul r9, rax
    r9 = t30;

    // 0x180f031cc: mov rsi, r9
    rsi = v4553;

    // 0x180f031cf: shr rsi, 0x3c
    rsi = t31;

    // 0x180f031d3: mov r11, r9
    r11 = v4553;

    // 0x180f031d8: shr r11, cl
    r11 = t32;

    // 0x180f031db: mov ecx, esi
    rcx = t33;

    // 0x180f031dd: shr r11, cl
    r11 = t34;

    // 0x180f031e0: xor r11, r9
    r11 = t35;

    // 0x180f031e3: imul r11, rax
    r11 = t36;

    // 0x180f031e7: xor r11, rdi
    r11 = t37;

    // 0x180f031f4: xor rcx, r11
    rcx = t38;

    // 0x180f031f7: mov rax, qword ptr [rbp - 8]
    rax = v4153;

    // 0x180f0320d: or rcx, rdx
    rcx = t39;

    // 0x180f03210: sete al
    rax = t40;

    // 0x180f0321d: xor r14, rdx
    r14 = t41;

    // 0x180f03220: imul r14, rdx
    r14 = t42;

    // 0x180f03224: mov rsi, r14
    rsi = v4671;

    // 0x180f03227: shr rsi, 0x3c
    rsi = t43;

    // 0x180f0322b: mov r9, r14
    r9 = v4671;

    // 0x180f03230: shr r9, cl
    r9 = t44;

    // 0x180f03233: mov ecx, esi
    rcx = t45;

    // 0x180f03235: shr r9, cl
    r9 = t46;

    // 0x180f03238: xor r9, r14
    r9 = t47;

    // 0x180f0323b: imul r9, rdx
    r9 = t48;

    // 0x180f0323f: xor r9, rdi
    r9 = t49;

    // 0x180f03252: sete r11b
    r11 = t50;

    // 0x180f03256: and r11d, eax
    r11 = t51;

    // 0x180f03259: imul r11, r8
    r11 = t52;

    // 0x180f03267: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2948;

    // 0x180f0326b: xor rcx, rax
    rcx = v4754;

    // 0x180f03272: mov rsi, rcx
    rsi = v4765;

    // 0x180f03279: mov rdx, rcx
    rdx = v4765;

    // 0x180f0327c: mov rdi, rcx
    rdi = v4765;

    // 0x180f0329c: mov rax, rdx
    rax = v4813;

    // 0x180f032ad: sub rdi, r11
    rdi = t53;

    // 0x180f032b0: add rdi, 0x27c18
    rdi = t54;

    // 0x180f032b7: imul rdi, qword ptr [rbp - 0x78]
    rdi = v4843;

    // 0x180f032bc: add rdi, r11
    rdi = t55;

    // 0x180f032bf: sub rax, rdi
    rax = t56;

    // 0x180f032cc: add rbx, rax
    rbx = t57;

    // 0x180f032d9: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3905;

    // 0x180f032e0: mov rdx, r9
    rdx = v4883;

    // 0x180f032e3: xor rdx, rax
    rdx = t58;

    // 0x180f032e6: imul rdx, rax
    rdx = t59;

    // 0x180f032ea: mov rsi, rdx
    rsi = v4894;

    // 0x180f032ed: shr rsi, 0x3c
    rsi = t60;

    // 0x180f032f1: mov r10, rdx
    r10 = v4894;

    // 0x180f032f7: shr r10, cl
    r10 = t61;

    // 0x180f032fa: mov ecx, esi
    rcx = t62;

    // 0x180f032fc: shr r10, cl
    r10 = t63;

    // 0x180f032ff: xor r10, rdx
    r10 = t64;

    // 0x180f03302: imul r10, rax
    r10 = t65;

    // 0x180f03310: mov rdx, r9
    rdx = v4883;

    // 0x180f03313: mov r11, r9
    r11 = v4883;

    // 0x180f03316: xor rdx, rax
    rdx = t66;

    // 0x180f03319: imul rdx, rax
    rdx = t67;

    // 0x180f0331d: mov rsi, rdx
    rsi = v4952;

    // 0x180f03320: shr rsi, 0x3c
    rsi = t68;

    // 0x180f03324: mov r9, rdx
    r9 = v4952;

    // 0x180f0332a: shr r9, cl
    r9 = t69;

    // 0x180f0332d: mov ecx, esi
    rcx = t70;

    // 0x180f0332f: shr r9, cl
    r9 = t71;

    // 0x180f03332: xor r9, rdx
    r9 = t72;

    // 0x180f03335: imul r9, rax
    r9 = t73;

    // 0x180f03339: xor r9, r10
    r9 = t74;

    // 0x180f03346: xor rax, r9
    rax = t75;

    // 0x180f03353: mov r9, r11
    r9 = v4943;

    // 0x180f03356: mov r14, r11
    r14 = v4943;

    // 0x180f03359: xor r9, rdx
    r9 = t76;

    // 0x180f0335c: imul r9, rdx
    r9 = t77;

    // 0x180f03360: mov rsi, r9
    rsi = v5026;

    // 0x180f03363: shr rsi, 0x3c
    rsi = t78;

    // 0x180f03367: mov r11, r9
    r11 = v5026;

    // 0x180f0336d: shr r11, cl
    r11 = t79;

    // 0x180f03370: mov ecx, esi
    rcx = t80;

    // 0x180f03372: shr r11, cl
    r11 = t81;

    // 0x180f03375: xor r11, r9
    r11 = t82;

    // 0x180f03378: imul r11, rdx
    r11 = t83;

    // 0x180f0337c: xor r11, r10
    r11 = t84;

    // 0x180f03389: xor rcx, r11
    rcx = t85;

    // 0x180f0338c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3210;

    // 0x180f0339b: or rcx, rax
    rcx = t86;

    // 0x180f0339e: sete al
    rax = t87;

    // 0x180f033ab: mov r9, r14
    r9 = v5017;

    // 0x180f033ae: xor r9, rdx
    r9 = t88;

    // 0x180f033b1: imul r9, rdx
    r9 = t89;

    // 0x180f033b5: mov rsi, r9
    rsi = v5131;

    // 0x180f033b8: shr rsi, 0x3c
    rsi = t90;

    // 0x180f033bc: mov r11, r9
    r11 = v5131;

    // 0x180f033c2: shr r11, cl
    r11 = t91;

    // 0x180f033c5: mov ecx, esi
    rcx = t92;

    // 0x180f033c7: shr r11, cl
    r11 = t93;

    // 0x180f033ca: xor r11, r9
    r11 = t94;

    // 0x180f033cd: imul r11, rdx
    r11 = t95;

    // 0x180f033d1: and r15b, al
    r15 = t96;

    // 0x180f033d4: mov r8, r15
    r8 = v5176;

    // 0x180f033d7: xor r11, r10
    r11 = t97;

    // 0x180f033ea: sete r15b
    r15 = t98;

    // 0x180f033f8: mov rdx, r14
    rdx = v5017;

    // 0x180f033fb: xor rdx, rax
    rdx = t99;

    // 0x180f033fe: imul rdx, rax
    rdx = t100;

    // 0x180f03402: mov rsi, rdx
    rsi = v5222;

    // 0x180f03405: shr rsi, 0x3c
    rsi = t101;

    // 0x180f03409: mov r12, rdx
    r12 = v5222;

    // 0x180f0340f: shr r12, cl
    r12 = t102;

    // 0x180f03412: mov ecx, esi
    rcx = t103;

    // 0x180f03414: shr r12, cl
    r12 = t104;

    // 0x180f03417: movzx ecx, r8b
    rcx = t105;

    // 0x180f0341b: and r15d, ecx
    r15 = t106;

    // 0x180f03422: xor r12, rdx
    r12 = t107;

    // 0x180f03425: imul r12, rax
    r12 = t108;

    // 0x180f03429: xor r12, r10
    r12 = t109;

    // 0x180f0342c: mov r9, rbx
    r9 = v5107;

    // 0x180f0342f: add r9, rdi
    r9 = v4855;

    // 0x180f03432: mov r10, r12
    r10 = v5290;

    // 0x180f03435: sub r10, r9
    r10 = t110;

    // 0x180f03449: mov r14, qword ptr [rbp - 0x58]
    r14 = v2794;

    // 0x180f0344d: mov rdi, r14
    rdi = v5330;

    // 0x180f03450: xor rdi, r8
    rdi = v5328;

    // 0x180f03457: mov rdx, rdi
    rdx = v5341;

    // 0x180f0345e: mov rax, rdi
    rax = v5341;

    // 0x180f0347a: add rsi, r10
    rsi = t111;

    // 0x180f03487: mov r11, r14
    r11 = v5330;

    // 0x180f0348a: xor r11, r10
    r11 = v5386;

    // 0x180f03491: mov rdx, r11
    rdx = v5397;

    // 0x180f03498: mov rbx, r11
    rbx = v5397;

    // 0x180f034c1: mov rdi, r14
    rdi = v5330;

    // 0x180f034c4: xor rdi, r8
    rdi = v5459;

    // 0x180f034cb: mov rdx, rdi
    rdx = v5470;

    // 0x180f034d2: mov r10, rdi
    r10 = v5470;

    // 0x180f034dd: shr r10, cl
    r10 = v5487;

    // 0x180f03504: imul rsi, r15
    rsi = t112;

    // 0x180f0350f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2796;

    // 0x180f03513: mov r8, qword ptr [rbp - 0x18]
    r8 = v3260;

    // 0x180f0351a: lea r10, [r9 + rsi]
    r10 = t113;

    // 0x180f03528: sub r11, r10
    r11 = t114;

    // 0x180f03535: imul r11, rdx
    r11 = v5569;

    // 0x180f0353c: sete r15b
    r15 = t115;

    // 0x180f0354a: mov rsi, r14
    rsi = v5330;

    // 0x180f0354d: xor rsi, rax
    rsi = v5603;

    // 0x180f03554: mov rdx, rsi
    rdx = v5614;

    // 0x180f0355b: mov rdi, rsi
    rdi = v5614;

    // 0x180f03570: and r15b, r8b
    r15 = t115;

    // 0x180f03585: mov rax, qword ptr [rbp - 8]
    rax = v4616;

    // 0x180f03589: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4260;

    // 0x180f03590: mov rax, qword ptr [rax + rdx]
    rax = v3918;

    // 0x180f03598: mov rax, qword ptr [rbp - 0x90]
    rax = v4285;

    // 0x180f0359f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4631;

    // 0x180f035a3: mov rax, qword ptr [rdx + rax]
    rax = v3918;

    // 0x180f035ae: mov r9, rcx
    r9 = v5723;

    // 0x180f035b1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3991;

    // 0x180f035c6: mov rax, r14
    rax = v5330;

    // 0x180f035d1: add rdx, r14
    rdx = v5330;

    // 0x180f035e5: xor rax, rdi
    rax = v5778;

    // 0x180f035ec: mov rdx, rax
    rdx = v5787;

    // 0x180f035f3: mov rsi, rax
    rsi = v5787;

    // 0x180f03620: mov rax, qword ptr [rbp - 0xb0]
    rax = v3799;

    // 0x180f03638: add r15, r12
    r15 = t116;

    // 0x180f0363b: mov r14, r10
    r14 = v5565;

    // 0x180f0363e: add r14, rax
    r14 = t117;

    // 0x180f03641: mov r13, qword ptr [rbp - 0x30]
    r13 = v5089;

    // 0x180f0365a: sub rax, rdi
    rax = v5860;

    // 0x180f0365d: add r15, rax
    r15 = t118;

    // 0x180f03663: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5299;

    // 0x180f0366a: sub rsi, rbx
    rsi = t119;

    // 0x180f0366d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5539;

    // 0x180f03674: sub rsi, r12
    rsi = t120;

    // 0x180f03677: mov r8, r11
    r8 = v5590;

    // 0x180f0367a: sub rsi, r11
    rsi = t121;

    // 0x180f03687: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3403;

    // 0x180f0368b: xor rcx, r10
    rcx = v5979;

    // 0x180f03692: mov rdx, rcx
    rdx = v5990;

    // 0x180f03699: mov r9, rcx
    r9 = v5990;

    // 0x180f0369c: mov r11, rcx
    r11 = v5990;

    // 0x180f036b4: add rcx, rsi
    rcx = t122;

    // 0x180f036d3: sub r9, rbx
    r9 = t123;

    // 0x180f036d6: sub r9, r12
    r9 = t124;

    // 0x180f036de: sub r9, r8
    r9 = t125;

    // 0x180f036e1: sub r9, rcx
    r9 = v6094;

    // 0x180f036ee: add rdx, r9
    rdx = t126;

    // 0x180f036f1: add r14, r8
    r14 = t127;

    // 0x180f036f4: add r14, rcx
    r14 = v6120;

    // 0x180f036f7: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6112;

    // 0x180f03706: add r14, rcx
    r14 = t128;

    // 0x180f03709: add r14, rdx
    r14 = t129;

    // 0x180f03710: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2796;

    // 0x180f03722: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3905;

    // 0x180f03729: and edx, r12d
    rdx = t130;

    // 0x180f0372c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3814;

    // 0x180f03733: sub rcx, rdx
    rcx = t131;

    // 0x180f0373d: mov r10, qword ptr [rbp - 0x70]
    r10 = v5261;

    // 0x180f03741: mov rbx, r10
    rbx = v6219;

    // 0x180f03744: mov r8, qword ptr [rbp - 0x78]
    r8 = v3660;

    // 0x180f03748: or rbx, r8
    rbx = t132;

    // 0x180f0374b: or rbx, r13
    rbx = v6225;

    // 0x180f03752: imul rbx, rcx
    rbx = t133;

    // 0x180f03763: mov r13, rsi
    r13 = v6169;

    // 0x180f0376d: sub rcx, rdx
    rcx = t134;

    // 0x180f03770: sub rcx, rbx
    rcx = t135;

    // 0x180f0377d: add r9, rcx
    r9 = t136;

    // 0x180f03780: imul r15, r10
    r15 = t137;

    // 0x180f03784: mov r11, r10
    r11 = v6219;

    // 0x180f03787: sub rax, r15
    rax = t138;

    // 0x180f03794: add rcx, rax
    rcx = t139;

    // 0x180f03797: add r15, rdi
    r15 = v6299;

    // 0x180f0379a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5822;

    // 0x180f037a2: add r15, rcx
    r15 = v6323;

    // 0x180f037a9: mov rcx, r8
    rcx = v6223;

    // 0x180f037ac: mov r14, qword ptr [rbp - 0x50]
    r14 = v3892;

    // 0x180f037b0: imul rcx, r14
    rcx = v6358;

    // 0x180f037d3: mov rax, qword ptr [rbp - 0x40]
    rax = v5693;

    // 0x180f037d7: mov rsi, rax
    rsi = v6400;

    // 0x180f037da: sub rax, r14
    rax = t140;

    // 0x180f037ea: mov rax, r12
    rax = v6188;

    // 0x180f037ed: shr rax, cl
    rax = t141;

    // 0x180f037f0: mov r15, rax
    r15 = v6442;

    // 0x180f037f7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3879;

    // 0x180f037fe: xor r14, rcx
    r14 = t142;

    // 0x180f03809: add eax, ecx
    rax = t143;

    // 0x180f0380b: add eax, 0x707b69fc
    rax = t144;

    // 0x180f0381e: imul r13, rax
    r13 = t145;

    // 0x180f03822: sub r13, r14
    r13 = t146;

    // 0x180f03825: mov rax, r8
    rax = v6223;

    // 0x180f03828: imul r13, r8
    r13 = v6515;

    // 0x180f03836: imul rcx, r12
    rcx = t147;

    // 0x180f0383a: sub rcx, r15
    rcx = t148;

    // 0x180f0383d: imul rcx, r8
    rcx = v6535;

    // 0x180f03845: mov r12, r8
    r12 = v6223;

    // 0x180f03852: imul rax, rcx
    rax = v6560;

    // 0x180f03868: sub rax, r10
    rax = v6562;

    // 0x180f03878: imul rcx, r11
    rcx = t149;

    // 0x180f03883: sub rax, rcx
    rax = t150;

    // 0x180f03890: add rcx, rax
    rcx = t151;

    // 0x180f03893: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5577;

    // 0x180f0389a: imul rcx, r15
    rcx = v6623;

    // 0x180f038a5: sub rax, rcx
    rax = t152;

    // 0x180f038b2: add rcx, rax
    rcx = t153;

    // 0x180f038b5: add rcx, 0x39f85
    rcx = t154;

    // 0x180f038c7: mov r11, rdi
    r11 = v6331;

    // 0x180f038ca: sub rax, rcx
    rax = v6648;

    // 0x180f038d7: add rax, rcx
    rax = t155;

    // 0x180f038da: mov rdi, rax
    rdi = v6701;

    // 0x180f038e7: sub rcx, qword ptr [rbp - 0x60]
    rcx = t156;

    // 0x180f038eb: mov rax, qword ptr [rbp - 0x28]
    rax = v5729;

    // 0x180f038ef: imul rcx, rax
    rcx = v6713;

    // 0x180f038fa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6055;

    // 0x180f038fe: imul rcx, rax
    rcx = v6738;

    // 0x180f03906: imul rdi, rax
    rdi = v6709;

    // 0x180f0390e: mov rdi, rax
    rdi = v6721;

    // 0x180f03911: or rdi, r11
    rdi = v6770;

    // 0x180f03914: add rdx, rbx
    rdx = t157;

    // 0x180f03917: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6200;

    // 0x180f0391e: sub rcx, rbx
    rcx = t158;

    // 0x180f03921: imul r9, r15
    r9 = v6291;

    // 0x180f03925: add rdx, r9
    rdx = t159;

    // 0x180f03928: sub rcx, r9
    rcx = t160;

    // 0x180f0392b: imul rcx, rdi
    rcx = v6809;

    // 0x180f0392f: add rcx, rdx
    rcx = t161;

    // 0x180f03932: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x180f03939: mov rax, qword ptr [rbp - 0x68]
    rax = v6150;

    // 0x180f0394e: mov r11, qword ptr [rbp - 0x48]
    r11 = v2796;

    // 0x180f03955: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x180f0395c: sub r9, r14
    r9 = t162;

    // 0x180f0395f: add r9, rdx
    r9 = t163;

    // 0x180f03962: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3827;

    // 0x180f03969: sub rcx, r14
    rcx = t164;

    // 0x180f0396c: mov rax, qword ptr [rbp - 8]
    rax = v6232;

    // 0x180f03970: mov rdx, rax
    rdx = v6894;

    // 0x180f03973: imul rdx, rcx
    rdx = t165;

    // 0x180f03977: sub r9, rdx
    r9 = t166;

    // 0x180f0397a: mov rbx, r9
    rbx = v6902;

    // 0x180f03987: add r9, rbx
    r9 = t167;

    // 0x180f0398a: sub rcx, rdx
    rcx = t168;

    // 0x180f0398d: add rdx, r14
    rdx = t169;

    // 0x180f03990: imul r9, r15
    r9 = v6914;

    // 0x180f03994: add rdx, r9
    rdx = t170;

    // 0x180f03997: sub rcx, r9
    rcx = t171;

    // 0x180f0399a: imul rcx, rdi
    rcx = v6950;

    // 0x180f0399e: add rcx, rdx
    rcx = t172;

    // 0x180f039b2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3840;

    // 0x180f039b9: sub rcx, rdx
    rcx = t173;

    // 0x180f039c6: add rcx, r9
    rcx = t174;

    // 0x180f039c9: mov rbx, rax
    rbx = v6894;

    // 0x180f039cc: imul rbx, rcx
    rbx = t175;

    // 0x180f039d0: add rdx, rbx
    rdx = t176;

    // 0x180f039d3: sub rsi, rdx
    rsi = t177;

    // 0x180f039d6: add rsi, r9
    rsi = t178;

    // 0x180f039d9: imul rsi, r15
    rsi = v7032;

    // 0x180f039dd: sub rcx, rsi
    rcx = t179;

    // 0x180f039e0: sub rcx, rbx
    rcx = t180;

    // 0x180f039e3: add rsi, rdx
    rsi = t181;

    // 0x180f039f0: add rdx, rsi
    rdx = t182;

    // 0x180f039f3: imul rcx, rdi
    rcx = v7052;

    // 0x180f039f7: add rdx, rcx
    rdx = t183;

    // 0x180f03a01: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3853;

    // 0x180f03a08: imul r12, rcx
    r12 = v7101;

    // 0x180f03a16: imul r8, r12
    r8 = t184;

    // 0x180f03a1a: add r8, rcx
    r8 = t185;

    // 0x180f03a1d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5710;

    // 0x180f03a21: mov rsi, rbx
    rsi = v7121;

    // 0x180f03a24: sub rsi, rcx
    rsi = t186;

    // 0x180f03a31: imul r9, r12
    r9 = t187;

    // 0x180f03a3f: mov rdx, r11
    rdx = v6857;

    // 0x180f03a4d: or rdx, qword ptr [rbp - 0x130]
    rdx = v3317;

    // 0x180f03a54: mov r11, qword ptr [rbp - 0x110]
    r11 = v3866;

    // 0x180f03a5b: mov rax, qword ptr [rbp - 0x50]
    rax = v6442;

    // 0x180f03a5f: sub r11, rax
    r11 = t188;

    // 0x180f03a62: mov rcx, qword ptr [rbp - 8]
    rcx = v6232;

    // 0x180f03a66: imul rcx, r11
    rcx = t189;

    // 0x180f03a6a: sub rbx, rax
    rbx = t190;

    // 0x180f03a6d: sub rbx, rcx
    rbx = t191;

    // 0x180f03a74: imul rbx, r15
    rbx = v7194;

    // 0x180f03a7c: sub r11, rcx
    r11 = t192;

    // 0x180f03a7f: sub r11, rbx
    r11 = t193;

    // 0x180f03a82: imul r11, rdi
    r11 = v7236;

    // 0x180f03a86: or rdx, r15
    rdx = v6631;

    // 0x180f03a89: mov rcx, r15
    rcx = v6631;

    // 0x180f03a8c: mov rax, qword ptr [rbp - 0x70]
    rax = v5261;

    // 0x180f03a90: or rdx, rax
    rdx = t194;

    // 0x180f03a93: mov r15, qword ptr [rbp - 0x30]
    r15 = v5089;

    // 0x180f03a97: or rdx, r15
    rdx = v7259;

    // 0x180f03a9a: or rdx, rdi
    rdx = t195;

    // 0x180f03aa0: add r13, r14
    r13 = t196;

    // 0x180f03aa3: sub r12, r13
    r12 = t197;

    // 0x180f03ab0: add r14, r12
    r14 = t198;

    // 0x180f03ab7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6490;

    // 0x180f03abb: sub rcx, r13
    rcx = t199;

    // 0x180f03abe: sub rcx, r14
    rcx = v7321;

    // 0x180f03ac1: imul rcx, rax
    rcx = t200;

    // 0x180f03ac9: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3879;

    // 0x180f03ad0: sub r12, r13
    r12 = t201;

    // 0x180f03ad3: sub r12, r14
    r12 = v7354;

    // 0x180f03ad6: sub r12, rcx
    r12 = t202;

    // 0x180f03ad9: imul r12, rdi
    r12 = v7370;

    // 0x180f03add: mov rcx, r12
    rcx = v7378;

    // 0x180f03ae0: mov rbx, rdi
    rbx = v7282;

    // 0x180f03ae3: or rbx, rax
    rbx = t203;

    // 0x180f03ae6: add rsi, r9
    rsi = t204;

    // 0x180f03aed: add r8, rsi
    r8 = v7113;

    // 0x180f03af0: sub r9, rsi
    r9 = v7135;

    // 0x180f03af3: imul r9, rbx
    r9 = t205;

    // 0x180f03af7: add r9, r8
    r9 = t206;

    // 0x180f03afa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180f03b09: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6442;

    // 0x180f03b0d: mov rax, qword ptr [rbp - 8]
    rax = v7182;

    // 0x180f03b11: lea rsi, [rax + rdi]
    rsi = t207;

    // 0x180f03b15: add rsi, qword ptr [rbp - 0x20]
    rsi = t208;

    // 0x180f03b19: add r11, rsi
    r11 = t209;

    // 0x180f03b24: lea rsi, [r14 + r13]
    rsi = v7289;

    // 0x180f03b28: add rsi, qword ptr [rbp - 0x18]
    rsi = t210;

    // 0x180f03b2c: add rcx, rsi
    rcx = t211;

    // 0x180f03b49: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6404;

    // 0x180f03b4d: add rcx, rsi
    rcx = t212;

    // 0x180f03b54: mov rax, qword ptr [rbp - 0xb0]
    rax = v6381;

    // 0x180f03b5b: add rax, rcx
    rax = v7528;

    // 0x180f03b5e: sub rsi, rcx
    rsi = v7510;

    // 0x180f03b61: imul rsi, rbx
    rsi = t213;

    // 0x180f03b65: add rsi, rax
    rsi = t214;

    // 0x180f03b70: mov rax, qword ptr [rbp - 0x80]
    rax = v6543;

    // 0x180f03b74: add rax, rdi
    rax = t215;

    // 0x180f03b77: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3931;

    // 0x180f03b7e: sub rdi, rax
    rdi = t216;

    // 0x180f03b85: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3905;

    // 0x180f03b8c: sub rsi, rax
    rsi = t217;

    // 0x180f03b8f: add rax, rdi
    rax = v7571;

    // 0x180f03b92: sub rsi, rdi
    rsi = v7595;

    // 0x180f03b95: imul rsi, rbx
    rsi = t218;

    // 0x180f03b99: add rsi, rax
    rsi = t219;

    // 0x180f03ba4: mov rax, qword ptr [rbp - 0x98]
    rax = v5759;

    // 0x180f03bbd: imul rax, rdx
    rax = t220;

    // 0x180f03bcb: add rdx, rax
    rdx = t221;

    // 0x180f03bce: imul rdx, qword ptr [rbp - 0x118]
    rdx = t222;

    // 0x180f03be8: add rax, qword ptr [rbp - 0x60]
    rax = t223;

    // 0x180f03bec: add rax, qword ptr [rbp - 0xe8]
    rax = t224;

    // 0x180f03bfb: mov rax, qword ptr [rbp - 0x38]
    rax = v5906;

    // 0x180f03c0b: add r10, qword ptr [rbp - 0x128]
    r10 = v3686;

    // 0x180f03c12: add r10, qword ptr [rbp - 0x90]
    r10 = t225;

    // 0x180f03c19: add r10, qword ptr [rbp - 0x88]
    r10 = t226;

    // 0x180f03c20: add r10, qword ptr [rbp - 0xf0]
    r10 = v7752;

    // 0x180f03c27: add r10, qword ptr [rbp - 0x78]
    r10 = t227;

    // 0x180f03c35: add rax, r10
    rax = t228;

    // 0x180f03c38: add rax, qword ptr [rbp - 0x68]
    rax = t229;

    // 0x180f03c43: pop rbp
    rbp = v2057;

    // 0x180c21939: mov rbp, rsp
    rbp = v7807;

    // 0x180c21943: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7717;

    // 0x180c2196a: mov rsi, rcx
    rsi = v7857;

    // 0x180c21983: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c2198b: mov r9, r12
    r9 = v7433;

    // 0x180c219ab: mov r12, rsi
    r12 = v7859;

    // 0x180c219d6: imul rcx, rsi
    rcx = v7975;

    // 0x180c21a04: mov rax, qword ptr [r9 + 0x120]
    rax = v7623;

    // 0x180c21a0b: mov r13, r9
    r13 = v7893;

    // 0x180c21a1f: mov r11, rdx
    r11 = v8074;

    // 0x180c21a30: imul rdx, rax
    rdx = t230;

    // 0x180c21a3e: mov rsi, rdx
    rsi = v8091;

    // 0x180c21a41: mov r8, rdx
    r8 = v8091;

    // 0x180c21a44: xor rsi, rax
    rsi = t231;

    // 0x180c21a47: imul rsi, rax
    rsi = t232;

    // 0x180c21a4b: mov rdx, rsi
    rdx = v8108;

    // 0x180c21a4e: shr rdx, 0x3c
    rdx = t233;

    // 0x180c21a52: mov r9, rsi
    r9 = v8108;

    // 0x180c21a58: shr r9, cl
    r9 = t234;

    // 0x180c21a5b: mov ecx, edx
    rcx = t235;

    // 0x180c21a5d: shr r9, cl
    r9 = t236;

    // 0x180c21a60: xor r9, rsi
    r9 = t237;

    // 0x180c21a63: imul r9, rax
    r9 = t238;

    // 0x180c21a67: mov r10, r9
    r10 = v8149;

    // 0x180c21a74: mov rsi, r8
    rsi = v8099;

    // 0x180c21a77: mov r9, r8
    r9 = v8099;

    // 0x180c21a7a: xor rsi, rax
    rsi = t239;

    // 0x180c21a7d: imul rsi, rax
    rsi = t240;

    // 0x180c21a81: mov rdx, rsi
    rdx = v8168;

    // 0x180c21a84: shr rdx, 0x3c
    rdx = t241;

    // 0x180c21a88: mov r8, rsi
    r8 = v8168;

    // 0x180c21a8e: shr r8, cl
    r8 = t242;

    // 0x180c21a91: mov ecx, edx
    rcx = t243;

    // 0x180c21a93: shr r8, cl
    r8 = t244;

    // 0x180c21a96: xor r8, rsi
    r8 = t245;

    // 0x180c21a99: imul r8, rax
    r8 = t246;

    // 0x180c21a9d: xor r8, r10
    r8 = t247;

    // 0x180c21aaa: xor rax, r8
    rax = t248;

    // 0x180c21abb: mov rsi, r9
    rsi = v8159;

    // 0x180c21ac5: xor rsi, rax
    rsi = t249;

    // 0x180c21ac8: imul rsi, rax
    rsi = t250;

    // 0x180c21acc: mov rdx, rsi
    rdx = v8262;

    // 0x180c21acf: shr rdx, 0x3c
    rdx = t251;

    // 0x180c21ad3: mov r8, rsi
    r8 = v8262;

    // 0x180c21add: shr r8, cl
    r8 = t252;

    // 0x180c21ae0: mov ecx, edx
    rcx = t253;

    // 0x180c21ae2: shr r8, cl
    r8 = t254;

    // 0x180c21ae5: xor r8, rsi
    r8 = t255;

    // 0x180c21ae8: imul r8, rax
    r8 = t256;

    // 0x180c21aec: xor r8, r10
    r8 = t257;

    // 0x180c21b00: xor rax, r8
    rax = t258;

    // 0x180c21b11: mov rsi, r9
    rsi = v8159;

    // 0x180c21b14: xor rsi, rax
    rsi = t259;

    // 0x180c21b17: imul rsi, rax
    rsi = t260;

    // 0x180c21b1b: mov rdx, rsi
    rdx = v8363;

    // 0x180c21b1e: shr rdx, 0x3c
    rdx = t261;

    // 0x180c21b22: mov r15, rsi
    r15 = v8363;

    // 0x180c21b28: shr r15, cl
    r15 = t262;

    // 0x180c21b2b: mov ecx, edx
    rcx = t263;

    // 0x180c21b2d: shr r15, cl
    r15 = t264;

    // 0x180c21b30: xor r15, rsi
    r15 = t265;

    // 0x180c21b33: imul r15, rax
    r15 = t266;

    // 0x180c21b40: xor r15, r10
    r15 = t267;

    // 0x180c21b4f: xor r11, r15
    r11 = t268;

    // 0x180c21b52: sete al
    rax = t269;

    // 0x180c21b59: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x180c21b67: mov r15, rcx
    r15 = v8464;

    // 0x180c21b6a: mov rbx, rcx
    rbx = v8464;

    // 0x180c21b6d: xor r15, r8
    r15 = t270;

    // 0x180c21b70: imul r15, r8
    r15 = t271;

    // 0x180c21b74: mov rsi, r15
    rsi = v8479;

    // 0x180c21b77: shr rsi, 0x3c
    rsi = t272;

    // 0x180c21b81: mov rdx, r15
    rdx = v8479;

    // 0x180c21b86: shr rdx, cl
    rdx = t273;

    // 0x180c21b89: mov ecx, esi
    rcx = t274;

    // 0x180c21b8b: shr rdx, cl
    rdx = t275;

    // 0x180c21b98: mov rsi, rbx
    rsi = v8470;

    // 0x180c21b9b: xor rsi, r14
    rsi = t276;

    // 0x180c21b9e: imul rsi, r14
    rsi = t277;

    // 0x180c21ba2: mov r9, rsi
    r9 = v8541;

    // 0x180c21ba5: shr r9, 0x3c
    r9 = t278;

    // 0x180c21ba9: mov r13, rsi
    r13 = v8541;

    // 0x180c21bae: shr r13, cl
    r13 = t279;

    // 0x180c21bb1: mov ecx, r9d
    rcx = t280;

    // 0x180c21bb4: shr r13, cl
    r13 = t281;

    // 0x180c21bb7: xor rdx, r15
    rdx = t282;

    // 0x180c21bba: imul rdx, r8
    rdx = t283;

    // 0x180c21bbe: xor r13, rsi
    r13 = t284;

    // 0x180c21bc1: imul r13, r14
    r13 = t285;

    // 0x180c21bc5: xor r13, rdx
    r13 = t286;

    // 0x180c21bc8: mov r15, rdx
    r15 = v8582;

    // 0x180c21bd5: mov rdx, rbx
    rdx = v8470;

    // 0x180c21bd8: mov r9, rbx
    r9 = v8470;

    // 0x180c21bdb: xor r9, r8
    r9 = t287;

    // 0x180c21bde: imul r9, r8
    r9 = t288;

    // 0x180c21be2: mov rsi, r9
    rsi = v8619;

    // 0x180c21be5: shr rsi, 0x3c
    rsi = t289;

    // 0x180c21be9: mov r14, r9
    r14 = v8619;

    // 0x180c21bf3: shr r14, cl
    r14 = t290;

    // 0x180c21bf6: mov ecx, esi
    rcx = t291;

    // 0x180c21bf8: shr r14, cl
    r14 = t292;

    // 0x180c21c05: xor rcx, r13
    rcx = t293;

    // 0x180c21c08: xor r14, r9
    r14 = t294;

    // 0x180c21c0b: imul r14, r8
    r14 = t295;

    // 0x180c21c0f: xor r14, r15
    r14 = t296;

    // 0x180c21c12: mov r8, r15
    r8 = v8604;

    // 0x180c21c26: xor rsi, r14
    rsi = t297;

    // 0x180c21c3d: mov rdi, r12
    rdi = v7929;

    // 0x180c21c4a: or rsi, rcx
    rsi = t298;

    // 0x180c21c4d: sete r15b
    r15 = t299;

    // 0x180c21c5b: mov r14, rdx
    r14 = v8608;

    // 0x180c21c5e: mov r12, rdx
    r12 = v8608;

    // 0x180c21c68: xor r14, r9
    r14 = t300;

    // 0x180c21c6b: imul r14, r9
    r14 = t301;

    // 0x180c21c6f: mov rsi, r14
    rsi = v8787;

    // 0x180c21c72: shr rsi, 0x3c
    rsi = t302;

    // 0x180c21c76: mov r13, r14
    r13 = v8787;

    // 0x180c21c7b: shr r13, cl
    r13 = t303;

    // 0x180c21c7e: mov ecx, esi
    rcx = t304;

    // 0x180c21c80: shr r13, cl
    r13 = t305;

    // 0x180c21c83: xor r13, r14
    r13 = t306;

    // 0x180c21c86: imul r13, r9
    r13 = t307;

    // 0x180c21c8a: and r15b, dil
    r15 = t308;

    // 0x180c21c8d: xor r13, r8
    r13 = t309;

    // 0x180c21ca2: sete dl
    rdx = t310;

    // 0x180c21cb2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8334;

    // 0x180c21cb6: or rsi, qword ptr [rbp - 0x28]
    rsi = t311;

    // 0x180c21cbe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7893;

    // 0x180c21cc5: mov r14, qword ptr [r8 + 0x178]
    r14 = v7671;

    // 0x180c21cd6: imul rdi, r14
    rdi = t312;

    // 0x180c21cde: mov rcx, qword ptr [r8 + 0x38]
    rcx = v6821;

    // 0x180c21ce2: add rcx, rdi
    rcx = t313;

    // 0x180c21cfd: mov rcx, rdx
    rcx = v8862;

    // 0x180c21d00: or rcx, rax
    rcx = v8955;

    // 0x180c21d0a: or r11, rsi
    r11 = t314;

    // 0x180c21d0d: setne al
    rax = t315;

    // 0x180c21d10: or al, bl
    rax = t316;

    // 0x180c21d12: and al, r10b
    rax = t317;

    // 0x180c21d15: movzx edx, al
    rdx = t318;

    // 0x180c21d18: or rdx, rcx
    rdx = v9013;

    // 0x180c21d2c: imul rax, rdx
    rax = t319;

    // 0x180c21d3a: add rcx, rax
    rcx = t320;

    // 0x180c21d3d: imul rcx, qword ptr [r8 + 0xb8]
    rcx = t321;

    // 0x180c21d56: imul rax, qword ptr [rbp - 0x60]
    rax = v9064;

    // 0x180c21d66: mov rax, qword ptr [r8]
    rax = v6831;

    // 0x180c21d70: mov rax, qword ptr [r8 + 0x78]
    rax = v6962;

    // 0x180c21d7b: mov rax, qword ptr [r8 + 0x80]
    rax = v7082;

    // 0x180c21d89: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x180c21d94: mov rax, qword ptr [r8 + 0xc8]
    rax = v7460;

    // 0x180c21da2: mov rax, qword ptr [r8 + 0xf0]
    rax = v7489;

    // 0x180c21db0: mov rax, qword ptr [r8 + 0xf8]
    rax = v7550;

    // 0x180c21dbe: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x180c21dc9: mov rax, qword ptr [r8 + 0x170]
    rax = v7642;

    // 0x180c21dd4: mov rax, qword ptr [r8 + 0x198]
    rax = v7696;

    // 0x180c21def: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7995;

    // 0x180c21dfd: sub r12, rdx
    r12 = t322;

    // 0x180c21e00: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7878;

    // 0x180c21e12: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7829;

    // 0x180c21e2a: mov r15, qword ptr [rbp - 0x118]
    r15 = v7891;

    // 0x180c21e31: mov rsi, r15
    rsi = v9273;

    // 0x180c21e4b: imul r11, qword ptr [rbp - 0x18]
    r11 = v9295;

    // 0x180c21e61: mov r8, rax
    r8 = v9303;

    // 0x180c21e80: mov rsi, rax
    rsi = v9303;

    // 0x180c21ea5: add r8, rcx
    r8 = v9437;

    // 0x180c21eba: mov r10, rax
    r10 = v9303;

    // 0x180c21efb: add r10, rax
    r10 = v9575;

    // 0x180c21efe: sub r10, r8
    r10 = v9583;

    // 0x180c21f16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7946;

    // 0x180c21f2a: imul rax, qword ptr [rbp - 0xc0]
    rax = v9624;

    // 0x180c21f49: mov rdx, r14
    rdx = v8902;

    // 0x180c21f4c: xor r14, rax
    r14 = t323;

    // 0x180c21f4f: imul r14, rax
    r14 = t324;

    // 0x180c21f53: mov rsi, r14
    rsi = v9674;

    // 0x180c21f56: shr rsi, 0x3c
    rsi = t325;

    // 0x180c21f60: mov r9, r14
    r9 = v9674;

    // 0x180c21f65: shr r9, cl
    r9 = t326;

    // 0x180c21f68: mov ecx, esi
    rcx = t327;

    // 0x180c21f6a: shr r9, cl
    r9 = t328;

    // 0x180c21f6d: xor r9, r14
    r9 = t329;

    // 0x180c21f70: imul r9, rax
    r9 = t330;

    // 0x180c21f7e: mov r15, rdx
    r15 = v9665;

    // 0x180c21f81: xor r15, r14
    r15 = t331;

    // 0x180c21f84: imul r15, r14
    r15 = t332;

    // 0x180c21f88: mov rsi, r15
    rsi = v9745;

    // 0x180c21f8b: shr rsi, 0x3c
    rsi = t333;

    // 0x180c21f8f: mov rax, r15
    rax = v9745;

    // 0x180c21f94: shr rax, cl
    rax = t334;

    // 0x180c21f97: mov ecx, esi
    rcx = t335;

    // 0x180c21f99: shr rax, cl
    rax = t336;

    // 0x180c21f9c: xor rax, r15
    rax = t337;

    // 0x180c21f9f: imul rax, r14
    rax = t338;

    // 0x180c21fa3: xor r9, rax
    r9 = t339;

    // 0x180c21fb0: add r12, r9
    r12 = t340;

    // 0x180c21fbd: mov r14, rdx
    r14 = v9665;

    // 0x180c21fc0: xor r14, r9
    r14 = t341;

    // 0x180c21fc3: imul r14, r9
    r14 = t342;

    // 0x180c21fc7: mov rsi, r14
    rsi = v9818;

    // 0x180c21fca: shr rsi, 0x3c
    rsi = t343;

    // 0x180c21fce: mov r15, r14
    r15 = v9818;

    // 0x180c21fd3: shr r15, cl
    r15 = t344;

    // 0x180c21fd6: mov ecx, esi
    rcx = t345;

    // 0x180c21fd8: shr r15, cl
    r15 = t346;

    // 0x180c21fdb: xor r15, r14
    r15 = t347;

    // 0x180c21fde: imul r15, r9
    r15 = t348;

    // 0x180c21fe2: xor r15, rax
    r15 = t349;

    // 0x180c21fef: xor r9, r15
    r9 = t350;

    // 0x180c21ffc: mov r15, rdx
    r15 = v9665;

    // 0x180c22006: xor r15, r14
    r15 = t351;

    // 0x180c22009: imul r15, r14
    r15 = t352;

    // 0x180c2200d: mov rsi, r15
    rsi = v9901;

    // 0x180c22010: shr rsi, 0x3c
    rsi = t353;

    // 0x180c22014: mov r13, r15
    r13 = v9901;

    // 0x180c22019: shr r13, cl
    r13 = t354;

    // 0x180c2201c: mov ecx, esi
    rcx = t355;

    // 0x180c2201e: shr r13, cl
    r13 = t356;

    // 0x180c22021: xor r13, r15
    r13 = t357;

    // 0x180c22024: imul r13, r14
    r13 = t358;

    // 0x180c22028: xor r13, rax
    r13 = t359;

    // 0x180c22035: xor rcx, r13
    rcx = t360;

    // 0x180c2203b: or rcx, r9
    rcx = t361;

    // 0x180c2203e: sete r14b
    r14 = t362;

    // 0x180c2204c: mov r15, rdx
    r15 = v9665;

    // 0x180c2204f: xor r15, r9
    r15 = t363;

    // 0x180c22052: imul r15, r9
    r15 = t364;

    // 0x180c22056: mov rsi, r15
    rsi = v9989;

    // 0x180c22059: shr rsi, 0x3c
    rsi = t365;

    // 0x180c2205d: mov r13, r15
    r13 = v9989;

    // 0x180c22062: shr r13, cl
    r13 = t366;

    // 0x180c22065: mov ecx, esi
    rcx = t367;

    // 0x180c22067: shr r13, cl
    r13 = t368;

    // 0x180c2206a: xor r13, r15
    r13 = t369;

    // 0x180c2206d: imul r13, r9
    r13 = t370;

    // 0x180c22071: xor r13, rax
    r13 = t371;

    // 0x180c22084: sete r9b
    r9 = t372;

    // 0x180c22088: and r9d, r14d
    r9 = t373;

    // 0x180c220a7: mov rsi, rax
    rsi = v10077;

    // 0x180c220aa: xor rsi, rdi
    rsi = v10081;

    // 0x180c220b1: mov r15, rsi
    r15 = v10092;

    // 0x180c220b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7829;

    // 0x180c220c4: mov r14, rsi
    r14 = v10092;

    // 0x180c220cf: shr r14, cl
    r14 = v10128;

    // 0x180c220d2: imul r9, r12
    r9 = t374;

    // 0x180c220e0: mov r12, rax
    r12 = v10077;

    // 0x180c220e3: xor r12, rdx
    r12 = v10148;

    // 0x180c220ea: mov r13, r12
    r13 = v10159;

    // 0x180c220f1: mov r15, r12
    r15 = v10159;

    // 0x180c2211a: mov rdi, rax
    rdi = v10077;

    // 0x180c2211d: xor rdi, rdx
    rdi = v10221;

    // 0x180c22124: mov rsi, rdi
    rsi = v10232;

    // 0x180c2212b: mov r12, rdi
    r12 = v10232;

    // 0x180c22166: sub r12, r9
    r12 = t375;

    // 0x180c22169: imul r12, qword ptr [rbp - 0x60]
    r12 = v10303;

    // 0x180c2217e: mov r14, rax
    r14 = v10077;

    // 0x180c22181: xor r14, rdi
    r14 = v10324;

    // 0x180c22188: mov rsi, r14
    rsi = v10335;

    // 0x180c2218f: mov r13, r14
    r13 = v10335;

    // 0x180c221a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8074;

    // 0x180c221bd: lea rcx, [r11 + r8]
    rcx = v9309;

    // 0x180c221da: xor rax, rdx
    rax = v10427;

    // 0x180c221e1: mov rsi, rax
    rsi = v10436;

    // 0x180c221e8: mov rdi, rax
    rdi = v10436;

    // 0x180c221ff: add r12, r9
    r12 = t376;

    // 0x180c22202: sub rdi, r12
    rdi = t377;

    // 0x180c2220f: add r8, rdi
    r8 = t378;

    // 0x180c2221a: add r8, r12
    r8 = v10487;

    // 0x180c2221d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7829;

    // 0x180c22223: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7878;

    // 0x180c22233: sub r9, r8
    r9 = t379;

    // 0x180c2223d: mov r12, rax
    r12 = v10559;

    // 0x180c22245: sete al
    rax = t380;

    // 0x180c22254: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8159;

    // 0x180c2225b: xor rdi, rdx
    rdi = t381;

    // 0x180c2225e: imul rdi, rdx
    rdi = t382;

    // 0x180c22262: mov rsi, rdi
    rsi = v10595;

    // 0x180c22265: shr rsi, 0x3c
    rsi = t383;

    // 0x180c22269: mov r10, rdi
    r10 = v10595;

    // 0x180c2226f: shr r10, cl
    r10 = t384;

    // 0x180c22272: mov ecx, esi
    rcx = t385;

    // 0x180c22274: shr r10, cl
    r10 = t386;

    // 0x180c2227a: mov r15, qword ptr [rbp - 0x58]
    r15 = v8451;

    // 0x180c22281: xor r10, rdi
    r10 = t387;

    // 0x180c22284: imul r10, rdx
    r10 = t388;

    // 0x180c22288: xor r10, qword ptr [rbp - 0xa0]
    r10 = t389;

    // 0x180c2228f: sub r10, r8
    r10 = t390;

    // 0x180c22292: sub r10, r9
    r10 = v10658;

    // 0x180c2229f: add rsi, r10
    rsi = t391;

    // 0x180c222ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8608;

    // 0x180c222b3: xor rcx, rdx
    rcx = t392;

    // 0x180c222b6: imul rcx, rdx
    rcx = t393;

    // 0x180c222ba: mov rax, rcx
    rax = v10695;

    // 0x180c222bd: shr rax, 0x3c
    rax = t394;

    // 0x180c222c1: mov r10, rcx
    r10 = v10695;

    // 0x180c222c4: mov rdi, rcx
    rdi = v10695;

    // 0x180c222c7: mov cl, byte ptr [rbp - 0x70]
    rcx = t395;

    // 0x180c222ca: shr r10, cl
    r10 = t396;

    // 0x180c222cd: mov ecx, eax
    rcx = t397;

    // 0x180c222cf: shr r10, cl
    r10 = t398;

    // 0x180c222d2: xor r10, rdi
    r10 = t399;

    // 0x180c222d5: imul r10, rdx
    r10 = t400;

    // 0x180c222d9: xor r10, qword ptr [rbp - 0x128]
    r10 = t401;

    // 0x180c222ec: add rax, r8
    rax = v10528;

    // 0x180c222ef: mov rcx, r10
    rcx = v10742;

    // 0x180c222f2: sub rcx, r8
    rcx = t402;

    // 0x180c222f5: sub rcx, r9
    rcx = v10776;

    // 0x180c222f8: sub rcx, rsi
    rcx = v10784;

    // 0x180c22305: sub rdx, rax
    rdx = t403;

    // 0x180c22310: sub rcx, rdx
    rcx = v10792;

    // 0x180c2231d: add rsi, rcx
    rsi = t404;

    // 0x180c22320: add rax, qword ptr [rbp - 0x108]
    rax = t405;

    // 0x180c22327: add rax, rdx
    rax = v10832;

    // 0x180c22334: add rcx, rax
    rcx = t406;

    // 0x180c2233f: add rcx, rsi
    rcx = v10850;

    // 0x180c2234f: mov rax, r15
    rax = v10633;

    // 0x180c22352: mov r8, r15
    r8 = v10633;

    // 0x180c22355: or rax, r11
    rax = v10883;

    // 0x180c22358: imul rax, qword ptr [rbp - 0x80]
    rax = v8923;

    // 0x180c22367: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t407;

    // 0x180c22373: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8906;

    // 0x180c22377: add rcx, qword ptr [rbp - 0xd0]
    rcx = t408;

    // 0x180c2237e: sub rcx, rax
    rcx = t409;

    // 0x180c22381: add rax, rdx
    rax = t410;

    // 0x180c22384: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8970;

    // 0x180c2238f: add rcx, rax
    rcx = v10940;

    // 0x180c22396: mov al, byte ptr [rbp - 0x68]
    rax = t411;

    // 0x180c22399: or al, byte ptr [rbp - 0x88]
    rax = t412;

    // 0x180c2239f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9102;

    // 0x180c223a6: sub rdx, r13
    rdx = v10982;

    // 0x180c223af: or rcx, r14
    rcx = v10420;

    // 0x180c223b2: mov rax, rcx
    rax = v11001;

    // 0x180c223b5: mov r9, rcx
    r9 = v11001;

    // 0x180c223c3: mov r15, qword ptr [rbp - 0x78]
    r15 = v9128;

    // 0x180c223c7: mov rsi, r15
    rsi = v11027;

    // 0x180c223ca: sub rsi, r13
    rsi = v11029;

    // 0x180c223cd: sub rsi, rax
    rsi = v11031;

    // 0x180c223d0: sub rdx, rax
    rdx = v10984;

    // 0x180c223d3: add rax, r13
    rax = v10414;

    // 0x180c223d6: mov rcx, rsi
    rcx = v11039;

    // 0x180c223d9: mov r14, r12
    r14 = v10565;

    // 0x180c223e0: add rax, rcx
    rax = v11067;

    // 0x180c223e3: sub rdx, rcx
    rdx = v11047;

    // 0x180c223e6: sub rsi, rcx
    rsi = v11039;

    // 0x180c223e9: mov rcx, rdx
    rcx = v11079;

    // 0x180c223f0: add rax, rcx
    rax = v11097;

    // 0x180c223f3: sub rsi, rcx
    rsi = v11087;

    // 0x180c223fa: add rsi, rax
    rsi = v11101;

    // 0x180c22404: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9180;

    // 0x180c22408: mov r12, qword ptr [rbp - 0x90]
    r12 = v9115;

    // 0x180c2240f: sub r12, rdx
    r12 = t413;

    // 0x180c22412: mov rax, r9
    rax = v11010;

    // 0x180c22423: mov rdi, rbx
    rdi = v10536;

    // 0x180c22429: add rdx, rax
    rdx = v11140;

    // 0x180c2242c: sub rcx, rdx
    rcx = t414;

    // 0x180c22439: add rbx, rcx
    rbx = t415;

    // 0x180c22444: add rax, rbx
    rax = v11195;

    // 0x180c22447: sub r12, rax
    r12 = v11144;

    // 0x180c2244a: mov r9, qword ptr [rbp - 0x98]
    r9 = v9154;

    // 0x180c22451: mov eax, r9d
    rax = t416;

    // 0x180c22454: sub rax, rdx
    rax = t417;

    // 0x180c22457: sub rax, rbx
    rax = v11231;

    // 0x180c2245a: add rbx, rdx
    rbx = v11169;

    // 0x180c2245d: mov rcx, r8
    rcx = v10892;

    // 0x180c22464: sub rax, r12
    rax = v11239;

    // 0x180c22467: add rbx, r12
    rbx = v11247;

    // 0x180c2246e: add rbx, rax
    rbx = v11269;

    // 0x180c22478: mov rax, r15
    rax = v11027;

    // 0x180c2247b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9206;

    // 0x180c22482: sub rax, r8
    rax = t418;

    // 0x180c22485: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8410;

    // 0x180c22489: mov r15, rdx
    r15 = v11312;

    // 0x180c2248c: or r15, r14
    r15 = v11314;

    // 0x180c2248f: or r15, r10
    r15 = v11316;

    // 0x180c22492: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10420;

    // 0x180c22496: or r15, rbx
    r15 = v11323;

    // 0x180c22499: or r15, rcx
    r15 = v11332;

    // 0x180c2249c: mov r14, rcx
    r14 = v11255;

    // 0x180c224a3: imul r15, rax
    r15 = v11304;

    // 0x180c224a7: add r15, r8
    r15 = t419;

    // 0x180c224bb: imul rax, r9
    rax = t420;

    // 0x180c224c5: lea ecx, [rax + rdi]
    rcx = t421;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    rcx = t422;

    // 0x180c224ce: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9141;

    // 0x180c224d5: sub r8, rcx
    r8 = t423;

    // 0x180c224d8: or r11, r10
    r11 = v10883;

    // 0x180c224db: or r11, r14
    r11 = v11417;

    // 0x180c224de: imul r11, r8
    r11 = v11409;

    // 0x180c224e2: add r11, rcx
    r11 = t424;

    // 0x180c224f3: imul rdi, r9
    rdi = t425;

    // 0x180c224f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9015;

    // 0x180c224fe: imul rdi, rcx
    rdi = t426;

    // 0x180c22502: add rdi, rax
    rdi = t427;

    // 0x180c22516: imul rax, rcx
    rax = t428;

    // 0x180c22524: add rsi, rax
    rsi = t429;

    // 0x180c22531: imul rax, qword ptr [rbp - 0xc8]
    rax = t430;

    // 0x180c22539: imul rax, rcx
    rax = t431;

    // 0x180c2253d: mov rdi, rax
    rdi = v11507;

    // 0x180c22540: mov rax, rbx
    rax = v11330;

    // 0x180c22543: or rax, rdx
    rax = v11312;

    // 0x180c22546: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9193;

    // 0x180c2256a: add rdx, rcx
    rdx = v11522;

    // 0x180c22571: mov r15, r14
    r15 = v11536;

    // 0x180c22574: sub r15, rcx
    r15 = v11559;

    // 0x180c2257e: add rdi, qword ptr [rbp - 0xd8]
    rdi = t432;

    // 0x180c22589: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t433;

    // 0x180c225d4: mov rax, r13
    rax = v10414;

    // 0x180c225e4: mov r9, r13
    r9 = v10414;

    // 0x180c2261a: mov rdi, r13
    rdi = v10414;

    // 0x180c22621: mov r11, r13
    r11 = v10414;

    // 0x180c22696: mov rax, rcx
    rax = v11973;

    // 0x180c2269c: mov rdi, rax
    rdi = v11984;

    // 0x180c226b3: mov rax, rsi
    rax = v11966;

    // 0x180c226cb: mov rdi, rax
    rdi = v12012;

    // 0x180c2271e: add r8, r15
    r8 = v12182;

    // 0x180c22729: mov rax, qword ptr [rbp - 0x10]
    rax = v11540;

    // 0x180c2272d: add rax, r8
    rax = v12212;

    // 0x180c22730: sub r14, r8
    r14 = v11536;

    // 0x180c22733: mov rcx, r14
    rcx = v12226;

    // 0x180c2273f: add rax, rcx
    rax = v12236;

    // 0x180c22750: mov rax, qword ptr [rbp - 0x30]
    rax = v9180;

    // 0x180c22754: and rax, rsi
    rax = t434;

    // 0x180c2278a: mov r11, r13
    r11 = v10414;

    // 0x180c227c1: mov r10, r13
    r10 = v10414;

    // 0x180c227fc: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9644;

    // 0x180c22803: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8159;

    // 0x180c22829: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9180;

    // 0x180c2282d: mov rax, rcx
    rax = v12610;

    // 0x180c22830: shr rax, 0x21
    rax = t435;

    // 0x180c22834: imul eax, edi
    rax = t436;

    // 0x180c2284a: imul rsi, qword ptr [rbp - 0x78]
    rsi = t437;

    // 0x180c22853: imul ecx, edi
    rcx = t438;

    // 0x180c22856: add ecx, eax
    rcx = t439;

    // 0x180c22858: shl rcx, 0x21
    rcx = t440;

    // 0x180c2285c: add rcx, rsi
    rcx = t441;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    rdx = t442;

    // 0x180c22865: and edx, ebx
    rdx = t443;

    // 0x180c22867: mov rax, rcx
    rax = v12681;

    // 0x180c2286a: mov r9, rcx
    r9 = v12681;

    // 0x180c2286d: shr rax, 0x18
    rax = t444;

    // 0x180c22879: setb cl
    rcx = t445;

    // 0x180c2287c: add eax, ecx
    rax = t446;

    // 0x180c22883: lea edi, [rax + rsi]
    rdi = t447;

    // 0x180c22886: and ebx, edi
    rbx = t448;

    // 0x180c22888: shl rdi, 0x18
    rdi = t449;

    // 0x180c2288c: or rdx, rdi
    rdx = t450;

    // 0x180c2288f: shr r9, 0x30
    r9 = t451;

    // 0x180c2289a: sete dil
    rdi = t452;

    // 0x180c2289e: and edi, ecx
    rdi = t453;

    // 0x180c228a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7893;

    // 0x180c228ab: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10862;

    // 0x180c228b3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10954;

    // 0x180c228bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11121;

    // 0x180c228c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11281;

    // 0x180c228d7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11363;

    // 0x180c228e6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9049;

    // 0x180c228f5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11435;

    // 0x180c22901: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11466;

    // 0x180c22910: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11599;

    // 0x180c2291f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11580;

    // 0x180c2292b: setb al
    rax = t454;

    // 0x180c2292e: or eax, edi
    rax = t455;

    // 0x180c22930: add eax, r9d
    rax = t456;

    // 0x180c22933: add eax, 0x1517
    rax = t457;

    // 0x180c22938: and rdx, r11
    rdx = t458;

    // 0x180c2293b: add rdx, qword ptr [rbp - 0x98]
    rdx = v12970;

    // 0x180c22942: shl rax, 0x30
    rax = t459;

    // 0x180c22946: add rdx, rax
    rdx = t460;

    // 0x180c22949: sub rdx, r8
    rdx = v12992;

    // 0x180c2294c: mov rax, qword ptr [rbp - 0x80]
    rax = v12236;

    // 0x180c22950: sub rdx, rax
    rdx = v13000;

    // 0x180c22953: sub r14, rax
    r14 = v12226;

    // 0x180c22956: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8955;

    // 0x180c22961: mov rax, qword ptr [rbp - 0x10]
    rax = v12251;

    // 0x180c22965: add rax, rdx
    rax = v13028;

    // 0x180c22968: sub r14, rdx
    r14 = v13018;

    // 0x180c2296b: mov r8, qword ptr [rbp - 0x100]
    r8 = v8862;

    // 0x180c22976: add r14, rax
    r14 = v13034;

    // 0x180c22992: imul r11, qword ptr [rbp - 0x60]
    r11 = v13077;

    // 0x180c229a9: sub r11, rax
    r11 = v13085;

    // 0x180c229b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v11065;

    // 0x180c229c1: sub r11, rcx
    r11 = v13103;

    // 0x180c229d1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11255;

    // 0x180c229d9: or rsi, r9
    rsi = v13121;

    // 0x180c229dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9665;

    // 0x180c229e3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9167;

    // 0x180c229ea: sub r9, r10
    r9 = t461;

    // 0x180c229ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11001;

    // 0x180c229f8: mov r14, qword ptr [rbp - 0x38]
    r14 = v10907;

    // 0x180c229fc: sub r14, r10
    r14 = t462;

    // 0x180c229ff: sub r14, r15
    r14 = v13178;

    // 0x180c22a06: lea rsi, [r15 + r10]
    rsi = v13160;

    // 0x180c22a0a: sub r9, r15
    r9 = v13162;

    // 0x180c22a0d: add rsi, r14
    rsi = v13198;

    // 0x180c22a10: sub r9, r14
    r9 = v13200;

    // 0x180c22a1b: add r9, rsi
    r9 = v13208;

    // 0x180c22a30: add rsi, qword ptr [rbp - 0x108]
    rsi = t463;

    // 0x180c22a37: add rsi, qword ptr [rbp - 0x48]
    rsi = t464;

    // 0x180c22a43: sub r11, rdx
    r11 = v13127;

    // 0x180c22a57: sub r11, rsi
    r11 = v13276;

    // 0x180c22a6b: add rax, qword ptr [rbp - 0x140]
    rax = v9070;

    // 0x180c22a72: add rax, rcx
    rax = v13320;

    // 0x180c22a75: add rax, rdx
    rax = v13328;

    // 0x180c22a78: add rax, rsi
    rax = v13336;

    // 0x180c22a7b: add rax, rdi
    rax = v13344;

    // 0x180c22a8b: add rcx, rbx
    rcx = t465;

    // 0x180c22a95: pop rbp
    rbp = v7802;

    // 0x1803abaf8: mov rsp, r12
    rsp = v12810;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12825;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12838;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12851;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12864;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12877;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12890;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12903;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12916;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12929;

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
    rax = v13056;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13228;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v13418;

    // 0x18019f210: mov r8, rcx
    r8 = v13418;

    // 0x18019f217: mov r14, r8
    r14 = v13556;

    // 0x18019f21e: mov rcx, r8
    rcx = v13556;

    // 0x18019f228: mov rsi, rdx
    rsi = v13420;

    // 0x18019f22b: xor r14, r8
    r14 = v13578;

    // 0x18019f232: xor r14, rdi
    r14 = v13594;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f2a1: xor r8, rdi
    r8 = v13665;

    // 0x18019f2a4: xor r8, rax
    r8 = v13667;

    // 0x18019f2b1: imul rax, r14
    rax = 0x0;

    // 0x18019f2bc: sub r9, rax
    r9 = v13687;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t466;
    *(uint8_t*)0x7fff001fee4e = t467;
    *(uint8_t*)0x7fff001fee4d = t468;
    *(uint8_t*)0x7fff001fee4c = t469;
    *(uint8_t*)0x7fff001fee4b = t470;
    *(uint8_t*)0x7fff001fee4a = t471;
    *(uint8_t*)0x7fff001fee49 = t472;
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
    *(uint8_t*)0x7fff001fee7f = t473;
    *(uint8_t*)0x7fff001fee7e = t474;
    *(uint8_t*)0x7fff001fee7d = t475;
    *(uint8_t*)0x7fff001fee7c = t476;
    *(uint8_t*)0x7fff001fee7b = t477;
    *(uint8_t*)0x7fff001fee7a = t478;
    *(uint8_t*)0x7fff001fee79 = t479;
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
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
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
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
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
    *(uint8_t*)0x7fff001feee7 = t501;
    *(uint8_t*)0x7fff001feee6 = t502;
    *(uint8_t*)0x7fff001feee5 = t503;
    *(uint8_t*)0x7fff001feee4 = t504;
    *(uint8_t*)0x7fff001feee3 = t505;
    *(uint8_t*)0x7fff001feee2 = t506;
    *(uint8_t*)0x7fff001feee1 = t507;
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
    *(uint8_t*)0x7fff001feeff = t508;
    *(uint8_t*)0x7fff001feefe = t509;
    *(uint8_t*)0x7fff001feefd = t510;
    *(uint8_t*)0x7fff001feefc = t511;
    *(uint8_t*)0x7fff001feefb = t512;
    *(uint8_t*)0x7fff001feefa = t513;
    *(uint8_t*)0x7fff001feef9 = t514;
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
    *(uint8_t*)0x7fff001fef0f = t515;
    *(uint8_t*)0x7fff001fef0e = t516;
    *(uint8_t*)0x7fff001fef0d = t517;
    *(uint8_t*)0x7fff001fef0c = t518;
    *(uint8_t*)0x7fff001fef0b = t519;
    *(uint8_t*)0x7fff001fef0a = t520;
    *(uint8_t*)0x7fff001fef09 = t521;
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
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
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
    *(uint8_t*)0x7fff001fef7f = t536;
    *(uint8_t*)0x7fff001fef7e = t537;
    *(uint8_t*)0x7fff001fef7d = t538;
    *(uint8_t*)0x7fff001fef7c = t539;
    *(uint8_t*)0x7fff001fef7b = t540;
    *(uint8_t*)0x7fff001fef7a = t541;
    *(uint8_t*)0x7fff001fef79 = t542;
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
    *(uint8_t*)0x7fff001fefbf = t543;
    *(uint8_t*)0x7fff001fefbe = t544;
    *(uint8_t*)0x7fff001fefbd = t545;
    *(uint8_t*)0x7fff001fefbc = t546;
    *(uint8_t*)0x7fff001fefbb = t547;
    *(uint8_t*)0x7fff001fefba = t548;
    *(uint8_t*)0x7fff001fefb9 = t549;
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

    // 0x180403774: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb042: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb053: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f02bc5: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f02bf5: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180f02bff: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2815;

    // 0x180f02c25: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x180f02ca2: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2948;

    // 0x180f02cdb: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x180f02d34: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f6ef764e3a30de5;

    // 0x180f02d41: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3210;

    // 0x180f02d49: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3228;

    // 0x180f02d59: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4884a164ca26cc70;

    // 0x180f02d62: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x180f02d72: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x58e9776370aa4ba4;

    // 0x180f02d78: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3292;

    // 0x180f02d86: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x58e9776370aa4ba3;

    // 0x180f02d91: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3317;

    // 0x180f02dc0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x180f02df5: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180f02e5d: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3403;

    // 0x180f02e99: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3550;

    // 0x180f02eb1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3660;

    // 0x180f02ece: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3686;

    // 0x180f02f18: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f02f30: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3799;

    // 0x180f02f3f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t550;
    *(uint8_t*)0x7fff001fed6e = t551;
    *(uint8_t*)0x7fff001fed6d = t552;
    *(uint8_t*)0x7fff001fed6c = t553;
    *(uint8_t*)0x7fff001fed6b = t554;
    *(uint8_t*)0x7fff001fed6a = t555;
    *(uint8_t*)0x7fff001fed69 = t556;
    *(uint64_t*)0x7fff001fed68 = v3814;

    // 0x180f02f4a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t557;
    *(uint8_t*)0x7fff001fed3e = t558;
    *(uint8_t*)0x7fff001fed3d = t559;
    *(uint8_t*)0x7fff001fed3c = t560;
    *(uint8_t*)0x7fff001fed3b = t561;
    *(uint8_t*)0x7fff001fed3a = t562;
    *(uint8_t*)0x7fff001fed39 = t563;
    *(uint64_t*)0x7fff001fed38 = v3827;

    // 0x180f02f58: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t564;
    *(uint8_t*)0x7fff001fed36 = t565;
    *(uint8_t*)0x7fff001fed35 = t566;
    *(uint8_t*)0x7fff001fed34 = t567;
    *(uint8_t*)0x7fff001fed33 = t568;
    *(uint8_t*)0x7fff001fed32 = t569;
    *(uint8_t*)0x7fff001fed31 = t570;
    *(uint64_t*)0x7fff001fed30 = v3840;

    // 0x180f02f66: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t571;
    *(uint8_t*)0x7fff001fed2e = t572;
    *(uint8_t*)0x7fff001fed2d = t573;
    *(uint8_t*)0x7fff001fed2c = t574;
    *(uint8_t*)0x7fff001fed2b = t575;
    *(uint8_t*)0x7fff001fed2a = t576;
    *(uint8_t*)0x7fff001fed29 = t577;
    *(uint64_t*)0x7fff001fed28 = v3853;

    // 0x180f02f74: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t578;
    *(uint8_t*)0x7fff001fed26 = t579;
    *(uint8_t*)0x7fff001fed25 = t580;
    *(uint8_t*)0x7fff001fed24 = t581;
    *(uint8_t*)0x7fff001fed23 = t582;
    *(uint8_t*)0x7fff001fed22 = t583;
    *(uint8_t*)0x7fff001fed21 = t584;
    *(uint64_t*)0x7fff001fed20 = v3866;

    // 0x180f02f82: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t585;
    *(uint8_t*)0x7fff001fed5e = t586;
    *(uint8_t*)0x7fff001fed5d = t587;
    *(uint8_t*)0x7fff001fed5c = t588;
    *(uint8_t*)0x7fff001fed5b = t589;
    *(uint8_t*)0x7fff001fed5a = t590;
    *(uint8_t*)0x7fff001fed59 = t591;
    *(uint64_t*)0x7fff001fed58 = v3879;

    // 0x180f02f90: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3892;

    // 0x180f02f9b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t592;
    *(uint8_t*)0x7fff001fed7e = t593;
    *(uint8_t*)0x7fff001fed7d = t594;
    *(uint8_t*)0x7fff001fed7c = t595;
    *(uint8_t*)0x7fff001fed7b = t596;
    *(uint8_t*)0x7fff001fed7a = t597;
    *(uint8_t*)0x7fff001fed79 = t598;
    *(uint64_t*)0x7fff001fed78 = v3905;

    // 0x180f02fa9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t599;
    *(uint8_t*)0x7fff001fed1e = t600;
    *(uint8_t*)0x7fff001fed1d = t601;
    *(uint8_t*)0x7fff001fed1c = t602;
    *(uint8_t*)0x7fff001fed1b = t603;
    *(uint8_t*)0x7fff001fed1a = t604;
    *(uint8_t*)0x7fff001fed19 = t605;
    *(uint64_t*)0x7fff001fed18 = v3918;

    // 0x180f02fb4: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3931;

    // 0x180f02ffc: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001fed57 = t599;
    *(uint8_t*)0x7fff001fed56 = t600;
    *(uint8_t*)0x7fff001fed55 = t601;
    *(uint8_t*)0x7fff001fed54 = t602;
    *(uint8_t*)0x7fff001fed53 = t603;
    *(uint8_t*)0x7fff001fed52 = t604;
    *(uint8_t*)0x7fff001fed51 = t605;
    *(uint64_t*)0x7fff001fed50 = v3918;

    // 0x180f03048: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3991;

    // 0x180f03082: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4153;

    // 0x180f030d7: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4260;

    // 0x180f030e8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4285;

    // 0x180f0312e: mov ecx, esi
    *(bytes<0>*)<sym> = t606;

    // 0x180f0315d: mov ecx, esi
    *(bytes<0>*)<sym> = t607;

    // 0x180f0319c: mov ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x180f031db: mov ecx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x180f031ff: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4616;

    // 0x180f03207: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4631;

    // 0x180f03233: mov ecx, esi
    *(bytes<0>*)<sym> = t610;

    // 0x180f0324f: cmp r9, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x180f03256: and r11d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x180f0329f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4813;

    // 0x180f032fa: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x180f0332d: mov ecx, esi
    *(bytes<0>*)<sym> = t614;

    // 0x180f03370: mov ecx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x180f03393: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5089;

    // 0x180f033c5: mov ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180f033e7: cmp r11, rax
    *(bytes<0>*)<sym> = t617;

    // 0x180f03412: mov ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x180f03417: movzx ecx, r8b
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x180f0341b: and r15d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x180f0341e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t622;
    *(uint8_t*)0x7fff001fedc6 = t623;
    *(uint8_t*)0x7fff001fedc5 = t624;
    *(uint8_t*)0x7fff001fedc4 = t625;
    *(uint8_t*)0x7fff001fedc3 = t626;
    *(uint8_t*)0x7fff001fedc2 = t627;
    *(uint8_t*)0x7fff001fedc1 = t628;
    *(uint64_t*)0x7fff001fedc0 = v5261;

    // 0x180f03438: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t629;
    *(uint8_t*)0x7fff001fedae = t630;
    *(uint8_t*)0x7fff001fedad = t631;
    *(uint8_t*)0x7fff001fedac = t632;
    *(uint8_t*)0x7fff001fedab = t633;
    *(uint8_t*)0x7fff001fedaa = t634;
    *(uint8_t*)0x7fff001feda9 = t635;
    *(uint64_t*)0x7fff001feda8 = v5299;

    // 0x180f03508: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t636;
    *(uint8_t*)0x7fff001fed96 = t637;
    *(uint8_t*)0x7fff001fed95 = t638;
    *(uint8_t*)0x7fff001fed94 = t639;
    *(uint8_t*)0x7fff001fed93 = t640;
    *(uint8_t*)0x7fff001fed92 = t641;
    *(uint8_t*)0x7fff001fed91 = t642;
    *(uint64_t*)0x7fff001fed90 = v5539;

    // 0x180f0352e: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5577;

    // 0x180f03582: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x699dd2e5a0a4c6d1;

    // 0x180f03594: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t643;
    *(uint8_t*)0x7fff001fedf6 = t644;
    *(uint8_t*)0x7fff001fedf5 = t645;
    *(uint8_t*)0x7fff001fedf4 = t646;
    *(uint8_t*)0x7fff001fedf3 = t647;
    *(uint8_t*)0x7fff001fedf2 = t648;
    *(uint8_t*)0x7fff001fedf1 = t649;
    *(uint64_t*)0x7fff001fedf0 = v5693;

    // 0x180f035a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t650;
    *(uint8_t*)0x7fff001fee16 = t651;
    *(uint8_t*)0x7fff001fee15 = t652;
    *(uint8_t*)0x7fff001fee14 = t653;
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint64_t*)0x7fff001fee10 = v5710;

    // 0x180f035b8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5729;

    // 0x180f035d4: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5759;

    // 0x180f03608: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5822;

    // 0x180f03656: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5906;

    // 0x180f036cf: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6055;

    // 0x180f0370c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t657;
    *(uint8_t*)0x7fff001fedce = t658;
    *(uint8_t*)0x7fff001fedcd = t659;
    *(uint8_t*)0x7fff001fedcc = t660;
    *(uint8_t*)0x7fff001fedcb = t661;
    *(uint8_t*)0x7fff001fedca = t662;
    *(uint8_t*)0x7fff001fedc9 = t663;
    *(uint64_t*)0x7fff001fedc8 = v6150;

    // 0x180f03729: and edx, r12d
    *(bytes<0>*)<sym> = t664;

    // 0x180f03736: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t665;
    *(uint8_t*)0x7fff001fed6e = t666;
    *(uint8_t*)0x7fff001fed6d = t667;
    *(uint8_t*)0x7fff001fed6c = t668;
    *(uint8_t*)0x7fff001fed6b = t669;
    *(uint8_t*)0x7fff001fed6a = t670;
    *(uint8_t*)0x7fff001fed69 = t671;
    *(uint64_t*)0x7fff001fed68 = v6200;

    // 0x180f0374e: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t672;
    *(uint8_t*)0x7fff001fee2e = t673;
    *(uint8_t*)0x7fff001fee2d = t674;
    *(uint8_t*)0x7fff001fee2c = t675;
    *(uint8_t*)0x7fff001fee2b = t676;
    *(uint8_t*)0x7fff001fee2a = t677;
    *(uint8_t*)0x7fff001fee29 = t678;
    *(uint64_t*)0x7fff001fee28 = v6232;

    // 0x180f037a5: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t679;
    *(uint8_t*)0x7fff001fedd6 = t680;
    *(uint8_t*)0x7fff001fedd5 = t681;
    *(uint8_t*)0x7fff001fedd4 = t682;
    *(uint8_t*)0x7fff001fedd3 = t683;
    *(uint8_t*)0x7fff001fedd2 = t684;
    *(uint8_t*)0x7fff001fedd1 = t685;
    *(uint64_t*)0x7fff001fedd0 = v6337;

    // 0x180f037b4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6360;

    // 0x180f037cc: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6381;

    // 0x180f037dd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t686;
    *(uint8_t*)0x7fff001fedf6 = t687;
    *(uint8_t*)0x7fff001fedf5 = t688;
    *(uint8_t*)0x7fff001fedf4 = t689;
    *(uint8_t*)0x7fff001fedf3 = t690;
    *(uint8_t*)0x7fff001fedf2 = t691;
    *(uint8_t*)0x7fff001fedf1 = t692;
    *(uint64_t*)0x7fff001fedf0 = v6404;

    // 0x180f037f3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t693;
    *(uint8_t*)0x7fff001fede6 = t694;
    *(uint8_t*)0x7fff001fede5 = t695;
    *(uint8_t*)0x7fff001fede4 = t696;
    *(uint8_t*)0x7fff001fede3 = t697;
    *(uint8_t*)0x7fff001fede2 = t698;
    *(uint8_t*)0x7fff001fede1 = t699;
    *(uint64_t*)0x7fff001fede0 = v6442;

    // 0x180f03809: add eax, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x180f0380b: add eax, 0x707b69fc
    *(bytes<0>*)<sym> = t701;

    // 0x180f03810: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t702;
    *(uint8_t*)0x7fff001fee1e = t703;
    *(uint8_t*)0x7fff001fee1d = t704;
    *(uint8_t*)0x7fff001fee1c = t705;
    *(uint8_t*)0x7fff001fee1b = t706;
    *(uint8_t*)0x7fff001fee1a = t707;
    *(uint8_t*)0x7fff001fee19 = t708;
    *(uint64_t*)0x7fff001fee18 = v6490;

    // 0x180f03841: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t709;
    *(uint8_t*)0x7fff001fedb6 = t710;
    *(uint8_t*)0x7fff001fedb5 = t711;
    *(uint8_t*)0x7fff001fedb4 = t712;
    *(uint8_t*)0x7fff001fedb3 = t713;
    *(uint8_t*)0x7fff001fedb2 = t714;
    *(uint8_t*)0x7fff001fedb1 = t715;
    *(uint64_t*)0x7fff001fedb0 = v6543;

    // 0x180f0387c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t716;
    *(uint8_t*)0x7fff001feda6 = t717;
    *(uint8_t*)0x7fff001feda5 = t718;
    *(uint8_t*)0x7fff001feda4 = t719;
    *(uint8_t*)0x7fff001feda3 = t720;
    *(uint8_t*)0x7fff001feda2 = t721;
    *(uint8_t*)0x7fff001feda1 = t722;
    *(uint64_t*)0x7fff001feda0 = v6598;

    // 0x180f0389e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t723;
    *(uint8_t*)0x7fff001fedae = t724;
    *(uint8_t*)0x7fff001fedad = t725;
    *(uint8_t*)0x7fff001fedac = t726;
    *(uint8_t*)0x7fff001fedab = t727;
    *(uint8_t*)0x7fff001fedaa = t728;
    *(uint8_t*)0x7fff001feda9 = t729;
    *(uint64_t*)0x7fff001feda8 = v6633;

    // 0x180f038c0: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6674;

    // 0x180f038f3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t730;
    *(uint8_t*)0x7fff001fed4e = t731;
    *(uint8_t*)0x7fff001fed4d = t732;
    *(uint8_t*)0x7fff001fed4c = t733;
    *(uint8_t*)0x7fff001fed4b = t734;
    *(uint8_t*)0x7fff001fed4a = t735;
    *(uint8_t*)0x7fff001fed49 = t736;
    *(uint64_t*)0x7fff001fed48 = v6723;

    // 0x180f03902: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6740;

    // 0x180f0390a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t737;
    *(uint8_t*)0x7fff001fedbe = t738;
    *(uint8_t*)0x7fff001fedbd = t739;
    *(uint8_t*)0x7fff001fedbc = t740;
    *(uint8_t*)0x7fff001fedbb = t741;
    *(uint8_t*)0x7fff001fedba = t742;
    *(uint8_t*)0x7fff001fedb9 = t743;
    *(uint64_t*)0x7fff001fedb8 = v6755;

    // 0x180f0393d: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t744;
    *(uint8_t*)0x7fff001fee46 = t745;
    *(uint8_t*)0x7fff001fee45 = t746;
    *(uint8_t*)0x7fff001fee44 = t747;
    *(uint8_t*)0x7fff001fee43 = t748;
    *(uint8_t*)0x7fff001fee42 = t749;
    *(uint8_t*)0x7fff001fee41 = t750;
    *(uint64_t*)0x7fff001fee40 = v6831;

    // 0x180f03940: mov qword ptr [r8 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t751;
    *(uint8_t*)0x7fff001fee7e = t752;
    *(uint8_t*)0x7fff001fee7d = t753;
    *(uint8_t*)0x7fff001fee7c = t754;
    *(uint8_t*)0x7fff001fee7b = t755;
    *(uint8_t*)0x7fff001fee7a = t756;
    *(uint8_t*)0x7fff001fee79 = t757;
    *(uint64_t*)0x7fff001fee78 = v6821;

    // 0x180f039a1: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t758;
    *(uint8_t*)0x7fff001feebe = t759;
    *(uint8_t*)0x7fff001feebd = t760;
    *(uint8_t*)0x7fff001feebc = t761;
    *(uint8_t*)0x7fff001feebb = t762;
    *(uint8_t*)0x7fff001feeba = t763;
    *(uint8_t*)0x7fff001feeb9 = t764;
    *(uint64_t*)0x7fff001feeb8 = v6962;

    // 0x180f039fa: mov qword ptr [r8 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t765;
    *(uint8_t*)0x7fff001feec6 = t766;
    *(uint8_t*)0x7fff001feec5 = t767;
    *(uint8_t*)0x7fff001feec4 = t768;
    *(uint8_t*)0x7fff001feec3 = t769;
    *(uint8_t*)0x7fff001feec2 = t770;
    *(uint8_t*)0x7fff001feec1 = t771;
    *(uint64_t*)0x7fff001feec0 = v7082;

    // 0x180f03a70: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t772;
    *(uint8_t*)0x7fff001fee2e = t773;
    *(uint8_t*)0x7fff001fee2d = t774;
    *(uint8_t*)0x7fff001fee2c = t775;
    *(uint8_t*)0x7fff001fee2b = t776;
    *(uint8_t*)0x7fff001fee2a = t777;
    *(uint8_t*)0x7fff001fee29 = t778;
    *(uint64_t*)0x7fff001fee28 = v7182;

    // 0x180f03a78: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t779;
    *(uint8_t*)0x7fff001fee16 = t780;
    *(uint8_t*)0x7fff001fee15 = t781;
    *(uint8_t*)0x7fff001fee14 = t782;
    *(uint8_t*)0x7fff001fee13 = t783;
    *(uint8_t*)0x7fff001fee12 = t784;
    *(uint8_t*)0x7fff001fee11 = t785;
    *(uint64_t*)0x7fff001fee10 = v7213;

    // 0x180f03ac5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t786;
    *(uint8_t*)0x7fff001fee1e = t787;
    *(uint8_t*)0x7fff001fee1d = t788;
    *(uint8_t*)0x7fff001fee1c = t789;
    *(uint8_t*)0x7fff001fee1b = t790;
    *(uint8_t*)0x7fff001fee1a = t791;
    *(uint8_t*)0x7fff001fee19 = t792;
    *(uint64_t*)0x7fff001fee18 = v7337;

    // 0x180f03b01: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t793;
    *(uint8_t*)0x7fff001feefe = t794;
    *(uint8_t*)0x7fff001feefd = t795;
    *(uint8_t*)0x7fff001feefc = t796;
    *(uint8_t*)0x7fff001feefb = t797;
    *(uint8_t*)0x7fff001feefa = t798;
    *(uint8_t*)0x7fff001feef9 = t799;
    *(uint64_t*)0x7fff001feef8 = v7425;

    // 0x180f03b1c: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t800;
    *(uint8_t*)0x7fff001fef0e = t801;
    *(uint8_t*)0x7fff001fef0d = t802;
    *(uint8_t*)0x7fff001fef0c = t803;
    *(uint8_t*)0x7fff001fef0b = t804;
    *(uint8_t*)0x7fff001fef0a = t805;
    *(uint8_t*)0x7fff001fef09 = t806;
    *(uint64_t*)0x7fff001fef08 = v7460;

    // 0x180f03b2f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t807;
    *(uint8_t*)0x7fff001fef36 = t808;
    *(uint8_t*)0x7fff001fef35 = t809;
    *(uint8_t*)0x7fff001fef34 = t810;
    *(uint8_t*)0x7fff001fef33 = t811;
    *(uint8_t*)0x7fff001fef32 = t812;
    *(uint8_t*)0x7fff001fef31 = t813;
    *(uint64_t*)0x7fff001fef30 = v7489;

    // 0x180f03b68: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t814;
    *(uint8_t*)0x7fff001fef3e = t815;
    *(uint8_t*)0x7fff001fef3d = t816;
    *(uint8_t*)0x7fff001fef3c = t817;
    *(uint8_t*)0x7fff001fef3b = t818;
    *(uint8_t*)0x7fff001fef3a = t819;
    *(uint8_t*)0x7fff001fef39 = t820;
    *(uint64_t*)0x7fff001fef38 = v7550;

    // 0x180f03b9c: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t821;
    *(uint8_t*)0x7fff001fef66 = t822;
    *(uint8_t*)0x7fff001fef65 = t823;
    *(uint8_t*)0x7fff001fef64 = t824;
    *(uint8_t*)0x7fff001fef63 = t825;
    *(uint8_t*)0x7fff001fef62 = t826;
    *(uint8_t*)0x7fff001fef61 = t827;
    *(uint64_t*)0x7fff001fef60 = v7623;

    // 0x180f03bab: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7642;

    // 0x180f03bd6: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t828;
    *(uint8_t*)0x7fff001fefbe = t829;
    *(uint8_t*)0x7fff001fefbd = t830;
    *(uint8_t*)0x7fff001fefbc = t831;
    *(uint8_t*)0x7fff001fefbb = t832;
    *(uint8_t*)0x7fff001fefba = t833;
    *(uint8_t*)0x7fff001fefb9 = t834;
    *(uint64_t*)0x7fff001fefb8 = v7671;

    // 0x180f03bf3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t835;
    *(uint8_t*)0x7fff001fefde = t836;
    *(uint8_t*)0x7fff001fefdd = t837;
    *(uint8_t*)0x7fff001fefdc = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint64_t*)0x7fff001fefd8 = v7696;

    // 0x180f03c03: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7717;

    // 0x180c21938: push rbp
    *(uint8_t*)0x7fff001fee37 = t842;
    *(uint8_t*)0x7fff001fee36 = t843;
    *(uint8_t*)0x7fff001fee35 = t844;
    *(uint8_t*)0x7fff001fee34 = t845;
    *(uint8_t*)0x7fff001fee33 = t846;
    *(uint8_t*)0x7fff001fee32 = t847;
    *(uint8_t*)0x7fff001fee31 = t848;
    *(uint64_t*)0x7fff001fee30 = v7802;

    // 0x180c21964: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xafd55511012b02c8;

    // 0x180c21979: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf19769348b1f5c68;

    // 0x180c2197f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7878;

    // 0x180c2198e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v7891;

    // 0x180c2199f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf19769348b1f5c67;

    // 0x180c219b1: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7931;

    // 0x180c219c2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7946;

    // 0x180c219e0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xe2;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x5c;
    *(uint8_t*)0x7fff001fedcc = 0x2c;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0xbd;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v7995;

    // 0x180c21a01: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51834;

    // 0x180c21a0e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7893;

    // 0x180c21a15: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t849;
    *(uint8_t*)0x7fff001fed6e = t850;
    *(uint8_t*)0x7fff001fed6d = t851;
    *(uint8_t*)0x7fff001fed6c = t852;
    *(uint8_t*)0x7fff001fed6b = t853;
    *(uint8_t*)0x7fff001fed6a = t854;
    *(uint8_t*)0x7fff001fed69 = t855;
    *(uint64_t*)0x7fff001fed68 = v8048;

    // 0x180c21a22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8074;

    // 0x180c21a5b: mov ecx, edx
    *(bytes<0>*)<sym> = t856;

    // 0x180c21a91: mov ecx, edx
    *(bytes<0>*)<sym> = t857;

    // 0x180c21aad: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t858;
    *(uint8_t*)0x7fff001fee0e = t859;
    *(uint8_t*)0x7fff001fee0d = t860;
    *(uint8_t*)0x7fff001fee0c = t861;
    *(uint8_t*)0x7fff001fee0b = t862;
    *(uint8_t*)0x7fff001fee0a = t863;
    *(uint8_t*)0x7fff001fee09 = t864;
    *(uint64_t*)0x7fff001fee08 = v8222;

    // 0x180c21abe: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t865;
    *(uint8_t*)0x7fff001fed5e = t866;
    *(uint8_t*)0x7fff001fed5d = t867;
    *(uint8_t*)0x7fff001fed5c = t868;
    *(uint8_t*)0x7fff001fed5b = t869;
    *(uint8_t*)0x7fff001fed5a = t870;
    *(uint8_t*)0x7fff001fed59 = t871;
    *(uint64_t*)0x7fff001fed58 = v8159;

    // 0x180c21ad9: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0xd96fa4c8;

    // 0x180c21ae0: mov ecx, edx
    *(bytes<0>*)<sym> = t872;

    // 0x180c21aef: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t873;
    *(uint8_t*)0x7fff001fed96 = t874;
    *(uint8_t*)0x7fff001fed95 = t875;
    *(uint8_t*)0x7fff001fed94 = t876;
    *(uint8_t*)0x7fff001fed93 = t877;
    *(uint8_t*)0x7fff001fed92 = t878;
    *(uint8_t*)0x7fff001fed91 = t879;
    *(uint64_t*)0x7fff001fed90 = v8153;

    // 0x180c21b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t880;
    *(uint8_t*)0x7fff001fee26 = t881;
    *(uint8_t*)0x7fff001fee25 = t882;
    *(uint8_t*)0x7fff001fee24 = t883;
    *(uint8_t*)0x7fff001fee23 = t884;
    *(uint8_t*)0x7fff001fee22 = t885;
    *(uint8_t*)0x7fff001fee21 = t886;
    *(uint64_t*)0x7fff001fee20 = v8334;

    // 0x180c21b2b: mov ecx, edx
    *(bytes<0>*)<sym> = t887;

    // 0x180c21b3c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8410;

    // 0x180c21b55: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8451;

    // 0x180c21b89: mov ecx, esi
    *(bytes<0>*)<sym> = t888;

    // 0x180c21bb1: mov ecx, r9d
    *(bytes<0>*)<sym> = t889;

    // 0x180c21bf6: mov ecx, esi
    *(bytes<0>*)<sym> = t890;

    // 0x180c21c15: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t891;
    *(uint8_t*)0x7fff001fed0e = t892;
    *(uint8_t*)0x7fff001fed0d = t893;
    *(uint8_t*)0x7fff001fed0c = t894;
    *(uint8_t*)0x7fff001fed0b = t895;
    *(uint8_t*)0x7fff001fed0a = t896;
    *(uint8_t*)0x7fff001fed09 = t897;
    *(uint64_t*)0x7fff001fed08 = v8604;

    // 0x180c21c29: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7829;

    // 0x180c21c40: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7929;

    // 0x180c21c61: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t898;
    *(uint8_t*)0x7fff001fed16 = t899;
    *(uint8_t*)0x7fff001fed15 = t900;
    *(uint8_t*)0x7fff001fed14 = t901;
    *(uint8_t*)0x7fff001fed13 = t902;
    *(uint8_t*)0x7fff001fed12 = t903;
    *(uint8_t*)0x7fff001fed11 = t904;
    *(uint64_t*)0x7fff001fed10 = v8608;

    // 0x180c21c7e: mov ecx, esi
    *(bytes<0>*)<sym> = t905;

    // 0x180c21c9a: cmp r13, rcx
    *(bytes<0>*)<sym> = t906;

    // 0x180c21cab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8862;

    // 0x180c21cba: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t907;
    *(uint8_t*)0x7fff001fee26 = t908;
    *(uint8_t*)0x7fff001fee25 = t909;
    *(uint8_t*)0x7fff001fee24 = t910;
    *(uint8_t*)0x7fff001fee23 = t911;
    *(uint8_t*)0x7fff001fee22 = t912;
    *(uint8_t*)0x7fff001fee21 = t913;
    *(uint64_t*)0x7fff001fee20 = v8882;

    // 0x180c21cda: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t914;
    *(uint8_t*)0x7fff001fee0e = t915;
    *(uint8_t*)0x7fff001fee0d = t916;
    *(uint8_t*)0x7fff001fee0c = t917;
    *(uint8_t*)0x7fff001fee0b = t918;
    *(uint8_t*)0x7fff001fee0a = t919;
    *(uint8_t*)0x7fff001fee09 = t920;
    *(uint64_t*)0x7fff001fee08 = v8906;

    // 0x180c21ce5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t921;
    *(uint8_t*)0x7fff001fedb6 = t922;
    *(uint8_t*)0x7fff001fedb5 = t923;
    *(uint8_t*)0x7fff001fedb4 = t924;
    *(uint8_t*)0x7fff001fedb3 = t925;
    *(uint8_t*)0x7fff001fedb2 = t926;
    *(uint8_t*)0x7fff001fedb1 = t927;
    *(uint64_t*)0x7fff001fedb0 = v8923;

    // 0x180c21cef: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x7f;

    // 0x180c21cf6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8955;

    // 0x180c21d03: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8970;

    // 0x180c21d15: movzx edx, al
    *(bytes<0>*)<sym> = t928;
    *(bytes<0>*)<sym> = t929;

    // 0x180c21d1b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t930;
    *(uint8_t*)0x7fff001fed7e = t931;
    *(uint8_t*)0x7fff001fed7d = t932;
    *(uint8_t*)0x7fff001fed7c = t933;
    *(uint8_t*)0x7fff001fed7b = t934;
    *(uint8_t*)0x7fff001fed7a = t935;
    *(uint8_t*)0x7fff001fed79 = t936;
    *(uint64_t*)0x7fff001fed78 = v9015;

    // 0x180c21d45: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t937;
    *(uint8_t*)0x7fff001fecfe = t938;
    *(uint8_t*)0x7fff001fecfd = t939;
    *(uint8_t*)0x7fff001fecfc = t940;
    *(uint8_t*)0x7fff001fecfb = t941;
    *(uint8_t*)0x7fff001fecfa = t942;
    *(uint8_t*)0x7fff001fecf9 = t943;
    *(uint64_t*)0x7fff001fecf8 = v9049;

    // 0x180c21d5f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0x2e;
    *(uint8_t*)0x7fff001fecf4 = 0x6f;
    *(uint8_t*)0x7fff001fecf3 = 0x53;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0xc7;
    *(uint64_t*)0x7fff001fecf0 = v9070;

    // 0x180c21d69: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t944;
    *(uint8_t*)0x7fff001fed2e = t945;
    *(uint8_t*)0x7fff001fed2d = t946;
    *(uint8_t*)0x7fff001fed2c = t947;
    *(uint8_t*)0x7fff001fed2b = t948;
    *(uint8_t*)0x7fff001fed2a = t949;
    *(uint8_t*)0x7fff001fed29 = t950;
    *(uint64_t*)0x7fff001fed28 = v9089;

    // 0x180c21d74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t951;
    *(uint8_t*)0x7fff001fed06 = t952;
    *(uint8_t*)0x7fff001fed05 = t953;
    *(uint8_t*)0x7fff001fed04 = t954;
    *(uint8_t*)0x7fff001fed03 = t955;
    *(uint8_t*)0x7fff001fed02 = t956;
    *(uint8_t*)0x7fff001fed01 = t957;
    *(uint64_t*)0x7fff001fed00 = v9102;

    // 0x180c21d82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t958;
    *(uint8_t*)0x7fff001feda6 = t959;
    *(uint8_t*)0x7fff001feda5 = t960;
    *(uint8_t*)0x7fff001feda4 = t961;
    *(uint8_t*)0x7fff001feda3 = t962;
    *(uint8_t*)0x7fff001feda2 = t963;
    *(uint8_t*)0x7fff001feda1 = t964;
    *(uint64_t*)0x7fff001feda0 = v9115;

    // 0x180c21d90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t965;
    *(uint8_t*)0x7fff001fedbe = t966;
    *(uint8_t*)0x7fff001fedbd = t967;
    *(uint8_t*)0x7fff001fedbc = t968;
    *(uint8_t*)0x7fff001fedbb = t969;
    *(uint8_t*)0x7fff001fedba = t970;
    *(uint8_t*)0x7fff001fedb9 = t971;
    *(uint64_t*)0x7fff001fedb8 = v9128;

    // 0x180c21d9b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t972;
    *(uint8_t*)0x7fff001fed86 = t973;
    *(uint8_t*)0x7fff001fed85 = t974;
    *(uint8_t*)0x7fff001fed84 = t975;
    *(uint8_t*)0x7fff001fed83 = t976;
    *(uint8_t*)0x7fff001fed82 = t977;
    *(uint8_t*)0x7fff001fed81 = t978;
    *(uint64_t*)0x7fff001fed80 = v9141;

    // 0x180c21da9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t979;
    *(uint8_t*)0x7fff001fed9e = t980;
    *(uint8_t*)0x7fff001fed9d = t981;
    *(uint8_t*)0x7fff001fed9c = t982;
    *(uint8_t*)0x7fff001fed9b = t983;
    *(uint8_t*)0x7fff001fed9a = t984;
    *(uint8_t*)0x7fff001fed99 = t985;
    *(uint64_t*)0x7fff001fed98 = v9154;

    // 0x180c21db7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t986;
    *(uint8_t*)0x7fff001fed66 = t987;
    *(uint8_t*)0x7fff001fed65 = t988;
    *(uint8_t*)0x7fff001fed64 = t989;
    *(uint8_t*)0x7fff001fed63 = t990;
    *(uint8_t*)0x7fff001fed62 = t991;
    *(uint8_t*)0x7fff001fed61 = t992;
    *(uint64_t*)0x7fff001fed60 = v9167;

    // 0x180c21dc5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t993;
    *(uint8_t*)0x7fff001fee06 = t994;
    *(uint8_t*)0x7fff001fee05 = t995;
    *(uint8_t*)0x7fff001fee04 = t996;
    *(uint8_t*)0x7fff001fee03 = t997;
    *(uint8_t*)0x7fff001fee02 = t998;
    *(uint8_t*)0x7fff001fee01 = t999;
    *(uint64_t*)0x7fff001fee00 = v9180;

    // 0x180c21dd0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9193;

    // 0x180c21ddb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1000;
    *(uint8_t*)0x7fff001fed8e = t1001;
    *(uint8_t*)0x7fff001fed8d = t1002;
    *(uint8_t*)0x7fff001fed8c = t1003;
    *(uint8_t*)0x7fff001fed8b = t1004;
    *(uint8_t*)0x7fff001fed8a = t1005;
    *(uint8_t*)0x7fff001fed89 = t1006;
    *(uint64_t*)0x7fff001fed88 = v9206;

    // 0x180c21df3: mov dword ptr [rax + rdx], ecx
    *(uint32_t*)0x7fff001fece8 = 0xd96fa4c8;

    // 0x180c21e16: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x44e5b4ea6bb51833;

    // 0x180c21e6e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x38;

    // 0x180c21e87: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21ec7: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c21edd: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c21f38: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x53;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x91;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xb7;
    *(uint64_t*)0x7fff001fed70 = v9644;

    // 0x180c21f68: mov ecx, esi
    *(bytes<0>*)<sym> = t1007;

    // 0x180c21f97: mov ecx, esi
    *(bytes<0>*)<sym> = t1008;

    // 0x180c21fd6: mov ecx, esi
    *(bytes<0>*)<sym> = t1009;

    // 0x180c21fff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1010;
    *(uint8_t*)0x7fff001fed4e = t1011;
    *(uint8_t*)0x7fff001fed4d = t1012;
    *(uint8_t*)0x7fff001fed4c = t1013;
    *(uint8_t*)0x7fff001fed4b = t1014;
    *(uint8_t*)0x7fff001fed4a = t1015;
    *(uint8_t*)0x7fff001fed49 = t1016;
    *(uint64_t*)0x7fff001fed48 = v9665;

    // 0x180c2201c: mov ecx, esi
    *(bytes<0>*)<sym> = t1017;

    // 0x180c22065: mov ecx, esi
    *(bytes<0>*)<sym> = t1018;

    // 0x180c22081: cmp r13, rax
    *(bytes<0>*)<sym> = t1019;

    // 0x180c22088: and r9d, r14d
    *(bytes<0>*)<sym> = t1020;

    // 0x180c221ba: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x506f690ef34662c5;

    // 0x180c22216: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10420;

    // 0x180c22240: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v8882;

    // 0x180c22272: mov ecx, esi
    *(bytes<0>*)<sym> = t1021;

    // 0x180c222cd: mov ecx, eax
    *(bytes<0>*)<sym> = t1022;

    // 0x180c222e0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1023;
    *(uint8_t*)0x7fff001fedee = t1024;
    *(uint8_t*)0x7fff001feded = t1025;
    *(uint8_t*)0x7fff001fedec = t1026;
    *(uint8_t*)0x7fff001fedeb = t1027;
    *(uint8_t*)0x7fff001fedea = t1028;
    *(uint8_t*)0x7fff001fede9 = t1029;
    *(uint64_t*)0x7fff001fede8 = v10742;

    // 0x180c22342: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1030;
    *(uint8_t*)0x7fff001fedc6 = t1031;
    *(uint8_t*)0x7fff001fedc5 = t1032;
    *(uint8_t*)0x7fff001fedc4 = t1033;
    *(uint8_t*)0x7fff001fedc3 = t1034;
    *(uint8_t*)0x7fff001fedc2 = t1035;
    *(uint8_t*)0x7fff001fedc1 = t1036;
    *(uint64_t*)0x7fff001fedc0 = v10862;

    // 0x180c2236f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1037;
    *(uint8_t*)0x7fff001fedfe = t1038;
    *(uint8_t*)0x7fff001fedfd = t1039;
    *(uint8_t*)0x7fff001fedfc = t1040;
    *(uint8_t*)0x7fff001fedfb = t1041;
    *(uint8_t*)0x7fff001fedfa = t1042;
    *(uint8_t*)0x7fff001fedf9 = t1043;
    *(uint64_t*)0x7fff001fedf8 = v10907;

    // 0x180c22392: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1044;
    *(uint8_t*)0x7fff001fee0e = t1045;
    *(uint8_t*)0x7fff001fee0d = t1046;
    *(uint8_t*)0x7fff001fee0c = t1047;
    *(uint8_t*)0x7fff001fee0b = t1048;
    *(uint8_t*)0x7fff001fee0a = t1049;
    *(uint8_t*)0x7fff001fee09 = t1050;
    *(uint64_t*)0x7fff001fee08 = v10954;

    // 0x180c223b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11001;

    // 0x180c223fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11121;

    // 0x180c22440: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11065;

    // 0x180c22451: mov eax, r9d
    *(bytes<0>*)<sym> = t1051;

    // 0x180c22471: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t1052;
    *(uint8_t*)0x7fff001feda6 = t1053;
    *(uint8_t*)0x7fff001feda5 = t1054;
    *(uint8_t*)0x7fff001feda4 = t1055;
    *(uint8_t*)0x7fff001feda3 = t1056;
    *(uint8_t*)0x7fff001feda2 = t1057;
    *(uint8_t*)0x7fff001feda1 = t1058;
    *(uint64_t*)0x7fff001feda0 = v11281;

    // 0x180c2249f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11255;

    // 0x180c224aa: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t1059;
    *(uint8_t*)0x7fff001fed8e = t1060;
    *(uint8_t*)0x7fff001fed8d = t1061;
    *(uint8_t*)0x7fff001fed8c = t1062;
    *(uint8_t*)0x7fff001fed8b = t1063;
    *(uint8_t*)0x7fff001fed8a = t1064;
    *(uint8_t*)0x7fff001fed89 = t1065;
    *(uint64_t*)0x7fff001fed88 = v11363;

    // 0x180c224c5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t1066;

    // 0x180c224c8: add ecx, 0xedbe6bf1
    *(bytes<0>*)<sym> = t1067;

    // 0x180c224e5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t1068;
    *(uint8_t*)0x7fff001fee16 = t1069;
    *(uint8_t*)0x7fff001fee15 = t1070;
    *(uint8_t*)0x7fff001fee14 = t1071;
    *(uint8_t*)0x7fff001fee13 = t1072;
    *(uint8_t*)0x7fff001fee12 = t1073;
    *(uint8_t*)0x7fff001fee11 = t1074;
    *(uint64_t*)0x7fff001fee10 = v11435;

    // 0x180c22505: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t1075;
    *(uint8_t*)0x7fff001fed86 = t1076;
    *(uint8_t*)0x7fff001fed85 = t1077;
    *(uint8_t*)0x7fff001fed84 = t1078;
    *(uint8_t*)0x7fff001fed83 = t1079;
    *(uint8_t*)0x7fff001fed82 = t1080;
    *(uint8_t*)0x7fff001fed81 = t1081;
    *(uint64_t*)0x7fff001fed80 = v11466;

    // 0x180c2256d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11540;

    // 0x180c22577: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11561;

    // 0x180c22585: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1082;
    *(uint8_t*)0x7fff001fede6 = t1083;
    *(uint8_t*)0x7fff001fede5 = t1084;
    *(uint8_t*)0x7fff001fede4 = t1085;
    *(uint8_t*)0x7fff001fede3 = t1086;
    *(uint8_t*)0x7fff001fede2 = t1087;
    *(uint8_t*)0x7fff001fede1 = t1088;
    *(uint64_t*)0x7fff001fede0 = v11580;

    // 0x180c22591: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t1089;
    *(uint8_t*)0x7fff001fed6e = t1090;
    *(uint8_t*)0x7fff001fed6d = t1091;
    *(uint8_t*)0x7fff001fed6c = t1092;
    *(uint8_t*)0x7fff001fed6b = t1093;
    *(uint8_t*)0x7fff001fed6a = t1094;
    *(uint8_t*)0x7fff001fed69 = t1095;
    *(uint64_t*)0x7fff001fed68 = v11599;

    // 0x180c225ac: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180c225f7: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c225fe: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1222380;

    // 0x180c22634: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22644: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c22658: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1ef0fc1;

    // 0x180c226d4: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff326380;

    // 0x180c226fb: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1d602b6;

    // 0x180c22708: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffd602b6;

    // 0x180c2273b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12236;

    // 0x180c22742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12251;

    // 0x180c22757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1096;
    *(uint8_t*)0x7fff001fedbe = t1097;
    *(uint8_t*)0x7fff001fedbd = t1098;
    *(uint8_t*)0x7fff001fedbc = t1099;
    *(uint8_t*)0x7fff001fedbb = t1100;
    *(uint8_t*)0x7fff001fedba = t1101;
    *(uint8_t*)0x7fff001fedb9 = t1102;
    *(uint64_t*)0x7fff001fedb8 = v12274;

    // 0x180c2279a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2279f: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x5a48c7;

    // 0x180c227de: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c227ec: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2280a: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fecef = t1103;
    *(uint8_t*)0x7fff001fecee = t1104;
    *(uint8_t*)0x7fff001feced = t1105;
    *(uint8_t*)0x7fff001fecec = t1106;
    *(uint8_t*)0x7fff001feceb = t1107;
    *(uint8_t*)0x7fff001fecea = t1108;
    *(uint8_t*)0x7fff001fece9 = t1109;
    *(uint64_t*)0x7fff001fece8 = v12543;

    // 0x180c22813: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xdac1e8;

    // 0x180c22834: imul eax, edi
    *(bytes<0>*)<sym> = t1110;

    // 0x180c22853: imul ecx, edi
    *(bytes<0>*)<sym> = t1111;

    // 0x180c22856: add ecx, eax
    *(bytes<0>*)<sym> = t1112;

    // 0x180c2285f: lea edx, [rcx - 0x429009]
    *(bytes<0>*)<sym> = t1113;

    // 0x180c22865: and edx, ebx
    *(bytes<0>*)<sym> = t1114;

    // 0x180c22873: cmp edx, 0xbd6ff7
    *(bytes<0>*)<sym> = t1115;

    // 0x180c2287c: add eax, ecx
    *(bytes<0>*)<sym> = t1116;

    // 0x180c22883: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t1117;

    // 0x180c22886: and ebx, edi
    *(bytes<0>*)<sym> = t1118;

    // 0x180c22895: test eax, 0xffffff
    *(bytes<0>*)<sym> = t1119;

    // 0x180c2289e: and edi, ecx
    *(bytes<0>*)<sym> = t1120;

    // 0x180c228a2: cmp ebx, esi
    *(bytes<0>*)<sym> = t1121;

    // 0x180c228af: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t1122;
    *(uint8_t*)0x7fff001fee46 = t1123;
    *(uint8_t*)0x7fff001fee45 = t1124;
    *(uint8_t*)0x7fff001fee44 = t1125;
    *(uint8_t*)0x7fff001fee43 = t1126;
    *(uint8_t*)0x7fff001fee42 = t1127;
    *(uint8_t*)0x7fff001fee41 = t1128;
    *(uint64_t*)0x7fff001fee40 = v12812;

    // 0x180c228b7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1129;
    *(uint8_t*)0x7fff001fee7e = t1130;
    *(uint8_t*)0x7fff001fee7d = t1131;
    *(uint8_t*)0x7fff001fee7c = t1132;
    *(uint8_t*)0x7fff001fee7b = t1133;
    *(uint8_t*)0x7fff001fee7a = t1134;
    *(uint8_t*)0x7fff001fee79 = t1135;
    *(uint64_t*)0x7fff001fee78 = v12825;

    // 0x180c228c3: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12838;

    // 0x180c228cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1136;
    *(uint8_t*)0x7fff001feec6 = t1137;
    *(uint8_t*)0x7fff001feec5 = t1138;
    *(uint8_t*)0x7fff001feec4 = t1139;
    *(uint8_t*)0x7fff001feec3 = t1140;
    *(uint8_t*)0x7fff001feec2 = t1141;
    *(uint8_t*)0x7fff001feec1 = t1142;
    *(uint64_t*)0x7fff001feec0 = v12851;

    // 0x180c228de: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1143;
    *(uint8_t*)0x7fff001feee6 = t1144;
    *(uint8_t*)0x7fff001feee5 = t1145;
    *(uint8_t*)0x7fff001feee4 = t1146;
    *(uint8_t*)0x7fff001feee3 = t1147;
    *(uint8_t*)0x7fff001feee2 = t1148;
    *(uint8_t*)0x7fff001feee1 = t1149;
    *(uint64_t*)0x7fff001feee0 = v12864;

    // 0x180c228ed: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1150;
    *(uint8_t*)0x7fff001feefe = t1151;
    *(uint8_t*)0x7fff001feefd = t1152;
    *(uint8_t*)0x7fff001feefc = t1153;
    *(uint8_t*)0x7fff001feefb = t1154;
    *(uint8_t*)0x7fff001feefa = t1155;
    *(uint8_t*)0x7fff001feef9 = t1156;
    *(uint64_t*)0x7fff001feef8 = v12877;

    // 0x180c228f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1157;
    *(uint8_t*)0x7fff001fef0e = t1158;
    *(uint8_t*)0x7fff001fef0d = t1159;
    *(uint8_t*)0x7fff001fef0c = t1160;
    *(uint8_t*)0x7fff001fef0b = t1161;
    *(uint8_t*)0x7fff001fef0a = t1162;
    *(uint8_t*)0x7fff001fef09 = t1163;
    *(uint64_t*)0x7fff001fef08 = v12890;

    // 0x180c22908: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1164;
    *(uint8_t*)0x7fff001fef36 = t1165;
    *(uint8_t*)0x7fff001fef35 = t1166;
    *(uint8_t*)0x7fff001fef34 = t1167;
    *(uint8_t*)0x7fff001fef33 = t1168;
    *(uint8_t*)0x7fff001fef32 = t1169;
    *(uint8_t*)0x7fff001fef31 = t1170;
    *(uint64_t*)0x7fff001fef30 = v12903;

    // 0x180c22917: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1171;
    *(uint8_t*)0x7fff001fef3e = t1172;
    *(uint8_t*)0x7fff001fef3d = t1173;
    *(uint8_t*)0x7fff001fef3c = t1174;
    *(uint8_t*)0x7fff001fef3b = t1175;
    *(uint8_t*)0x7fff001fef3a = t1176;
    *(uint8_t*)0x7fff001fef39 = t1177;
    *(uint64_t*)0x7fff001fef38 = v12916;

    // 0x180c22923: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1178;
    *(uint8_t*)0x7fff001fef66 = t1179;
    *(uint8_t*)0x7fff001fef65 = t1180;
    *(uint8_t*)0x7fff001fef64 = t1181;
    *(uint8_t*)0x7fff001fef63 = t1182;
    *(uint8_t*)0x7fff001fef62 = t1183;
    *(uint8_t*)0x7fff001fef61 = t1184;
    *(uint64_t*)0x7fff001fef60 = v12929;

    // 0x180c2292e: or eax, edi
    *(bytes<0>*)<sym> = t1185;

    // 0x180c22930: add eax, r9d
    *(bytes<0>*)<sym> = t1186;

    // 0x180c22933: add eax, 0x1517
    *(bytes<0>*)<sym> = t1187;

    // 0x180c22979: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13056;

    // 0x180c22a1e: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t1188;
    *(uint8_t*)0x7fff001fefbe = t1189;
    *(uint8_t*)0x7fff001fefbd = t1190;
    *(uint8_t*)0x7fff001fefbc = t1191;
    *(uint8_t*)0x7fff001fefbb = t1192;
    *(uint8_t*)0x7fff001fefba = t1193;
    *(uint8_t*)0x7fff001fefb9 = t1194;
    *(uint64_t*)0x7fff001fefb8 = v13228;

    // 0x180c22a3b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1195;
    *(uint8_t*)0x7fff001fefde = t1196;
    *(uint8_t*)0x7fff001fefdd = t1197;
    *(uint8_t*)0x7fff001fefdc = t1198;
    *(uint8_t*)0x7fff001fefdb = t1199;
    *(uint8_t*)0x7fff001fefda = t1200;
    *(uint8_t*)0x7fff001fefd9 = t1201;
    *(uint64_t*)0x7fff001fefd8 = v13257;

    // 0x1803abafb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1803abb00;

    // 0x1803abb08: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1803abb0d;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t1202;
    *(uint8_t*)0x7fff001feff6 = t1203;
    *(uint8_t*)0x7fff001feff5 = t1204;
    *(uint8_t*)0x7fff001feff4 = t1205;
    *(uint8_t*)0x7fff001feff3 = t1206;
    *(uint8_t*)0x7fff001feff2 = t1207;
    *(uint8_t*)0x7fff001feff1 = t1208;
    *(uint64_t*)0x7fff001feff0 = v13430;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t1209;
    *(uint8_t*)0x7fff001fefee = t1210;
    *(uint8_t*)0x7fff001fefed = t1211;
    *(uint8_t*)0x7fff001fefec = t1212;
    *(uint8_t*)0x7fff001fefeb = t1213;
    *(uint8_t*)0x7fff001fefea = t1214;
    *(uint8_t*)0x7fff001fefe9 = t1215;
    *(uint64_t*)0x7fff001fefe8 = v13446;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1216;
    *(uint8_t*)0x7fff001fefe6 = t1217;
    *(uint8_t*)0x7fff001fefe5 = t1218;
    *(uint8_t*)0x7fff001fefe4 = t1219;
    *(uint8_t*)0x7fff001fefe3 = t1220;
    *(uint8_t*)0x7fff001fefe2 = t1221;
    *(uint8_t*)0x7fff001fefe1 = t1222;
    *(uint64_t*)0x7fff001fefe0 = v13404;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t1223;
    *(uint8_t*)0x7fff001fefde = t1224;
    *(uint8_t*)0x7fff001fefdd = t1225;
    *(uint8_t*)0x7fff001fefdc = t1226;
    *(uint8_t*)0x7fff001fefdb = t1227;
    *(uint8_t*)0x7fff001fefda = t1228;
    *(uint8_t*)0x7fff001fefd9 = t1229;
    *(uint64_t*)0x7fff001fefd8 = v13460;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1230;
    *(uint8_t*)0x7fff001fefd6 = t1231;
    *(uint8_t*)0x7fff001fefd5 = t1232;
    *(uint8_t*)0x7fff001fefd4 = t1233;
    *(uint8_t*)0x7fff001fefd3 = t1234;
    *(uint8_t*)0x7fff001fefd2 = t1235;
    *(uint8_t*)0x7fff001fefd1 = t1236;
    *(uint64_t*)0x7fff001fefd0 = v13438;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fed43: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
