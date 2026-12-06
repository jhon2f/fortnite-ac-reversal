# Devirtualized pseudocode — chain driver_1403adef3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403adef3` |
| seed | `0xa28f01a6ab86232e` |
| insns_emulated | `1440` |
| expected_insns | `1253` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 1534 |
| stmts after lifting | 2839 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 803 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3430 - v3638)
    t2 = (v3653 + v3645)
    t3 = zext<?>(v4227)
    t4 = zext<?>(v4281)
    t5 = zext<?>(v4289)
    t6 = zext<?>(v4298)
    t7 = zext<?>(v4307)
    t8 = zext<?>(v4310)
    t9 = zext<?>(v4336)
   t10 = zext<?>(v4348)
   t11 = zext<?>(v4356)
   t12 = zext<?>(v4359)
   t13 = zext<?>(v4367)
   t14 = zext<?>(v4372)
   t15 = zext<?>(v4380)
   t16 = zext<?>(v4393)
   t17 = zext<?>(v4403)
   t18 = zext<?>(v4411)
   t19 = zext<?>(v4419)
   t20 = zext<?>(v4429)
   t21 = zext<?>(v4437)
   t22 = concat(0x0, (((~(v4454) & ~(v4458)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4464)
   t24 = concat(0x0, ((v4476 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4492)
   t26 = zext<?>(v4510)
   t27 = zext<?>(v4518)
   t28 = zext<?>(v4521)
   t29 = zext<?>(v4530)
   t30 = zext<?>(v4539)
   t31 = zext<?>(v4544)
   t32 = zext<?>(v4552)
   t33 = zext<?>(v4568)
   t34 = zext<?>(v4590)
   t35 = zext<?>(v4598)
   t36 = zext<?>(v4606)
   t37 = zext<?>(v4619)
   t38 = (v4629 ^ v4627)
   t39 = (v4633 * v4627)
   t40 = (v4644 >> 0x3c)
   t41 = (v4653 >> 0x20)
   t42 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t43 = (v4662 ^ v4640)
   t44 = (v4669 * v4627)
   t45 = (v4682 ^ v4680)
   t46 = (v4684 * v4680)
   t47 = (v4695 >> 0x3c)
   t48 = (v4704 >> 0x20)
   t49 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t50 = (v4713 ^ v4691)
   t51 = (v4720 * v4680)
   t52 = (v4727 ^ v4676)
   t53 = (v4740 ^ v4738)
   t54 = (v4753 * v4738)
   t55 = (v4764 >> 0x3c)
   t56 = (v4773 >> 0x20)
   t57 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t58 = (v4789 ^ v4731)
   t59 = (v4782 ^ v4760)
   t60 = (v4798 * v4738)
   t61 = (v4805 ^ v4676)
   t62 = (v4816 ^ v4809)
   t63 = zext<?>(v4825)
   t64 = zext<?>(v4842)
   t65 = (v4818 | v4791)
   t66 = concat(0x0, ((v4869 == 1) ? 0x1 : 0x0))
   t67 = (v4875 ^ v4873)
   t68 = (v4877 * v4873)
   t69 = (v4888 >> 0x3c)
   t70 = (v4897 >> 0x20)
   t71 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t72 = (v4906 ^ v4884)
   t73 = (v4913 * v4873)
   t74 = (v4920 ^ v4676)
   t75 = concat(0x0, ((v4939 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4945)
   t77 = (v4271 * v4946)
   t78 = (v4970 + v4964)
   t79 = (v4978 + 0xffffffffffffff90)
   t80 = (v5129 ^ v5125)
   t81 = (v5131 * v5125)
   t82 = (v5142 >> 0x3c)
   t83 = (v5151 >> 0x20)
   t84 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t85 = (v5160 ^ v5138)
   t86 = (v5176 ^ v5174)
   t87 = (v5180 * v5174)
   t88 = (v5191 >> 0x3c)
   t89 = (v5200 >> 0x20)
   t90 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t91 = (v5167 * v5125)
   t92 = (v5209 ^ v5187)
   t93 = (v5220 * v5174)
   t94 = (v5216 ^ v5227)
   t95 = (v5240 ^ v5238)
   t96 = (v5242 * v5238)
   t97 = (v5253 >> 0x3c)
   t98 = (v5262 >> 0x20)
   t99 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
  t100 = (v5278 + v5231)
  t101 = (v5271 ^ v5249)
  t102 = (v5288 * v5238)
  t103 = (v5295 ^ v5227)
  t104 = (v5306 ^ v5299)
  t105 = (v5317 ^ v5315)
  t106 = (v5319 * v5315)
  t107 = (v5330 >> 0x3c)
  t108 = (v5339 >> 0x20)
  t109 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
  t110 = (v5348 ^ v5326)
  t111 = (v5355 * v5315)
  t112 = (v5362 ^ v5227)
  t113 = (v5373 ^ v5366)
  t114 = (v5375 | v5308)
  t115 = concat(0x0, ((v5409 == 1) ? 0x1 : 0x0))
  t116 = (v5415 ^ v5413)
  t117 = (v5417 * v5413)
  t118 = (v5428 >> 0x3c)
  t119 = (v5437 >> 0x20)
  t120 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
  t121 = (v5446 ^ v5424)
  t122 = (v5453 * v5413)
  t123 = (v5460 ^ v5227)
  t124 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5485)
  t126 = (v5280 * v5493)
  t127 = (v5557 - v5564)
  t128 = (v5576 + v5568)
  t129 = (v5586 + v5564)
  t130 = (v5602 ^ v5598)
  t131 = (v5604 * v5598)
  t132 = (v5615 >> 0x3c)
  t133 = (v5624 >> 0x20)
  t134 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t135 = (v5642 ^ v5640)
  t136 = (v5644 * v5640)
  t137 = (v5655 >> 0x3c)
  t138 = (v5664 >> 0x20)
  t139 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t140 = (v5633 ^ v5611)
  t141 = (v5680 * v5598)
  t142 = (v5673 ^ v5651)
  t143 = (v5691 * v5640)
  t144 = (v5698 ^ v5687)
  t145 = (v5709 ^ v5702)
  t146 = (v5720 ^ v5718)
  t147 = (v5722 * v5718)
  t148 = (v5733 >> 0x3c)
  t149 = (v5742 >> 0x20)
  t150 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
  t151 = (v5751 ^ v5729)
  t152 = (v5758 * v5718)
  t153 = (v5765 ^ v5687)
  t154 = (v5776 ^ v5769)
  t155 = (v5787 ^ v5785)
  t156 = (v5789 * v5785)
  t157 = (v5800 >> 0x3c)
  t158 = (v5809 >> 0x20)
  t159 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t160 = (v5778 | v5711)
  t161 = (v5818 ^ v5796)
  t162 = (v5832 * v5785)
  t163 = (v5839 ^ v5687)
  t164 = (v5850 ^ v5843)
  t165 = (v5868 - v5590)
  t166 = (v5852 | v5825)
  t167 = concat(0x0, ((v5907 == 1) ? 0x1 : 0x0))
  t168 = (v5913 ^ v5911)
  t169 = (v5915 * v5911)
  t170 = (v5926 >> 0x3c)
  t171 = (v5935 >> 0x20)
  t172 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t173 = (v5944 ^ v5922)
  t174 = (v5951 * v5911)
  t175 = (v5958 ^ v5687)
  t176 = (v5980 - v5590)
  t177 = (v5998 + v5990)
  t178 = (v6010 ^ v6008)
  t179 = (v6012 * v6008)
  t180 = (v6023 >> 0x3c)
  t181 = (v6032 >> 0x20)
  t182 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
  t183 = (v6041 ^ v6019)
  t184 = (v6048 * v6008)
  t185 = (v6055 ^ v4676)
  t186 = (v6066 + v6059)
  t187 = (v6068 - v6142)
  t188 = (v6170 - v6162)
  t189 = (v6184 ^ v6180)
  t190 = (v6186 * v6180)
  t191 = (v6197 >> 0x3c)
  t192 = (v6206 >> 0x20)
  t193 = (v6208 >> (zext<64>(extract<7:0>(v6199)) & 0x3f))
  t194 = (v6215 ^ v6193)
  t195 = (v6231 ^ v6229)
  t196 = (v6233 * v6229)
  t197 = (v6244 >> 0x3c)
  t198 = (v6253 >> 0x20)
  t199 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t200 = (v6222 * v6180)
  t201 = (v6262 ^ v6240)
  t202 = (v6273 * v6229)
  t203 = (v6280 ^ v6269)
  t204 = (v6293 ^ v6291)
  t205 = (v6295 * v6291)
  t206 = (v6306 >> 0x3c)
  t207 = (v6315 >> 0x20)
  t208 = (v6317 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
  t209 = (v6331 ^ v6284)
  t210 = (v6324 ^ v6302)
  t211 = (v6340 * v6291)
  t212 = (v6347 ^ v6269)
  t213 = (v6358 ^ v6351)
  t214 = (v6360 | v6333)
  t215 = (v6376 ^ v6374)
  t216 = (v6380 * v6374)
  t217 = (v6391 >> 0x3c)
  t218 = (v6400 >> 0x20)
  t219 = (v6402 >> (zext<64>(extract<7:0>(v6393)) & 0x3f))
  t220 = (v6409 ^ v6387)
  t221 = (v6416 * v6374)
  t222 = (v6423 ^ v6269)
  t223 = (v6434 ^ v6427)
  t224 = (v6436 | v6367)
  t225 = concat(0x0, ((v6483 == 1) ? 0x1 : 0x0))
  t226 = (v6489 ^ v6487)
  t227 = (v6491 * v6487)
  t228 = (v6502 >> 0x3c)
  t229 = (v6511 >> 0x20)
  t230 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
  t231 = (v6520 ^ v6498)
  t232 = (v6562 * v6487)
  t233 = (v6569 ^ v6269)
  t234 = (v6573 - v5590)
  t235 = (v6620 + v6612)
  t236 = (v5590 + v3352)
  t237 = (v6662 + v6654)
  t238 = (v6699 * v6695)
  t239 = (v6705 * v6697)
  t240 = (v6713 * v6707)
  t241 = (v6707 * v6719)
  t242 = (v6721 + v6701)
  t243 = (v6744 * v6711)
  t244 = (v6746 + v6715)
  t245 = (v6758 + v6750)
  t246 = (v6719 * v6711)
  t247 = (v6715 - v6768)
  t248 = (v6787 + v6783)
  t249 = (v6807 ^ v6803)
  t250 = (v6809 * v6803)
  t251 = (v6820 >> 0x3c)
  t252 = (v6829 >> 0x20)
  t253 = (v6831 >> (zext<64>(extract<7:0>(v6822)) & 0x3f))
  t254 = (v6838 ^ v6816)
  t255 = (v6845 * v6803)
  t256 = (v6858 ^ v6856)
  t257 = (v6860 * v6856)
  t258 = (v6871 >> 0x3c)
  t259 = (v6867 >> 0x20)
  t260 = (v6882 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t261 = (v6889 ^ v6873)
  t262 = (v6896 * v6856)
  t263 = (v6903 ^ v6852)
  t264 = (v6914 ^ v6907)
  t265 = (v6934 + v6916)
  t266 = (v6944 ^ v6907)
  t267 = (v6953 + v6946)
  t268 = zext<?>(v6965)
  t269 = zext<?>(v6968)
  t270 = zext<?>(v6976)
  t271 = zext<?>(v6987)
  t272 = zext<?>(v7003)
  t273 = zext<?>(v7008)
  t274 = zext<?>(v7016)
  t275 = zext<?>(v7021)
  t276 = zext<?>(v7031)
  t277 = zext<?>(v7039)
  t278 = (v7047 >> 0x18)
  t279 = zext<?>(v7056)
  t280 = zext<?>(v7065)
  t281 = zext<?>(v7070)
  t282 = zext<?>(v7078)
  t283 = zext<?>(v7083)
  t284 = zext<?>(v7091)
  t285 = zext<?>(v7096)
  t286 = zext<?>(v7101)
  t287 = zext<?>(v7112)
  t288 = zext<?>(v7120)
  t289 = zext<?>(v7131)
  t290 = zext<?>(v7139)
  t291 = zext<?>(v7174)
  t292 = zext<?>(v7179)
  t293 = zext<?>(v7187)
  t294 = zext<?>(v7197)
  t295 = zext<?>(v7205)
  t296 = zext<?>(v7213)
  t297 = zext<?>(v7222)
  t298 = zext<?>(v7230)
  t299 = zext<?>(v7248)
  t300 = zext<?>(v7256)
  t301 = concat(0x0, (((~(v7280) & ~(v7284)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7296)
  t303 = zext<?>(v7307)
  t304 = (v6955 >> 0x19)
  t305 = zext<?>(v7330)
  t306 = zext<?>(v7347)
  t307 = zext<?>(v7367)
  t308 = zext<?>(v7370)
  t309 = zext<?>(v7375)
  t310 = zext<?>(v7386)
  t311 = zext<?>(v7394)
  t312 = (v7395 * v7402)
  t313 = (v7408 - v7416)
  t314 = (v7418 + v7404)
  t315 = (v7416 + v6725)
  t316 = (v7542 - v7540)
  t317 = (v7544 - v7533)
  t318 = (v7562 + v7560)
  t319 = (v7679 - v7677)
  t320 = (v7731 - v7677)
  t321 = (v7733 - v7727)
  t322 = (v7727 + v7677)
  t323 = (v7790 | v3545)
  t324 = (v7812 * v7784)
  t325 = (v7825 * v7823)
  t326 = (v7827 + v7786)
  t327 = (v7819 * v7780)
  t328 = (v7843 ^ v6907)
  t329 = (v7852 + v7845)
  t330 = zext<?>(v7862)
  t331 = zext<?>(v7867)
  t332 = zext<?>(v7875)
  t333 = zext<?>(v7878)
  t334 = (v7895 >> 0x19)
  t335 = zext<?>(v7904)
  t336 = zext<?>(v7907)
  t337 = concat(0x0, (((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v7934)
  t339 = zext<?>(v7943)
  t340 = (v7944 << 0x19)
  t341 = (v7879 | v7954)
  t342 = (v7854 >> 0x32)
  t343 = zext<?>(v7984)
  t344 = zext<?>(v7993)
  t345 = concat(0x0, (((~(v8010) & ~(v8014)) == 1) ? 0x1 : 0x0))
  t346 = concat(0x0, ((v8082 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v8086)
  t348 = zext<?>(v8094)
  t349 = zext<?>(v8102)
  t350 = (v8111 & v7961)
  t351 = (v8103 << 0x32)
  t352 = (v8113 | v8120)
  t353 = (v8134 - v8127)
  t354 = (v8146 * v8136)
  t355 = (v8148 + v7839)
  t356 = (v8152 + v7839)
  t357 = (v8224 - v8217)
  t358 = (v8234 + v8226)
  t359 = concat(0x0, (((~(v8374) & ~(v8378)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v8384)
  t361 = zext<?>(v8392)
  t362 = zext<?>(v8401)
  t363 = zext<?>(v8410)
  t364 = zext<?>(v8418)
  t365 = (v8482 ^ v6907)
  t366 = (v8491 + v8484)
  t367 = zext<?>(v8501)
  t368 = zext<?>(v8506)
  t369 = zext<?>(v8516)
  t370 = zext<?>(v8526)
  t371 = (v8493 >> 0x18)
  t372 = zext<?>(v8541)
  t373 = zext<?>(v8548)
  t374 = zext<?>(v8555)
  t375 = zext<?>(v8563)
  t376 = zext<?>(v8571)
  t377 = zext<?>(v8576)
  t378 = zext<?>(v8583)
  t379 = zext<?>(v8590)
  t380 = zext<?>(v8598)
  t381 = zext<?>(v8609)
  t382 = zext<?>(v8617)
  t383 = zext<?>(v8628)
  t384 = zext<?>(v8636)
  t385 = zext<?>(v8644)
  t386 = zext<?>(v8653)
  t387 = zext<?>(v8661)
  t388 = zext<?>(v8670)
  t389 = zext<?>(v8678)
  t390 = concat(0x0, (((~(v8720) & ~(v8724)) == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v8749)
  t392 = zext<?>(v8760)
  t393 = zext<?>(v8768)
  t394 = zext<?>(v8773)
  t395 = zext<?>(v8784)
  t396 = zext<?>(v8792)
  t397 = zext<?>(v8802)
  t398 = zext<?>(v8813)
  t399 = zext<?>(v8821)
  t400 = concat(0x0, (((~(v8838) & ~(v8842)) == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v8846)
  t402 = zext<?>(v8854)
  t403 = zext<?>(v8863)
  t404 = zext<?>(v8872)
  t405 = zext<?>(v8880)
  t406 = (v8881 * v8888)
  t407 = (v8959 - v8961)
  t408 = (v8980 + v8961)
  t409 = (v9011 - v9018)
  t410 = (v9020 - v9005)
  t411 = (v9038 + v9028)
  t412 = (v9018 + v9054)
  t413 = -(v9054)
  t414 = (v9114 + v5962)
  t415 = (v9181 * v9183)
  t416 = (v9189 * v9183)
  t417 = (v9195 + v9191)
  t418 = (v9229 + v9221)
  t419 = (v9185 + v3404)
  t420 = (v9275 + v9267)
  t421 = (v9277 + v6676)
  t422 = extract<63:56>(v2048)
  t423 = extract<55:48>(v2048)
  t424 = extract<47:40>(v2048)
  t425 = extract<39:32>(v2048)
  t426 = extract<31:24>(v2048)
  t427 = extract<23:16>(v2048)
  t428 = extract<15:8>(v2048)
  t429 = extract<63:56>(v2050)
  t430 = extract<55:48>(v2050)
  t431 = extract<47:40>(v2050)
  t432 = extract<39:32>(v2050)
  t433 = extract<31:24>(v2050)
  t434 = extract<23:16>(v2050)
  t435 = extract<15:8>(v2050)
  t436 = extract<63:56>(v2054)
  t437 = extract<55:48>(v2054)
  t438 = extract<47:40>(v2054)
  t439 = extract<39:32>(v2054)
  t440 = extract<31:24>(v2054)
  t441 = extract<23:16>(v2054)
  t442 = extract<15:8>(v2054)
  t443 = extract<63:56>(v2058)
  t444 = extract<55:48>(v2058)
  t445 = extract<47:40>(v2058)
  t446 = extract<39:32>(v2058)
  t447 = extract<31:24>(v2058)
  t448 = extract<23:16>(v2058)
  t449 = extract<15:8>(v2058)
  t450 = extract<63:56>(v2056)
  t451 = extract<55:48>(v2056)
  t452 = extract<47:40>(v2056)
  t453 = extract<39:32>(v2056)
  t454 = extract<31:24>(v2056)
  t455 = extract<23:16>(v2056)
  t456 = extract<15:8>(v2056)
  t457 = extract<63:56>(v2051)
  t458 = extract<55:48>(v2051)
  t459 = extract<47:40>(v2051)
  t460 = extract<39:32>(v2051)
  t461 = extract<31:24>(v2051)
  t462 = extract<23:16>(v2051)
  t463 = extract<15:8>(v2051)
  t464 = extract<63:56>(v2053)
  t465 = extract<55:48>(v2053)
  t466 = extract<47:40>(v2053)
  t467 = extract<39:32>(v2053)
  t468 = extract<31:24>(v2053)
  t469 = extract<23:16>(v2053)
  t470 = extract<15:8>(v2053)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2057)
  t479 = extract<55:48>(v2057)
  t480 = extract<47:40>(v2057)
  t481 = extract<39:32>(v2057)
  t482 = extract<31:24>(v2057)
  t483 = extract<23:16>(v2057)
  t484 = extract<15:8>(v2057)
  t485 = extract<63:56>(v2403)
  t486 = extract<55:48>(v2403)
  t487 = extract<47:40>(v2403)
  t488 = extract<39:32>(v2403)
  t489 = extract<31:24>(v2403)
  t490 = extract<23:16>(v2403)
  t491 = extract<15:8>(v2403)
  t492 = extract<63:56>(v2059)
  t493 = extract<55:48>(v2059)
  t494 = extract<47:40>(v2059)
  t495 = extract<39:32>(v2059)
  t496 = extract<31:24>(v2059)
  t497 = extract<23:16>(v2059)
  t498 = extract<15:8>(v2059)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<63:56>(v3365)
  t507 = extract<55:48>(v3365)
  t508 = extract<47:40>(v3365)
  t509 = extract<39:32>(v3365)
  t510 = extract<31:24>(v3365)
  t511 = extract<23:16>(v3365)
  t512 = extract<15:8>(v3365)
  t513 = extract<63:56>(v3378)
  t514 = extract<55:48>(v3378)
  t515 = extract<47:40>(v3378)
  t516 = extract<39:32>(v3378)
  t517 = extract<31:24>(v3378)
  t518 = extract<23:16>(v3378)
  t519 = extract<15:8>(v3378)
  t520 = extract<63:56>(v3391)
  t521 = extract<55:48>(v3391)
  t522 = extract<47:40>(v3391)
  t523 = extract<39:32>(v3391)
  t524 = extract<31:24>(v3391)
  t525 = extract<23:16>(v3391)
  t526 = extract<15:8>(v3391)
  t527 = extract<63:56>(v3417)
  t528 = extract<55:48>(v3417)
  t529 = extract<47:40>(v3417)
  t530 = extract<39:32>(v3417)
  t531 = extract<31:24>(v3417)
  t532 = extract<23:16>(v3417)
  t533 = extract<15:8>(v3417)
  t534 = extract<63:56>(v3430)
  t535 = extract<55:48>(v3430)
  t536 = extract<47:40>(v3430)
  t537 = extract<39:32>(v3430)
  t538 = extract<31:24>(v3430)
  t539 = extract<23:16>(v3430)
  t540 = extract<15:8>(v3430)
  t541 = extract<63:56>(v3443)
  t542 = extract<55:48>(v3443)
  t543 = extract<47:40>(v3443)
  t544 = extract<39:32>(v3443)
  t545 = extract<31:24>(v3443)
  t546 = extract<23:16>(v3443)
  t547 = extract<15:8>(v3443)
  t548 = zext<?>(v3479)
  t549 = (v4227 & 0xffffff97)
  t550 = (v4281 + v4281)
  t551 = -(v4289)
  t552 = extract<31:0>((v4228 + v4299))
  t553 = (v4307 + 0x97)
  t554 = extract<63:56>(v4228)
  t555 = extract<55:48>(v4228)
  t556 = extract<47:40>(v4228)
  t557 = extract<39:32>(v4228)
  t558 = extract<31:24>(v4227)
  t559 = extract<23:16>(v4227)
  t560 = extract<15:8>(v4227)
  t561 = (v4310 & 0xfff000)
  t562 = (v4310 & 0xfff)
  t563 = extract<31:0>((v4349 + (v4349 * 0x8)))
  t564 = (v4336 >> 0xc)
  t565 = extract<31:0>((v4360 + (v4360 * 0x8)))
  t566 = (v4367 << 0xc)
  t567 = (v4372 + v4356)
  t568 = (v4380 & 0xffffff)
  t569 = (v4380 & 0xfff)
  t570 = (v4403 << 0x3)
  t571 = (v4380 & 0x1ff000)
  t572 = (v4393 >> 0x15)
  t573 = (v4367 >> 0xc)
  t574 = (v4356 - v4393)
  t575 = extract<31:0>((v4319 + v4462))
  t576 = (v4464 - 0x97)
  t577 = (v4464 - v4310)
  t578 = (extract<31:0>(v4482) - zext<?>(v4486))
  t579 = extract<31:24>(v4492)
  t580 = extract<23:16>(v4492)
  t581 = extract<15:8>(v4492)
  t582 = extract<7:0>(v4492)
  t583 = extract<31:0>((v4511 + (v4511 * 0x8)))
  t584 = (v4518 + v4437)
  t585 = (v4521 + extract<31:0>(v4460))
  t586 = extract<31:0>((v4412 + (v4420 * 0x8)))
  t587 = (v4530 & 0xff)
  t588 = (v4544 << 0x3)
  t589 = (v4539 - v4411)
  t590 = ((v4552 + v4429) + zext<?>(v4562))
  t591 = extract<63:56>(v4569)
  t592 = extract<55:48>(v4569)
  t593 = extract<47:40>(v4569)
  t594 = extract<39:32>(v4569)
  t595 = extract<31:24>(v4568)
  t596 = extract<23:16>(v4568)
  t597 = extract<15:8>(v4568)
  t598 = (v4568 << 0x18)
  t599 = (v4590 | v4539)
  t600 = (v4310 + v4598)
  t601 = (v4606 & 0xff)
  t602 = extract<63:56>(v4631)
  t603 = extract<55:48>(v4631)
  t604 = extract<47:40>(v4631)
  t605 = extract<39:32>(v4631)
  t606 = extract<31:24>(v4619)
  t607 = extract<23:16>(v4619)
  t608 = extract<15:8>(v4619)
  t609 = (v4598 & 0x1fffff8)
  t610 = extract<31:24>(v4825)
  t611 = extract<23:16>(v4825)
  t612 = extract<15:8>(v4825)
  t613 = extract<7:0>(v4825)
  t614 = (v4606 & 0x1ffffff)
  t615 = extract<31:24>(v4842)
  t616 = extract<23:16>(v4842)
  t617 = extract<15:8>(v4842)
  t618 = extract<7:0>(v4842)
  t619 = (v4924 - v4931)
  t620 = (extract<31:0>(v4943) & extract<31:0>(v4871))
  t621 = extract<63:56>(v4946)
  t622 = extract<55:48>(v4946)
  t623 = extract<47:40>(v4946)
  t624 = extract<39:32>(v4946)
  t625 = extract<31:24>(v4945)
  t626 = extract<23:16>(v4945)
  t627 = extract<15:8>(v4945)
  t628 = (v5464 - v5471)
  t629 = (extract<31:0>(v5483) & extract<31:0>(v5411))
  t630 = extract<63:56>(v5486)
  t631 = extract<55:48>(v5486)
  t632 = extract<47:40>(v5486)
  t633 = extract<39:32>(v5486)
  t634 = extract<31:24>(v5485)
  t635 = extract<23:16>(v5485)
  t636 = extract<15:8>(v5485)
  t637 = extract<63:56>(v5962)
  t638 = extract<55:48>(v5962)
  t639 = extract<47:40>(v5962)
  t640 = extract<39:32>(v5962)
  t641 = extract<31:24>(v5962)
  t642 = extract<23:16>(v5962)
  t643 = extract<15:8>(v5962)
  t644 = extract<63:56>(v6068)
  t645 = extract<55:48>(v6068)
  t646 = extract<47:40>(v6068)
  t647 = extract<39:32>(v6068)
  t648 = extract<31:24>(v6068)
  t649 = extract<23:16>(v6068)
  t650 = extract<15:8>(v6068)
  t651 = extract<63:56>(v6676)
  t652 = extract<55:48>(v6676)
  t653 = extract<47:40>(v6676)
  t654 = extract<39:32>(v6676)
  t655 = extract<31:24>(v6676)
  t656 = extract<23:16>(v6676)
  t657 = extract<15:8>(v6676)
  t658 = extract<63:56>(v6725)
  t659 = extract<55:48>(v6725)
  t660 = extract<47:40>(v6725)
  t661 = extract<39:32>(v6725)
  t662 = extract<31:24>(v6725)
  t663 = extract<23:16>(v6725)
  t664 = extract<15:8>(v6725)
  t665 = extract<63:56>(v6768)
  t666 = extract<55:48>(v6768)
  t667 = extract<47:40>(v6768)
  t668 = extract<39:32>(v6768)
  t669 = extract<31:24>(v6768)
  t670 = extract<23:16>(v6768)
  t671 = extract<15:8>(v6768)
  t672 = extract<63:56>(v6907)
  t673 = extract<55:48>(v6907)
  t674 = extract<47:40>(v6907)
  t675 = extract<39:32>(v6907)
  t676 = extract<31:24>(v6907)
  t677 = extract<23:16>(v6907)
  t678 = extract<15:8>(v6907)
  t679 = extract<31:0>((v6955 + v6963))
  t680 = (v4227 & extract<31:0>(v6955))
  t681 = (v6968 + v6968)
  t682 = (v6965 - v6976)
  t683 = extract<31:24>(v6987)
  t684 = extract<23:16>(v6987)
  t685 = extract<15:8>(v6987)
  t686 = extract<31:0>(v6936)
  t687 = (v7003 & 0xfff000)
  t688 = (v7016 & 0xfff)
  t689 = (v6987 & 0xfff000)
  t690 = (v6987 & 0xfff)
  t691 = (extract<31:0>(v7049) * v7039)
  t692 = (v7039 * v7021)
  t693 = (v7008 >> 0xc)
  t694 = (v7039 * v7070)
  t695 = (v7031 >> 0xc)
  t696 = (v7021 * v7083)
  t697 = (v7083 * v7070)
  t698 = (v7096 + v7056)
  t699 = (v7091 >> 0xc)
  t700 = (v7112 + v7101)
  t701 = (v7078 >> 0xc)
  t702 = (v7131 + v7120)
  t703 = extract<31:0>(v6955)
  t704 = (v7174 & 0x1ffffff)
  t705 = (v6965 & 0x1ffffff)
  t706 = (v6987 & 0x1ffffff)
  t707 = (v7078 << 0xc)
  t708 = (v7205 + v7065)
  t709 = (v7091 << 0xc)
  t710 = (v7222 + v7213)
  t711 = extract<31:24>(v7230)
  t712 = extract<23:16>(v7230)
  t713 = extract<15:8>(v7230)
  t714 = (v7213 & 0xffffff)
  t715 = (v7230 & 0xffffff)
  t716 = extract<31:24>(v7256)
  t717 = extract<23:16>(v7256)
  t718 = extract<15:8>(v7256)
  t719 = (v7065 - v7248)
  t720 = (v7256 - v7248)
  t721 = ((extract<31:0>(v7286) + v7139) + zext<?>(v7290))
  t722 = (v7197 >> 0x18)
  t723 = (v7187 - v7179)
  t724 = (extract<31:0>(v7315) + zext<?>(v7324))
  t725 = (v7187 - v7197)
  t726 = (v7330 - zext<?>(v7341))
  t727 = extract<63:56>(v7348)
  t728 = extract<55:48>(v7348)
  t729 = extract<47:40>(v7348)
  t730 = extract<39:32>(v7348)
  t731 = extract<31:24>(v7347)
  t732 = extract<23:16>(v7347)
  t733 = extract<15:8>(v7347)
  t734 = extract<31:0>((v7308 + (v7348 * 0x2)))
  t735 = (v7367 * extract<31:0>(v6936))
  t736 = (v7370 + v7296)
  t737 = (v7375 << 0x18)
  t738 = (v7386 | v7256)
  t739 = extract<63:56>(v7510)
  t740 = extract<55:48>(v7510)
  t741 = extract<47:40>(v7510)
  t742 = extract<39:32>(v7510)
  t743 = extract<31:24>(v7510)
  t744 = extract<23:16>(v7510)
  t745 = extract<15:8>(v7510)
  t746 = extract<63:56>(v7681)
  t747 = extract<55:48>(v7681)
  t748 = extract<47:40>(v7681)
  t749 = extract<39:32>(v7681)
  t750 = extract<31:24>(v7681)
  t751 = extract<23:16>(v7681)
  t752 = extract<15:8>(v7681)
  t753 = extract<63:56>(v7761)
  t754 = extract<55:48>(v7761)
  t755 = extract<47:40>(v7761)
  t756 = extract<39:32>(v7761)
  t757 = extract<31:24>(v7761)
  t758 = extract<23:16>(v7761)
  t759 = extract<15:8>(v7761)
  t760 = extract<63:56>(v7792)
  t761 = extract<55:48>(v7792)
  t762 = extract<47:40>(v7792)
  t763 = extract<39:32>(v7792)
  t764 = extract<31:24>(v7792)
  t765 = extract<23:16>(v7792)
  t766 = extract<15:8>(v7792)
  t767 = extract<31:0>(v7854)
  t768 = (v7862 & 0x1ffffff)
  t769 = extract<31:0>((v7784 + v7854))
  t770 = (v7875 & 0x1ffffff)
  t771 = extract<31:0>(v7897)
  t772 = (v7904 & 0x1ffffff)
  t773 = (v7867 - v7878)
  t774 = (0x3fff80 + extract<31:0>(v7932))
  t775 = (extract<31:0>(v7897) + v7934)
  t776 = extract<31:0>(v7977)
  t777 = (v7943 & 0x1ffffff)
  t778 = (v7907 - v7993)
  t779 = extract<63:56>(v8018)
  t780 = extract<55:48>(v8018)
  t781 = extract<47:40>(v8018)
  t782 = extract<39:32>(v8018)
  t783 = extract<31:24>(v8018)
  t784 = extract<23:16>(v8018)
  t785 = extract<15:8>(v8018)
  t786 = extract<63:56>(v8031)
  t787 = extract<55:48>(v8031)
  t788 = extract<47:40>(v8031)
  t789 = extract<39:32>(v8031)
  t790 = extract<31:24>(v8031)
  t791 = extract<23:16>(v8031)
  t792 = extract<15:8>(v8031)
  t793 = extract<63:56>(v8055)
  t794 = extract<55:48>(v8055)
  t795 = extract<47:40>(v8055)
  t796 = extract<39:32>(v8055)
  t797 = extract<31:24>(v8055)
  t798 = extract<23:16>(v8055)
  t799 = extract<15:8>(v8055)
  t800 = (v7934 & 0x1ffffff)
  t801 = (extract<31:0>(v8084) & extract<31:0>(v7932))
  t802 = (v8086 | extract<31:0>(v8068))
  t803 = (v8094 + v7984)
  t804 = extract<63:56>(v8196)
  t805 = extract<55:48>(v8196)
  t806 = extract<47:40>(v8196)
  t807 = extract<39:32>(v8196)
  t808 = extract<31:24>(v8196)
  t809 = extract<23:16>(v8196)
  t810 = extract<15:8>(v8196)
  t811 = (v4825 - v4842)
  t812 = (v4568 >> 0x1)
  t813 = (v8384 + v4492)
  t814 = (v8392 + extract<31:0>(v8380))
  t815 = (v8401 << 0x19)
  t816 = (v8410 | v4842)
  t817 = extract<31:0>(v8493)
  t818 = (v8501 & 0xfff)
  t819 = (v7230 & 0xfff)
  t820 = (0xfff000 & extract<31:0>(v8493))
  t821 = (extract<31:0>(v8534) * v8516)
  t822 = (v8516 * v8506)
  t823 = (v7256 >> 0xc)
  t824 = (v8526 >> 0xc)
  t825 = (v8516 * v8563)
  t826 = (v8563 * v8555)
  t827 = (v8555 * v8506)
  t828 = (v8583 << 0xc)
  t829 = (v8590 + v8548)
  t830 = (v8571 << 0xc)
  t831 = (v8609 + v8598)
  t832 = (v8598 & 0xffffff)
  t833 = (v8617 & 0xffffff)
  t834 = (v8541 + v8576)
  t835 = (v8571 >> 0xc)
  t836 = (v8653 + v8644)
  t837 = (v8583 >> 0xc)
  t838 = (v8670 + v8661)
  t839 = (v8548 - v8628)
  t840 = (v8636 - v8628)
  t841 = ((extract<31:0>(v8726) + v8678) + zext<?>(v8743))
  t842 = (v7375 & 0xff)
  t843 = (v8760 * v8506)
  t844 = (v8768 + v8749)
  t845 = (v8773 << 0x18)
  t846 = (v8784 | v8636)
  t847 = (v8792 + v6987)
  t848 = (v8792 & 0x1ffffff)
  t849 = (v8802 & 0x1ffffff)
  t850 = (v8813 - v8821)
  t851 = (v8773 >> 0x1)
  t852 = (v8846 + v7347)
  t853 = (v8854 + extract<31:0>(v8844))
  t854 = (v8863 << 0x19)
  t855 = (v8872 | v8821)
  t856 = extract<63:56>(v8984)
  t857 = extract<55:48>(v8984)
  t858 = extract<47:40>(v8984)
  t859 = extract<39:32>(v8984)
  t860 = extract<31:24>(v8984)
  t861 = extract<23:16>(v8984)
  t862 = extract<15:8>(v8984)
  t863 = extract<63:56>(v9095)
  t864 = extract<55:48>(v9095)
  t865 = extract<47:40>(v9095)
  t866 = extract<39:32>(v9095)
  t867 = extract<31:24>(v9095)
  t868 = extract<23:16>(v9095)
  t869 = extract<15:8>(v9095)
  t870 = extract<63:56>(v9355)
  t871 = extract<55:48>(v9355)
  t872 = extract<47:40>(v9355)
  t873 = extract<39:32>(v9355)
  t874 = extract<31:24>(v9355)
  t875 = extract<23:16>(v9355)
  t876 = extract<15:8>(v9355)
  t877 = extract<63:56>(v9331)
  t878 = extract<55:48>(v9331)
  t879 = extract<47:40>(v9331)
  t880 = extract<39:32>(v9331)
  t881 = extract<31:24>(v9331)
  t882 = extract<23:16>(v9331)
  t883 = extract<15:8>(v9331)
  t884 = extract<63:56>(v9353)
  t885 = extract<55:48>(v9353)
  t886 = extract<47:40>(v9353)
  t887 = extract<39:32>(v9353)
  t888 = extract<31:24>(v9353)
  t889 = extract<23:16>(v9353)
  t890 = extract<15:8>(v9353)
  t891 = extract<63:56>(v9339)
  t892 = extract<55:48>(v9339)
  t893 = extract<47:40>(v9339)
  t894 = extract<39:32>(v9339)
  t895 = extract<31:24>(v9339)
  t896 = extract<23:16>(v9339)
  t897 = extract<15:8>(v9339)
  t898 = extract<63:56>(v9371)
  t899 = extract<55:48>(v9371)
  t900 = extract<47:40>(v9371)
  t901 = extract<39:32>(v9371)
  t902 = extract<31:24>(v9371)
  t903 = extract<23:16>(v9371)
  t904 = extract<15:8>(v9371)
  t905 = extract<63:56>(v9361)
  t906 = extract<55:48>(v9361)
  t907 = extract<47:40>(v9361)
  t908 = extract<39:32>(v9361)
  t909 = extract<31:24>(v9361)
  t910 = extract<23:16>(v9361)
  t911 = extract<15:8>(v9361)
  t912 = extract<63:56>(v9369)
  t913 = extract<55:48>(v9369)
  t914 = extract<47:40>(v9369)
  t915 = extract<39:32>(v9369)
  t916 = extract<31:24>(v9369)
  t917 = extract<23:16>(v9369)
  t918 = extract<15:8>(v9369)
  t919 = extract<63:56>(v9375)
  t920 = extract<55:48>(v9375)
  t921 = extract<47:40>(v9375)
  t922 = extract<39:32>(v9375)
  t923 = extract<31:24>(v9375)
  t924 = extract<23:16>(v9375)
  t925 = extract<15:8>(v9375)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140221e2a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14057356b: mov rbp, rsp
    rbp = v2783;

    // 0x140573575: mov r15, r12
    r15 = v2673;

    // 0x140573578: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x14057359f: mov rsi, rdx
    rsi = v2835;

    // 0x1405735a6: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140573607: imul r8, rsi
    r8 = v2949;

    // 0x14057363c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140573658: mov rbx, rdx
    rbx = v3038;

    // 0x14057365b: xor rbx, r8
    rbx = v3040;

    // 0x140573662: mov rcx, rbx
    rcx = v3051;

    // 0x140573669: mov r9, rbx
    r9 = v3051;

    // 0x140573680: mov r12, rdx
    r12 = v3038;

    // 0x140573683: xor r12, rbx
    r12 = v3087;

    // 0x14057368a: mov rcx, r12
    rcx = v3098;

    // 0x140573691: mov r13, r12
    r13 = v3098;

    // 0x140573698: shr r13, cl
    r13 = v3113;

    // 0x1405736cc: mov r12, rdx
    r12 = v3038;

    // 0x1405736d3: xor r12, rbx
    r12 = v3178;

    // 0x1405736da: mov rcx, r12
    rcx = v3200;

    // 0x1405736e1: mov r13, r12
    r13 = v3200;

    // 0x140573714: or rcx, r8
    rcx = v3158;

    // 0x140573724: xor rdx, r8
    rdx = v3303;

    // 0x14057372b: mov rcx, rdx
    rcx = v3312;

    // 0x140573732: mov r13, rdx
    r13 = v3312;

    // 0x140573743: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x14057374d: mov rax, qword ptr [r15 + 8]
    rax = v2048;

    // 0x140573758: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x140573760: mov rsi, qword ptr [r15 + 0x88]
    rsi = v2058;

    // 0x14057376b: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x140573776: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x140573784: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x140573792: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x1405737a0: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x1405737e9: imul r11, rcx
    r11 = v3017;

    // 0x1405737ed: mov rdx, rcx
    rdx = v3534;

    // 0x1405737fd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2988;

    // 0x14057381e: mov rcx, r8
    rcx = v3586;

    // 0x140573821: mov r9, r8
    r9 = v3586;

    // 0x14057382a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2869;

    // 0x140573832: add r11, rdi
    r11 = v3606;

    // 0x140573835: sub rcx, rdi
    rcx = v3598;

    // 0x140573845: sub rax, rdi
    rax = t1;

    // 0x140573852: add r12, rax
    r12 = t2;

    // 0x140573866: add rbx, r12
    rbx = v3665;

    // 0x140573869: mov rax, qword ptr [rbp - 8]
    rax = v2835;

    // 0x140573885: mov r8, rsi
    r8 = v3556;

    // 0x140573895: imul rdi, rdx
    rdi = v3723;

    // 0x1405738ad: mov r11, rcx
    r11 = v3744;

    // 0x1405738c3: mov r11, r9
    r11 = v3596;

    // 0x1405738d1: add r12, rbx
    r12 = v3790;

    // 0x1405738d4: sub r11, rbx
    r11 = v3782;

    // 0x140573905: mov rsi, rax
    rsi = v3685;

    // 0x140573919: add r13, rax
    r13 = v3860;

    // 0x140573931: mov r13, r14
    r13 = v2807;

    // 0x14057393a: mov r14, r8
    r14 = v3719;

    // 0x140573957: mov r8, qword ptr [rbp - 0x68]
    r8 = v3404;

    // 0x14057395b: mov r12, r8
    r12 = v3938;

    // 0x140573964: imul rbx, rdx
    rbx = v3921;

    // 0x14057397c: mov r12, r9
    r12 = v3596;

    // 0x140573989: add rbx, r11
    rbx = v4001;

    // 0x14057398c: sub r12, r11
    r12 = v3993;

    // 0x1405739a7: add rdi, rax
    rdi = v3860;

    // 0x1405739bb: mov rsi, r14
    rsi = v3917;

    // 0x1405739ce: imul rdi, rdx
    rdi = v4095;

    // 0x1405739d6: mov rcx, r9
    rcx = v3596;

    // 0x1405739e3: mov r14, r15
    r14 = v3614;

    // 0x140573a12: mov r9, rdi
    r9 = v4185;

    // 0x140573a22: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4197;

    // 0x140573a37: movzx ecx, byte ptr [rax + rcx]
    rcx = t3;

    // 0x140573a58: imul rsi, rdx
    rsi = v4249;

    // 0x140573a6b: mov eax, ecx
    rax = t3;

    // 0x140573a6d: and eax, 0xffffff97
    rax = t4;

    // 0x140573a70: add eax, eax
    rax = t5;

    // 0x140573a72: neg eax
    rax = t6;

    // 0x140573a74: lea r15d, [rcx + rax]
    r15 = t7;

    // 0x140573a78: add r15d, 0x97
    r15 = t8;

    // 0x140573a7f: mov r8, rcx
    r8 = v4228;

    // 0x140573a8b: mov eax, r15d
    rax = t8;

    // 0x140573a8e: and eax, ecx
    rax = t9;

    // 0x140573a95: mov ecx, r15d
    rcx = t8;

    // 0x140573a98: and ecx, edx
    rcx = t10;

    // 0x140573a9a: lea r11d, [rcx + rcx*8]
    r11 = t11;

    // 0x140573a9e: shr eax, 0xc
    rax = t12;

    // 0x140573aa1: lea edi, [rax + rax*8]
    rdi = t13;

    // 0x140573aa4: mov eax, edi
    rax = t13;

    // 0x140573aa6: shl eax, 0xc
    rax = t14;

    // 0x140573aa9: add eax, r11d
    rax = t15;

    // 0x140573ab1: mov r12d, eax
    r12 = t15;

    // 0x140573ab4: and r12d, ecx
    r12 = t16;

    // 0x140573ab7: mov ecx, eax
    rcx = t15;

    // 0x140573ab9: and ecx, edx
    rcx = t17;

    // 0x140573abb: shl ecx, 3
    rcx = t18;

    // 0x140573abe: and eax, 0x1ff000
    rax = t19;

    // 0x140573ac3: mov ebx, r12d
    rbx = t16;

    // 0x140573ac6: shr ebx, 0x15
    rbx = t20;

    // 0x140573ac9: shr edi, 0xc
    rdi = t21;

    // 0x140573ad1: seta dl
    rdx = t22;

    // 0x140573ada: lea r12d, [r8 + r11]
    r12 = t23;

    // 0x140573ae4: setb r8b
    r8 = t24;

    // 0x140573aeb: sbb r8d, 0
    r8 = t25;

    // 0x140573af6: mov r11d, r8d
    r11 = t25;

    // 0x140573af9: shld r11d, r15d, 1
    r11 = t26;

    // 0x140573afe: lea r8d, [r11 + r11*8]
    r8 = t27;

    // 0x140573b02: add r8d, edi
    r8 = t28;

    // 0x140573b05: add r8d, edx
    r8 = t29;

    // 0x140573b08: lea eax, [rcx + rax*8]
    rax = t30;

    // 0x140573b10: and r8d, edx
    r8 = t31;

    // 0x140573b13: shl r8d, 3
    r8 = t32;

    // 0x140573b19: adc r8d, ebx
    r8 = t33;

    // 0x140573b23: mov ecx, r8d
    rcx = t33;

    // 0x140573b26: shl ecx, 0x18
    rcx = t34;

    // 0x140573b29: or ecx, eax
    rcx = t35;

    // 0x140573b2b: add r15d, ecx
    r15 = t36;

    // 0x140573b2e: mov r8d, ecx
    r8 = t35;

    // 0x140573b31: mov r12d, r15d
    r12 = t36;

    // 0x140573b34: and r15d, edx
    r15 = t37;

    // 0x140573b41: mov rdi, r15
    rdi = v4620;

    // 0x140573b44: mov rax, r15
    rax = v4620;

    // 0x140573b47: xor rdi, rdx
    rdi = t38;

    // 0x140573b4a: imul rdi, rdx
    rdi = t39;

    // 0x140573b4e: mov rcx, rdi
    rcx = v4640;

    // 0x140573b51: shr rcx, 0x3c
    rcx = t40;

    // 0x140573b55: mov r15, rdi
    r15 = v4640;

    // 0x140573b58: shr r15, 0x20
    r15 = t41;

    // 0x140573b5c: shr r15, cl
    r15 = t42;

    // 0x140573b5f: xor r15, rdi
    r15 = t43;

    // 0x140573b62: imul r15, rdx
    r15 = t44;

    // 0x140573b70: mov r11, rax
    r11 = v4631;

    // 0x140573b73: xor r11, rdx
    r11 = t45;

    // 0x140573b76: imul r11, rdx
    r11 = t46;

    // 0x140573b7a: mov rcx, r11
    rcx = v4691;

    // 0x140573b7d: shr rcx, 0x3c
    rcx = t47;

    // 0x140573b81: mov rdi, r11
    rdi = v4691;

    // 0x140573b84: shr rdi, 0x20
    rdi = t48;

    // 0x140573b88: shr rdi, cl
    rdi = t49;

    // 0x140573b8b: xor rdi, r11
    rdi = t50;

    // 0x140573b8e: imul rdi, rdx
    rdi = t51;

    // 0x140573b92: xor rdi, r15
    rdi = t52;

    // 0x140573b9f: mov r11, rax
    r11 = v4631;

    // 0x140573ba6: xor r11, rdx
    r11 = t53;

    // 0x140573ba9: imul r11, rdx
    r11 = t54;

    // 0x140573bad: mov rcx, r11
    rcx = v4760;

    // 0x140573bb0: shr rcx, 0x3c
    rcx = t55;

    // 0x140573bb4: mov rbx, r11
    rbx = v4760;

    // 0x140573bb7: shr rbx, 0x20
    rbx = t56;

    // 0x140573bbb: shr rbx, cl
    rbx = t57;

    // 0x140573bc8: xor rcx, rdi
    rcx = t58;

    // 0x140573bcb: xor rbx, r11
    rbx = t59;

    // 0x140573bce: imul rbx, rdx
    rbx = t60;

    // 0x140573bd2: xor rbx, r15
    rbx = t61;

    // 0x140573bdf: xor rdx, rbx
    rdx = t62;

    // 0x140573be2: and r8d, 0x1fffff8
    r8 = t63;

    // 0x140573bf5: and r12d, edi
    r12 = t64;

    // 0x140573c01: or rdx, rcx
    rdx = t65;

    // 0x140573c04: sete dil
    rdi = t66;

    // 0x140573c12: mov r11, rax
    r11 = v4631;

    // 0x140573c15: xor r11, rdx
    r11 = t67;

    // 0x140573c18: imul r11, rdx
    r11 = t68;

    // 0x140573c1c: mov rcx, r11
    rcx = v4884;

    // 0x140573c1f: shr rcx, 0x3c
    rcx = t69;

    // 0x140573c23: mov rbx, r11
    rbx = v4884;

    // 0x140573c26: shr rbx, 0x20
    rbx = t70;

    // 0x140573c2a: shr rbx, cl
    rbx = t71;

    // 0x140573c2d: xor rbx, r11
    rbx = t72;

    // 0x140573c30: imul rbx, rdx
    rbx = t73;

    // 0x140573c34: xor rbx, r15
    rbx = t74;

    // 0x140573c49: sete al
    rax = t75;

    // 0x140573c4c: and eax, edi
    rax = t76;

    // 0x140573c52: imul r10, rax
    r10 = t77;

    // 0x140573c56: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2988;

    // 0x140573c5d: add rcx, r10
    rcx = t78;

    // 0x140573c60: add rcx, -0x70
    rcx = t79;

    // 0x140573c64: mov rax, qword ptr [rbp - 0x28]
    rax = v3596;

    // 0x140573c6b: mov rbx, r14
    rbx = v4140;

    // 0x140573c72: add r9, rcx
    r9 = v4261;

    // 0x140573c79: sub rax, rcx
    rax = v4996;

    // 0x140573cbf: add rdx, rsi
    rdx = v5094;

    // 0x140573cd0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3391;

    // 0x140573cd4: mov rdx, rdi
    rdx = v5127;

    // 0x140573cd7: xor rdx, rsi
    rdx = t80;

    // 0x140573cda: imul rdx, rsi
    rdx = t81;

    // 0x140573cde: mov rcx, rdx
    rcx = v5138;

    // 0x140573ce1: shr rcx, 0x3c
    rcx = t82;

    // 0x140573ce5: mov r10, rdx
    r10 = v5138;

    // 0x140573ce8: shr r10, 0x20
    r10 = t83;

    // 0x140573cec: shr r10, cl
    r10 = t84;

    // 0x140573cef: xor r10, rdx
    r10 = t85;

    // 0x140573cfc: mov r11, rdi
    r11 = v5127;

    // 0x140573cff: mov r8, rdi
    r8 = v5127;

    // 0x140573d02: xor r11, rdx
    r11 = t86;

    // 0x140573d05: imul r11, rdx
    r11 = t87;

    // 0x140573d09: mov rcx, r11
    rcx = v5187;

    // 0x140573d0c: shr rcx, 0x3c
    rcx = t88;

    // 0x140573d10: mov rdi, r11
    rdi = v5187;

    // 0x140573d13: shr rdi, 0x20
    rdi = t89;

    // 0x140573d17: shr rdi, cl
    rdi = t90;

    // 0x140573d1a: imul r10, rsi
    r10 = t91;

    // 0x140573d1e: xor rdi, r11
    rdi = t92;

    // 0x140573d21: imul rdi, rdx
    rdi = t93;

    // 0x140573d25: xor r10, rdi
    r10 = t94;

    // 0x140573d32: mov r11, r8
    r11 = v5178;

    // 0x140573d35: xor r11, rdx
    r11 = t95;

    // 0x140573d38: imul r11, rdx
    r11 = t96;

    // 0x140573d3c: mov rcx, r11
    rcx = v5249;

    // 0x140573d3f: shr rcx, 0x3c
    rcx = t97;

    // 0x140573d43: mov r14, r11
    r14 = v5249;

    // 0x140573d46: shr r14, 0x20
    r14 = t98;

    // 0x140573d4a: shr r14, cl
    r14 = t99;

    // 0x140573d57: add rsi, r10
    rsi = t100;

    // 0x140573d5a: xor r14, r11
    r14 = t101;

    // 0x140573d5d: imul r14, rdx
    r14 = t102;

    // 0x140573d61: xor r14, rdi
    r14 = t103;

    // 0x140573d6e: xor rdx, r14
    rdx = t104;

    // 0x140573d7b: mov r11, r8
    r11 = v5178;

    // 0x140573d7e: xor r11, r10
    r11 = t105;

    // 0x140573d81: imul r11, r10
    r11 = t106;

    // 0x140573d85: mov rcx, r11
    rcx = v5326;

    // 0x140573d88: shr rcx, 0x3c
    rcx = t107;

    // 0x140573d8c: mov r14, r11
    r14 = v5326;

    // 0x140573d8f: shr r14, 0x20
    r14 = t108;

    // 0x140573d93: shr r14, cl
    r14 = t109;

    // 0x140573d96: xor r14, r11
    r14 = t110;

    // 0x140573d99: imul r14, r10
    r14 = t111;

    // 0x140573d9d: xor r14, rdi
    r14 = t112;

    // 0x140573daa: xor rcx, r14
    rcx = t113;

    // 0x140573db9: or rcx, rdx
    rcx = t114;

    // 0x140573dbc: sete r10b
    r10 = t115;

    // 0x140573dca: mov r11, r8
    r11 = v5178;

    // 0x140573dcd: xor r11, rdx
    r11 = t116;

    // 0x140573dd0: imul r11, rdx
    r11 = t117;

    // 0x140573dd4: mov rcx, r11
    rcx = v5424;

    // 0x140573dd7: shr rcx, 0x3c
    rcx = t118;

    // 0x140573ddb: mov r14, r11
    r14 = v5424;

    // 0x140573dde: shr r14, 0x20
    r14 = t119;

    // 0x140573de2: shr r14, cl
    r14 = t120;

    // 0x140573de5: xor r14, r11
    r14 = t121;

    // 0x140573de8: imul r14, rdx
    r14 = t122;

    // 0x140573dec: xor r14, rdi
    r14 = t123;

    // 0x140573e01: sete cl
    rcx = t124;

    // 0x140573e04: and ecx, r10d
    rcx = t125;

    // 0x140573e07: mov r8, rcx
    r8 = v5486;

    // 0x140573e1b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3038;

    // 0x140573e1f: xor r9, rdx
    r9 = v5506;

    // 0x140573e26: mov rcx, r9
    rcx = v5517;

    // 0x140573e2d: mov rdi, r9
    rdi = v5517;

    // 0x140573e42: imul rsi, r8
    rsi = t126;

    // 0x140573e46: sub rdi, rsi
    rdi = t127;

    // 0x140573e53: add r9, rdi
    r9 = t128;

    // 0x140573e56: imul r9, qword ptr [rbp - 0x40]
    r9 = v5578;

    // 0x140573e5b: add r9, rsi
    r9 = t129;

    // 0x140573e68: mov r8, qword ptr [rbp - 0x98]
    r8 = v3365;

    // 0x140573e6f: mov rdi, r8
    rdi = v5600;

    // 0x140573e72: xor rdi, rsi
    rdi = t130;

    // 0x140573e75: imul rdi, rsi
    rdi = t131;

    // 0x140573e79: mov rcx, rdi
    rcx = v5611;

    // 0x140573e7c: shr rcx, 0x3c
    rcx = t132;

    // 0x140573e80: mov r10, rdi
    r10 = v5611;

    // 0x140573e83: shr r10, 0x20
    r10 = t133;

    // 0x140573e87: shr r10, cl
    r10 = t134;

    // 0x140573e94: mov r11, r8
    r11 = v5600;

    // 0x140573e97: xor r11, rdx
    r11 = t135;

    // 0x140573e9a: imul r11, rdx
    r11 = t136;

    // 0x140573e9e: mov rcx, r11
    rcx = v5651;

    // 0x140573ea1: shr rcx, 0x3c
    rcx = t137;

    // 0x140573ea5: mov r14, r11
    r14 = v5651;

    // 0x140573ea8: shr r14, 0x20
    r14 = t138;

    // 0x140573eac: shr r14, cl
    r14 = t139;

    // 0x140573eaf: xor r10, rdi
    r10 = t140;

    // 0x140573eb2: imul r10, rsi
    r10 = t141;

    // 0x140573eb6: xor r14, r11
    r14 = t142;

    // 0x140573eb9: imul r14, rdx
    r14 = t143;

    // 0x140573ebd: xor r14, r10
    r14 = t144;

    // 0x140573eca: xor rsi, r14
    rsi = t145;

    // 0x140573ed7: mov rdi, r8
    rdi = v5600;

    // 0x140573eda: xor rdi, rdx
    rdi = t146;

    // 0x140573edd: imul rdi, rdx
    rdi = t147;

    // 0x140573ee1: mov rcx, rdi
    rcx = v5729;

    // 0x140573ee4: shr rcx, 0x3c
    rcx = t148;

    // 0x140573ee8: mov r11, rdi
    r11 = v5729;

    // 0x140573eeb: shr r11, 0x20
    r11 = t149;

    // 0x140573eef: shr r11, cl
    r11 = t150;

    // 0x140573ef2: xor r11, rdi
    r11 = t151;

    // 0x140573ef5: imul r11, rdx
    r11 = t152;

    // 0x140573ef9: xor r11, r10
    r11 = t153;

    // 0x140573f06: xor rdi, r11
    rdi = t154;

    // 0x140573f13: mov r11, r8
    r11 = v5600;

    // 0x140573f16: xor r11, rdx
    r11 = t155;

    // 0x140573f19: imul r11, rdx
    r11 = t156;

    // 0x140573f1d: mov rcx, r11
    rcx = v5796;

    // 0x140573f20: shr rcx, 0x3c
    rcx = t157;

    // 0x140573f24: mov r14, r11
    r14 = v5796;

    // 0x140573f27: shr r14, 0x20
    r14 = t158;

    // 0x140573f2b: shr r14, cl
    r14 = t159;

    // 0x140573f2e: or rdi, rsi
    rdi = t160;

    // 0x140573f31: xor r14, r11
    r14 = t161;

    // 0x140573f34: imul r14, rdx
    r14 = t162;

    // 0x140573f38: xor r14, r10
    r14 = t163;

    // 0x140573f45: xor rcx, r14
    rcx = t164;

    // 0x140573f57: sub r13, r9
    r13 = t165;

    // 0x140573f67: or rcx, rdi
    rcx = t166;

    // 0x140573f6a: sete sil
    rsi = t167;

    // 0x140573f78: mov rdi, r8
    rdi = v5600;

    // 0x140573f7b: xor rdi, rdx
    rdi = t168;

    // 0x140573f7e: imul rdi, rdx
    rdi = t169;

    // 0x140573f82: mov rcx, rdi
    rcx = v5922;

    // 0x140573f85: shr rcx, 0x3c
    rcx = t170;

    // 0x140573f89: mov r11, rdi
    r11 = v5922;

    // 0x140573f8c: shr r11, 0x20
    r11 = t171;

    // 0x140573f90: shr r11, cl
    r11 = t172;

    // 0x140573f93: xor r11, rdi
    r11 = t173;

    // 0x140573f96: imul r11, rdx
    r11 = t174;

    // 0x140573f9a: xor r11, r10
    r11 = t175;

    // 0x140573fa4: mov rcx, r11
    rcx = v5962;

    // 0x140573fa7: sub rcx, r9
    rcx = t176;

    // 0x140573faa: sub rcx, r13
    rcx = v5982;

    // 0x140573fb7: add r10, rcx
    r10 = t177;

    // 0x140573fc4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4631;

    // 0x140573fc8: xor rdi, rdx
    rdi = t178;

    // 0x140573fcb: imul rdi, rdx
    rdi = t179;

    // 0x140573fcf: mov rcx, rdi
    rcx = v6019;

    // 0x140573fd2: shr rcx, 0x3c
    rcx = t180;

    // 0x140573fd6: mov r11, rdi
    r11 = v6019;

    // 0x140573fd9: shr r11, 0x20
    r11 = t181;

    // 0x140573fdd: shr r11, cl
    r11 = t182;

    // 0x140573fe0: xor r11, rdi
    r11 = t183;

    // 0x140573fe3: imul r11, rdx
    r11 = t184;

    // 0x140573fe7: xor r11, r15
    r11 = t185;

    // 0x140573ff4: add r8, r11
    r8 = t186;

    // 0x140574004: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4946;

    // 0x14057401a: add rax, r9
    rax = v5590;

    // 0x14057401d: sub r8, rax
    r8 = t187;

    // 0x140574024: add rax, r8
    rax = v6142;

    // 0x140574031: sub r15, rax
    r15 = t188;

    // 0x14057403e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3378;

    // 0x140574042: mov r14, rsi
    r14 = v6182;

    // 0x140574045: xor r14, r11
    r14 = t189;

    // 0x140574048: imul r14, r11
    r14 = t190;

    // 0x14057404c: mov rcx, r14
    rcx = v6193;

    // 0x14057404f: shr rcx, 0x3c
    rcx = t191;

    // 0x140574053: mov rdx, r14
    rdx = v6193;

    // 0x140574056: shr rdx, 0x20
    rdx = t192;

    // 0x14057405a: shr rdx, cl
    rdx = t193;

    // 0x14057405d: xor rdx, r14
    rdx = t194;

    // 0x14057406a: mov rax, rsi
    rax = v6182;

    // 0x14057406d: xor rax, r12
    rax = t195;

    // 0x140574070: imul rax, r12
    rax = t196;

    // 0x140574074: mov rcx, rax
    rcx = v6240;

    // 0x140574077: shr rcx, 0x3c
    rcx = t197;

    // 0x14057407b: mov r14, rax
    r14 = v6240;

    // 0x14057407e: shr r14, 0x20
    r14 = t198;

    // 0x140574082: shr r14, cl
    r14 = t199;

    // 0x140574085: imul rdx, r11
    rdx = t200;

    // 0x140574089: xor r14, rax
    r14 = t201;

    // 0x14057408c: imul r14, r12
    r14 = t202;

    // 0x140574090: xor r14, rdx
    r14 = t203;

    // 0x14057409d: mov r11, rsi
    r11 = v6182;

    // 0x1405740a0: xor r11, rax
    r11 = t204;

    // 0x1405740a3: imul r11, rax
    r11 = t205;

    // 0x1405740a7: mov rcx, r11
    rcx = v6302;

    // 0x1405740aa: shr rcx, 0x3c
    rcx = t206;

    // 0x1405740ae: mov r12, r11
    r12 = v6302;

    // 0x1405740b1: shr r12, 0x20
    r12 = t207;

    // 0x1405740b5: shr r12, cl
    r12 = t208;

    // 0x1405740c2: xor rcx, r14
    rcx = t209;

    // 0x1405740c5: xor r12, r11
    r12 = t210;

    // 0x1405740c8: imul r12, rax
    r12 = t211;

    // 0x1405740cc: xor r12, rdx
    r12 = t212;

    // 0x1405740d9: xor r11, r12
    r11 = t213;

    // 0x1405740dc: or r11, rcx
    r11 = t214;

    // 0x1405740e9: mov r14, rsi
    r14 = v6182;

    // 0x1405740ec: mov rbx, rsi
    rbx = v6182;

    // 0x1405740ef: xor r14, rax
    r14 = t215;

    // 0x1405740f2: imul r14, rax
    r14 = t216;

    // 0x1405740f6: mov rcx, r14
    rcx = v6387;

    // 0x1405740f9: shr rcx, 0x3c
    rcx = t217;

    // 0x1405740fd: mov r12, r14
    r12 = v6387;

    // 0x140574100: shr r12, 0x20
    r12 = t218;

    // 0x140574104: shr r12, cl
    r12 = t219;

    // 0x140574107: xor r12, r14
    r12 = t220;

    // 0x14057410a: imul r12, rax
    r12 = t221;

    // 0x14057410e: xor r12, rdx
    r12 = t222;

    // 0x14057411b: xor rax, r12
    rax = t223;

    // 0x14057411e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3900;

    // 0x140574122: mov r14, qword ptr [rbp - 8]
    r14 = v2835;

    // 0x140574139: or rax, r11
    rax = t224;

    // 0x14057413c: sete dil
    rdi = t225;

    // 0x14057414a: mov rax, rbx
    rax = v6378;

    // 0x14057414d: xor rax, rsi
    rax = t226;

    // 0x140574150: imul rax, rsi
    rax = t227;

    // 0x140574154: mov rcx, rax
    rcx = v6498;

    // 0x140574157: shr rcx, 0x3c
    rcx = t228;

    // 0x14057415b: mov r11, rax
    r11 = v6498;

    // 0x14057415e: shr r11, 0x20
    r11 = t229;

    // 0x140574162: shr r11, cl
    r11 = t230;

    // 0x140574165: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5010;

    // 0x140574169: mov r12, qword ptr [rbp - 0x78]
    r12 = v5106;

    // 0x14057416d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5382;

    // 0x14057417f: xor r11, rax
    r11 = t231;

    // 0x140574182: imul r11, rsi
    r11 = t232;

    // 0x140574186: xor r11, rdx
    r11 = t233;

    // 0x140574189: sub r11, r9
    r11 = t234;

    // 0x14057418c: sub r11, r13
    r11 = v6580;

    // 0x14057418f: sub r11, r10
    r11 = v6588;

    // 0x140574192: sub r11, r8
    r11 = v6596;

    // 0x140574195: sub r11, r15
    r11 = v6604;

    // 0x1405741a2: add rax, r11
    rax = t235;

    // 0x1405741a5: add r9, qword ptr [rbp - 0xe0]
    r9 = t236;

    // 0x1405741ac: add r9, qword ptr [rbp - 0x20]
    r9 = v6630;

    // 0x1405741b0: add r9, r8
    r9 = v6638;

    // 0x1405741b3: add r9, r15
    r9 = v6646;

    // 0x1405741c0: add rcx, r9
    rcx = t237;

    // 0x1405741c7: add rcx, rax
    rcx = v6664;

    // 0x1405741d8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3365;

    // 0x1405741df: mov rax, rcx
    rax = v6697;

    // 0x1405741e2: imul rax, rsi
    rax = t238;

    // 0x1405741e6: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5486;

    // 0x1405741ed: imul r10, rcx
    r10 = t239;

    // 0x1405741f1: mov rdx, rcx
    rdx = v6697;

    // 0x1405741f8: imul rbx, r10
    rbx = t240;

    // 0x140574206: imul r10, rcx
    r10 = t241;

    // 0x14057420a: add r10, rax
    r10 = t242;

    // 0x140574218: imul r15, rdx
    r15 = t243;

    // 0x14057421c: add r15, rbx
    r15 = t244;

    // 0x14057421f: mov rax, qword ptr [rbp - 0xd8]
    rax = v3430;

    // 0x140574226: add rax, r15
    rax = t245;

    // 0x140574229: imul rax, qword ptr [rbp - 0x40]
    rax = v6760;

    // 0x140574232: imul rcx, rdx
    rcx = t246;

    // 0x140574236: sub rbx, rax
    rbx = t247;

    // 0x140574239: add rbx, rcx
    rbx = t248;

    // 0x140574246: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4631;

    // 0x14057424a: mov rdx, rsi
    rdx = v6805;

    // 0x14057424d: xor rdx, rax
    rdx = t249;

    // 0x140574250: imul rdx, rax
    rdx = t250;

    // 0x140574254: mov rcx, rdx
    rcx = v6816;

    // 0x140574257: shr rcx, 0x3c
    rcx = t251;

    // 0x14057425b: mov rdi, rdx
    rdi = v6816;

    // 0x14057425e: shr rdi, 0x20
    rdi = t252;

    // 0x140574262: shr rdi, cl
    rdi = t253;

    // 0x140574265: xor rdi, rdx
    rdi = t254;

    // 0x140574268: imul rdi, rax
    rdi = t255;

    // 0x140574276: mov rdx, rsi
    rdx = v6805;

    // 0x140574279: xor rdx, rax
    rdx = t256;

    // 0x14057427c: imul rdx, rax
    rdx = t257;

    // 0x140574280: mov rcx, rdx
    rcx = v6867;

    // 0x140574283: mov rsi, rdx
    rsi = v6867;

    // 0x140574286: shr rcx, 0x3c
    rcx = t258;

    // 0x14057428a: shr rdx, 0x20
    rdx = t259;

    // 0x14057428e: shr rdx, cl
    rdx = t260;

    // 0x140574291: xor rdx, rsi
    rdx = t261;

    // 0x140574294: imul rdx, rax
    rdx = t262;

    // 0x140574298: xor rdx, rdi
    rdx = t263;

    // 0x1405742a5: xor rax, rdx
    rax = t264;

    // 0x1405742b6: add r14, rax
    r14 = t265;

    // 0x1405742c3: xor rax, rdx
    rax = t266;

    // 0x1405742d0: add r10, rax
    r10 = t267;

    // 0x1405742d3: mov rax, qword ptr [rbp - 0x48]
    rax = v4228;

    // 0x1405742d7: lea edx, [r10 + rax]
    rdx = t268;

    // 0x1405742db: and eax, r10d
    rax = t269;

    // 0x1405742de: add eax, eax
    rax = t270;

    // 0x1405742e0: mov r13d, edx
    r13 = t268;

    // 0x1405742e3: sub edx, eax
    rdx = t271;

    // 0x1405742e8: mov r8d, r14d
    r8 = t272;

    // 0x1405742f0: and r8d, ecx
    r8 = t273;

    // 0x1405742f3: mov eax, r14d
    rax = t274;

    // 0x1405742fb: and eax, esi
    rax = t275;

    // 0x1405742fd: mov r9d, edx
    r9 = t271;

    // 0x140574300: and r9d, ecx
    r9 = t276;

    // 0x140574303: and edx, esi
    rdx = t277;

    // 0x140574305: mov rdi, r14
    rdi = v6936;

    // 0x140574308: shr rdi, 0x18
    rdi = t278;

    // 0x14057430c: imul edi, edx
    rdi = t279;

    // 0x14057430f: mov ecx, edx
    rcx = t277;

    // 0x140574311: mov esi, edx
    rsi = t277;

    // 0x140574313: imul esi, eax
    rsi = t280;

    // 0x140574316: shr r8d, 0xc
    r8 = t281;

    // 0x14057431a: imul ecx, r8d
    rcx = t282;

    // 0x14057431e: shr r9d, 0xc
    r9 = t283;

    // 0x140574322: imul eax, r9d
    rax = t284;

    // 0x140574326: imul r9d, r8d
    r9 = t285;

    // 0x14057432a: add r9d, edi
    r9 = t286;

    // 0x14057432d: mov r12d, eax
    r12 = t284;

    // 0x140574330: shr eax, 0xc
    rax = t287;

    // 0x140574333: add eax, r9d
    rax = t288;

    // 0x140574336: mov edi, ecx
    rdi = t282;

    // 0x140574338: shr ecx, 0xc
    rcx = t289;

    // 0x14057433b: add ecx, eax
    rcx = t290;

    // 0x14057433d: mov rax, qword ptr [rbp - 0x38]
    rax = v6087;

    // 0x140574341: or rax, qword ptr [rbp - 0x10]
    rax = v5878;

    // 0x14057434c: mov r11, rbx
    r11 = v6795;

    // 0x140574353: mov r8d, r10d
    r8 = t291;

    // 0x14057435b: and r8d, eax
    r8 = t292;

    // 0x14057435e: and r13d, eax
    r13 = t293;

    // 0x140574361: mov edx, dword ptr [rbp - 0x30]
    rdx = t271;

    // 0x140574364: and edx, eax
    rdx = t294;

    // 0x140574366: shl edi, 0xc
    rdi = t295;

    // 0x140574369: add edi, esi
    rdi = t296;

    // 0x14057436b: shl r12d, 0xc
    r12 = t297;

    // 0x14057436f: add r12d, edi
    r12 = t298;

    // 0x14057437c: and edi, r9d
    rdi = t299;

    // 0x14057437f: and r12d, r9d
    r12 = t300;

    // 0x14057438a: seta al
    rax = t301;

    // 0x140574390: adc eax, ecx
    rax = t302;

    // 0x140574392: mov ecx, edx
    rcx = t294;

    // 0x140574394: shr ecx, 0x18
    rcx = t303;

    // 0x140574397: shr r10, 0x19
    r10 = t304;

    // 0x14057439e: adc r10d, 0
    r10 = t305;

    // 0x1405743a5: sbb r10d, 0
    r10 = t306;

    // 0x1405743ad: lea r13d, [rcx + r10*2]
    r13 = t307;

    // 0x1405743b1: imul r13d, r14d
    r13 = t308;

    // 0x1405743b5: add r13d, eax
    r13 = t309;

    // 0x1405743b8: mov eax, r13d
    rax = t309;

    // 0x1405743bb: shl eax, 0x18
    rax = t310;

    // 0x1405743be: or eax, r12d
    rax = t311;

    // 0x1405743cb: imul rax, rcx
    rax = t312;

    // 0x1405743cf: sub r15, r11
    r15 = v6750;

    // 0x1405743d2: mov r9, qword ptr [rbp - 8]
    r9 = v6768;

    // 0x1405743d6: sub r15, r9
    r15 = t313;

    // 0x1405743d9: add r15, rax
    r15 = t314;

    // 0x1405743dc: add r9, qword ptr [rbp - 0xf8]
    r9 = t315;

    // 0x1405743e3: sub rbx, r11
    rbx = v6795;

    // 0x1405743e6: add r9, r11
    r9 = v7434;

    // 0x1405743e9: mov r8, qword ptr [rbp - 0x18]
    r8 = v6107;

    // 0x1405743f1: sub rbx, r15
    rbx = v7442;

    // 0x1405743f4: add r9, r15
    r9 = v7450;

    // 0x1405743f7: mov r11, qword ptr [rbp - 0x100]
    r11 = v6544;

    // 0x1405743fe: mov rax, r11
    rax = v7480;

    // 0x140574401: mov r14, qword ptr [rbp - 0x108]
    r14 = v6454;

    // 0x140574408: or rax, r14
    rax = v7484;

    // 0x14057440f: mov r10, rax
    r10 = v7486;

    // 0x140574416: add r9, rbx
    r9 = v7472;

    // 0x140574427: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3900;

    // 0x14057442e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3404;

    // 0x140574432: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3378;

    // 0x140574436: sub rcx, rdx
    rcx = t316;

    // 0x140574439: sub rcx, rax
    rcx = t317;

    // 0x14057443c: mov rsi, rcx
    rsi = v7552;

    // 0x140574449: add rcx, rsi
    rcx = t318;

    // 0x14057444c: or r14, qword ptr [rbp - 0x10]
    r14 = v5878;

    // 0x140574450: or r14, r11
    r14 = v7480;

    // 0x140574453: or r14, qword ptr [rbp - 0x130]
    r14 = v3274;

    // 0x14057445a: or r14, qword ptr [rbp - 0x128]
    r14 = v3517;

    // 0x140574461: or r14, qword ptr [rbp - 0x88]
    r14 = v3165;

    // 0x140574478: mov rax, r8
    rax = v7458;

    // 0x14057447b: or rax, qword ptr [rbp - 0x38]
    rax = v6087;

    // 0x14057447f: or r14, rax
    r14 = v7627;

    // 0x140574482: mov r8, rax
    r8 = v7627;

    // 0x140574490: add rsi, rcx
    rsi = v7617;

    // 0x14057449d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3443;

    // 0x1405744a4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3391;

    // 0x1405744a8: sub rdx, rcx
    rdx = t319;

    // 0x1405744b5: or rax, r8
    rax = v7702;

    // 0x1405744bf: imul rax, rdx
    rax = v7681;

    // 0x1405744c3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3456;

    // 0x1405744ca: sub rdx, rcx
    rdx = t320;

    // 0x1405744cd: sub rdx, rax
    rdx = t321;

    // 0x1405744d0: add rax, rcx
    rax = t322;

    // 0x1405744d7: add rdx, rax
    rdx = v7749;

    // 0x1405744ef: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2850;

    // 0x1405744fa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5486;

    // 0x140574501: or rdx, qword ptr [rbp - 0x40]
    rdx = t323;

    // 0x140574509: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7150;

    // 0x140574510: or r9, rdx
    r9 = v7792;

    // 0x140574513: imul r9, r8
    r9 = t324;

    // 0x140574521: mov r12, r9
    r12 = v7819;

    // 0x140574524: imul r12, rdx
    r12 = t325;

    // 0x140574528: add r12, rcx
    r12 = t326;

    // 0x14057452b: imul r9, rax
    r9 = t327;

    // 0x140574539: xor rax, qword ptr [rbp - 0x20]
    rax = t328;

    // 0x140574547: add rdx, rax
    rdx = t329;

    // 0x14057454a: mov ebx, edx
    rbx = t330;

    // 0x140574551: and ebx, ecx
    rbx = t331;

    // 0x140574553: lea eax, [r8 + rdx]
    rax = t332;

    // 0x140574557: and eax, ecx
    rax = t333;

    // 0x140574559: mov r10, r8
    r10 = v7784;

    // 0x140574560: mov r11, rdx
    r11 = v7854;

    // 0x140574563: shr r11, 0x19
    r11 = t334;

    // 0x140574567: mov edi, r11d
    rdi = t335;

    // 0x14057456a: and edi, ecx
    rdi = t336;

    // 0x140574576: seta cl
    rcx = t337;

    // 0x140574579: add r10d, ecx
    r10 = t338;

    // 0x14057457c: add r11d, r10d
    r11 = t339;

    // 0x14057457f: mov ebx, r11d
    rbx = t339;

    // 0x140574582: shl r11, 0x19
    r11 = t340;

    // 0x140574586: or rax, r11
    rax = t341;

    // 0x140574589: mov r11, r8
    r11 = v7784;

    // 0x140574590: shr rdx, 0x32
    rdx = t342;

    // 0x140574594: add edx, r11d
    rdx = t343;

    // 0x140574597: and ebx, r15d
    rbx = t344;

    // 0x14057459f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2805;

    // 0x1405745a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6676;

    // 0x1405745ad: mov rdi, qword ptr [rbp - 8]
    rdi = v7510;

    // 0x1405745b9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7761;

    // 0x1405745c7: seta r11b
    r11 = t345;

    // 0x1405745d4: sete sil
    rsi = t346;

    // 0x1405745d8: and esi, ecx
    rsi = t347;

    // 0x1405745da: or esi, r11d
    rsi = t348;

    // 0x1405745dd: add esi, edx
    rsi = t349;

    // 0x1405745e9: and rcx, rax
    rcx = t350;

    // 0x1405745ec: shl rsi, 0x32
    rsi = t351;

    // 0x1405745f0: or rcx, rsi
    rcx = t352;

    // 0x1405745f3: mov rax, r8
    rax = v7784;

    // 0x1405745f6: sub rax, rcx
    rax = t353;

    // 0x140574607: imul rcx, rax
    rcx = t354;

    // 0x14057460f: add rcx, r9
    rcx = t355;

    // 0x140574612: add r8, r9
    r8 = t356;

    // 0x14057461a: add r12, rcx
    r12 = v7831;

    // 0x14057461d: sub r8, rcx
    r8 = v8164;

    // 0x140574625: add r8, r12
    r8 = v8176;

    // 0x14057463d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3417;

    // 0x140574644: sub rdx, rax
    rdx = t357;

    // 0x140574651: add rcx, rdx
    rcx = t358;

    // 0x140574665: add r12, rcx
    r12 = v8250;

    // 0x140574672: mov rax, qword ptr [rbp - 0x148]
    rax = v3025;

    // 0x140574679: mov rcx, rax
    rcx = v8268;

    // 0x140574680: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5486;

    // 0x14057468b: mov rdx, rax
    rdx = v8268;

    // 0x1405746a3: add r9, rcx
    r9 = v8272;

    // 0x1405746ae: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3860;

    // 0x1405746b5: add rcx, r14
    rcx = v8311;

    // 0x1405746b8: add rcx, rsi
    rcx = v8291;

    // 0x1405746c0: add r9, rcx
    r9 = v8333;

    // 0x1405746c3: add r14, rsi
    r14 = v8291;

    // 0x1405746c6: sub r14, rcx
    r14 = v8345;

    // 0x1405746c9: mov rdi, rcx
    rdi = v8333;

    // 0x1405746ce: mov ebx, dword ptr [rbp - 0xb4]
    rbx = t64;

    // 0x1405746da: seta cl
    rcx = t359;

    // 0x1405746dd: mov r10, qword ptr [rbp - 0x120]
    r10 = v4569;

    // 0x1405746e4: shr r10d, 1
    r10 = t360;

    // 0x1405746e7: add r10d, dword ptr [rbp - 0xbc]
    r10 = t361;

    // 0x1405746ee: add r10d, ecx
    r10 = t362;

    // 0x1405746f1: shl r10d, 0x19
    r10 = t363;

    // 0x1405746f5: or r10d, ebx
    r10 = t364;

    // 0x1405746fc: sub rsi, rdi
    rsi = v8291;

    // 0x1405746ff: add rsi, rdx
    rsi = v8426;

    // 0x140574702: add r10, r14
    r10 = v8419;

    // 0x14057470a: add r9, r10
    r9 = v8454;

    // 0x14057470d: sub rsi, r10
    rsi = v8438;

    // 0x140574710: sub r14, r10
    r14 = v8353;

    // 0x14057471d: xor rax, qword ptr [rbp - 0x20]
    rax = t365;

    // 0x14057472b: add r11, rax
    r11 = t366;

    // 0x14057472e: mov edi, r11d
    rdi = t367;

    // 0x140574736: and edi, eax
    rdi = t368;

    // 0x140574738: mov r10d, dword ptr [rbp - 0x70]
    r10 = t298;

    // 0x14057473c: and r10d, eax
    r10 = t369;

    // 0x140574745: and r15d, r11d
    r15 = t370;

    // 0x140574748: shr r11, 0x18
    r11 = t371;

    // 0x14057474c: imul r11d, r10d
    r11 = t372;

    // 0x140574750: mov eax, r10d
    rax = t369;

    // 0x140574753: imul r10d, edi
    r10 = t373;

    // 0x140574757: mov edx, dword ptr [rbp - 0x78]
    rdx = t300;

    // 0x14057475a: shr edx, 0xc
    rdx = t374;

    // 0x14057475d: shr r15d, 0xc
    r15 = t375;

    // 0x140574761: imul eax, r15d
    rax = t376;

    // 0x140574765: imul r15d, edx
    r15 = t377;

    // 0x140574769: mov ecx, edx
    rcx = t374;

    // 0x14057476b: imul ecx, edi
    rcx = t378;

    // 0x14057476e: mov ebx, ecx
    rbx = t378;

    // 0x140574770: shl ebx, 0xc
    rbx = t379;

    // 0x140574773: add ebx, r10d
    rbx = t380;

    // 0x140574776: mov edx, eax
    rdx = t376;

    // 0x140574778: shl edx, 0xc
    rdx = t381;

    // 0x14057477b: add edx, ebx
    rdx = t382;

    // 0x140574783: and ebx, r8d
    rbx = t383;

    // 0x140574786: and edx, r8d
    rdx = t384;

    // 0x140574789: add r11d, r15d
    r11 = t385;

    // 0x14057478c: shr eax, 0xc
    rax = t386;

    // 0x14057478f: add eax, r11d
    rax = t387;

    // 0x140574792: shr ecx, 0xc
    rcx = t388;

    // 0x140574795: add ecx, eax
    rcx = t389;

    // 0x140574797: mov rax, rsi
    rax = v8466;

    // 0x14057479a: mov r8, qword ptr [rbp - 0x38]
    r8 = v6087;

    // 0x1405747a2: add r9, rax
    r9 = v8691;

    // 0x1405747a5: sub r14, rax
    r14 = v8474;

    // 0x1405747ae: seta r11b
    r11 = t390;

    // 0x1405747b2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2805;

    // 0x1405747c2: adc r11d, ecx
    r11 = t391;

    // 0x1405747ca: and r13d, ecx
    r13 = t392;

    // 0x1405747cd: imul r13d, edi
    r13 = t393;

    // 0x1405747d1: add r13d, r11d
    r13 = t394;

    // 0x1405747d4: mov ecx, r13d
    rcx = t394;

    // 0x1405747d7: shl ecx, 0x18
    rcx = t395;

    // 0x1405747da: or ecx, edx
    rcx = t396;

    // 0x1405747dc: mov edx, ecx
    rdx = t396;

    // 0x1405747de: add ecx, dword ptr [rbp - 0x30]
    rcx = t397;

    // 0x1405747e6: and edx, edi
    rdx = t398;

    // 0x1405747e8: and ecx, edi
    rcx = t399;

    // 0x1405747ee: seta dil
    rdi = t400;

    // 0x1405747f2: shr r13d, 1
    r13 = t401;

    // 0x1405747f5: add r13d, dword ptr [rbp - 0x80]
    r13 = t402;

    // 0x1405747f9: add r13d, edi
    r13 = t403;

    // 0x1405747fc: shl r13d, 0x19
    r13 = t404;

    // 0x140574800: or r13d, ecx
    r13 = t405;

    // 0x14057480d: imul r13, rcx
    r13 = t406;

    // 0x140574811: add r13, r14
    r13 = v8890;

    // 0x140574814: sub rsi, rax
    rsi = v8466;

    // 0x140574817: mov r10, qword ptr [rbp - 0x18]
    r10 = v6107;

    // 0x14057481f: add r9, r13
    r9 = v8912;

    // 0x140574822: sub rsi, r13
    rsi = v8902;

    // 0x140574825: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7486;

    // 0x14057482d: add rsi, r9
    rsi = v8916;

    // 0x140574830: mov r12, r15
    r12 = v8728;

    // 0x14057483a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3430;

    // 0x140574841: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3365;

    // 0x140574848: sub rax, rcx
    rax = t407;

    // 0x14057484b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7709;

    // 0x140574852: or rdx, rdi
    rdx = v8971;

    // 0x140574855: imul rdx, rax
    rdx = v8963;

    // 0x140574859: add rdx, rcx
    rdx = t408;

    // 0x140574863: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7681;

    // 0x140574867: imul rcx, qword ptr [rbp - 0x40]
    rcx = v9003;

    // 0x14057487a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3443;

    // 0x140574881: sub rax, r9
    rax = t409;

    // 0x140574884: sub rax, rcx
    rax = t410;

    // 0x140574887: mov rdx, rcx
    rdx = v9005;

    // 0x140574894: add rcx, rax
    rcx = t411;

    // 0x140574897: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5878;

    // 0x14057489f: add rcx, rdx
    rcx = v9036;

    // 0x1405748a2: add r9, rcx
    r9 = t412;

    // 0x1405748a5: mov rdx, r9
    rdx = v9062;

    // 0x1405748a8: neg rcx
    rcx = t413;

    // 0x1405748ab: mov r9, qword ptr [rbp - 0x88]
    r9 = v7627;

    // 0x1405748b2: mov rax, r9
    rax = v9080;

    // 0x1405748b5: or rax, rdi
    rax = v8932;

    // 0x1405748bc: add rax, rdx
    rax = v9070;

    // 0x1405748d0: add rax, qword ptr [rbp - 0x118]
    rax = t414;

    // 0x1405748db: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6068;

    // 0x1405748e2: sub rcx, rax
    rcx = v9128;

    // 0x1405748e9: mov rdx, rcx
    rdx = v9138;

    // 0x1405748ec: add rax, qword ptr [rbp - 0xe0]
    rax = v3352;

    // 0x140574900: add rcx, rdx
    rcx = v9154;

    // 0x140574914: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7792;

    // 0x140574918: imul rax, rdx
    rax = t415;

    // 0x140574926: imul rcx, rdx
    rcx = t416;

    // 0x140574934: add rdx, rcx
    rdx = t417;

    // 0x14057493b: sub rcx, rdx
    rcx = v9191;

    // 0x140574942: sub rcx, r9
    rcx = v9209;

    // 0x14057494f: add rsi, rcx
    rsi = t418;

    // 0x140574956: add rax, qword ptr [rbp - 0x68]
    rax = t419;

    // 0x14057495a: add rax, rdx
    rax = v9243;

    // 0x14057495d: add rax, r9
    rax = v9251;

    // 0x140574960: add rax, rsi
    rax = v9259;

    // 0x14057496d: add rcx, rax
    rcx = t420;

    // 0x140574970: add rcx, qword ptr [rbp - 0x28]
    rcx = t421;

    // 0x14057497b: pop rbp
    rbp = v2057;

    // 0x1403a1ca6: mov rsp, r12
    rsp = v8946;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8031;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7658;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8055;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8258;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8938;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v8984;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9095;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v9349;

    // 0x1401c07ec: mov rsi, r8
    rsi = v9325;

    // 0x1401c07f4: mov r15, rcx
    r15 = v9319;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3677;

    // 0x1401c0824: mov r8, rbx
    r8 = v9520;

    // 0x1401c082b: mov r13, r8
    r13 = v9530;

    // 0x1401c0832: mov rcx, r8
    rcx = v9530;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0xb2d05e00;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v9612;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9647;

    // 0x14014ff78: mov rsi, r8
    rsi = v9684;

    // 0x14014ff7b: mov rax, rcx
    rax = v9663;

    // 0x14014ff88: mov r10, rsi
    r10 = v9754;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9762;

    // 0x14014ff96: mov rcx, r10
    rcx = v9762;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9630;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v9656;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v9818;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v9881;

    // 0x140097d94: mov rax, rcx
    rax = v9858;

    // 0x140097da1: mov r10, rcx
    r10 = v9858;

    // 0x140097da8: mov rsi, r10
    rsi = v9939;

    // 0x140097daf: mov rcx, r10
    rcx = v9939;

    // 0x140097db6: shr rsi, cl
    rsi = v9945;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v9994;

    // 0x140097e1c: mov rax, r10
    rax = v10031;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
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
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t443;
    *(uint8_t*)0x7fff001feece = t444;
    *(uint8_t*)0x7fff001feecd = t445;
    *(uint8_t*)0x7fff001feecc = t446;
    *(uint8_t*)0x7fff001feecb = t447;
    *(uint8_t*)0x7fff001feeca = t448;
    *(uint8_t*)0x7fff001feec9 = t449;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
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
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t464;
    *(uint8_t*)0x7fff001fef3e = t465;
    *(uint8_t*)0x7fff001fef3d = t466;
    *(uint8_t*)0x7fff001fef3c = t467;
    *(uint8_t*)0x7fff001fef3b = t468;
    *(uint8_t*)0x7fff001fef3a = t469;
    *(uint8_t*)0x7fff001fef39 = t470;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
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
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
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
    *(uint8_t*)0x7fff001fef97 = t485;
    *(uint8_t*)0x7fff001fef96 = t486;
    *(uint8_t*)0x7fff001fef95 = t487;
    *(uint8_t*)0x7fff001fef94 = t488;
    *(uint8_t*)0x7fff001fef93 = t489;
    *(uint8_t*)0x7fff001fef92 = t490;
    *(uint8_t*)0x7fff001fef91 = t491;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t492;
    *(uint8_t*)0x7fff001fef9e = t493;
    *(uint8_t*)0x7fff001fef9d = t494;
    *(uint8_t*)0x7fff001fef9c = t495;
    *(uint8_t*)0x7fff001fef9b = t496;
    *(uint8_t*)0x7fff001fef9a = t497;
    *(uint8_t*)0x7fff001fef99 = t498;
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
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403adf0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140221e3b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140221e49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140221e5e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14057356a: push rbp
    *(uint8_t*)0x7fff001fee37 = t478;
    *(uint8_t*)0x7fff001fee36 = t479;
    *(uint8_t*)0x7fff001fee35 = t480;
    *(uint8_t*)0x7fff001fee34 = t481;
    *(uint8_t*)0x7fff001fee33 = t482;
    *(uint8_t*)0x7fff001fee32 = t483;
    *(uint8_t*)0x7fff001fee31 = t484;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140573599: cmp r14, rax
    *(bytes<0>*)<sym> = 0x77119933adaa88f6;

    // 0x1405735a2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2835;

    // 0x1405735bb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf7f601eb0ce4cba0;

    // 0x1405735c2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2869;

    // 0x1405735d0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf7f601eb0ce4cb9f;

    // 0x1405735e2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x1405735ed: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2850;

    // 0x140573628: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2988;

    // 0x140573644: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3025;

    // 0x1405736bb: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3165;

    // 0x1405736cf: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3038;

    // 0x1405736f2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3127;

    // 0x14057370b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3274;

    // 0x14057373c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x140573746: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xae;
    *(uint8_t*)0x7fff001fed56 = 0x84;
    *(uint8_t*)0x7fff001fed55 = 0x6a;
    *(uint8_t*)0x7fff001fed54 = 0xd5;
    *(uint8_t*)0x7fff001fed53 = 0x24;
    *(uint8_t*)0x7fff001fed52 = 0x82;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v3352;

    // 0x140573751: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t506;
    *(uint8_t*)0x7fff001fed9e = t507;
    *(uint8_t*)0x7fff001fed9d = t508;
    *(uint8_t*)0x7fff001fed9c = t509;
    *(uint8_t*)0x7fff001fed9b = t510;
    *(uint8_t*)0x7fff001fed9a = t511;
    *(uint8_t*)0x7fff001fed99 = t512;
    *(uint64_t*)0x7fff001fed98 = v3365;

    // 0x14057375c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t513;
    *(uint8_t*)0x7fff001fede6 = t514;
    *(uint8_t*)0x7fff001fede5 = t515;
    *(uint8_t*)0x7fff001fede4 = t516;
    *(uint8_t*)0x7fff001fede3 = t517;
    *(uint8_t*)0x7fff001fede2 = t518;
    *(uint8_t*)0x7fff001fede1 = t519;
    *(uint64_t*)0x7fff001fede0 = v3378;

    // 0x140573767: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t520;
    *(uint8_t*)0x7fff001fedd6 = t521;
    *(uint8_t*)0x7fff001fedd5 = t522;
    *(uint8_t*)0x7fff001fedd4 = t523;
    *(uint8_t*)0x7fff001fedd3 = t524;
    *(uint8_t*)0x7fff001fedd2 = t525;
    *(uint8_t*)0x7fff001fedd1 = t526;
    *(uint64_t*)0x7fff001fedd0 = v3391;

    // 0x140573772: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3404;

    // 0x14057377d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t527;
    *(uint8_t*)0x7fff001fecf6 = t528;
    *(uint8_t*)0x7fff001fecf5 = t529;
    *(uint8_t*)0x7fff001fecf4 = t530;
    *(uint8_t*)0x7fff001fecf3 = t531;
    *(uint8_t*)0x7fff001fecf2 = t532;
    *(uint8_t*)0x7fff001fecf1 = t533;
    *(uint64_t*)0x7fff001fecf0 = v3417;

    // 0x14057378b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t534;
    *(uint8_t*)0x7fff001fed5e = t535;
    *(uint8_t*)0x7fff001fed5d = t536;
    *(uint8_t*)0x7fff001fed5c = t537;
    *(uint8_t*)0x7fff001fed5b = t538;
    *(uint8_t*)0x7fff001fed5a = t539;
    *(uint8_t*)0x7fff001fed59 = t540;
    *(uint64_t*)0x7fff001fed58 = v3430;

    // 0x140573799: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t541;
    *(uint8_t*)0x7fff001fed6e = t542;
    *(uint8_t*)0x7fff001fed6d = t543;
    *(uint8_t*)0x7fff001fed6c = t544;
    *(uint8_t*)0x7fff001fed6b = t545;
    *(uint8_t*)0x7fff001fed6a = t546;
    *(uint8_t*)0x7fff001fed69 = t547;
    *(uint64_t*)0x7fff001fed68 = v3443;

    // 0x1405737a7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3456;

    // 0x1405737b8: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed4f = t520;
    *(uint8_t*)0x7fff001fed4e = t521;
    *(uint8_t*)0x7fff001fed4d = t522;
    *(uint8_t*)0x7fff001fed4c = t523;
    *(uint8_t*)0x7fff001fed4b = t524;
    *(uint8_t*)0x7fff001fed4a = t525;
    *(uint8_t*)0x7fff001fed49 = t526;
    *(uint64_t*)0x7fff001fed48 = v3391;

    // 0x1405737d2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405737d8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3517;

    // 0x140573871: mov qword ptr [rcx + r11], rbx
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v3677;

    // 0x14057391c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3860;

    // 0x140573923: mov qword ptr [r11 + r12], r13
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3868;

    // 0x140573978: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3596;

    // 0x1405739aa: mov qword ptr [r12 + rbx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4055;

    // 0x1405739d2: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3545;

    // 0x1405739f5: mov dword ptr [rcx + rdi], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x4;
    *(uint8_t*)0x7fff001ff021 = 0x93;
    *(uint8_t*)0x7fff001ff020 = 0xe0;
    *(uint32_t*)0x7fff001ff020 = 0x493e0;

    // 0x140573a37: movzx ecx, byte ptr [rax + rcx]
    *(bytes<0>*)<sym> = t548;

    // 0x140573a6d: and eax, 0xffffff97
    *(bytes<0>*)<sym> = t549;

    // 0x140573a70: add eax, eax
    *(bytes<0>*)<sym> = t550;

    // 0x140573a72: neg eax
    *(bytes<0>*)<sym> = t551;

    // 0x140573a74: lea r15d, [rcx + rax]
    *(bytes<0>*)<sym> = t552;

    // 0x140573a78: add r15d, 0x97
    *(bytes<0>*)<sym> = t553;

    // 0x140573a82: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t554;
    *(uint8_t*)0x7fff001fedee = t555;
    *(uint8_t*)0x7fff001feded = t556;
    *(uint8_t*)0x7fff001fedec = t557;
    *(uint8_t*)0x7fff001fedeb = t558;
    *(uint8_t*)0x7fff001fedea = t559;
    *(uint8_t*)0x7fff001fede9 = t560;
    *(uint64_t*)0x7fff001fede8 = v4228;

    // 0x140573a8e: and eax, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x140573a98: and ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x140573a9a: lea r11d, [rcx + rcx*8]
    *(bytes<0>*)<sym> = t563;

    // 0x140573a9e: shr eax, 0xc
    *(bytes<0>*)<sym> = t564;

    // 0x140573aa1: lea edi, [rax + rax*8]
    *(bytes<0>*)<sym> = t565;

    // 0x140573aa6: shl eax, 0xc
    *(bytes<0>*)<sym> = t566;

    // 0x140573aa9: add eax, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x140573ab4: and r12d, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x140573ab9: and ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x140573abb: shl ecx, 3
    *(bytes<0>*)<sym> = t570;

    // 0x140573abe: and eax, 0x1ff000
    *(bytes<0>*)<sym> = t571;

    // 0x140573ac6: shr ebx, 0x15
    *(bytes<0>*)<sym> = t572;

    // 0x140573ac9: shr edi, 0xc
    *(bytes<0>*)<sym> = t573;

    // 0x140573ace: cmp r11d, r12d
    *(bytes<0>*)<sym> = t574;

    // 0x140573ada: lea r12d, [r8 + r11]
    *(bytes<0>*)<sym> = t575;

    // 0x140573ae1: cmp r12d, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x140573ae8: cmp r12d, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x140573aeb: sbb r8d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x140573aef: mov dword ptr [rbp - 0xbc], r8d
    *(uint8_t*)0x7fff001fed77 = t579;
    *(uint8_t*)0x7fff001fed76 = t580;
    *(uint8_t*)0x7fff001fed75 = t581;
    *(uint8_t*)0x7fff001fed74 = t582;
    *(uint32_t*)0x7fff001fed74 = v4492;

    // 0x140573afe: lea r8d, [r11 + r11*8]
    *(bytes<0>*)<sym> = t583;

    // 0x140573b02: add r8d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x140573b05: add r8d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x140573b08: lea eax, [rcx + rax*8]
    *(bytes<0>*)<sym> = t586;

    // 0x140573b10: and r8d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x140573b13: shl r8d, 3
    *(bytes<0>*)<sym> = t588;

    // 0x140573b17: cmp eax, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x140573b19: adc r8d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140573b1c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t591;
    *(uint8_t*)0x7fff001fed16 = t592;
    *(uint8_t*)0x7fff001fed15 = t593;
    *(uint8_t*)0x7fff001fed14 = t594;
    *(uint8_t*)0x7fff001fed13 = t595;
    *(uint8_t*)0x7fff001fed12 = t596;
    *(uint8_t*)0x7fff001fed11 = t597;
    *(uint64_t*)0x7fff001fed10 = v4569;

    // 0x140573b26: shl ecx, 0x18
    *(bytes<0>*)<sym> = t598;

    // 0x140573b29: or ecx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x140573b2b: add r15d, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x140573b34: and r15d, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140573ba2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v4631;

    // 0x140573be2: and r8d, 0x1fffff8
    *(bytes<0>*)<sym> = t609;

    // 0x140573be9: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = t610;
    *(uint8_t*)0x7fff001fed7a = t611;
    *(uint8_t*)0x7fff001fed79 = t612;
    *(uint8_t*)0x7fff001fed78 = t613;
    *(uint32_t*)0x7fff001fed78 = v4825;

    // 0x140573bf5: and r12d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x140573bf8: mov dword ptr [rbp - 0xb4], r12d
    *(uint8_t*)0x7fff001fed7f = t615;
    *(uint8_t*)0x7fff001fed7e = t616;
    *(uint8_t*)0x7fff001fed7d = t617;
    *(uint8_t*)0x7fff001fed7c = t618;
    *(uint32_t*)0x7fff001fed7c = v4842;

    // 0x140573c41: cmp rbx, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x140573c4c: and eax, edi
    *(bytes<0>*)<sym> = t620;

    // 0x140573c4e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t621;
    *(uint8_t*)0x7fff001fee1e = t622;
    *(uint8_t*)0x7fff001fee1d = t623;
    *(uint8_t*)0x7fff001fee1c = t624;
    *(uint8_t*)0x7fff001fee1b = t625;
    *(uint8_t*)0x7fff001fee1a = t626;
    *(uint8_t*)0x7fff001fee19 = t627;
    *(uint64_t*)0x7fff001fee18 = v4946;

    // 0x140573c75: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5010;

    // 0x140573c96: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x45;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x5c;
    *(uint8_t*)0x7fff001feddc = 0xf3;
    *(uint8_t*)0x7fff001feddb = 0x6c;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x78;
    *(uint64_t*)0x7fff001fedd8 = v3900;

    // 0x140573cc2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v5106;

    // 0x140573db2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5382;

    // 0x140573df9: cmp r14, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x140573e04: and ecx, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x140573e0a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t630;
    *(uint8_t*)0x7fff001fed96 = t631;
    *(uint8_t*)0x7fff001fed95 = t632;
    *(uint8_t*)0x7fff001fed94 = t633;
    *(uint8_t*)0x7fff001fed93 = t634;
    *(uint8_t*)0x7fff001fed92 = t635;
    *(uint8_t*)0x7fff001fed91 = t636;
    *(uint64_t*)0x7fff001fed90 = v5486;

    // 0x140573f5d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5878;

    // 0x140573f9d: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t637;
    *(uint8_t*)0x7fff001fed1e = t638;
    *(uint8_t*)0x7fff001fed1d = t639;
    *(uint8_t*)0x7fff001fed1c = t640;
    *(uint8_t*)0x7fff001fed1b = t641;
    *(uint8_t*)0x7fff001fed1a = t642;
    *(uint8_t*)0x7fff001fed19 = t643;
    *(uint64_t*)0x7fff001fed18 = v5962;

    // 0x140573ff7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t644;
    *(uint8_t*)0x7fff001fed26 = t645;
    *(uint8_t*)0x7fff001fed25 = t646;
    *(uint8_t*)0x7fff001fed24 = t647;
    *(uint8_t*)0x7fff001fed23 = t648;
    *(uint8_t*)0x7fff001fed22 = t649;
    *(uint8_t*)0x7fff001fed21 = t650;
    *(uint64_t*)0x7fff001fed20 = v6068;

    // 0x140574000: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6087;

    // 0x14057400a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6107;

    // 0x140574016: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6129;

    // 0x14057412c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6454;

    // 0x140574171: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6529;

    // 0x140574178: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6544;

    // 0x1405741ca: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t651;
    *(uint8_t*)0x7fff001fee0e = t652;
    *(uint8_t*)0x7fff001fee0d = t653;
    *(uint8_t*)0x7fff001fee0c = t654;
    *(uint8_t*)0x7fff001fee0b = t655;
    *(uint8_t*)0x7fff001fee0a = t656;
    *(uint8_t*)0x7fff001fee09 = t657;
    *(uint64_t*)0x7fff001fee08 = v6676;

    // 0x14057420d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t658;
    *(uint8_t*)0x7fff001fed3e = t659;
    *(uint8_t*)0x7fff001fed3d = t660;
    *(uint8_t*)0x7fff001fed3c = t661;
    *(uint8_t*)0x7fff001fed3b = t662;
    *(uint8_t*)0x7fff001fed3a = t663;
    *(uint8_t*)0x7fff001fed39 = t664;
    *(uint64_t*)0x7fff001fed38 = v6725;

    // 0x14057422e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t665;
    *(uint8_t*)0x7fff001fee2e = t666;
    *(uint8_t*)0x7fff001fee2d = t667;
    *(uint8_t*)0x7fff001fee2c = t668;
    *(uint8_t*)0x7fff001fee2b = t669;
    *(uint8_t*)0x7fff001fee2a = t670;
    *(uint8_t*)0x7fff001fee29 = t671;
    *(uint64_t*)0x7fff001fee28 = v6768;

    // 0x1405742a8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t672;
    *(uint8_t*)0x7fff001fee16 = t673;
    *(uint8_t*)0x7fff001fee15 = t674;
    *(uint8_t*)0x7fff001fee14 = t675;
    *(uint8_t*)0x7fff001fee13 = t676;
    *(uint8_t*)0x7fff001fee12 = t677;
    *(uint8_t*)0x7fff001fee11 = t678;
    *(uint64_t*)0x7fff001fee10 = v6907;

    // 0x1405742d7: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t679;

    // 0x1405742db: and eax, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x1405742de: add eax, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1405742e3: sub edx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1405742e5: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t683;
    *(uint8_t*)0x7fff001fee02 = t684;
    *(uint8_t*)0x7fff001fee01 = t685;
    *(uint32_t*)0x7fff001fee00 = v6987;

    // 0x1405742e8: mov r8d, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x1405742f0: and r8d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x1405742f3: mov eax, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x1405742fb: and eax, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140574300: and r9d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x140574303: and edx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x14057430c: imul edi, edx
    *(bytes<0>*)<sym> = t691;

    // 0x140574313: imul esi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x140574316: shr r8d, 0xc
    *(bytes<0>*)<sym> = t693;

    // 0x14057431a: imul ecx, r8d
    *(bytes<0>*)<sym> = t694;

    // 0x14057431e: shr r9d, 0xc
    *(bytes<0>*)<sym> = t695;

    // 0x140574322: imul eax, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x140574326: imul r9d, r8d
    *(bytes<0>*)<sym> = t697;

    // 0x14057432a: add r9d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x140574330: shr eax, 0xc
    *(bytes<0>*)<sym> = t699;

    // 0x140574333: add eax, r9d
    *(bytes<0>*)<sym> = t700;

    // 0x140574338: shr ecx, 0xc
    *(bytes<0>*)<sym> = t701;

    // 0x14057433b: add ecx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x140574345: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7150;

    // 0x140574353: mov r8d, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x14057435b: and r8d, eax
    *(bytes<0>*)<sym> = t704;

    // 0x14057435e: and r13d, eax
    *(bytes<0>*)<sym> = t705;

    // 0x140574364: and edx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x140574366: shl edi, 0xc
    *(bytes<0>*)<sym> = t707;

    // 0x140574369: add edi, esi
    *(bytes<0>*)<sym> = t708;

    // 0x14057436b: shl r12d, 0xc
    *(bytes<0>*)<sym> = t709;

    // 0x14057436f: add r12d, edi
    *(bytes<0>*)<sym> = t710;

    // 0x140574372: mov dword ptr [rbp - 0x70], r12d
    *(uint8_t*)0x7fff001fedc3 = t711;
    *(uint8_t*)0x7fff001fedc2 = t712;
    *(uint8_t*)0x7fff001fedc1 = t713;
    *(uint32_t*)0x7fff001fedc0 = v7230;

    // 0x14057437c: and edi, r9d
    *(bytes<0>*)<sym> = t714;

    // 0x14057437f: and r12d, r9d
    *(bytes<0>*)<sym> = t715;

    // 0x140574382: mov dword ptr [rbp - 0x78], r12d
    *(uint8_t*)0x7fff001fedbb = t716;
    *(uint8_t*)0x7fff001fedba = t717;
    *(uint8_t*)0x7fff001fedb9 = t718;
    *(uint32_t*)0x7fff001fedb8 = v7256;

    // 0x140574388: cmp esi, edi
    *(bytes<0>*)<sym> = t719;

    // 0x14057438d: cmp r12d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x140574390: adc eax, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x140574394: shr ecx, 0x18
    *(bytes<0>*)<sym> = t722;

    // 0x14057439b: cmp r13d, r8d
    *(bytes<0>*)<sym> = t723;

    // 0x14057439e: adc r10d, 0
    *(bytes<0>*)<sym> = t724;

    // 0x1405743a2: cmp r13d, edx
    *(bytes<0>*)<sym> = t725;

    // 0x1405743a5: sbb r10d, 0
    *(bytes<0>*)<sym> = t726;

    // 0x1405743a9: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t727;
    *(uint8_t*)0x7fff001fedb6 = t728;
    *(uint8_t*)0x7fff001fedb5 = t729;
    *(uint8_t*)0x7fff001fedb4 = t730;
    *(uint8_t*)0x7fff001fedb3 = t731;
    *(uint8_t*)0x7fff001fedb2 = t732;
    *(uint8_t*)0x7fff001fedb1 = t733;
    *(uint64_t*)0x7fff001fedb0 = v7348;

    // 0x1405743ad: lea r13d, [rcx + r10*2]
    *(bytes<0>*)<sym> = t734;

    // 0x1405743b1: imul r13d, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x1405743b5: add r13d, eax
    *(bytes<0>*)<sym> = t736;

    // 0x1405743bb: shl eax, 0x18
    *(bytes<0>*)<sym> = t737;

    // 0x1405743be: or eax, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x140574412: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7486;

    // 0x140574419: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t739;
    *(uint8_t*)0x7fff001fee2e = t740;
    *(uint8_t*)0x7fff001fee2d = t741;
    *(uint8_t*)0x7fff001fee2c = t742;
    *(uint8_t*)0x7fff001fee2b = t743;
    *(uint8_t*)0x7fff001fee2a = t744;
    *(uint8_t*)0x7fff001fee29 = t745;
    *(uint64_t*)0x7fff001fee28 = v7510;

    // 0x140574485: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7627;

    // 0x1405744ab: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t746;
    *(uint8_t*)0x7fff001fedd6 = t747;
    *(uint8_t*)0x7fff001fedd5 = t748;
    *(uint8_t*)0x7fff001fedd4 = t749;
    *(uint8_t*)0x7fff001fedd3 = t750;
    *(uint8_t*)0x7fff001fedd2 = t751;
    *(uint8_t*)0x7fff001fedd1 = t752;
    *(uint64_t*)0x7fff001fedd0 = v7681;

    // 0x1405744b8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7709;

    // 0x1405744da: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t753;
    *(uint8_t*)0x7fff001fed86 = t754;
    *(uint8_t*)0x7fff001fed85 = t755;
    *(uint8_t*)0x7fff001fed84 = t756;
    *(uint8_t*)0x7fff001fed83 = t757;
    *(uint8_t*)0x7fff001fed82 = t758;
    *(uint8_t*)0x7fff001fed81 = t759;
    *(uint64_t*)0x7fff001fed80 = v7761;

    // 0x140574505: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t760;
    *(uint8_t*)0x7fff001fede6 = t761;
    *(uint8_t*)0x7fff001fede5 = t762;
    *(uint8_t*)0x7fff001fede4 = t763;
    *(uint8_t*)0x7fff001fede3 = t764;
    *(uint8_t*)0x7fff001fede2 = t765;
    *(uint8_t*)0x7fff001fede1 = t766;
    *(uint64_t*)0x7fff001fede0 = v7792;

    // 0x14057454a: mov ebx, edx
    *(bytes<0>*)<sym> = t767;

    // 0x140574551: and ebx, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x140574553: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t769;

    // 0x140574557: and eax, ecx
    *(bytes<0>*)<sym> = t770;

    // 0x140574567: mov edi, r11d
    *(bytes<0>*)<sym> = t771;

    // 0x14057456a: and edi, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x140574574: cmp ebx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x140574579: add r10d, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x14057457c: add r11d, r10d
    *(bytes<0>*)<sym> = t775;

    // 0x140574594: add edx, r11d
    *(bytes<0>*)<sym> = t776;

    // 0x140574597: and ebx, r15d
    *(bytes<0>*)<sym> = t777;

    // 0x14057459d: cmp edi, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1405745aa: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v8018;

    // 0x1405745b1: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v8031;

    // 0x1405745b5: mov qword ptr [r15 + 0x30], rsi
    *(uint64_t*)0x7fff001fee70 = v7658;

    // 0x1405745c0: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t793;
    *(uint8_t*)0x7fff001feece = t794;
    *(uint8_t*)0x7fff001feecd = t795;
    *(uint8_t*)0x7fff001feecc = t796;
    *(uint8_t*)0x7fff001feecb = t797;
    *(uint8_t*)0x7fff001feeca = t798;
    *(uint8_t*)0x7fff001feec9 = t799;
    *(uint64_t*)0x7fff001feec8 = v8055;

    // 0x1405745cd: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t800;

    // 0x1405745d8: and esi, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x1405745da: or esi, r11d
    *(bytes<0>*)<sym> = t802;

    // 0x1405745dd: add esi, edx
    *(bytes<0>*)<sym> = t803;

    // 0x140574628: mov qword ptr [r15 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t804;
    *(uint8_t*)0x7fff001feeee = t805;
    *(uint8_t*)0x7fff001feeed = t806;
    *(uint8_t*)0x7fff001feeec = t807;
    *(uint8_t*)0x7fff001feeeb = t808;
    *(uint8_t*)0x7fff001feeea = t809;
    *(uint8_t*)0x7fff001feee9 = t810;
    *(uint64_t*)0x7fff001feee8 = v8196;

    // 0x1405746d4: cmp dword ptr [rbp - 0xb8], ebx
    *(bytes<0>*)<sym> = t811;

    // 0x1405746e4: shr r10d, 1
    *(bytes<0>*)<sym> = t812;

    // 0x1405746e7: add r10d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t813;

    // 0x1405746ee: add r10d, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x1405746f1: shl r10d, 0x19
    *(bytes<0>*)<sym> = t815;

    // 0x1405746f5: or r10d, ebx
    *(bytes<0>*)<sym> = t816;

    // 0x14057472e: mov edi, r11d
    *(bytes<0>*)<sym> = t817;

    // 0x140574736: and edi, eax
    *(bytes<0>*)<sym> = t818;

    // 0x14057473c: and r10d, eax
    *(bytes<0>*)<sym> = t819;

    // 0x140574745: and r15d, r11d
    *(bytes<0>*)<sym> = t820;

    // 0x14057474c: imul r11d, r10d
    *(bytes<0>*)<sym> = t821;

    // 0x140574753: imul r10d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x14057475a: shr edx, 0xc
    *(bytes<0>*)<sym> = t823;

    // 0x14057475d: shr r15d, 0xc
    *(bytes<0>*)<sym> = t824;

    // 0x140574761: imul eax, r15d
    *(bytes<0>*)<sym> = t825;

    // 0x140574765: imul r15d, edx
    *(bytes<0>*)<sym> = t826;

    // 0x14057476b: imul ecx, edi
    *(bytes<0>*)<sym> = t827;

    // 0x140574770: shl ebx, 0xc
    *(bytes<0>*)<sym> = t828;

    // 0x140574773: add ebx, r10d
    *(bytes<0>*)<sym> = t829;

    // 0x140574778: shl edx, 0xc
    *(bytes<0>*)<sym> = t830;

    // 0x14057477b: add edx, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x140574783: and ebx, r8d
    *(bytes<0>*)<sym> = t832;

    // 0x140574786: and edx, r8d
    *(bytes<0>*)<sym> = t833;

    // 0x140574789: add r11d, r15d
    *(bytes<0>*)<sym> = t834;

    // 0x14057478c: shr eax, 0xc
    *(bytes<0>*)<sym> = t835;

    // 0x14057478f: add eax, r11d
    *(bytes<0>*)<sym> = t836;

    // 0x140574792: shr ecx, 0xc
    *(bytes<0>*)<sym> = t837;

    // 0x140574795: add ecx, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1405747ab: cmp r10d, ebx
    *(bytes<0>*)<sym> = t839;

    // 0x1405747b9: mov qword ptr [r15 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = 0xf6;
    *(uint8_t*)0x7fff001fef2e = 0x6f;
    *(uint8_t*)0x7fff001fef2d = 0x86;
    *(uint8_t*)0x7fff001fef2c = 0xfb;
    *(uint8_t*)0x7fff001fef2b = 0xbd;
    *(uint8_t*)0x7fff001fef2a = 0x51;
    *(uint8_t*)0x7fff001fef29 = 0x2a;
    *(uint64_t*)0x7fff001fef28 = v8258;

    // 0x1405747c0: cmp edx, ebx
    *(bytes<0>*)<sym> = t840;

    // 0x1405747c2: adc r11d, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x1405747ca: and r13d, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x1405747cd: imul r13d, edi
    *(bytes<0>*)<sym> = t843;

    // 0x1405747d1: add r13d, r11d
    *(bytes<0>*)<sym> = t844;

    // 0x1405747d7: shl ecx, 0x18
    *(bytes<0>*)<sym> = t845;

    // 0x1405747da: or ecx, edx
    *(bytes<0>*)<sym> = t846;

    // 0x1405747de: add ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t847;

    // 0x1405747e6: and edx, edi
    *(bytes<0>*)<sym> = t848;

    // 0x1405747e8: and ecx, edi
    *(bytes<0>*)<sym> = t849;

    // 0x1405747ec: cmp edx, ecx
    *(bytes<0>*)<sym> = t850;

    // 0x1405747f2: shr r13d, 1
    *(bytes<0>*)<sym> = t851;

    // 0x1405747f5: add r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t852;

    // 0x1405747f9: add r13d, edi
    *(bytes<0>*)<sym> = t853;

    // 0x1405747fc: shl r13d, 0x19
    *(bytes<0>*)<sym> = t854;

    // 0x140574800: or r13d, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x140574833: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8938;

    // 0x14057485c: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t856;
    *(uint8_t*)0x7fff001fef9e = t857;
    *(uint8_t*)0x7fff001fef9d = t858;
    *(uint8_t*)0x7fff001fef9c = t859;
    *(uint8_t*)0x7fff001fef9b = t860;
    *(uint8_t*)0x7fff001fef9a = t861;
    *(uint8_t*)0x7fff001fef99 = t862;
    *(uint64_t*)0x7fff001fef98 = v8984;

    // 0x1405748bf: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v9095;

    // 0x140574903: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9162;

    // 0x1403a1ca9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a1cae;

    // 0x1403a1cb6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a1cba;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t870;
    *(uint8_t*)0x7fff001feff6 = t871;
    *(uint8_t*)0x7fff001feff5 = t872;
    *(uint8_t*)0x7fff001feff4 = t873;
    *(uint8_t*)0x7fff001feff3 = t874;
    *(uint8_t*)0x7fff001feff2 = t875;
    *(uint8_t*)0x7fff001feff1 = t876;
    *(uint64_t*)0x7fff001feff0 = v9355;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t877;
    *(uint8_t*)0x7fff001fefee = t878;
    *(uint8_t*)0x7fff001fefed = t879;
    *(uint8_t*)0x7fff001fefec = t880;
    *(uint8_t*)0x7fff001fefeb = t881;
    *(uint8_t*)0x7fff001fefea = t882;
    *(uint8_t*)0x7fff001fefe9 = t883;
    *(uint64_t*)0x7fff001fefe8 = v9331;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v9353;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9329;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t891;
    *(uint8_t*)0x7fff001fefd6 = t892;
    *(uint8_t*)0x7fff001fefd5 = t893;
    *(uint8_t*)0x7fff001fefd4 = t894;
    *(uint8_t*)0x7fff001fefd3 = t895;
    *(uint8_t*)0x7fff001fefd2 = t896;
    *(uint8_t*)0x7fff001fefd1 = t897;
    *(uint64_t*)0x7fff001fefd0 = v9339;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t898;
    *(uint8_t*)0x7fff001fefce = t899;
    *(uint8_t*)0x7fff001fefcd = t900;
    *(uint8_t*)0x7fff001fefcc = t901;
    *(uint8_t*)0x7fff001fefcb = t902;
    *(uint8_t*)0x7fff001fefca = t903;
    *(uint8_t*)0x7fff001fefc9 = t904;
    *(uint64_t*)0x7fff001fefc8 = v9371;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t905;
    *(uint8_t*)0x7fff001fefc6 = t906;
    *(uint8_t*)0x7fff001fefc5 = t907;
    *(uint8_t*)0x7fff001fefc4 = t908;
    *(uint8_t*)0x7fff001fefc3 = t909;
    *(uint8_t*)0x7fff001fefc2 = t910;
    *(uint8_t*)0x7fff001fefc1 = t911;
    *(uint64_t*)0x7fff001fefc0 = v9361;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t912;
    *(uint8_t*)0x7fff001fefbe = t913;
    *(uint8_t*)0x7fff001fefbd = t914;
    *(uint8_t*)0x7fff001fefbc = t915;
    *(uint8_t*)0x7fff001fefbb = t916;
    *(uint8_t*)0x7fff001fefba = t917;
    *(uint8_t*)0x7fff001fefb9 = t918;
    *(uint64_t*)0x7fff001fefb8 = v9369;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t919;
    *(uint8_t*)0x7fff001fef16 = t920;
    *(uint8_t*)0x7fff001fef15 = t921;
    *(uint8_t*)0x7fff001fef14 = t922;
    *(uint8_t*)0x7fff001fef13 = t923;
    *(uint8_t*)0x7fff001fef12 = t924;
    *(uint8_t*)0x7fff001fef11 = t925;
    *(uint64_t*)0x7fff001fef10 = v9375;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0xb2;
    *(uint8_t*)0x7fff001feed2 = 0xd0;
    *(uint8_t*)0x7fff001feed1 = 0x5e;
    *(uint64_t*)0x7fff001feed0 = v9592;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x16;
    *(uint8_t*)0x7fff001feec9 = 0xbd;
    *(uint64_t*)0x7fff001feec8 = v9503;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = 0xf6;
    *(uint8_t*)0x7fff001feec6 = 0x6f;
    *(uint8_t*)0x7fff001feec5 = 0x86;
    *(uint8_t*)0x7fff001feec4 = 0xfb;
    *(uint8_t*)0x7fff001feec3 = 0xbd;
    *(uint8_t*)0x7fff001feec2 = 0x51;
    *(uint8_t*)0x7fff001feec1 = 0x2a;
    *(uint64_t*)0x7fff001feec0 = v9501;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v9520;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v9754;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9791;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v9804;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
