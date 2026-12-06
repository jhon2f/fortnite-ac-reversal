# Devirtualized pseudocode — chain driver_140494bc7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494bc7` |
| seed | `0x5179da084f148678` |
| insns_emulated | `4000` |
| expected_insns | `1493` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cee0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1415 |
| raw mem_writes | 6412 |
| stmts after lifting | 3081 |
| constant-only writes before fold | 1553 |
| constant-only writes after fold  | 1553 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 875 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cee0e
```

## CSE common sub-expressions

```
    t1 = (v3176 - v2805)
    t2 = (v3168 + v3189)
    t3 = (v3170 + v3249)
    t4 = (v3287 * v2805)
    t5 = (v3306 & v3304)
    t6 = (v3328 & v3304)
    t7 = (v3337 + 0xc)
    t8 = (v3339 & v3304)
    t9 = (v3361 >> 0x28)
   t10 = zext<?>(v3381)
   t11 = concat(0x0, (((~(v3399) & ~(v3403)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3415)
   t13 = (v3416 << 0x28)
   t14 = (v3424 | v3347)
   t15 = (v3438 - v3431)
   t16 = (v4151 & v4147)
   t17 = -(v4160)
   t18 = (v4162 & v4147)
   t19 = -(v4149)
   t20 = (v4189 & v4147)
   t21 = (v4179 + v4200)
   t22 = (v4225 & v4147)
   t23 = zext<?>(v4256)
   t24 = zext<?>(v4259)
   t25 = zext<?>(v4268)
   t26 = (v4277 >> 0x2a)
   t27 = (v4301 & v4147)
   t28 = concat(0x0, (((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0))
   t29 = (v4292 - v4200)
   t30 = zext<?>(v4359)
   t31 = (v4368 & v4147)
   t32 = zext<?>(v4385)
   t33 = zext<?>(v4402)
   t34 = (v4344 + v4419)
   t35 = (v4421 & v4147)
   t36 = zext<?>(v4446)
   t37 = zext<?>(v4455)
   t38 = zext<?>(v4463)
   t39 = zext<?>(v4488)
   t40 = zext<?>(v4505)
   t41 = zext<?>(v4514)
   t42 = zext<?>(v4531)
   t43 = (v4411 << 0x2a)
   t44 = (v4551 | v4370)
   t45 = zext<?>(v4567)
   t46 = zext<?>(v4575)
   t47 = (v4585 ^ v4583)
   t48 = (v4587 * v4583)
   t49 = (v4598 >> 0x3c)
   t50 = (v4607 >> 0x20)
   t51 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
   t52 = concat(extract<63:8>(v4623), (extract<7:0>(v4575) & extract<7:0>(v4463)))
   t53 = concat(extract<63:8>(v4623), ((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463)))
   t54 = (v4616 ^ v4594)
   t55 = (v4639 * v4583)
   t56 = (v4652 ^ v4650)
   t57 = (v4654 * v4650)
   t58 = (v4665 >> 0x3c)
   t59 = (v4674 >> 0x20)
   t60 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t61 = (v4683 ^ v4661)
   t62 = (v4690 * v4650)
   t63 = (v4646 ^ v4697)
   t64 = (v4710 ^ v4708)
   t65 = (v4712 * v4708)
   t66 = (v4723 >> 0x3c)
   t67 = (v4732 >> 0x20)
   t68 = (v4734 >> (zext<64>(extract<7:0>(v4725)) & 0x3f))
   t69 = (v4748 ^ v4701)
   t70 = (v4741 ^ v4719)
   t71 = (v4757 * v4708)
   t72 = (v4764 ^ v4697)
   t73 = (v4558 ^ v4775)
   t74 = (v4777 * v4775)
   t75 = (v4788 >> 0x3c)
   t76 = (v4797 >> 0x20)
   t77 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t78 = (v4813 ^ v4768)
   t79 = (v4815 | v4750)
   t80 = (v4806 ^ v4784)
   t81 = (v4829 * v4775)
   t82 = (v4836 ^ v4697)
   t83 = (v4847 ^ v4840)
   t84 = (v4849 | v4822)
   t85 = concat(extract<63:8>(v4623), ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463))))
   t86 = concat(extract<63:8>(v4856), ((v4861 == 0) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v4856), (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463)))))
   t88 = concat(extract<63:8>(v4576), (extract<7:0>(v4575) & (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463))))))
   t89 = concat(extract<63:8>(v4576), ((extract<7:0>(v4575) & (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463))))) ^ (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463))))))
   t90 = zext<?>(v4889)
   t91 = zext<?>(v4892)
   t92 = zext<?>(v4912)
   t93 = zext<?>(v4921)
   t94 = zext<?>(v4992)
   t95 = zext<?>(v5001)
   t96 = zext<?>(v5006)
   t97 = (v5666 + v5679)
   t98 = (v5681 & v5683)
   t99 = (v5692 + 0xc)
  t100 = (v5694 & v5683)
  t101 = zext<?>(v5716)
  t102 = concat(0x0, (((~(v5734) & ~(v5738)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5750)
  t104 = (v5751 << 0x28)
  t105 = (v5759 | v5702)
  t106 = (v5835 - v5766)
  t107 = (v6210 ^ v6206)
  t108 = (v6212 * v6206)
  t109 = (v6223 >> 0x3c)
  t110 = (v6232 >> 0x20)
  t111 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t112 = (v6250 ^ v6248)
  t113 = (v6254 * v6248)
  t114 = (v6265 >> 0x3c)
  t115 = (v6274 >> 0x20)
  t116 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
  t117 = (v6241 ^ v6219)
  t118 = (v6290 * v6206)
  t119 = (v6283 ^ v6261)
  t120 = (v6301 * v6248)
  t121 = (v6308 ^ v6297)
  t122 = (v6319 ^ v6312)
  t123 = (v6343 ^ v6341)
  t124 = (v6345 * v6341)
  t125 = (v6356 >> 0x3c)
  t126 = (v6365 >> 0x20)
  t127 = (v6367 >> (zext<64>(extract<7:0>(v6358)) & 0x3f))
  t128 = (v6374 ^ v6352)
  t129 = (v6381 * v6341)
  t130 = (v6388 ^ v6297)
  t131 = (v6399 ^ v6392)
  t132 = (v6401 | v6328)
  t133 = concat(0x0, ((v6431 == 1) ? 0x1 : 0x0))
  t134 = (v6437 ^ v6435)
  t135 = (v6441 * v6435)
  t136 = (v6452 >> 0x3c)
  t137 = (v6461 >> 0x20)
  t138 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
  t139 = (v6470 ^ v6448)
  t140 = (v6477 * v6435)
  t141 = (v6484 ^ v6297)
  t142 = (v6495 ^ v6488)
  t143 = concat(0x0, ((v6509 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6524)
  t145 = (v6198 * v6525)
  t146 = (v6536 - v6544)
  t147 = (v6558 + v6544)
  t148 = (v6735 * v6525)
  t149 = (v6784 - v6792)
  t150 = (v6804 + v6796)
  t151 = (v6814 + v6792)
  t152 = (v6971 ^ v6969)
  t153 = (v6973 * v6969)
  t154 = (v6984 >> 0x3c)
  t155 = (v6993 >> 0x20)
  t156 = (v6995 >> (zext<64>(extract<7:0>(v6986)) & 0x3f))
  t157 = (v7002 ^ v6980)
  t158 = (v7032 * v6969)
  t159 = (v7039 ^ v6297)
  t160 = (v7050 + v7043)
  t161 = (v7249 - v6562)
  t162 = (v7265 - v6818)
  t163 = (v7052 * v7408)
  t164 = (v7463 - v7437)
  t165 = (v7481 ^ v7477)
  t166 = (v7483 * v7477)
  t167 = (v7494 >> 0x3c)
  t168 = (v7503 >> 0x20)
  t169 = (v7505 >> (zext<64>(extract<7:0>(v7496)) & 0x3f))
  t170 = (v7473 + v7437)
  t171 = (v7512 ^ v7490)
  t172 = (v7527 * v7477)
  t173 = (v7540 ^ v7538)
  t174 = (v7542 * v7538)
  t175 = (v7553 >> 0x3c)
  t176 = (v7562 >> 0x20)
  t177 = (v7564 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t178 = (v7571 ^ v7549)
  t179 = (v7578 * v7538)
  t180 = (v7534 ^ v7585)
  t181 = (v7596 ^ v7589)
  t182 = (v7607 ^ v7605)
  t183 = (v7609 * v7605)
  t184 = (v7620 >> 0x3c)
  t185 = (v7629 >> 0x20)
  t186 = (v7631 >> (zext<64>(extract<7:0>(v7622)) & 0x3f))
  t187 = (v7638 ^ v7616)
  t188 = (v7645 * v7605)
  t189 = (v7652 ^ v7585)
  t190 = (v7665 ^ v7663)
  t191 = (v7667 * v7663)
  t192 = (v7678 >> 0x3c)
  t193 = (v7687 >> 0x20)
  t194 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t195 = (v7703 ^ v7656)
  t196 = (v7705 | v7598)
  t197 = (v7696 ^ v7674)
  t198 = (v7719 * v7663)
  t199 = (v7726 ^ v7585)
  t200 = (v7737 ^ v7730)
  t201 = (v7746 - v7519)
  t202 = (v7739 | v7712)
  t203 = (0xfffffffffffffed0 + (v2782 + v7780))
  t204 = concat(0x0, ((v7778 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7801)
  t206 = (v7824 ^ v7822)
  t207 = (v7826 * v7822)
  t208 = (v7837 >> 0x3c)
  t209 = (v7846 >> 0x20)
  t210 = (v7848 >> (zext<64>(extract<7:0>(v7839)) & 0x3f))
  t211 = (v7855 ^ v7833)
  t212 = (v7862 * v7822)
  t213 = (v7869 ^ v7585)
  t214 = (v7891 - v7519)
  t215 = (v7909 + v7901)
  t216 = (v7923 ^ v7919)
  t217 = (v7925 * v7919)
  t218 = (v7936 >> 0x3c)
  t219 = (v7945 >> 0x20)
  t220 = (v7947 >> (zext<64>(extract<7:0>(v7938)) & 0x3f))
  t221 = (v7963 ^ v7961)
  t222 = (v7967 * v7961)
  t223 = (v7978 >> 0x3c)
  t224 = (v7987 >> 0x20)
  t225 = (v7989 >> (zext<64>(extract<7:0>(v7980)) & 0x3f))
  t226 = (v7954 ^ v7932)
  t227 = (v8003 * v7919)
  t228 = (v7996 ^ v7974)
  t229 = (v8014 * v7961)
  t230 = (v8010 ^ v8021)
  t231 = (v8032 ^ v8025)
  t232 = (v8056 ^ v8054)
  t233 = (v8058 * v8054)
  t234 = (v8069 >> 0x3c)
  t235 = (v8078 >> 0x20)
  t236 = (v8080 >> (zext<64>(extract<7:0>(v8071)) & 0x3f))
  t237 = (v8087 ^ v8065)
  t238 = (v8094 * v8054)
  t239 = (v8101 ^ v8021)
  t240 = (v8112 ^ v8105)
  t241 = (v8136 ^ v8134)
  t242 = (v8138 * v8134)
  t243 = (v8149 >> 0x3c)
  t244 = (v8158 >> 0x20)
  t245 = (v8160 >> (zext<64>(extract<7:0>(v8151)) & 0x3f))
  t246 = (v8167 ^ v8145)
  t247 = (v8174 * v8134)
  t248 = (v8181 ^ v8021)
  t249 = (v8192 ^ v8185)
  t250 = (v7911 * v7809)
  t251 = (v8218 + v7519)
  t252 = (v8239 + v8220)
  t253 = -(v8220)
  t254 = (v8282 | v8041)
  t255 = (v8284 | v8201)
  t256 = concat(0x0, ((v8303 == 1) ? 0x1 : 0x0))
  t257 = (v8309 ^ v8307)
  t258 = (v8311 * v8307)
  t259 = (v8322 >> 0x3c)
  t260 = (v8331 >> 0x20)
  t261 = (v8333 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t262 = (v8340 ^ v8318)
  t263 = (v8364 * v8307)
  t264 = (v8371 ^ v8021)
  t265 = (v8393 - v7519)
  t266 = (v8403 - v8214)
  t267 = (v8427 + v8419)
  t268 = (v8488 - v7519)
  t269 = (v8503 - v8214)
  t270 = (v8569 + v8561)
  t271 = (v8643 | v8645)
  t272 = (v8647 * v3208)
  t273 = (v8636 + v3189)
  t274 = (v8666 - v8654)
  t275 = (v8658 - v8654)
  t276 = (v8654 + v2805)
  t277 = (v8668 * v8725)
  t278 = (v8676 - v8743)
  t279 = (v8684 + v8743)
  t280 = (v8763 + v8755)
  t281 = (v8823 | v6321)
  t282 = (v8825 | v6401)
  t283 = concat(0x0, ((v8844 == 0) ? 0x1 : 0x0))
  t284 = zext<?>(v8848)
  t285 = (v8798 | v8692)
  t286 = (v8863 | v8849)
  t287 = (v8877 & v8879)
  t288 = (v8881 + v8881)
  t289 = (v8896 + v8879)
  t290 = (v8898 - v8888)
  t291 = (v8916 * v8870)
  t292 = (v8922 & v8924)
  t293 = (v8906 & v8924)
  t294 = (v8940 >> 0x2a)
  t295 = (v8949 >> 0x29)
  t296 = zext<?>(v8958)
  t297 = zext<?>(v8974)
  t298 = (v8908 & v8924)
  t299 = zext<?>(v8998)
  t300 = (v9007 + v2782)
  t301 = (v9009 + 0xfffffffffffffed0)
  t302 = zext<?>(v9040)
  t303 = (v9041 << 0x2a)
  t304 = (v9049 | v8983)
  t305 = (v9063 + v9056)
  t306 = (v9065 - v8918)
  t307 = (v9073 + v3229)
  t308 = (v9091 + v9083)
  t309 = (v9056 - v9113)
  t310 = (v9146 - v8879)
  t311 = (v9148 * v8870)
  t312 = (v9214 - v8879)
  t313 = (v9156 + v8879)
  t314 = (v9237 - v9156)
  t315 = (v9247 + v9263)
  t316 = (v9330 ^ v9326)
  t317 = (v9332 * v9326)
  t318 = (v9343 >> 0x3c)
  t319 = (v9352 >> 0x20)
  t320 = (v9354 >> (zext<64>(extract<7:0>(v9345)) & 0x3f))
  t321 = zext<?>(v9374)
  t322 = zext<?>(v9382)
  t323 = (v9328 ^ v9387)
  t324 = (v9389 * v9387)
  t325 = (v9400 >> 0x3c)
  t326 = (v9409 >> 0x20)
  t327 = (v9411 >> (zext<64>(extract<7:0>(v9402)) & 0x3f))
  t328 = zext<?>(v9425)
  t329 = zext<?>(v9433)
  t330 = zext<?>(v9438)
  t331 = concat(extract<63:8>(v9439), (extract<7:0>(v9438) ^ 0x13))
  t332 = concat(extract<63:8>(v9439), ((extract<7:0>(v9438) ^ 0x13) + 0xa))
  t333 = zext<?>(v9461)
  t334 = (v9572 - v9565)
  t335 = (v9582 + v9574)
  t336 = (v9592 << 0x2a)
  t337 = (v9584 + v9594)
  t338 = (v9609 * v9601)
  t339 = (v9623 + v9611)
  t340 = (v9625 + v9655)
  t341 = (v9717 | v8034)
  t342 = (v9719 | v8114)
  t343 = concat(extract<63:8>(v9726), ((v9731 == 0) ? 0x1 : 0x0))
  t344 = concat(extract<63:8>(v9726), (((v9731 == 0) ? 0x1 : 0x0) | 0x1))
  t345 = zext<?>(v9815)
  t346 = (v9827 * v9820)
  t347 = (v9833 + v9829)
  t348 = (v9860 - v9858)
  t349 = (v9893 * v9820)
  t350 = (v9899 + v9895)
  t351 = (v9926 - v9934)
  t352 = (v10073 - v10071)
  t353 = (v10083 * v9479)
  t354 = (v10091 * v9479)
  t355 = (v10085 * v10075)
  t356 = (v10064 - v10071)
  t357 = (v10103 - v10099)
  t358 = (v10119 + v10111)
  t359 = (v10131 + v10099)
  t360 = (v10143 + v10135)
  t361 = (v10153 - v10135)
  t362 = -(v10135)
  t363 = (v10163 * v8725)
  t364 = (v10145 + v10171)
  t365 = (v10155 - v10171)
  t366 = (v10230 + v7873)
  t367 = (v10238 * v7802)
  t368 = -(v10246)
  t369 = (v10258 + v10250)
  t370 = (v10250 + v8375)
  t371 = (v10290 + v10282)
  t372 = (v10300 + v10246)
  t373 = (v10324 + v10316)
  t374 = (v10357 + v10093)
  t375 = (v10093 - v10367)
  t376 = (v10379 + v10371)
  t377 = (v10381 * v8698)
  t378 = (v10371 - v10389)
  t379 = (v10417 + v10407)
  t380 = (v10439 + v10431)
  t381 = (v10087 + v3025)
  t382 = (v10453 + v10367)
  t383 = (v10461 + v10389)
  t384 = (v10501 + v10493)
  t385 = (v10503 + v9735)
  t386 = (v10673 * v10671)
  t387 = (v10679 >> 0x20)
  t388 = (v10688 >> 0x3c)
  t389 = (v10681 >> (zext<64>(extract<7:0>(v10690)) & 0x3f))
  t390 = (v10697 ^ v10675)
  t391 = (v10704 * v10671)
  t392 = (v10711 ^ v10669)
  t393 = (v10722 * v10715)
  t394 = (v10728 ^ v10669)
  t395 = (v10730 ^ v10724)
  t396 = (v10744 * v10715)
  t397 = (v10750 ^ v10746)
  t398 = (v10759 * v10715)
  t399 = (v10765 - v10761)
  t400 = extract<63:56>(v2048)
  t401 = extract<55:48>(v2048)
  t402 = extract<47:40>(v2048)
  t403 = extract<39:32>(v2048)
  t404 = extract<31:24>(v2048)
  t405 = extract<23:16>(v2048)
  t406 = extract<15:8>(v2048)
  t407 = extract<63:56>(v2050)
  t408 = extract<55:48>(v2050)
  t409 = extract<47:40>(v2050)
  t410 = extract<39:32>(v2050)
  t411 = extract<31:24>(v2050)
  t412 = extract<23:16>(v2050)
  t413 = extract<15:8>(v2050)
  t414 = extract<63:56>(v2054)
  t415 = extract<55:48>(v2054)
  t416 = extract<47:40>(v2054)
  t417 = extract<39:32>(v2054)
  t418 = extract<31:24>(v2054)
  t419 = extract<23:16>(v2054)
  t420 = extract<15:8>(v2054)
  t421 = extract<63:56>(v2058)
  t422 = extract<55:48>(v2058)
  t423 = extract<47:40>(v2058)
  t424 = extract<39:32>(v2058)
  t425 = extract<31:24>(v2058)
  t426 = extract<23:16>(v2058)
  t427 = extract<15:8>(v2058)
  t428 = extract<63:56>(v2056)
  t429 = extract<55:48>(v2056)
  t430 = extract<47:40>(v2056)
  t431 = extract<39:32>(v2056)
  t432 = extract<31:24>(v2056)
  t433 = extract<23:16>(v2056)
  t434 = extract<15:8>(v2056)
  t435 = extract<63:56>(v2051)
  t436 = extract<55:48>(v2051)
  t437 = extract<47:40>(v2051)
  t438 = extract<39:32>(v2051)
  t439 = extract<31:24>(v2051)
  t440 = extract<23:16>(v2051)
  t441 = extract<15:8>(v2051)
  t442 = extract<63:56>(v2053)
  t443 = extract<55:48>(v2053)
  t444 = extract<47:40>(v2053)
  t445 = extract<39:32>(v2053)
  t446 = extract<31:24>(v2053)
  t447 = extract<23:16>(v2053)
  t448 = extract<15:8>(v2053)
  t449 = extract<63:56>(v2055)
  t450 = extract<55:48>(v2055)
  t451 = extract<47:40>(v2055)
  t452 = extract<39:32>(v2055)
  t453 = extract<31:24>(v2055)
  t454 = extract<23:16>(v2055)
  t455 = extract<15:8>(v2055)
  t456 = extract<63:56>(v2057)
  t457 = extract<55:48>(v2057)
  t458 = extract<47:40>(v2057)
  t459 = extract<39:32>(v2057)
  t460 = extract<31:24>(v2057)
  t461 = extract<23:16>(v2057)
  t462 = extract<15:8>(v2057)
  t463 = extract<63:56>(v2403)
  t464 = extract<55:48>(v2403)
  t465 = extract<47:40>(v2403)
  t466 = extract<39:32>(v2403)
  t467 = extract<31:24>(v2403)
  t468 = extract<23:16>(v2403)
  t469 = extract<15:8>(v2403)
  t470 = extract<63:56>(v2059)
  t471 = extract<55:48>(v2059)
  t472 = extract<47:40>(v2059)
  t473 = extract<39:32>(v2059)
  t474 = extract<31:24>(v2059)
  t475 = extract<23:16>(v2059)
  t476 = extract<15:8>(v2059)
  t477 = extract<63:56>(v2049)
  t478 = extract<55:48>(v2049)
  t479 = extract<47:40>(v2049)
  t480 = extract<39:32>(v2049)
  t481 = extract<31:24>(v2049)
  t482 = extract<23:16>(v2049)
  t483 = extract<15:8>(v2049)
  t484 = extract<63:56>(v2999)
  t485 = extract<55:48>(v2999)
  t486 = extract<47:40>(v2999)
  t487 = extract<39:32>(v2999)
  t488 = extract<31:24>(v2999)
  t489 = extract<23:16>(v2999)
  t490 = extract<15:8>(v2999)
  t491 = extract<63:56>(v3012)
  t492 = extract<55:48>(v3012)
  t493 = extract<47:40>(v3012)
  t494 = extract<39:32>(v3012)
  t495 = extract<31:24>(v3012)
  t496 = extract<23:16>(v3012)
  t497 = extract<15:8>(v3012)
  t498 = extract<63:56>(v3038)
  t499 = extract<55:48>(v3038)
  t500 = extract<47:40>(v3038)
  t501 = extract<39:32>(v3038)
  t502 = extract<31:24>(v3038)
  t503 = extract<23:16>(v3038)
  t504 = extract<15:8>(v3038)
  t505 = extract<63:56>(v3064)
  t506 = extract<55:48>(v3064)
  t507 = extract<47:40>(v3064)
  t508 = extract<39:32>(v3064)
  t509 = extract<31:24>(v3064)
  t510 = extract<23:16>(v3064)
  t511 = extract<15:8>(v3064)
  t512 = extract<63:56>(v3090)
  t513 = extract<55:48>(v3090)
  t514 = extract<47:40>(v3090)
  t515 = extract<39:32>(v3090)
  t516 = extract<31:24>(v3090)
  t517 = extract<23:16>(v3090)
  t518 = extract<15:8>(v3090)
  t519 = extract<63:56>(v3116)
  t520 = extract<55:48>(v3116)
  t521 = extract<47:40>(v3116)
  t522 = extract<39:32>(v3116)
  t523 = extract<31:24>(v3116)
  t524 = extract<23:16>(v3116)
  t525 = extract<15:8>(v3116)
  t526 = extract<63:56>(v3155)
  t527 = extract<55:48>(v3155)
  t528 = extract<47:40>(v3155)
  t529 = extract<39:32>(v3155)
  t530 = extract<31:24>(v3155)
  t531 = extract<23:16>(v3155)
  t532 = extract<15:8>(v3155)
  t533 = extract<63:56>(v2805)
  t534 = extract<55:48>(v2805)
  t535 = extract<47:40>(v2805)
  t536 = extract<39:32>(v2805)
  t537 = extract<31:24>(v2805)
  t538 = extract<23:16>(v2805)
  t539 = extract<15:8>(v2805)
  t540 = extract<63:56>(v3189)
  t541 = extract<55:48>(v3189)
  t542 = extract<47:40>(v3189)
  t543 = extract<39:32>(v3189)
  t544 = extract<31:24>(v3189)
  t545 = extract<23:16>(v3189)
  t546 = extract<15:8>(v3189)
  t547 = extract<63:56>(v3208)
  t548 = extract<55:48>(v3208)
  t549 = extract<47:40>(v3208)
  t550 = extract<39:32>(v3208)
  t551 = extract<31:24>(v3208)
  t552 = extract<23:16>(v3208)
  t553 = extract<15:8>(v3208)
  t554 = extract<63:56>(v3268)
  t555 = extract<55:48>(v3268)
  t556 = extract<47:40>(v3268)
  t557 = extract<39:32>(v3268)
  t558 = extract<31:24>(v3268)
  t559 = extract<23:16>(v3268)
  t560 = extract<15:8>(v3268)
  t561 = extract<63:56>(v3289)
  t562 = extract<55:48>(v3289)
  t563 = extract<47:40>(v3289)
  t564 = extract<39:32>(v3289)
  t565 = extract<31:24>(v3289)
  t566 = extract<23:16>(v3289)
  t567 = extract<15:8>(v3289)
  t568 = extract<63:56>(v3308)
  t569 = extract<55:48>(v3308)
  t570 = extract<47:40>(v3308)
  t571 = extract<39:32>(v3308)
  t572 = extract<31:24>(v3308)
  t573 = extract<23:16>(v3308)
  t574 = extract<15:8>(v3308)
  t575 = extract<63:56>(v3363)
  t576 = extract<55:48>(v3363)
  t577 = extract<47:40>(v3363)
  t578 = extract<39:32>(v3363)
  t579 = extract<31:24>(v3363)
  t580 = extract<23:16>(v3363)
  t581 = extract<15:8>(v3363)
  t582 = extract<31:0>(v3363)
  t583 = (v3315 - v3330)
  t584 = (v3347 - v3330)
  t585 = ((extract<31:0>(v3405) + v3381) + zext<?>(v3409))
  t586 = extract<63:56>(v4227)
  t587 = extract<55:48>(v4227)
  t588 = extract<47:40>(v4227)
  t589 = extract<39:32>(v4227)
  t590 = extract<31:24>(v4227)
  t591 = extract<23:16>(v4227)
  t592 = extract<15:8>(v4227)
  t593 = extract<31:0>(v4217)
  t594 = (v4256 - 0x71e09cb2)
  t595 = (v4259 + 0x509e)
  t596 = (v4153 - v4303)
  t597 = extract<31:0>(v4279)
  t598 = (v4370 - v4303)
  t599 = ((v4359 + extract<31:0>(v4325)) + zext<?>(v4379))
  t600 = (v4385 + 0xffffffff)
  t601 = (v4429 - v4419)
  t602 = (v4402 + zext<?>(v4438))
  t603 = (v4446 >> 0x15)
  t604 = (v4455 & 0x1)
  t605 = (v4191 - v4170)
  t606 = zext<?>(v4482)
  t607 = (v4170 - 0x1)
  t608 = ((v4488 + 0xffffffff) + zext<?>(v4499))
  t609 = (v4505 - extract<31:0>(v4279))
  t610 = (v4227 - v4210)
  t611 = (v4514 + zext<?>(v4525))
  t612 = extract<63:56>(v4532)
  t613 = extract<55:48>(v4532)
  t614 = extract<47:40>(v4532)
  t615 = extract<39:32>(v4532)
  t616 = extract<31:24>(v4531)
  t617 = extract<23:16>(v4531)
  t618 = extract<15:8>(v4531)
  t619 = (v4531 >> 0x15)
  t620 = (v4567 & 0x1)
  t621 = ((extract<7:0>(v4575) & (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463))))) ^ (((v4861 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4575) & extract<7:0>(v4463)) ^ extract<7:0>(v4463)))))
  t622 = zext<?>(v4888)
  t623 = (v4268 * v4889)
  t624 = extract<63:56>(v4890)
  t625 = extract<55:48>(v4890)
  t626 = extract<47:40>(v4890)
  t627 = extract<39:32>(v4890)
  t628 = extract<31:24>(v4889)
  t629 = extract<23:16>(v4889)
  t630 = extract<15:8>(v4889)
  t631 = (0x71e09cb2 + v4892)
  t632 = (v4912 + 0xffffaf62)
  t633 = extract<15:8>(v4921)
  t634 = extract<15:0>(v4921)
  t635 = (extract<31:0>(v4217) + 0x30004)
  t636 = (v4992 * v4889)
  t637 = (v5001 + 0xfffffffe)
  t638 = extract<15:8>(v5006)
  t639 = extract<15:0>(v5006)
  t640 = extract<63:56>(v5067)
  t641 = extract<55:48>(v5067)
  t642 = extract<47:40>(v5067)
  t643 = extract<39:32>(v5067)
  t644 = extract<31:24>(v5067)
  t645 = extract<23:16>(v5067)
  t646 = extract<15:8>(v5067)
  t647 = (0x53ab70 + extract<31:0>(v3363))
  t648 = (v3308 - v5685)
  t649 = (v5702 - v5685)
  t650 = ((extract<31:0>(v5740) + v5716) + zext<?>(v5744))
  t651 = extract<63:56>(v6321)
  t652 = extract<55:48>(v6321)
  t653 = extract<47:40>(v6321)
  t654 = extract<39:32>(v6321)
  t655 = extract<31:24>(v6321)
  t656 = extract<23:16>(v6321)
  t657 = extract<15:8>(v6321)
  t658 = extract<63:56>(v6401)
  t659 = extract<55:48>(v6401)
  t660 = extract<47:40>(v6401)
  t661 = extract<39:32>(v6401)
  t662 = extract<31:24>(v6401)
  t663 = extract<23:16>(v6401)
  t664 = extract<15:8>(v6401)
  t665 = extract<63:56>(v6504)
  t666 = extract<55:48>(v6504)
  t667 = extract<47:40>(v6504)
  t668 = extract<39:32>(v6504)
  t669 = extract<31:24>(v6504)
  t670 = extract<23:16>(v6504)
  t671 = extract<15:8>(v6504)
  t672 = (extract<31:0>(v6522) & extract<31:0>(v6433))
  t673 = extract<63:56>(v6562)
  t674 = extract<55:48>(v6562)
  t675 = extract<47:40>(v6562)
  t676 = extract<39:32>(v6562)
  t677 = extract<31:24>(v6562)
  t678 = extract<23:16>(v6562)
  t679 = extract<15:8>(v6562)
  t680 = extract<63:56>(v6818)
  t681 = extract<55:48>(v6818)
  t682 = extract<47:40>(v6818)
  t683 = extract<39:32>(v6818)
  t684 = extract<31:24>(v6818)
  t685 = extract<23:16>(v6818)
  t686 = extract<15:8>(v6818)
  t687 = extract<63:56>(v7408)
  t688 = extract<55:48>(v7408)
  t689 = extract<47:40>(v7408)
  t690 = extract<39:32>(v7408)
  t691 = extract<31:24>(v6524)
  t692 = extract<23:16>(v6524)
  t693 = extract<15:8>(v6524)
  t694 = (extract<31:0>(v7799) & 0x1)
  t695 = extract<63:56>(v7802)
  t696 = extract<55:48>(v7802)
  t697 = extract<47:40>(v7802)
  t698 = extract<39:32>(v7802)
  t699 = extract<31:24>(v7801)
  t700 = extract<23:16>(v7801)
  t701 = extract<15:8>(v7801)
  t702 = extract<63:56>(v7873)
  t703 = extract<55:48>(v7873)
  t704 = extract<47:40>(v7873)
  t705 = extract<39:32>(v7873)
  t706 = extract<31:24>(v7873)
  t707 = extract<23:16>(v7873)
  t708 = extract<15:8>(v7873)
  t709 = extract<63:56>(v8034)
  t710 = extract<55:48>(v8034)
  t711 = extract<47:40>(v8034)
  t712 = extract<39:32>(v8034)
  t713 = extract<31:24>(v8034)
  t714 = extract<23:16>(v8034)
  t715 = extract<15:8>(v8034)
  t716 = extract<63:56>(v8114)
  t717 = extract<55:48>(v8114)
  t718 = extract<47:40>(v8114)
  t719 = extract<39:32>(v8114)
  t720 = extract<31:24>(v8114)
  t721 = extract<23:16>(v8114)
  t722 = extract<15:8>(v8114)
  t723 = extract<63:56>(v8194)
  t724 = extract<55:48>(v8194)
  t725 = extract<47:40>(v8194)
  t726 = extract<39:32>(v8194)
  t727 = extract<31:24>(v8194)
  t728 = extract<23:16>(v8194)
  t729 = extract<15:8>(v8194)
  t730 = extract<63:56>(v8349)
  t731 = extract<55:48>(v8349)
  t732 = extract<47:40>(v8349)
  t733 = extract<39:32>(v8349)
  t734 = extract<31:24>(v8349)
  t735 = extract<23:16>(v8349)
  t736 = extract<15:8>(v8349)
  t737 = extract<63:56>(v8375)
  t738 = extract<55:48>(v8375)
  t739 = extract<47:40>(v8375)
  t740 = extract<39:32>(v8375)
  t741 = extract<31:24>(v8375)
  t742 = extract<23:16>(v8375)
  t743 = extract<15:8>(v8375)
  t744 = extract<63:56>(v8594)
  t745 = extract<55:48>(v8594)
  t746 = extract<47:40>(v8594)
  t747 = extract<39:32>(v8594)
  t748 = extract<31:24>(v8594)
  t749 = extract<23:16>(v8594)
  t750 = extract<15:8>(v8594)
  t751 = extract<63:56>(v8698)
  t752 = extract<55:48>(v8698)
  t753 = extract<47:40>(v8698)
  t754 = extract<39:32>(v8698)
  t755 = extract<63:56>(v8725)
  t756 = extract<55:48>(v8725)
  t757 = extract<47:40>(v8725)
  t758 = extract<39:32>(v8725)
  t759 = extract<63:56>(v8777)
  t760 = extract<55:48>(v8777)
  t761 = extract<47:40>(v8777)
  t762 = extract<39:32>(v8777)
  t763 = extract<31:24>(v8777)
  t764 = extract<23:16>(v8777)
  t765 = extract<15:8>(v8777)
  t766 = (extract<31:0>(v8846) & 0x1)
  t767 = (extract<31:0>(v8951) & 0x275513)
  t768 = (v8933 - v8926)
  t769 = (extract<31:0>(v8942) + zext<?>(v8968))
  t770 = (v8933 - v8983)
  t771 = (v8974 - (v8958 + zext<?>(v8992)))
  t772 = (v8998 + 0x13aa89)
  t773 = (extract<31:0>(v9339) ^ extract<31:0>(v9361))
  t774 = (0xb73b1977 * v9374)
  t775 = (extract<31:0>(v9396) ^ extract<31:0>(v9418))
  t776 = (0xb54dcb63 * v9425)
  t777 = (v9433 ^ v9382)
  t778 = extract<31:0>(v9453)
  t779 = extract<63:56>(v9735)
  t780 = extract<55:48>(v9735)
  t781 = extract<47:40>(v9735)
  t782 = extract<39:32>(v9735)
  t783 = extract<31:24>(v9735)
  t784 = extract<23:16>(v9735)
  t785 = extract<15:8>(v9735)
  t786 = extract<63:56>(v9748)
  t787 = extract<55:48>(v9748)
  t788 = extract<47:40>(v9748)
  t789 = extract<39:32>(v9748)
  t790 = extract<31:24>(v9748)
  t791 = extract<23:16>(v9748)
  t792 = extract<15:8>(v9748)
  t793 = extract<63:56>(v9105)
  t794 = extract<55:48>(v9105)
  t795 = extract<47:40>(v9105)
  t796 = extract<39:32>(v9105)
  t797 = extract<31:24>(v9105)
  t798 = extract<23:16>(v9105)
  t799 = extract<15:8>(v9105)
  t800 = extract<63:56>(v9312)
  t801 = extract<55:48>(v9312)
  t802 = extract<47:40>(v9312)
  t803 = extract<39:32>(v9312)
  t804 = extract<31:24>(v9312)
  t805 = extract<23:16>(v9312)
  t806 = extract<15:8>(v9312)
  t807 = (((v9731 == 0) ? 0x1 : 0x0) | 0x1)
  t808 = zext<?>(v9814)
  t809 = extract<63:56>(v9874)
  t810 = extract<55:48>(v9874)
  t811 = extract<47:40>(v9874)
  t812 = extract<39:32>(v9874)
  t813 = extract<31:24>(v9874)
  t814 = extract<23:16>(v9874)
  t815 = extract<15:8>(v9874)
  t816 = extract<63:56>(v9948)
  t817 = extract<55:48>(v9948)
  t818 = extract<47:40>(v9948)
  t819 = extract<39:32>(v9948)
  t820 = extract<31:24>(v9948)
  t821 = extract<23:16>(v9948)
  t822 = extract<15:8>(v9948)
  t823 = extract<63:56>(v10195)
  t824 = extract<55:48>(v10195)
  t825 = extract<47:40>(v10195)
  t826 = extract<39:32>(v10195)
  t827 = extract<31:24>(v10195)
  t828 = extract<23:16>(v10195)
  t829 = extract<15:8>(v10195)
  t830 = extract<63:56>(v10338)
  t831 = extract<55:48>(v10338)
  t832 = extract<47:40>(v10338)
  t833 = extract<39:32>(v10338)
  t834 = extract<31:24>(v10338)
  t835 = extract<23:16>(v10338)
  t836 = extract<15:8>(v10338)
  t837 = extract<63:56>(v10565)
  t838 = extract<55:48>(v10565)
  t839 = extract<47:40>(v10565)
  t840 = extract<39:32>(v10565)
  t841 = extract<31:24>(v10565)
  t842 = extract<23:16>(v10565)
  t843 = extract<15:8>(v10565)
  t844 = extract<63:56>(v10597)
  t845 = extract<55:48>(v10597)
  t846 = extract<47:40>(v10597)
  t847 = extract<39:32>(v10597)
  t848 = extract<31:24>(v10597)
  t849 = extract<23:16>(v10597)
  t850 = extract<15:8>(v10597)
  t851 = extract<63:56>(v10595)
  t852 = extract<55:48>(v10595)
  t853 = extract<47:40>(v10595)
  t854 = extract<39:32>(v10595)
  t855 = extract<31:24>(v10595)
  t856 = extract<23:16>(v10595)
  t857 = extract<15:8>(v10595)
  t858 = extract<7:0>(v10761)
  t859 = (0x2 * extract<7:0>(v10761))
  t860 = (0x3 * extract<7:0>(v10761))
  t861 = (0x4 * extract<7:0>(v10761))
  t862 = (0x5 * extract<7:0>(v10761))
  t863 = (0x6 * extract<7:0>(v10761))
  t864 = (0x7 * extract<7:0>(v10761))
  t865 = (0x8 * extract<7:0>(v10761))
  t866 = (0x9 * extract<7:0>(v10761))
  t867 = (0xa * extract<7:0>(v10761))
  t868 = (0xb * extract<7:0>(v10761))
  t869 = (0xc * extract<7:0>(v10761))
  t870 = (0xd * extract<7:0>(v10761))
  t871 = (0xe * extract<7:0>(v10761))
  t872 = (0xf * extract<7:0>(v10761))
  t873 = (0x10 * extract<7:0>(v10761))
  t874 = (0x11 * extract<7:0>(v10761))
  t875 = (0x12 * extract<7:0>(v10761))
  t876 = (0x13 * extract<7:0>(v10761))
  t877 = (0x14 * extract<7:0>(v10761))
  t878 = (0x15 * extract<7:0>(v10761))
  t879 = (0x16 * extract<7:0>(v10761))
  t880 = (0x17 * extract<7:0>(v10761))
  t881 = (0x18 * extract<7:0>(v10761))
  t882 = (0x19 * extract<7:0>(v10761))
  t883 = (0x1a * extract<7:0>(v10761))
  t884 = (0x1b * extract<7:0>(v10761))
  t885 = (0x1c * extract<7:0>(v10761))
  t886 = (0x1d * extract<7:0>(v10761))
  t887 = (0x1e * extract<7:0>(v10761))
  t888 = (0x1f * extract<7:0>(v10761))
  t889 = (0x20 * extract<7:0>(v10761))
  t890 = (0x21 * extract<7:0>(v10761))
  t891 = (0x22 * extract<7:0>(v10761))
  t892 = (0x23 * extract<7:0>(v10761))
  t893 = (0x24 * extract<7:0>(v10761))
  t894 = (0x25 * extract<7:0>(v10761))
  t895 = (0x26 * extract<7:0>(v10761))
  t896 = (0x27 * extract<7:0>(v10761))
  t897 = (0x28 * extract<7:0>(v10761))
  t898 = (0x29 * extract<7:0>(v10761))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141094d07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141575d2e: mov rbp, rsp
    rbp = v2770;

    // 0x141575d38: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141575d43: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141575d48: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141575d50: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141575d8c: mov r8, rdx
    r8 = v2856;

    // 0x141575da5: mov rdi, rdx
    rdi = v2888;

    // 0x141575dbc: mov rcx, r10
    rcx = v2901;

    // 0x141575de2: imul rdx, rdi
    rdx = v2934;

    // 0x141575de6: mov r11, rdi
    r11 = v2890;

    // 0x141575dfa: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141575e06: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141575e12: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141575e21: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141575e30: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141575e3c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141575e5a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141575e78: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141575ea5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141575eb4: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141575ebc: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141575ee0: sub rcx, r9
    rcx = t1;

    // 0x141575eea: add rsi, rcx
    rsi = t2;

    // 0x141575f1c: add rdx, rcx
    rdx = t3;

    // 0x141575f30: imul rsi, r9
    rsi = t4;

    // 0x141575f45: mov rcx, rsi
    rcx = v3289;

    // 0x141575f48: and rcx, rbx
    rcx = t5;

    // 0x141575f4b: mov r9, rcx
    r9 = v3308;

    // 0x141575f52: lea rcx, [rax + rsi]
    rcx = v3289;

    // 0x141575f56: and rcx, rbx
    rcx = t6;

    // 0x141575f59: lea rdx, [rax + rsi]
    rdx = v3289;

    // 0x141575f5d: add rdx, 0xc
    rdx = t7;

    // 0x141575f61: and rdx, rbx
    rdx = t8;

    // 0x141575f68: mov rbx, rsi
    rbx = v3289;

    // 0x141575f6b: shr rbx, 0x28
    rbx = t9;

    // 0x141575f73: add eax, ebx
    rax = t10;

    // 0x141575f7a: seta sil
    rsi = t11;

    // 0x141575f81: adc esi, eax
    rsi = t12;

    // 0x141575f83: shl rsi, 0x28
    rsi = t13;

    // 0x141575f87: or rsi, rdx
    rsi = t14;

    // 0x141575f8a: mov rax, r10
    rax = v2901;

    // 0x141575f8d: sub rax, rsi
    rax = t15;

    // 0x141575f90: imul rax, r11
    rax = v3440;

    // 0x141575fd7: mov r8, r10
    r8 = v2901;

    // 0x141575ff5: mov rsi, rcx
    rsi = v3521;

    // 0x141575ff8: mov r9, rcx
    r9 = v3521;

    // 0x141575ffb: xor rsi, rdx
    rsi = v3545;

    // 0x141576002: mov rcx, rsi
    rcx = v3558;

    // 0x141576009: mov rdi, rsi
    rdi = v3558;

    // 0x141576020: mov r15, rcx
    r15 = v3589;

    // 0x14157603b: mov rdx, r9
    rdx = v3549;

    // 0x14157603e: mov r10, r9
    r10 = v3549;

    // 0x141576041: xor rdx, rax
    rdx = v3621;

    // 0x141576048: mov rcx, rdx
    rcx = v3634;

    // 0x14157604f: mov rsi, rdx
    rsi = v3634;

    // 0x141576067: mov rax, rcx
    rax = v3674;

    // 0x14157606d: mov r8, rax
    r8 = v3678;

    // 0x141576077: mov rax, r14
    rax = v2807;

    // 0x14157607d: mov r14, rax
    r14 = v3701;

    // 0x141576084: mov r9, rdi
    r9 = v3617;

    // 0x1415760ae: mov rdx, r10
    rdx = v3625;

    // 0x1415760b1: xor rdx, rax
    rdx = v3759;

    // 0x1415760b8: mov rcx, rdx
    rcx = v3770;

    // 0x1415760bf: mov rsi, rdx
    rsi = v3770;

    // 0x1415760fe: mov rdx, r10
    rdx = v3625;

    // 0x141576101: xor rdx, rax
    rdx = v3856;

    // 0x141576108: mov rcx, rdx
    rcx = v3867;

    // 0x14157610f: mov rsi, rdx
    rsi = v3867;

    // 0x141576154: mov rdx, r10
    rdx = v3625;

    // 0x141576157: xor rdx, rax
    rdx = v3951;

    // 0x14157615e: mov rcx, rdx
    rcx = v3973;

    // 0x141576165: mov rsi, rdx
    rsi = v3973;

    // 0x141576180: mov rdx, r10
    rdx = v3625;

    // 0x141576183: xor rdx, rax
    rdx = v4013;

    // 0x14157618a: mov rcx, rdx
    rcx = v4024;

    // 0x141576191: mov rdi, rdx
    rdi = v4024;

    // 0x1415761bd: imul rax, r11
    rax = v4098;

    // 0x1415761d7: mov rsi, r13
    rsi = v4127;

    // 0x1415761eb: mov rax, qword ptr [rbp - 0xe8]
    rax = v3116;

    // 0x1415761f2: mov r8, rax
    r8 = v4149;

    // 0x1415761f5: and r8, rbx
    r8 = t16;

    // 0x1415761f8: mov rdi, rax
    rdi = v4149;

    // 0x1415761fb: neg rdi
    rdi = t17;

    // 0x1415761fe: and rdi, rbx
    rdi = t18;

    // 0x141576201: mov r14, qword ptr [rbp - 0x60]
    r14 = v3486;

    // 0x141576205: sub r14, rax
    r14 = t19;

    // 0x141576208: mov rcx, rax
    rcx = v4149;

    // 0x14157620b: mov r15, r14
    r15 = v4179;

    // 0x14157620e: and r15, rbx
    r15 = t20;

    // 0x14157621e: mov r13, r11
    r13 = v4200;

    // 0x141576224: add r14, r11
    r14 = t21;

    // 0x141576227: mov rax, r14
    rax = v4217;

    // 0x14157622a: and rax, rbx
    rax = t22;

    // 0x14157623b: mov r12d, r14d
    r12 = t23;

    // 0x14157623e: sub r12d, esi
    r12 = t24;

    // 0x141576241: add r12d, 0x509e
    r12 = t25;

    // 0x141576248: mov r10, rcx
    r10 = v4187;

    // 0x14157624b: shr r10, 0x2a
    r10 = t26;

    // 0x14157625e: lea rsi, [rcx + rax]
    rsi = v4187;

    // 0x141576266: mov rcx, rsi
    rcx = v4292;

    // 0x141576269: and rcx, rbx
    rcx = t27;

    // 0x141576271: seta dl
    rdx = t28;

    // 0x141576284: sub rsi, r11
    rsi = t29;

    // 0x14157628b: add eax, r10d
    rax = t30;

    // 0x14157628e: mov r9, rsi
    r9 = v4344;

    // 0x141576291: and r9, rbx
    r9 = t31;

    // 0x141576297: adc eax, edx
    rax = t32;

    // 0x14157629d: adc eax, -1
    rax = t33;

    // 0x1415762a0: sub eax, r11d
    rax = t33;

    // 0x1415762a8: add rsi, rcx
    rsi = t34;

    // 0x1415762ab: and rsi, rbx
    rsi = t35;

    // 0x1415762b1: mov edx, eax
    rdx = t33;

    // 0x1415762b3: adc edx, 0
    rdx = t36;

    // 0x1415762b6: shr edx, 0x15
    rdx = t37;

    // 0x1415762b9: and edx, 1
    rdx = t38;

    // 0x1415762bc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3486;

    // 0x1415762c7: adc ecx, 0
    rcx = t39;

    // 0x1415762ce: adc ecx, -1
    rcx = t40;

    // 0x1415762d1: sub ecx, r10d
    rcx = t41;

    // 0x1415762db: adc ecx, r11d
    rcx = t42;

    // 0x1415762e2: shl rax, 0x2a
    rax = t43;

    // 0x1415762e6: or rax, r9
    rax = t44;

    // 0x1415762e9: mov edi, ecx
    rdi = t42;

    // 0x1415762eb: shr edi, 0x15
    rdi = t45;

    // 0x1415762ee: and edi, 1
    rdi = t46;

    // 0x1415762fb: mov r9, rax
    r9 = v4558;

    // 0x1415762fe: xor r9, rsi
    r9 = t47;

    // 0x141576301: imul r9, rsi
    r9 = t48;

    // 0x141576305: mov rcx, r9
    rcx = v4594;

    // 0x141576308: shr rcx, 0x3c
    rcx = t49;

    // 0x14157630c: mov r8, r9
    r8 = v4594;

    // 0x14157630f: shr r8, 0x20
    r8 = t50;

    // 0x141576313: shr r8, cl
    r8 = t51;

    // 0x141576316: mov r11d, edi
    r11 = t46;

    // 0x141576319: and r11b, dl
    r11 = t52;

    // 0x14157631c: xor r11b, dl
    r11 = t53;

    // 0x14157631f: xor r8, r9
    r8 = t54;

    // 0x141576322: imul r8, rsi
    r8 = t55;

    // 0x141576330: mov r9, rax
    r9 = v4558;

    // 0x141576333: xor r9, rdx
    r9 = t56;

    // 0x141576336: imul r9, rdx
    r9 = t57;

    // 0x14157633a: mov rcx, r9
    rcx = v4661;

    // 0x14157633d: shr rcx, 0x3c
    rcx = t58;

    // 0x141576341: mov rsi, r9
    rsi = v4661;

    // 0x141576344: shr rsi, 0x20
    rsi = t59;

    // 0x141576348: shr rsi, cl
    rsi = t60;

    // 0x14157634b: xor rsi, r9
    rsi = t61;

    // 0x14157634e: imul rsi, rdx
    rsi = t62;

    // 0x141576352: xor r8, rsi
    r8 = t63;

    // 0x14157635f: mov r10, rax
    r10 = v4558;

    // 0x141576362: xor r10, r9
    r10 = t64;

    // 0x141576365: imul r10, r9
    r10 = t65;

    // 0x141576369: mov rcx, r10
    rcx = v4719;

    // 0x14157636c: shr rcx, 0x3c
    rcx = t66;

    // 0x141576370: mov rdx, r10
    rdx = v4719;

    // 0x141576373: shr rdx, 0x20
    rdx = t67;

    // 0x141576377: shr rdx, cl
    rdx = t68;

    // 0x141576384: xor rbx, r8
    rbx = t69;

    // 0x141576387: xor rdx, r10
    rdx = t70;

    // 0x14157638a: imul rdx, r9
    rdx = t71;

    // 0x14157638e: xor rdx, rsi
    rdx = t72;

    // 0x14157639b: xor rax, r8
    rax = t73;

    // 0x14157639e: imul rax, r8
    rax = t74;

    // 0x1415763a2: mov rcx, rax
    rcx = v4784;

    // 0x1415763a5: shr rcx, 0x3c
    rcx = t75;

    // 0x1415763a9: mov r9, rax
    r9 = v4784;

    // 0x1415763ac: shr r9, 0x20
    r9 = t76;

    // 0x1415763b0: shr r9, cl
    r9 = t77;

    // 0x1415763bd: xor rcx, rdx
    rcx = t78;

    // 0x1415763c0: or rcx, rbx
    rcx = t79;

    // 0x1415763c3: xor r9, rax
    r9 = t80;

    // 0x1415763c6: imul r9, r8
    r9 = t81;

    // 0x1415763ca: xor r9, rsi
    r9 = t82;

    // 0x1415763d7: xor rax, r9
    rax = t83;

    // 0x1415763da: or rax, rcx
    rax = t84;

    // 0x1415763dd: not r11b
    r11 = t85;

    // 0x1415763e0: setne al
    rax = t86;

    // 0x1415763e3: and al, r11b
    rax = t87;

    // 0x1415763e6: and dil, al
    rdi = t88;

    // 0x1415763e9: xor dil, al
    rdi = t89;

    // 0x1415763ec: movzx eax, dil
    rax = t90;

    // 0x1415763f0: imul r12d, eax
    r12 = t91;

    // 0x1415763f4: mov rdx, rax
    rdx = v4890;

    // 0x1415763fe: mov rax, qword ptr [rbp - 0xa8]
    rax = v4127;

    // 0x141576405: add eax, r12d
    rax = t92;

    // 0x141576408: add eax, 0xffffaf62
    rax = t93;

    // 0x141576414: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4112;

    // 0x14157642a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2809;

    // 0x141576431: mov r11, qword ptr [rbp - 0x28]
    r11 = v3701;

    // 0x141576445: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4080;

    // 0x141576449: imul rcx, rsi
    rcx = v4962;

    // 0x14157644d: mov r10, qword ptr [rbp - 0x90]
    r10 = v3678;

    // 0x141576457: mov r9, qword ptr [rbp - 0x20]
    r9 = v2856;

    // 0x14157645f: add r14d, 0x30004
    r14 = t94;

    // 0x141576466: imul r14d, edx
    r14 = t95;

    // 0x14157646a: add r14d, -2
    r14 = t96;

    // 0x141576473: mov rdx, r8
    rdx = v4930;

    // 0x141576493: imul rcx, rsi
    rcx = v5041;

    // 0x141576497: mov r8, rsi
    r8 = v4970;

    // 0x1415764a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3116;

    // 0x1415764a8: mov rsi, rdx
    rsi = v5020;

    // 0x1415764d0: mov rdx, r11
    rdx = v4950;

    // 0x1415764d7: imul rax, r8
    rax = v5114;

    // 0x1415764f3: mov r11, rsi
    r11 = v5069;

    // 0x141576506: mov rsi, rdx
    rsi = v5112;

    // 0x141576537: imul rcx, r8
    rcx = v5179;

    // 0x141576546: mov rbx, r11
    rbx = v5156;

    // 0x141576559: mov r11, rsi
    r11 = v5175;

    // 0x141576569: imul rcx, r8
    rcx = v5267;

    // 0x141576590: mov rsi, rdi
    rsi = v4941;

    // 0x1415765a3: imul rcx, r8
    rcx = v5336;

    // 0x1415765ae: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2807;

    // 0x1415765b5: mov rax, qword ptr [rbp - 0x98]
    rax = v3589;

    // 0x1415765e0: imul rcx, r8
    rcx = v5402;

    // 0x14157662f: mov r14, rbx
    r14 = v5244;

    // 0x141576632: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3025;

    // 0x14157667e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2905;

    // 0x141576685: mov r10, qword ptr [rbp - 0x30]
    r10 = v2890;

    // 0x141576689: imul rsi, r10
    rsi = v5575;

    // 0x141576694: imul rcx, r8
    rcx = v5546;

    // 0x1415766ab: add rax, rdx
    rax = v5644;

    // 0x1415766c3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3289;

    // 0x1415766ca: lea rcx, [rsi + rax]
    rcx = t97;

    // 0x1415766d8: and rcx, rdi
    rcx = t98;

    // 0x1415766db: lea rdx, [rsi + rax]
    rdx = t97;

    // 0x1415766df: add rdx, 0xc
    rdx = t99;

    // 0x1415766e3: and rdx, rdi
    rdx = t100;

    // 0x1415766ea: add esi, dword ptr [rbp - 0x10]
    rsi = t101;

    // 0x1415766f4: seta r9b
    r9 = t102;

    // 0x1415766fb: adc r9d, esi
    r9 = t103;

    // 0x1415766fe: shl r9, 0x28
    r9 = t104;

    // 0x141576702: or r9, rdx
    r9 = t105;

    // 0x141576714: mov r15, qword ptr [rbp - 0x38]
    r15 = v3452;

    // 0x141576737: mov rcx, r14
    rcx = v5502;

    // 0x14157673a: sub rcx, r9
    rcx = t106;

    // 0x14157673d: imul rcx, r10
    rcx = v5837;

    // 0x14157678f: mov rdi, r15
    rdi = v5779;

    // 0x141576803: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2809;

    // 0x14157680a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3701;

    // 0x141576828: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3289;

    // 0x14157682f: mov rsi, r9
    rsi = v6208;

    // 0x141576832: xor rsi, rdx
    rsi = t107;

    // 0x141576835: imul rsi, rdx
    rsi = t108;

    // 0x141576839: mov rcx, rsi
    rcx = v6219;

    // 0x14157683c: shr rcx, 0x3c
    rcx = t109;

    // 0x141576840: mov r15, rsi
    r15 = v6219;

    // 0x141576843: shr r15, 0x20
    r15 = t110;

    // 0x141576847: shr r15, cl
    r15 = t111;

    // 0x141576854: mov r8, r9
    r8 = v6208;

    // 0x141576857: mov r10, r9
    r10 = v6208;

    // 0x14157685a: xor r8, rdi
    r8 = t112;

    // 0x14157685d: imul r8, rdi
    r8 = t113;

    // 0x141576861: mov rcx, r8
    rcx = v6261;

    // 0x141576864: shr rcx, 0x3c
    rcx = t114;

    // 0x141576868: mov r9, r8
    r9 = v6261;

    // 0x14157686b: shr r9, 0x20
    r9 = t115;

    // 0x14157686f: shr r9, cl
    r9 = t116;

    // 0x141576872: xor r15, rsi
    r15 = t117;

    // 0x141576875: imul r15, rdx
    r15 = t118;

    // 0x141576879: xor r9, r8
    r9 = t119;

    // 0x14157687c: imul r9, rdi
    r9 = t120;

    // 0x141576880: xor r9, r15
    r9 = t121;

    // 0x14157688d: xor rcx, r9
    rcx = t122;

    // 0x141576890: mov r8, rcx
    r8 = v6321;

    // 0x1415768a4: mov rsi, r10
    rsi = v6252;

    // 0x1415768a7: xor rsi, rdx
    rsi = t123;

    // 0x1415768aa: imul rsi, rdx
    rsi = t124;

    // 0x1415768ae: mov rcx, rsi
    rcx = v6352;

    // 0x1415768b1: shr rcx, 0x3c
    rcx = t125;

    // 0x1415768b5: mov rdi, rsi
    rdi = v6352;

    // 0x1415768b8: shr rdi, 0x20
    rdi = t126;

    // 0x1415768bc: shr rdi, cl
    rdi = t127;

    // 0x1415768bf: xor rdi, rsi
    rdi = t128;

    // 0x1415768c2: imul rdi, rdx
    rdi = t129;

    // 0x1415768c6: xor rdi, r15
    rdi = t130;

    // 0x1415768d3: xor rcx, rdi
    rcx = t131;

    // 0x1415768df: or rcx, r8
    rcx = t132;

    // 0x1415768e2: sete dl
    rdx = t133;

    // 0x1415768ef: mov rdi, r10
    rdi = v6252;

    // 0x1415768f2: mov r9, r10
    r9 = v6252;

    // 0x1415768f5: xor rdi, rsi
    rdi = t134;

    // 0x1415768f8: imul rdi, rsi
    rdi = t135;

    // 0x1415768fc: mov rcx, rdi
    rcx = v6448;

    // 0x1415768ff: shr rcx, 0x3c
    rcx = t136;

    // 0x141576903: mov r8, rdi
    r8 = v6448;

    // 0x141576906: shr r8, 0x20
    r8 = t137;

    // 0x14157690a: shr r8, cl
    r8 = t138;

    // 0x14157690d: xor r8, rdi
    r8 = t139;

    // 0x141576910: imul r8, rsi
    r8 = t140;

    // 0x141576914: xor r8, r15
    r8 = t141;

    // 0x141576924: xor rcx, r8
    rcx = t142;

    // 0x14157692e: sete r10b
    r10 = t143;

    // 0x141576932: and r10d, edx
    r10 = t144;

    // 0x141576946: imul rax, r10
    rax = t145;

    // 0x14157694a: sub rcx, rax
    rcx = t146;

    // 0x14157694d: mov r13, qword ptr [rbp - 0x30]
    r13 = v2890;

    // 0x141576951: imul rcx, r13
    rcx = v6548;

    // 0x141576955: add rcx, rax
    rcx = t147;

    // 0x141576966: mov rdi, rbx
    rdi = v6177;

    // 0x141576997: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5589;

    // 0x1415769a3: mov r8, qword ptr [rbp - 0x68]
    r8 = v3051;

    // 0x1415769b2: mov r12, qword ptr [rbp - 0x20]
    r12 = v2856;

    // 0x1415769b9: sub rax, rcx
    rax = v6633;

    // 0x1415769ca: add rsi, rcx
    rsi = v6679;

    // 0x1415769cd: add rsi, rax
    rsi = v6687;

    // 0x1415769e4: mov rsi, r11
    rsi = v6186;

    // 0x141576a04: mov r11, rbx
    r11 = v6629;

    // 0x141576a1e: add rax, rdx
    rax = v6776;

    // 0x141576a21: imul rcx, r10
    rcx = t148;

    // 0x141576a25: sub rax, rcx
    rax = t149;

    // 0x141576a32: add rdx, rax
    rdx = t150;

    // 0x141576a35: imul rdx, r13
    rdx = v6806;

    // 0x141576a39: add rdx, rcx
    rdx = t151;

    // 0x141576a4a: mov rdx, rdi
    rdx = v6583;

    // 0x141576a8a: imul rsi, r13
    rsi = v6894;

    // 0x141576ac5: mov r11, rcx
    r11 = v6959;

    // 0x141576ad2: mov rsi, r9
    rsi = v6439;

    // 0x141576ad5: xor rsi, rax
    rsi = t152;

    // 0x141576ad8: imul rsi, rax
    rsi = t153;

    // 0x141576adc: mov rcx, rsi
    rcx = v6980;

    // 0x141576adf: shr rcx, 0x3c
    rcx = t154;

    // 0x141576ae3: mov r9, rsi
    r9 = v6980;

    // 0x141576ae6: shr r9, 0x20
    r9 = t155;

    // 0x141576aea: shr r9, cl
    r9 = t156;

    // 0x141576af1: add r11, rdx
    r11 = v6967;

    // 0x141576af8: xor r9, rsi
    r9 = t157;

    // 0x141576afb: imul r9, rax
    r9 = t158;

    // 0x141576aff: xor r9, r15
    r9 = t159;

    // 0x141576b0c: add rdx, r9
    rdx = t160;

    // 0x141576b19: mov r15, qword ptr [rbp - 0x38]
    r15 = v3452;

    // 0x141576b1d: mov rax, r15
    rax = v7062;

    // 0x141576b20: xor rax, r9
    rax = v7060;

    // 0x141576b27: mov rcx, rax
    rcx = v7073;

    // 0x141576b2e: mov rsi, rax
    rsi = v7073;

    // 0x141576b45: mov rbx, r15
    rbx = v7062;

    // 0x141576b48: xor rbx, r11
    rbx = v7109;

    // 0x141576b4f: mov rcx, rbx
    rcx = v7120;

    // 0x141576b56: mov rax, rbx
    rax = v7120;

    // 0x141576b78: mov r11, r15
    r11 = v7062;

    // 0x141576b7b: xor r11, r9
    r11 = v7171;

    // 0x141576b82: mov rcx, r11
    rcx = v7182;

    // 0x141576b89: mov rbx, r11
    rbx = v7182;

    // 0x141576bb7: mov r9, qword ptr [rbp - 0x40]
    r9 = v4080;

    // 0x141576bbb: imul r14, r9
    r14 = v6602;

    // 0x141576bbf: sub r14, qword ptr [rbp - 0x10]
    r14 = t161;

    // 0x141576bc7: imul rdi, r9
    rdi = v6858;

    // 0x141576bcb: sub rdi, qword ptr [rbp - 0x50]
    rdi = t162;

    // 0x141576bf4: mov rbx, r15
    rbx = v7062;

    // 0x141576bf7: xor rbx, r9
    rbx = v7319;

    // 0x141576bfe: mov rcx, rbx
    rcx = v7330;

    // 0x141576c05: mov r11, rbx
    r11 = v7330;

    // 0x141576c37: or eax, r10d
    rax = t144;

    // 0x141576c3e: mov r15, r13
    r15 = v6556;

    // 0x141576c47: imul rdx, rax
    rdx = t163;

    // 0x141576c4b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2809;

    // 0x141576c63: sub rax, rdx
    rax = t164;

    // 0x141576c66: imul rax, rcx
    rax = v7465;

    // 0x141576c74: mov r13, qword ptr [rbp - 0x80]
    r13 = v3012;

    // 0x141576c78: mov r9, r13
    r9 = v7479;

    // 0x141576c7b: xor r9, r8
    r9 = t165;

    // 0x141576c7e: imul r9, r8
    r9 = t166;

    // 0x141576c82: mov rcx, r9
    rcx = v7490;

    // 0x141576c85: shr rcx, 0x3c
    rcx = t167;

    // 0x141576c89: mov rsi, r9
    rsi = v7490;

    // 0x141576c8c: shr rsi, 0x20
    rsi = t168;

    // 0x141576c90: shr rsi, cl
    rsi = t169;

    // 0x141576c93: add rax, rdx
    rax = t170;

    // 0x141576c96: xor rsi, r9
    rsi = t171;

    // 0x141576c99: imul rsi, r8
    rsi = t172;

    // 0x141576ca7: mov r9, r13
    r9 = v7479;

    // 0x141576caa: xor r9, rdx
    r9 = t173;

    // 0x141576cad: imul r9, rdx
    r9 = t174;

    // 0x141576cb1: mov rcx, r9
    rcx = v7549;

    // 0x141576cb4: shr rcx, 0x3c
    rcx = t175;

    // 0x141576cb8: mov r8, r9
    r8 = v7549;

    // 0x141576cbb: shr r8, 0x20
    r8 = t176;

    // 0x141576cbf: shr r8, cl
    r8 = t177;

    // 0x141576cc2: xor r8, r9
    r8 = t178;

    // 0x141576cc5: imul r8, rdx
    r8 = t179;

    // 0x141576cc9: xor rsi, r8
    rsi = t180;

    // 0x141576cd6: xor rdx, rsi
    rdx = t181;

    // 0x141576ce3: mov r10, r13
    r10 = v7479;

    // 0x141576ce6: xor r10, r9
    r10 = t182;

    // 0x141576ce9: imul r10, r9
    r10 = t183;

    // 0x141576ced: mov rcx, r10
    rcx = v7616;

    // 0x141576cf0: shr rcx, 0x3c
    rcx = t184;

    // 0x141576cf4: mov rsi, r10
    rsi = v7616;

    // 0x141576cf7: shr rsi, 0x20
    rsi = t185;

    // 0x141576cfb: shr rsi, cl
    rsi = t186;

    // 0x141576cfe: xor rsi, r10
    rsi = t187;

    // 0x141576d01: imul rsi, r9
    rsi = t188;

    // 0x141576d05: xor rsi, r8
    rsi = t189;

    // 0x141576d12: mov r10, r13
    r10 = v7479;

    // 0x141576d15: xor r10, r9
    r10 = t190;

    // 0x141576d18: imul r10, r9
    r10 = t191;

    // 0x141576d1c: mov rcx, r10
    rcx = v7674;

    // 0x141576d1f: shr rcx, 0x3c
    rcx = t192;

    // 0x141576d23: mov r11, r10
    r11 = v7674;

    // 0x141576d26: shr r11, 0x20
    r11 = t193;

    // 0x141576d2a: shr r11, cl
    r11 = t194;

    // 0x141576d37: xor rcx, rsi
    rcx = t195;

    // 0x141576d3a: or rcx, rdx
    rcx = t196;

    // 0x141576d3d: xor r11, r10
    r11 = t197;

    // 0x141576d40: imul r11, r9
    r11 = t198;

    // 0x141576d44: xor r11, r8
    r11 = t199;

    // 0x141576d51: xor rsi, r11
    rsi = t200;

    // 0x141576d5e: sub rdx, rax
    rdx = t201;

    // 0x141576d6c: or rsi, rcx
    rsi = t202;

    // 0x141576d6f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6562;

    // 0x141576d73: lea rcx, [rbp + rcx - 0x130]
    rcx = t203;

    // 0x141576d88: sete cl
    rcx = t204;

    // 0x141576d8b: and ecx, r15d
    rcx = t205;

    // 0x141576d8e: mov r14, rcx
    r14 = v7802;

    // 0x141576d9f: mov rdi, r13
    rdi = v7479;

    // 0x141576da2: xor rdi, rsi
    rdi = t206;

    // 0x141576da5: imul rdi, rsi
    rdi = t207;

    // 0x141576da9: mov rcx, rdi
    rcx = v7833;

    // 0x141576dac: shr rcx, 0x3c
    rcx = t208;

    // 0x141576db0: mov r9, rdi
    r9 = v7833;

    // 0x141576db3: shr r9, 0x20
    r9 = t209;

    // 0x141576db7: shr r9, cl
    r9 = t210;

    // 0x141576dba: xor r9, rdi
    r9 = t211;

    // 0x141576dbd: imul r9, rsi
    r9 = t212;

    // 0x141576dc1: xor r9, r8
    r9 = t213;

    // 0x141576dc8: mov rcx, r9
    rcx = v7873;

    // 0x141576dcb: sub rcx, rax
    rcx = t214;

    // 0x141576dce: sub rcx, rdx
    rcx = v7893;

    // 0x141576ddb: add rsi, rcx
    rsi = t215;

    // 0x141576de8: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2999;

    // 0x141576def: mov r10, rdi
    r10 = v7921;

    // 0x141576df2: xor r10, r9
    r10 = t216;

    // 0x141576df5: imul r10, r9
    r10 = t217;

    // 0x141576df9: mov rcx, r10
    rcx = v7932;

    // 0x141576dfc: shr rcx, 0x3c
    rcx = t218;

    // 0x141576e00: mov r8, r10
    r8 = v7932;

    // 0x141576e03: shr r8, 0x20
    r8 = t219;

    // 0x141576e07: shr r8, cl
    r8 = t220;

    // 0x141576e14: mov rbx, rdi
    rbx = v7921;

    // 0x141576e17: mov r15, rdi
    r15 = v7921;

    // 0x141576e1a: xor rbx, r11
    rbx = t221;

    // 0x141576e1d: imul rbx, r11
    rbx = t222;

    // 0x141576e21: mov rcx, rbx
    rcx = v7974;

    // 0x141576e24: shr rcx, 0x3c
    rcx = t223;

    // 0x141576e28: mov rdi, rbx
    rdi = v7974;

    // 0x141576e2b: shr rdi, 0x20
    rdi = t224;

    // 0x141576e2f: shr rdi, cl
    rdi = t225;

    // 0x141576e32: xor r8, r10
    r8 = t226;

    // 0x141576e35: imul r8, r9
    r8 = t227;

    // 0x141576e39: xor rdi, rbx
    rdi = t228;

    // 0x141576e3c: imul rdi, r11
    rdi = t229;

    // 0x141576e40: xor r8, rdi
    r8 = t230;

    // 0x141576e4d: xor rcx, r8
    rcx = t231;

    // 0x141576e50: mov r11, rcx
    r11 = v8034;

    // 0x141576e64: mov r9, r15
    r9 = v7965;

    // 0x141576e67: xor r9, r8
    r9 = t232;

    // 0x141576e6a: imul r9, r8
    r9 = t233;

    // 0x141576e6e: mov rcx, r9
    rcx = v8065;

    // 0x141576e71: shr rcx, 0x3c
    rcx = t234;

    // 0x141576e75: mov r10, r9
    r10 = v8065;

    // 0x141576e78: shr r10, 0x20
    r10 = t235;

    // 0x141576e7c: shr r10, cl
    r10 = t236;

    // 0x141576e7f: xor r10, r9
    r10 = t237;

    // 0x141576e82: imul r10, r8
    r10 = t238;

    // 0x141576e86: xor r10, rdi
    r10 = t239;

    // 0x141576e93: xor rcx, r10
    rcx = t240;

    // 0x141576e96: mov rbx, rcx
    rbx = v8114;

    // 0x141576ea7: mov r9, r15
    r9 = v7965;

    // 0x141576eaa: xor r9, r8
    r9 = t241;

    // 0x141576ead: imul r9, r8
    r9 = t242;

    // 0x141576eb1: mov rcx, r9
    rcx = v8145;

    // 0x141576eb4: shr rcx, 0x3c
    rcx = t243;

    // 0x141576eb8: mov r10, r9
    r10 = v8145;

    // 0x141576ebb: shr r10, 0x20
    r10 = t244;

    // 0x141576ebf: shr r10, cl
    r10 = t245;

    // 0x141576ec2: xor r10, r9
    r10 = t246;

    // 0x141576ec5: imul r10, r8
    r10 = t247;

    // 0x141576ec9: xor r10, rdi
    r10 = t248;

    // 0x141576ed6: xor rcx, r10
    rcx = t249;

    // 0x141576ed9: mov r10, rcx
    r10 = v8194;

    // 0x141576ee3: imul rsi, r14
    rsi = t250;

    // 0x141576ee7: lea r9, [rdx + rsi]
    r9 = v8214;

    // 0x141576eeb: add r9, rax
    r9 = t251;

    // 0x141576eee: mov r13, r12
    r13 = v7441;

    // 0x141576ef7: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x141576efe: add r8, r9
    r8 = t252;

    // 0x141576f01: neg r9
    r9 = t253;

    // 0x141576f0f: add r8, r9
    r8 = v8241;

    // 0x141576f12: mov rcx, rbx
    rcx = v8121;

    // 0x141576f15: or rcx, r11
    rcx = t254;

    // 0x141576f1b: or rcx, r10
    rcx = t255;

    // 0x141576f1e: sete r14b
    r14 = t256;

    // 0x141576f2c: mov rbx, r15
    rbx = v7965;

    // 0x141576f2f: xor rbx, r10
    rbx = t257;

    // 0x141576f32: imul rbx, r10
    rbx = t258;

    // 0x141576f36: mov rcx, rbx
    rcx = v8318;

    // 0x141576f39: shr rcx, 0x3c
    rcx = t259;

    // 0x141576f3d: mov r15, rbx
    r15 = v8318;

    // 0x141576f40: shr r15, 0x20
    r15 = t260;

    // 0x141576f44: shr r15, cl
    r15 = t261;

    // 0x141576f51: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3064;

    // 0x141576f58: mov r12, qword ptr [rbp - 0x158]
    r12 = v6695;

    // 0x141576f63: xor r15, rbx
    r15 = t262;

    // 0x141576f66: imul r15, r10
    r15 = t263;

    // 0x141576f6a: xor r15, rdi
    r15 = t264;

    // 0x141576f74: mov rcx, r15
    rcx = v8375;

    // 0x141576f77: sub rcx, rax
    rcx = t265;

    // 0x141576f7a: sub rcx, rdx
    rcx = v8395;

    // 0x141576f7d: sub rcx, rsi
    rcx = t266;

    // 0x141576f80: sub rcx, r9
    rcx = v8411;

    // 0x141576f8d: add rdi, rcx
    rdi = t267;

    // 0x141576f9a: mov r11, qword ptr [rbp - 0x88]
    r11 = v3625;

    // 0x141576fa1: xor r11, r10
    r11 = v8437;

    // 0x141576fa8: mov rcx, r11
    rcx = v8448;

    // 0x141576faf: mov rbx, r11
    rbx = v8448;

    // 0x141576fc7: sub rbx, rax
    rbx = t268;

    // 0x141576fca: sub rbx, rdx
    rbx = v8495;

    // 0x141576fcd: sub rbx, rsi
    rbx = t269;

    // 0x141576fd0: sub rbx, r9
    rbx = v8511;

    // 0x141576fd3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2856;

    // 0x141576fde: mov r10, r14
    r10 = v8529;

    // 0x141576fe8: add r8, rdi
    r8 = v8274;

    // 0x141576feb: sub rbx, rdi
    rbx = v8519;

    // 0x141576ff8: add rax, rbx
    rax = t270;

    // 0x141576ffb: mov r15, qword ptr [rbp - 0x40]
    r15 = v4080;

    // 0x141577006: mov r12, r15
    r12 = v8581;

    // 0x141577009: add rax, r8
    rax = v8553;

    // 0x141577016: mov r14, r13
    r14 = v8228;

    // 0x14157701f: mov r15, qword ptr [rbp - 0x180]
    r15 = v5666;

    // 0x141577026: mov rdx, r15
    rdx = v8632;

    // 0x14157702c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7408;

    // 0x141577030: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7445;

    // 0x141577034: or rcx, rdi
    rcx = t271;

    // 0x141577037: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t272;

    // 0x14157703f: add rdx, qword ptr [rbp - 0xc8]
    rdx = t273;

    // 0x141577050: sub rsi, rcx
    rsi = t274;

    // 0x141577053: sub rdx, rcx
    rdx = t275;

    // 0x141577056: add rcx, qword ptr [rbp - 0xd0]
    rcx = t276;

    // 0x14157705d: mov r9, qword ptr [rbp - 0x30]
    r9 = v7802;

    // 0x141577061: mov r11, r9
    r11 = v8692;

    // 0x141577064: mov r8, qword ptr [rbp - 0x28]
    r8 = v7756;

    // 0x141577068: or r11, r8
    r11 = v8694;

    // 0x141577072: mov rax, qword ptr [rbp - 0x18]
    rax = v8257;

    // 0x141577076: or rax, r10
    rax = v8540;

    // 0x141577079: or r11, rax
    r11 = v8698;

    // 0x141577083: imul rsi, r11
    rsi = t277;

    // 0x141577087: sub rdx, rsi
    rdx = t278;

    // 0x14157708a: add rcx, rsi
    rcx = t279;

    // 0x141577097: add rsi, rcx
    rsi = t280;

    // 0x14157709e: add rsi, rdx
    rsi = v8765;

    // 0x1415770a8: mov r11, rdi
    r11 = v8645;

    // 0x1415770ab: or r11, r8
    r11 = v8796;

    // 0x1415770b0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7379;

    // 0x1415770c1: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6504;

    // 0x1415770c8: or rsi, qword ptr [rbp - 0x170]
    rsi = t281;

    // 0x1415770d1: or rsi, qword ptr [rbp - 0x178]
    rsi = t282;

    // 0x1415770d8: setne dl
    rdx = t283;

    // 0x1415770db: and edx, ecx
    rdx = t284;

    // 0x1415770dd: or r11, r9
    r11 = t285;

    // 0x1415770e0: or rax, r11
    rax = v8856;

    // 0x1415770e3: or rax, rdx
    rax = t286;

    // 0x1415770f0: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2999;

    // 0x1415770f7: and rdx, rdi
    rdx = t287;

    // 0x1415770fa: add rdx, rdx
    rdx = t288;

    // 0x141577107: add rcx, rdi
    rcx = t289;

    // 0x14157710a: mov rsi, rcx
    rsi = v8898;

    // 0x14157710d: sub rcx, rdx
    rcx = t290;

    // 0x141577110: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3268;

    // 0x141577117: imul r8, rax
    r8 = t291;

    // 0x14157711b: mov rdx, rdi
    rdx = v8879;

    // 0x141577128: and rdx, rbx
    rdx = t292;

    // 0x14157712b: and rsi, rbx
    rsi = t293;

    // 0x14157712e: mov r10, rdi
    r10 = v8879;

    // 0x141577131: shr r10, 0x2a
    r10 = t294;

    // 0x141577135: mov r9, rdi
    r9 = v8879;

    // 0x141577138: shr r9, 0x29
    r9 = t295;

    // 0x14157713c: and r9d, 0x275513
    r9 = t296;

    // 0x141577146: adc r10d, 0
    r10 = t297;

    // 0x14157714a: and rcx, rbx
    rcx = t298;

    // 0x141577150: sbb r10d, r9d
    r10 = t299;

    // 0x141577153: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6818;

    // 0x141577157: add rdx, rbp
    rdx = t300;

    // 0x14157715a: add rdx, -0x130
    rdx = t301;

    // 0x141577161: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7013;

    // 0x141577165: mov r9, qword ptr [rbp - 0x160]
    r9 = v7277;

    // 0x141577170: add r10d, 0x13aa89
    r10 = t302;

    // 0x141577177: shl r10, 0x2a
    r10 = t303;

    // 0x14157717b: or r10, rcx
    r10 = t304;

    // 0x14157717e: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3249;

    // 0x141577185: add rdx, r10
    rdx = t305;

    // 0x141577188: mov rcx, r8
    rcx = v8918;

    // 0x14157718b: sub rdx, r8
    rdx = t306;

    // 0x14157718e: add rcx, qword ptr [rbp - 0x1b0]
    rcx = t307;

    // 0x14157719f: add r13, rcx
    r13 = t308;

    // 0x1415771a6: add r13, rdx
    r13 = v9093;

    // 0x1415771a9: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v2942;

    // 0x1415771b0: sub r10, rcx
    r10 = t309;

    // 0x1415771bb: add r10, rcx
    r10 = v9113;

    // 0x1415771be: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3038;

    // 0x1415771c5: sub r8, rdi
    r8 = t310;

    // 0x1415771c8: imul r8, rax
    r8 = t311;

    // 0x1415771cc: mov r9, r15
    r9 = v8632;

    // 0x1415771cf: mov rax, r15
    rax = v8632;

    // 0x1415771f5: sub r9, rdi
    r9 = t312;

    // 0x1415771f8: lea rax, [r8 + rdi]
    rax = t313;

    // 0x1415771fc: sub r9, r8
    r9 = t314;

    // 0x141577206: add r9, rsi
    r9 = t315;

    // 0x141577209: mov rbx, r9
    rbx = v9270;

    // 0x141577215: mov r15, qword ptr [rbp - 0x188]
    r15 = v5775;

    // 0x141577225: add rbx, rax
    rbx = v9245;

    // 0x141577240: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3289;

    // 0x141577247: mov rax, r9
    rax = v9328;

    // 0x14157724a: xor rax, rdi
    rax = t316;

    // 0x14157724d: imul rax, rdi
    rax = t317;

    // 0x141577251: mov rcx, rax
    rcx = v9339;

    // 0x141577254: shr rcx, 0x3c
    rcx = t318;

    // 0x141577258: mov rdx, rax
    rdx = v9339;

    // 0x14157725b: shr rdx, 0x20
    rdx = t319;

    // 0x14157725f: shr rdx, cl
    rdx = t320;

    // 0x141577270: xor eax, edx
    rax = t321;

    // 0x141577272: imul edi, eax
    rdi = t322;

    // 0x14157727f: xor r9, rax
    r9 = t323;

    // 0x141577282: imul r9, rax
    r9 = t324;

    // 0x141577286: mov rcx, r9
    rcx = v9396;

    // 0x141577289: shr rcx, 0x3c
    rcx = t325;

    // 0x14157728d: mov rdx, r9
    rdx = v9396;

    // 0x141577290: shr rdx, 0x20
    rdx = t326;

    // 0x141577294: shr rdx, cl
    rdx = t327;

    // 0x141577297: xor r9d, edx
    r9 = t328;

    // 0x14157729a: imul eax, r9d
    rax = t329;

    // 0x14157729e: xor eax, edi
    rax = t330;

    // 0x1415772a0: xor al, 0x13
    rax = t331;

    // 0x1415772a2: add al, 0xa
    rax = t332;

    // 0x1415772a4: mov ecx, eax
    rcx = t333;

    // 0x1415772a9: add r15, r8
    r15 = v9370;

    // 0x1415772ac: mov r9, qword ptr [rbp - 0x38]
    r9 = v7408;

    // 0x1415772b4: sub r8, r15
    r8 = v9370;

    // 0x1415772b7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3051;

    // 0x1415772c3: sub rcx, r11
    rcx = v9495;

    // 0x1415772d0: add rax, rcx
    rax = v9509;

    // 0x1415772e6: add rdx, r8
    rdx = v9485;

    // 0x1415772e9: sub rdx, r11
    rdx = v9529;

    // 0x1415772ec: sub rdx, rax
    rdx = v9537;

    // 0x1415772f9: add rcx, rdx
    rcx = v9553;

    // 0x141577309: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4227;

    // 0x141577310: sub rdi, rdx
    rdi = t334;

    // 0x14157731d: add rsi, rdi
    rsi = t335;

    // 0x141577320: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4532;

    // 0x141577324: shl rdi, 0x2a
    rdi = t336;

    // 0x141577328: add rsi, rdi
    rsi = t337;

    // 0x14157732b: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4890;

    // 0x141577332: imul rdi, rsi
    rdi = t338;

    // 0x141577336: add rdx, r8
    rdx = v9565;

    // 0x141577343: add rsi, rdi
    rsi = t339;

    // 0x141577346: mov r14, qword ptr [rbp - 0x88]
    r14 = v8529;

    // 0x141577351: sub rdx, r11
    rdx = v9615;

    // 0x141577354: sub rdx, rax
    rdx = v9639;

    // 0x141577357: sub rdx, rcx
    rdx = v9647;

    // 0x14157735a: add rsi, rdx
    rsi = t340;

    // 0x14157735d: add r11, r12
    r11 = v9322;

    // 0x141577360: add r11, r15
    r11 = v9481;

    // 0x141577363: add r11, rax
    r11 = v9525;

    // 0x141577366: add r11, rcx
    r11 = v9635;

    // 0x141577369: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8592;

    // 0x141577371: add r11, rsi
    r11 = v9705;

    // 0x141577374: mov rax, qword ptr [rbp - 0x138]
    rax = v8194;

    // 0x14157737b: or rax, qword ptr [rbp - 0x140]
    rax = t341;

    // 0x141577382: or rax, qword ptr [rbp - 0x80]
    rax = t342;

    // 0x141577386: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x14157738d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8594;

    // 0x141577398: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8777;

    // 0x1415773be: setne al
    rax = t343;

    // 0x1415773c1: or al, byte ptr [rbp - 1]
    rax = t344;

    // 0x1415773c4: movzx eax, al
    rax = t345;

    // 0x1415773c7: mov rbx, rdx
    rbx = v9703;

    // 0x1415773ca: or rax, rdx
    rax = v9816;

    // 0x1415773d7: imul rcx, rax
    rcx = t346;

    // 0x1415773e5: add rdx, rcx
    rdx = t347;

    // 0x1415773f8: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3090;

    // 0x1415773ff: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5198;

    // 0x141577406: sub rdx, rcx
    rdx = t348;

    // 0x14157740d: add rdx, rcx
    rdx = v9858;

    // 0x141577422: imul rcx, rax
    rcx = t349;

    // 0x141577430: add rax, rcx
    rax = t350;

    // 0x141577443: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5093;

    // 0x141577451: mov rax, qword ptr [rbp - 0xe8]
    rax = v3116;

    // 0x141577458: sub rcx, rax
    rcx = t351;

    // 0x14157745f: add rcx, rax
    rcx = v9934;

    // 0x14157746a: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3142;

    // 0x141577471: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5437;

    // 0x141577478: sub rsi, rdx
    rsi = v9969;

    // 0x14157747b: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3129;

    // 0x141577482: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5458;

    // 0x141577489: sbb rdi, rcx
    rdi = v9981;

    // 0x1415774ac: add rsi, rdx
    rsi = v9967;

    // 0x1415774d0: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3155;

    // 0x1415774d7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7784;

    // 0x1415774db: sub rdi, r8
    rdi = t352;

    // 0x1415774e8: mov rsi, r9
    rsi = v9479;

    // 0x1415774eb: imul rax, r9
    rax = t353;

    // 0x1415774f9: imul rdx, r9
    rdx = t354;

    // 0x1415774fd: mov r9, rdi
    r9 = v10075;

    // 0x141577500: imul rsi, rdi
    rsi = t355;

    // 0x141577504: sub rcx, r8
    rcx = t356;

    // 0x141577507: sub rcx, rsi
    rcx = t357;

    // 0x141577514: add rdi, rcx
    rdi = t358;

    // 0x141577517: mov r11, qword ptr [rbp - 0x48]
    r11 = v7445;

    // 0x14157751b: imul rdi, r11
    rdi = v10121;

    // 0x14157751f: add rdi, rsi
    rdi = t359;

    // 0x141577522: mov rcx, r8
    rcx = v10071;

    // 0x141577525: add rcx, rdi
    rcx = t360;

    // 0x141577528: mov rsi, r9
    rsi = v10097;

    // 0x14157752b: sub rsi, rdi
    rsi = t361;

    // 0x14157752e: neg rdi
    rdi = t362;

    // 0x141577531: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t363;

    // 0x141577539: add rcx, rdi
    rcx = t364;

    // 0x14157753c: sub rsi, rdi
    rsi = t365;

    // 0x141577543: add rsi, rcx
    rsi = v10175;

    // 0x141577558: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7756;

    // 0x141577578: add rdi, rsi
    rdi = v10228;

    // 0x14157757b: add rdi, qword ptr [rbp - 0x10]
    rdi = t366;

    // 0x14157757f: imul rdi, qword ptr [rbp - 0x30]
    rdi = t367;

    // 0x141577584: sub rsi, rdi
    rsi = t368;

    // 0x141577591: add r8, rsi
    r8 = t369;

    // 0x141577594: add rsi, qword ptr [rbp - 0xb8]
    rsi = t370;

    // 0x14157759b: mov r10, qword ptr [rbp - 0x18]
    r10 = v8257;

    // 0x1415775a3: sub rsi, r8
    rsi = v10268;

    // 0x1415775b0: add r9, rsi
    r9 = t371;

    // 0x1415775b3: add rcx, qword ptr [rbp - 0x118]
    rcx = v2792;

    // 0x1415775ba: add rcx, rdi
    rcx = t372;

    // 0x1415775bd: add rcx, r8
    rcx = v10308;

    // 0x1415775ca: add rsi, rcx
    rsi = t373;

    // 0x1415775d1: add rsi, r9
    rsi = v10326;

    // 0x1415775e6: add rcx, rdx
    rcx = t374;

    // 0x1415775e9: imul rcx, r11
    rcx = v10359;

    // 0x1415775ed: sub rdx, rcx
    rdx = t375;

    // 0x1415775fa: add rsi, rdx
    rsi = t376;

    // 0x1415775fd: imul rsi, qword ptr [rbp - 0xd0]
    rsi = t377;

    // 0x141577605: sub rdx, rsi
    rdx = t378;

    // 0x141577608: mov rdi, r10
    rdi = v10276;

    // 0x14157760f: sub rdx, rdi
    rdx = v10393;

    // 0x141577612: mov r9, rdi
    r9 = v10403;

    // 0x14157761f: add rdi, rdx
    rdi = t379;

    // 0x141577626: sub rdx, rdi
    rdx = v10407;

    // 0x141577633: add r8, rdx
    r8 = t380;

    // 0x14157763a: add rax, qword ptr [rbp - 0xf0]
    rax = t381;

    // 0x141577641: add rax, rcx
    rax = t382;

    // 0x141577644: add rax, rsi
    rax = t383;

    // 0x141577647: add rax, r9
    rax = v10469;

    // 0x14157764a: add rax, rdi
    rax = v10477;

    // 0x14157764d: add rax, r8
    rax = v10485;

    // 0x14157765a: add rcx, rax
    rcx = t384;

    // 0x14157765d: add rcx, r15
    rcx = t385;

    // 0x141577667: pop rbp
    rbp = v2057;

    // 0x1404876a4: mov rsp, r12
    rsp = v9733;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9105;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9138;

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
    r9 = v9312;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9709;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9843;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9874;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9909;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9948;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10195;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10601;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10545;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10545;

    // 0x1401b0898: imul rdx, rax
    rdx = t386;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10675;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t387;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10675;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t388;

    // 0x1401b08aa: shr rbx, cl
    rbx = t389;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t390;

    // 0x1401b08b0: imul rbx, rax
    rbx = t391;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t392;

    // 0x1401b08c1: imul rax, rbx
    rax = t393;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t394;

    // 0x1401b08d2: xor rcx, rax
    rcx = t395;

    // 0x1401b08df: imul rax, rbx
    rax = t396;

    // 0x1401b08ed: xor r8, rax
    r8 = t397;

    // 0x1401b08fa: imul rax, rbx
    rax = t398;

    // 0x1401b0905: sub r9, rax
    r9 = t399;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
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
    *(uint8_t*)0x7fff001fee77 = t407;
    *(uint8_t*)0x7fff001fee76 = t408;
    *(uint8_t*)0x7fff001fee75 = t409;
    *(uint8_t*)0x7fff001fee74 = t410;
    *(uint8_t*)0x7fff001fee73 = t411;
    *(uint8_t*)0x7fff001fee72 = t412;
    *(uint8_t*)0x7fff001fee71 = t413;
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
    *(uint8_t*)0x7fff001fee97 = t414;
    *(uint8_t*)0x7fff001fee96 = t415;
    *(uint8_t*)0x7fff001fee95 = t416;
    *(uint8_t*)0x7fff001fee94 = t417;
    *(uint8_t*)0x7fff001fee93 = t418;
    *(uint8_t*)0x7fff001fee92 = t419;
    *(uint8_t*)0x7fff001fee91 = t420;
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
    *(uint8_t*)0x7fff001feecf = t421;
    *(uint8_t*)0x7fff001feece = t422;
    *(uint8_t*)0x7fff001feecd = t423;
    *(uint8_t*)0x7fff001feecc = t424;
    *(uint8_t*)0x7fff001feecb = t425;
    *(uint8_t*)0x7fff001feeca = t426;
    *(uint8_t*)0x7fff001feec9 = t427;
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
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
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
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t442;
    *(uint8_t*)0x7fff001fef3e = t443;
    *(uint8_t*)0x7fff001fef3d = t444;
    *(uint8_t*)0x7fff001fef3c = t445;
    *(uint8_t*)0x7fff001fef3b = t446;
    *(uint8_t*)0x7fff001fef3a = t447;
    *(uint8_t*)0x7fff001fef39 = t448;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t449;
    *(uint8_t*)0x7fff001fef46 = t450;
    *(uint8_t*)0x7fff001fef45 = t451;
    *(uint8_t*)0x7fff001fef44 = t452;
    *(uint8_t*)0x7fff001fef43 = t453;
    *(uint8_t*)0x7fff001fef42 = t454;
    *(uint8_t*)0x7fff001fef41 = t455;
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
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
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
    *(uint8_t*)0x7fff001fef97 = t463;
    *(uint8_t*)0x7fff001fef96 = t464;
    *(uint8_t*)0x7fff001fef95 = t465;
    *(uint8_t*)0x7fff001fef94 = t466;
    *(uint8_t*)0x7fff001fef93 = t467;
    *(uint8_t*)0x7fff001fef92 = t468;
    *(uint8_t*)0x7fff001fef91 = t469;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t470;
    *(uint8_t*)0x7fff001fef9e = t471;
    *(uint8_t*)0x7fff001fef9d = t472;
    *(uint8_t*)0x7fff001fef9c = t473;
    *(uint8_t*)0x7fff001fef9b = t474;
    *(uint8_t*)0x7fff001fef9a = t475;
    *(uint8_t*)0x7fff001fef99 = t476;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t477;
    *(uint8_t*)0x7fff001fefb6 = t478;
    *(uint8_t*)0x7fff001fefb5 = t479;
    *(uint8_t*)0x7fff001fefb4 = t480;
    *(uint8_t*)0x7fff001fefb3 = t481;
    *(uint8_t*)0x7fff001fefb2 = t482;
    *(uint8_t*)0x7fff001fefb1 = t483;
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

    // 0x140494bde: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141094d18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141094d29: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141575d2d: push rbp
    *(uint8_t*)0x7fff001fee37 = t456;
    *(uint8_t*)0x7fff001fee36 = t457;
    *(uint8_t*)0x7fff001fee35 = t458;
    *(uint8_t*)0x7fff001fee34 = t459;
    *(uint8_t*)0x7fff001fee33 = t460;
    *(uint8_t*)0x7fff001fee32 = t461;
    *(uint8_t*)0x7fff001fee31 = t462;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141575d3c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd3;
    *(uint8_t*)0x7fff001fed1e = 0x3a;
    *(uint8_t*)0x7fff001fed1d = 0x88;
    *(uint8_t*)0x7fff001fed1c = 0xed;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0xd8;
    *(uint8_t*)0x7fff001fed19 = 0xab;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141575d62: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfca70410a0dd85a7;

    // 0x141575d65: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141575d73: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3607df9f3c9c75c1;

    // 0x141575d86: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfca70410a0dd85a8;

    // 0x141575d8f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x141575d9f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3607df9f3c9c75c2;

    // 0x141575dc2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x141575ddb: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v2942;

    // 0x141575de9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2890;

    // 0x141575df0: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x141575dff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t484;
    *(uint8_t*)0x7fff001fed2e = t485;
    *(uint8_t*)0x7fff001fed2d = t486;
    *(uint8_t*)0x7fff001fed2c = t487;
    *(uint8_t*)0x7fff001fed2b = t488;
    *(uint8_t*)0x7fff001fed2a = t489;
    *(uint8_t*)0x7fff001fed29 = t490;
    *(uint64_t*)0x7fff001fed28 = v2999;

    // 0x141575e0e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t491;
    *(uint8_t*)0x7fff001fedb6 = t492;
    *(uint8_t*)0x7fff001fedb5 = t493;
    *(uint8_t*)0x7fff001fedb4 = t494;
    *(uint8_t*)0x7fff001fedb3 = t495;
    *(uint8_t*)0x7fff001fedb2 = t496;
    *(uint8_t*)0x7fff001fedb1 = t497;
    *(uint64_t*)0x7fff001fedb0 = v3012;

    // 0x141575e1a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3025;

    // 0x141575e29: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t498;
    *(uint8_t*)0x7fff001fec7e = t499;
    *(uint8_t*)0x7fff001fec7d = t500;
    *(uint8_t*)0x7fff001fec7c = t501;
    *(uint8_t*)0x7fff001fec7b = t502;
    *(uint8_t*)0x7fff001fec7a = t503;
    *(uint8_t*)0x7fff001fec79 = t504;
    *(uint64_t*)0x7fff001fec78 = v3038;

    // 0x141575e38: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3051;

    // 0x141575e44: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v3064;

    // 0x141575e53: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3077;

    // 0x141575e62: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t512;
    *(uint8_t*)0x7fff001fec66 = t513;
    *(uint8_t*)0x7fff001fec65 = t514;
    *(uint8_t*)0x7fff001fec64 = t515;
    *(uint8_t*)0x7fff001fec63 = t516;
    *(uint8_t*)0x7fff001fec62 = t517;
    *(uint8_t*)0x7fff001fec61 = t518;
    *(uint64_t*)0x7fff001fec60 = v3090;

    // 0x141575e71: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3103;

    // 0x141575e80: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t519;
    *(uint8_t*)0x7fff001fed4e = t520;
    *(uint8_t*)0x7fff001fed4d = t521;
    *(uint8_t*)0x7fff001fed4c = t522;
    *(uint8_t*)0x7fff001fed4b = t523;
    *(uint8_t*)0x7fff001fed4a = t524;
    *(uint8_t*)0x7fff001fed49 = t525;
    *(uint64_t*)0x7fff001fed48 = v3116;

    // 0x141575e8f: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3129;

    // 0x141575e9e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3142;

    // 0x141575ead: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t526;
    *(uint8_t*)0x7fff001fec46 = t527;
    *(uint8_t*)0x7fff001fec45 = t528;
    *(uint8_t*)0x7fff001fec44 = t529;
    *(uint8_t*)0x7fff001fec43 = t530;
    *(uint8_t*)0x7fff001fec42 = t531;
    *(uint8_t*)0x7fff001fec41 = t532;
    *(uint64_t*)0x7fff001fec40 = v3155;

    // 0x141575ed9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t533;
    *(uint8_t*)0x7fff001fed66 = t534;
    *(uint8_t*)0x7fff001fed65 = t535;
    *(uint8_t*)0x7fff001fed64 = t536;
    *(uint8_t*)0x7fff001fed63 = t537;
    *(uint8_t*)0x7fff001fed62 = t538;
    *(uint8_t*)0x7fff001fed61 = t539;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141575ee3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t540;
    *(uint8_t*)0x7fff001fed6e = t541;
    *(uint8_t*)0x7fff001fed6d = t542;
    *(uint8_t*)0x7fff001fed6c = t543;
    *(uint8_t*)0x7fff001fed6b = t544;
    *(uint8_t*)0x7fff001fed6a = t545;
    *(uint8_t*)0x7fff001fed69 = t546;
    *(uint64_t*)0x7fff001fed68 = v3189;

    // 0x141575eed: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t547;
    *(uint8_t*)0x7fff001fed76 = t548;
    *(uint8_t*)0x7fff001fed75 = t549;
    *(uint8_t*)0x7fff001fed74 = t550;
    *(uint8_t*)0x7fff001fed73 = t551;
    *(uint8_t*)0x7fff001fed72 = t552;
    *(uint8_t*)0x7fff001fed71 = t553;
    *(uint64_t*)0x7fff001fed70 = v3208;

    // 0x141575f01: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x52;
    *(uint8_t*)0x7fff001fec86 = 0x69;
    *(uint8_t*)0x7fff001fec85 = 0xa6;
    *(uint8_t*)0x7fff001fec84 = 0x32;
    *(uint8_t*)0x7fff001fec83 = 0x84;
    *(uint8_t*)0x7fff001fec82 = 0x57;
    *(uint8_t*)0x7fff001fec81 = 0x8a;
    *(uint64_t*)0x7fff001fec80 = v3229;

    // 0x141575f15: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x4e;
    *(uint8_t*)0x7fff001fec8e = 0xf1;
    *(uint8_t*)0x7fff001fec8d = 0xd0;
    *(uint8_t*)0x7fff001fec8c = 0x58;
    *(uint8_t*)0x7fff001fec8b = 0xc7;
    *(uint8_t*)0x7fff001fec8a = 0x8e;
    *(uint8_t*)0x7fff001fec89 = 0x58;
    *(uint64_t*)0x7fff001fec88 = v3249;

    // 0x141575f1f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t554;
    *(uint8_t*)0x7fff001fec96 = t555;
    *(uint8_t*)0x7fff001fec95 = t556;
    *(uint8_t*)0x7fff001fec94 = t557;
    *(uint8_t*)0x7fff001fec93 = t558;
    *(uint8_t*)0x7fff001fec92 = t559;
    *(uint8_t*)0x7fff001fec91 = t560;
    *(uint64_t*)0x7fff001fec90 = v3268;

    // 0x141575f34: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t561;
    *(uint8_t*)0x7fff001fed5e = t562;
    *(uint8_t*)0x7fff001fed5d = t563;
    *(uint8_t*)0x7fff001fed5c = t564;
    *(uint8_t*)0x7fff001fed5b = t565;
    *(uint8_t*)0x7fff001fed5a = t566;
    *(uint8_t*)0x7fff001fed59 = t567;
    *(uint64_t*)0x7fff001fed58 = v3289;

    // 0x141575f4e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v3308;

    // 0x141575f6f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v3363;

    // 0x141575f73: add eax, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141575f77: cmp r9, rcx
    *(bytes<0>*)<sym> = t583;

    // 0x141575f7e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x141575f81: adc esi, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141575f98: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3452;

    // 0x141575fc4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3486;

    // 0x141575fe7: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x2b;
    *(uint8_t*)0x7fff001feddd = 0x72;
    *(uint8_t*)0x7fff001feddc = 0x5d;
    *(uint8_t*)0x7fff001feddb = 0x71;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0xa9;
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x141576023: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3589;

    // 0x141576070: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3678;

    // 0x141576080: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3701;

    // 0x141576096: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157609e: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x1415760d3: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3722;

    // 0x1415760e6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415760ee: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x1;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141576135: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157613d: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x14157614d: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3625;

    // 0x1415761b5: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4080;

    // 0x1415761c9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4112;

    // 0x1415761da: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4127;

    // 0x14157622d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t586;
    *(uint8_t*)0x7fff001fed26 = t587;
    *(uint8_t*)0x7fff001fed25 = t588;
    *(uint8_t*)0x7fff001fed24 = t589;
    *(uint8_t*)0x7fff001fed23 = t590;
    *(uint8_t*)0x7fff001fed22 = t591;
    *(uint8_t*)0x7fff001fed21 = t592;
    *(uint64_t*)0x7fff001fed20 = v4227;

    // 0x141576234: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x14157623b: mov r12d, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x14157623e: sub r12d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x141576241: add r12d, 0x509e
    *(bytes<0>*)<sym> = t595;

    // 0x14157626e: cmp r8, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x14157628b: add eax, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x141576294: cmp r9, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x141576297: adc eax, edx
    *(bytes<0>*)<sym> = t599;

    // 0x141576299: cmp r8, 1
    *(bytes<0>*)<sym> = 0x3fffffffffd;

    // 0x14157629d: adc eax, -1
    *(bytes<0>*)<sym> = t600;

    // 0x1415762ae: cmp rsi, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x1415762b3: adc edx, 0
    *(bytes<0>*)<sym> = t602;

    // 0x1415762b6: shr edx, 0x15
    *(bytes<0>*)<sym> = t603;

    // 0x1415762b9: and edx, 1
    *(bytes<0>*)<sym> = t604;

    // 0x1415762c4: cmp r15, rdi
    *(bytes<0>*)<sym> = t605;

    // 0x1415762c7: adc ecx, 0
    *(bytes<0>*)<sym> = t606;

    // 0x1415762ca: cmp rdi, 1
    *(bytes<0>*)<sym> = t607;

    // 0x1415762ce: adc ecx, -1
    *(bytes<0>*)<sym> = t608;

    // 0x1415762d1: sub ecx, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x1415762d4: cmp qword ptr [rbp - 0x110], r13
    *(bytes<0>*)<sym> = t610;

    // 0x1415762db: adc ecx, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x1415762de: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t612;
    *(uint8_t*)0x7fff001fedd6 = t613;
    *(uint8_t*)0x7fff001fedd5 = t614;
    *(uint8_t*)0x7fff001fedd4 = t615;
    *(uint8_t*)0x7fff001fedd3 = t616;
    *(uint8_t*)0x7fff001fedd2 = t617;
    *(uint8_t*)0x7fff001fedd1 = t618;
    *(uint64_t*)0x7fff001fedd0 = v4532;

    // 0x1415762eb: shr edi, 0x15
    *(bytes<0>*)<sym> = t619;

    // 0x1415762ee: and edi, 1
    *(bytes<0>*)<sym> = t620;

    // 0x1415763ec: movzx eax, dil
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1415763f0: imul r12d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x1415763f7: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t624;
    *(uint8_t*)0x7fff001feca6 = t625;
    *(uint8_t*)0x7fff001feca5 = t626;
    *(uint8_t*)0x7fff001feca4 = t627;
    *(uint8_t*)0x7fff001feca3 = t628;
    *(uint8_t*)0x7fff001feca2 = t629;
    *(uint8_t*)0x7fff001feca1 = t630;
    *(uint64_t*)0x7fff001feca0 = v4890;

    // 0x141576405: add eax, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x141576408: add eax, 0xffffaf62
    *(bytes<0>*)<sym> = t632;

    // 0x14157641b: mov word ptr [rcx + r8], ax
    *(uint8_t*)0x7fff001fec31 = t633;
    *(uint16_t*)0x7fff001fec30 = t634;

    // 0x14157645f: add r14d, 0x30004
    *(bytes<0>*)<sym> = t635;

    // 0x141576466: imul r14d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x14157646a: add r14d, -2
    *(bytes<0>*)<sym> = t637;

    // 0x14157646e: mov word ptr [rcx + r8], r14w
    *(uint8_t*)0x7fff001fec31 = t638;
    *(uint16_t*)0x7fff001fec30 = t639;

    // 0x1415764ab: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fec37 = t640;
    *(uint8_t*)0x7fff001fec36 = t641;
    *(uint8_t*)0x7fff001fec35 = t642;
    *(uint8_t*)0x7fff001fec34 = t643;
    *(uint8_t*)0x7fff001fec33 = t644;
    *(uint8_t*)0x7fff001fec32 = t645;
    *(uint8_t*)0x7fff001fec31 = t646;
    *(uint64_t*)0x7fff001fec30 = v5067;

    // 0x1415764c9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x33;
    *(uint8_t*)0x7fff001fed86 = 0xd4;
    *(uint8_t*)0x7fff001fed85 = 0x8c;
    *(uint8_t*)0x7fff001fed84 = 0x3d;
    *(uint8_t*)0x7fff001fed83 = 0x2e;
    *(uint8_t*)0x7fff001fed82 = 0x4c;
    *(uint8_t*)0x7fff001fed81 = 0x34;
    *(uint64_t*)0x7fff001fed80 = v5093;

    // 0x141576530: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0x2c;
    *(uint8_t*)0x7fff001fed8d = 0x90;
    *(uint8_t*)0x7fff001fed8c = 0xc2;
    *(uint8_t*)0x7fff001fed8b = 0x9e;
    *(uint8_t*)0x7fff001fed8a = 0x54;
    *(uint8_t*)0x7fff001fed89 = 0xb4;
    *(uint64_t*)0x7fff001fed88 = v5198;

    // 0x141576542: mov qword ptr [rcx + r11], rdx
    *(uint64_t*)0x7fff001fec30 = v5198;

    // 0x141576580: mov dword ptr [rcx + rbx], eax
    *(uint32_t*)0x7fff001fec30 = 0x19ccc618;

    // 0x1415765bf: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fec30 = v5364;

    // 0x141576605: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x53;
    *(uint8_t*)0x7fff001feda6 = 0xab;
    *(uint8_t*)0x7fff001feda5 = 0x70;
    *(uint8_t*)0x7fff001feda4 = 0xc0;
    *(uint8_t*)0x7fff001feda3 = 0xad;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0xbb;
    *(uint64_t*)0x7fff001feda0 = v5437;

    // 0x141576615: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5458;

    // 0x14157662a: movdqu xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = 0x53;
    *(uint8_t*)0x7fff001fec36 = 0xab;
    *(uint8_t*)0x7fff001fec35 = 0x70;
    *(uint8_t*)0x7fff001fec34 = 0xc0;
    *(uint8_t*)0x7fff001fec33 = 0xad;
    *(uint8_t*)0x7fff001fec32 = 0xab;
    *(uint8_t*)0x7fff001fec31 = 0xbb;
    *(uint128_t*)0x7fff001fec30 = 0x53ab70c0adabbbe8;

    // 0x141576643: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5508;

    // 0x141576690: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5589;

    // 0x1415766bc: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x53;
    *(uint8_t*)0x7fff001fecb6 = 0xab;
    *(uint8_t*)0x7fff001fecb5 = 0x70;
    *(uint8_t*)0x7fff001fecb4 = 0xc0;
    *(uint8_t*)0x7fff001fecb3 = 0xad;
    *(uint8_t*)0x7fff001fecb2 = 0xab;
    *(uint8_t*)0x7fff001fecb1 = 0xbb;
    *(uint64_t*)0x7fff001fecb0 = v5666;

    // 0x1415766ea: add esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t647;

    // 0x1415766f0: cmp qword ptr [rbp - 0x48], rcx
    *(bytes<0>*)<sym> = t648;

    // 0x1415766f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x1415766fb: adc r9d, esi
    *(bytes<0>*)<sym> = t650;

    // 0x141576763: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14157676e: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141576799: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5775;

    // 0x1415767ad: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415767b7: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415767c5: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415767d1: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141576893: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t651;
    *(uint8_t*)0x7fff001fecc6 = t652;
    *(uint8_t*)0x7fff001fecc5 = t653;
    *(uint8_t*)0x7fff001fecc4 = t654;
    *(uint8_t*)0x7fff001fecc3 = t655;
    *(uint8_t*)0x7fff001fecc2 = t656;
    *(uint8_t*)0x7fff001fecc1 = t657;
    *(uint64_t*)0x7fff001fecc0 = v6321;

    // 0x1415768d6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t658;
    *(uint8_t*)0x7fff001fecbe = t659;
    *(uint8_t*)0x7fff001fecbd = t660;
    *(uint8_t*)0x7fff001fecbc = t661;
    *(uint8_t*)0x7fff001fecbb = t662;
    *(uint8_t*)0x7fff001fecba = t663;
    *(uint8_t*)0x7fff001fecb9 = t664;
    *(uint64_t*)0x7fff001fecb8 = v6401;

    // 0x141576927: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t665;
    *(uint8_t*)0x7fff001fecce = t666;
    *(uint8_t*)0x7fff001feccd = t667;
    *(uint8_t*)0x7fff001feccc = t668;
    *(uint8_t*)0x7fff001feccb = t669;
    *(uint8_t*)0x7fff001fecca = t670;
    *(uint8_t*)0x7fff001fecc9 = t671;
    *(uint64_t*)0x7fff001fecc8 = v6504;

    // 0x141576932: and r10d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x141576958: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t673;
    *(uint8_t*)0x7fff001fee26 = t674;
    *(uint8_t*)0x7fff001fee25 = t675;
    *(uint8_t*)0x7fff001fee24 = t676;
    *(uint8_t*)0x7fff001fee23 = t677;
    *(uint8_t*)0x7fff001fee22 = t678;
    *(uint8_t*)0x7fff001fee21 = t679;
    *(uint64_t*)0x7fff001fee20 = v6562;

    // 0x1415769d0: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x67;
    *(uint8_t*)0x7fff001fecde = 0x9;
    *(uint8_t*)0x7fff001fecdd = 0x3d;
    *(uint8_t*)0x7fff001fecdc = 0x75;
    *(uint8_t*)0x7fff001fecdb = 0xe2;
    *(uint8_t*)0x7fff001fecda = 0x11;
    *(uint8_t*)0x7fff001fecd9 = 0x28;
    *(uint64_t*)0x7fff001fecd8 = v6695;

    // 0x141576a3c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t680;
    *(uint8_t*)0x7fff001fede6 = t681;
    *(uint8_t*)0x7fff001fede5 = t682;
    *(uint8_t*)0x7fff001fede4 = t683;
    *(uint8_t*)0x7fff001fede3 = t684;
    *(uint8_t*)0x7fff001fede2 = t685;
    *(uint8_t*)0x7fff001fede1 = t686;
    *(uint64_t*)0x7fff001fede0 = v6818;

    // 0x141576af4: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x1b;
    *(uint8_t*)0x7fff001fedc1 = 0x8;
    *(uint64_t*)0x7fff001fedc0 = v7013;

    // 0x141576bd3: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7277;

    // 0x141576bdf: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0xed;
    *(uint8_t*)0x7fff001fece6 = 0xec;
    *(uint8_t*)0x7fff001fece5 = 0xb3;
    *(uint8_t*)0x7fff001fece4 = 0x6c;
    *(uint8_t*)0x7fff001fece3 = 0xf7;
    *(uint8_t*)0x7fff001fece2 = 0x7b;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v7299;

    // 0x141576c26: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x1c;
    *(uint8_t*)0x7fff001fecee = 0x65;
    *(uint8_t*)0x7fff001feced = 0x21;
    *(uint8_t*)0x7fff001fecec = 0xe8;
    *(uint8_t*)0x7fff001feceb = 0xed;
    *(uint8_t*)0x7fff001fecea = 0x8c;
    *(uint8_t*)0x7fff001fece9 = 0xe9;
    *(uint64_t*)0x7fff001fece8 = v7379;

    // 0x141576c3a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v7408;

    // 0x141576c55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7445;

    // 0x141576d64: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7756;

    // 0x141576d7f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x53;
    *(uint8_t*)0x7fff001fedbe = 0xab;
    *(uint8_t*)0x7fff001fedbd = 0x70;
    *(uint8_t*)0x7fff001fedbc = 0xc0;
    *(uint8_t*)0x7fff001fedbb = 0xad;
    *(uint8_t*)0x7fff001fedba = 0xab;
    *(uint8_t*)0x7fff001fedb9 = 0xbb;
    *(uint64_t*)0x7fff001fedb8 = v7784;

    // 0x141576d8b: and ecx, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x141576d91: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t695;
    *(uint8_t*)0x7fff001fee06 = t696;
    *(uint8_t*)0x7fff001fee05 = t697;
    *(uint8_t*)0x7fff001fee04 = t698;
    *(uint8_t*)0x7fff001fee03 = t699;
    *(uint8_t*)0x7fff001fee02 = t700;
    *(uint8_t*)0x7fff001fee01 = t701;
    *(uint64_t*)0x7fff001fee00 = v7802;

    // 0x141576dc4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t702;
    *(uint8_t*)0x7fff001fee26 = t703;
    *(uint8_t*)0x7fff001fee25 = t704;
    *(uint8_t*)0x7fff001fee24 = t705;
    *(uint8_t*)0x7fff001fee23 = t706;
    *(uint8_t*)0x7fff001fee22 = t707;
    *(uint8_t*)0x7fff001fee21 = t708;
    *(uint64_t*)0x7fff001fee20 = v7873;

    // 0x141576e53: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t709;
    *(uint8_t*)0x7fff001fecf6 = t710;
    *(uint8_t*)0x7fff001fecf5 = t711;
    *(uint8_t*)0x7fff001fecf4 = t712;
    *(uint8_t*)0x7fff001fecf3 = t713;
    *(uint8_t*)0x7fff001fecf2 = t714;
    *(uint8_t*)0x7fff001fecf1 = t715;
    *(uint64_t*)0x7fff001fecf0 = v8034;

    // 0x141576e99: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t716;
    *(uint8_t*)0x7fff001fedb6 = t717;
    *(uint8_t*)0x7fff001fedb5 = t718;
    *(uint8_t*)0x7fff001fedb4 = t719;
    *(uint8_t*)0x7fff001fedb3 = t720;
    *(uint8_t*)0x7fff001fedb2 = t721;
    *(uint8_t*)0x7fff001fedb1 = t722;
    *(uint64_t*)0x7fff001fedb0 = v8114;

    // 0x141576edc: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t723;
    *(uint8_t*)0x7fff001fecfe = t724;
    *(uint8_t*)0x7fff001fecfd = t725;
    *(uint8_t*)0x7fff001fecfc = t726;
    *(uint8_t*)0x7fff001fecfb = t727;
    *(uint8_t*)0x7fff001fecfa = t728;
    *(uint8_t*)0x7fff001fecf9 = t729;
    *(uint64_t*)0x7fff001fecf8 = v8194;

    // 0x141576f07: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8257;

    // 0x141576f5f: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff067 = t730;
    *(uint8_t*)0x7fff001ff066 = t731;
    *(uint8_t*)0x7fff001ff065 = t732;
    *(uint8_t*)0x7fff001ff064 = t733;
    *(uint8_t*)0x7fff001ff063 = t734;
    *(uint8_t*)0x7fff001ff062 = t735;
    *(uint8_t*)0x7fff001ff061 = t736;
    *(uint64_t*)0x7fff001ff060 = v8349;

    // 0x141576f6d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t737;
    *(uint8_t*)0x7fff001fed7e = t738;
    *(uint8_t*)0x7fff001fed7d = t739;
    *(uint8_t*)0x7fff001fed7c = t740;
    *(uint8_t*)0x7fff001fed7b = t741;
    *(uint8_t*)0x7fff001fed7a = t742;
    *(uint8_t*)0x7fff001fed79 = t743;
    *(uint64_t*)0x7fff001fed78 = v8375;

    // 0x141576fe1: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8529;

    // 0x14157700c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t744;
    *(uint8_t*)0x7fff001fed96 = t745;
    *(uint8_t*)0x7fff001fed95 = t746;
    *(uint8_t*)0x7fff001fed94 = t747;
    *(uint8_t*)0x7fff001fed93 = t748;
    *(uint8_t*)0x7fff001fed92 = t749;
    *(uint8_t*)0x7fff001fed91 = t750;
    *(uint64_t*)0x7fff001fed90 = v8594;

    // 0x14157706b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t751;
    *(uint8_t*)0x7fff001fed66 = t752;
    *(uint8_t*)0x7fff001fed65 = t753;
    *(uint8_t*)0x7fff001fed64 = t754;
    *(uint8_t*)0x7fff001fed63 = t699;
    *(uint8_t*)0x7fff001fed62 = t700;
    *(uint8_t*)0x7fff001fed61 = t701;
    *(uint64_t*)0x7fff001fed60 = v8698;

    // 0x14157707c: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t755;
    *(uint8_t*)0x7fff001fed6e = t756;
    *(uint8_t*)0x7fff001fed6d = t757;
    *(uint8_t*)0x7fff001fed6c = t758;
    *(uint8_t*)0x7fff001fed6b = t699;
    *(uint8_t*)0x7fff001fed6a = t700;
    *(uint8_t*)0x7fff001fed69 = t701;
    *(uint64_t*)0x7fff001fed68 = v8725;

    // 0x1415770a1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t759;
    *(uint8_t*)0x7fff001fed76 = t760;
    *(uint8_t*)0x7fff001fed75 = t761;
    *(uint8_t*)0x7fff001fed74 = t762;
    *(uint8_t*)0x7fff001fed73 = t763;
    *(uint8_t*)0x7fff001fed72 = t764;
    *(uint8_t*)0x7fff001fed71 = t765;
    *(uint64_t*)0x7fff001fed70 = v8777;

    // 0x1415770db: and edx, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x14157713c: and r9d, 0x275513
    *(bytes<0>*)<sym> = t767;

    // 0x141577143: cmp rsi, rdx
    *(bytes<0>*)<sym> = t768;

    // 0x141577146: adc r10d, 0
    *(bytes<0>*)<sym> = t769;

    // 0x14157714d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x141577150: sbb r10d, r9d
    *(bytes<0>*)<sym> = t771;

    // 0x14157716c: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9025;

    // 0x141577170: add r10d, 0x13aa89
    *(bytes<0>*)<sym> = t772;

    // 0x1415771b7: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8592;

    // 0x1415771e4: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0xfffffcc0adabbbe8;

    // 0x1415771f0: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141577270: xor eax, edx
    *(bytes<0>*)<sym> = t773;

    // 0x141577272: imul edi, eax
    *(bytes<0>*)<sym> = t774;

    // 0x141577297: xor r9d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x14157729a: imul eax, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x14157729e: xor eax, edi
    *(bytes<0>*)<sym> = t777;

    // 0x1415772a4: mov ecx, eax
    *(bytes<0>*)<sym> = t778;

    // 0x141577394: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v9735;

    // 0x14157739f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v9748;

    // 0x1415773a4: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v9105;

    // 0x1415773a9: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9138;

    // 0x1415773ae: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t800;
    *(uint8_t*)0x7fff001fef2e = t801;
    *(uint8_t*)0x7fff001fef2d = t802;
    *(uint8_t*)0x7fff001fef2c = t803;
    *(uint8_t*)0x7fff001fef2b = t804;
    *(uint8_t*)0x7fff001fef2a = t805;
    *(uint8_t*)0x7fff001fef29 = t806;
    *(uint64_t*)0x7fff001fef28 = v9312;

    // 0x1415773b6: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9709;

    // 0x1415773c4: movzx eax, al
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x1415773f0: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9843;

    // 0x141577410: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t809;
    *(uint8_t*)0x7fff001fef66 = t810;
    *(uint8_t*)0x7fff001fef65 = t811;
    *(uint8_t*)0x7fff001fef64 = t812;
    *(uint8_t*)0x7fff001fef63 = t813;
    *(uint8_t*)0x7fff001fef62 = t814;
    *(uint8_t*)0x7fff001fef61 = t815;
    *(uint64_t*)0x7fff001fef60 = v9874;

    // 0x14157743b: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9909;

    // 0x141577462: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t816;
    *(uint8_t*)0x7fff001fef9e = t817;
    *(uint8_t*)0x7fff001fef9d = t818;
    *(uint8_t*)0x7fff001fef9c = t819;
    *(uint8_t*)0x7fff001fef9b = t820;
    *(uint8_t*)0x7fff001fef9a = t821;
    *(uint8_t*)0x7fff001fef99 = t822;
    *(uint64_t*)0x7fff001fef98 = v9948;

    // 0x1415774b2: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10032;

    // 0x1415774ba: mov qword ptr [r12 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10024;

    // 0x141577546: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t823;
    *(uint8_t*)0x7fff001fefb6 = t824;
    *(uint8_t*)0x7fff001fefb5 = t825;
    *(uint8_t*)0x7fff001fefb4 = t826;
    *(uint8_t*)0x7fff001fefb3 = t827;
    *(uint8_t*)0x7fff001fefb2 = t828;
    *(uint8_t*)0x7fff001fefb1 = t829;
    *(uint64_t*)0x7fff001fefb0 = v10195;

    // 0x1415775d4: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v10338;

    // 0x1404876a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1404876ac;

    // 0x1404876b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1404876b8;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t837;
    *(uint8_t*)0x7fff001feff6 = t838;
    *(uint8_t*)0x7fff001feff5 = t839;
    *(uint8_t*)0x7fff001feff4 = t840;
    *(uint8_t*)0x7fff001feff3 = t841;
    *(uint8_t*)0x7fff001feff2 = t842;
    *(uint8_t*)0x7fff001feff1 = t843;
    *(uint64_t*)0x7fff001feff0 = v10565;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t844;
    *(uint8_t*)0x7fff001fefee = t845;
    *(uint8_t*)0x7fff001fefed = t846;
    *(uint8_t*)0x7fff001fefec = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v10597;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v10595;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;
```
