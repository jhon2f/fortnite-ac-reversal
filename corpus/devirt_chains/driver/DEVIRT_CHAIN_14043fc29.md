# Devirtualized pseudocode — chain driver_14043fc29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fc29` |
| seed | `0xed8a4ea16136728b` |
| insns_emulated | `4000` |
| expected_insns | `11145` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14255ff7d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3533 |
| raw mem_writes | 3049 |
| stmts after lifting | 6582 |
| constant-only writes before fold | 4248 |
| constant-only writes after fold  | 4248 |
| byte-stores coalesced | 312 |
| stmts killed by DCE | 3151 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xf67a5b7c51dc1769
   rcx = 0xf
   rdx = 0x4da7d747e1b8f791
   r12 = 0xd8e4c8d
   r13 = 0x71ddd451b15c56ed
   rsp = 0x7fff001fea80
   rip = 0x14255ff80
```

## CSE common sub-expressions

```
    t1 = (v3659 ^ v3657)
    t2 = (v3663 * v3657)
    t3 = (v3674 >> 0x3c)
    t4 = (v3683 >> 0x20)
    t5 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
    t6 = (v3692 ^ v3670)
    t7 = (v3760 * v3657)
    t8 = (v3773 ^ v3771)
    t9 = (v3775 * v3771)
   t10 = (v3786 >> 0x3c)
   t11 = (v3795 >> 0x20)
   t12 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t13 = (v3804 ^ v3782)
   t14 = (v3811 * v3771)
   t15 = (v3767 ^ v3818)
   t16 = (v3831 ^ v3829)
   t17 = (v3835 * v3829)
   t18 = (v3846 >> 0x3c)
   t19 = (v3855 >> 0x20)
   t20 = (v3857 >> (zext<64>(extract<7:0>(v3848)) & 0x3f))
   t21 = (v3871 ^ v3822)
   t22 = (v3864 ^ v3842)
   t23 = (v3880 * v3829)
   t24 = (v3887 ^ v3818)
   t25 = (v3898 ^ v3891)
   t26 = (v3900 | v3873)
   t27 = concat(extract<63:8>(v3949), ((v3954 == 1) ? 0x1 : 0x0))
   t28 = (v3960 ^ v3958)
   t29 = (v3973 * v3958)
   t30 = (v3984 >> 0x3c)
   t31 = (v3993 >> 0x20)
   t32 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t33 = concat(extract<63:8>(v3949), (((v3954 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v4002 ^ v3980)
   t35 = (v4016 * v3958)
   t36 = (v4023 ^ v3818)
   t37 = concat(0x0, ((v4049 == 1) ? 0x1 : 0x0))
   t38 = (v4055 ^ v4053)
   t39 = (v4057 * v4053)
   t40 = (v4068 >> 0x3c)
   t41 = (v4077 >> 0x20)
   t42 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t43 = zext<?>(v4094)
   t44 = zext<?>(v4097)
   t45 = (v4086 ^ v4064)
   t46 = (v4105 * v4053)
   t47 = (v4112 ^ v3818)
   t48 = (v4116 - v4123)
   t49 = (v4139 + v4131)
   t50 = (v4141 * v4098)
   t51 = (v4176 ^ v4174)
   t52 = (v4178 * v4174)
   t53 = (v4189 >> 0x3c)
   t54 = (v4198 >> 0x20)
   t55 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t56 = (v4216 - v4149)
   t57 = (v4207 ^ v4185)
   t58 = (v4232 * v4174)
   t59 = (v4245 ^ v4243)
   t60 = (v4247 * v4243)
   t61 = (v4258 >> 0x3c)
   t62 = (v4267 >> 0x20)
   t63 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t64 = (v4276 ^ v4254)
   t65 = (v4283 * v4243)
   t66 = (v4290 ^ v4239)
   t67 = (v4303 ^ v4301)
   t68 = (v4305 * v4301)
   t69 = (v4316 >> 0x3c)
   t70 = (v4325 >> 0x20)
   t71 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t72 = (v4341 ^ v4294)
   t73 = (v4334 ^ v4312)
   t74 = (v4350 * v4301)
   t75 = (v4357 ^ v4239)
   t76 = (v4368 ^ v4361)
   t77 = (v4370 | v4343)
   t78 = concat(extract<63:8>(v4392), ((v4397 == 1) ? 0x1 : 0x0))
   t79 = (v4403 ^ v4401)
   t80 = (v4405 * v4401)
   t81 = (v4416 >> 0x3c)
   t82 = (v4425 >> 0x20)
   t83 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t84 = (v4434 ^ v4412)
   t85 = (v4441 * v4401)
   t86 = concat(0x0, (0x1 & ((v4397 == 1) ? 0x1 : 0x0)))
   t87 = (v4448 ^ v4239)
   t88 = concat(0x0, ((v4481 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4486)
   t90 = (v3712 ^ v4489)
   t91 = (v4491 * v4489)
   t92 = (v4502 >> 0x3c)
   t93 = (v4511 >> 0x20)
   t94 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t95 = zext<?>(v4527)
   t96 = (v4520 ^ v4498)
   t97 = (v4535 * v4489)
   t98 = (v4542 ^ v4239)
   t99 = (v4553 + v4546)
  t100 = (v4546 - v4123)
  t101 = (v4563 - v4149)
  t102 = (v4571 - v4388)
  t103 = (v4587 + v4579)
  t104 = (v4599 + v4149)
  t105 = (v4607 + v4388)
  t106 = (v4623 + v4615)
  t107 = (v4589 * v4528)
  t108 = (v4625 + v4633)
  t109 = (v4666 - v4658)
  t110 = (v4676 + v4668)
  t111 = (v4098 | v3932)
  t112 = (v4386 | v4528)
  t113 = (v4700 * v4686)
  t114 = (v4708 * v4686)
  t115 = (v4686 | v4693)
  t116 = (v4678 * v4729)
  t117 = (v4738 + v4746)
  t118 = (v4784 * v4729)
  t119 = (v4792 + v4782)
  t120 = (v4555 * v4528)
  t121 = (v4861 + v4845)
  t122 = (v4888 + v4720)
  t123 = (v4890 * v4693)
  t124 = (v4702 + v4656)
  t125 = (v4902 + v4898)
  t126 = (v4918 + v4910)
  t127 = (v4920 + v4637)
  t128 = zext<?>(v4981)
  t129 = zext<?>(v5096)
  t130 = zext<?>(v5173)
  t131 = zext<?>(v5288)
  t132 = zext<?>(v5517)
  t133 = zext<?>(v5556)
  t134 = zext<?>(v5595)
  t135 = zext<?>(v5672)
  t136 = zext<?>(v5787)
  t137 = zext<?>(v5864)
  t138 = (v6000 + v5998)
  t139 = (v6021 + v5998)
  t140 = (v6002 + 0x140003dc3)
  t141 = (v6050 + v6042)
  t142 = concat(0x0, ((v6151 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0))
  t144 = (v6189 ^ v6138)
  t145 = (v6200 + v6191)
  t146 = (v6218 ^ v6138)
  t147 = (v6238 + v6220)
  t148 = (v6248 - v6216)
  t149 = (v6250 * v6187)
  t150 = (v6338 ^ v6138)
  t151 = (v6340 + v6349)
  t152 = (v6376 + v6368)
  t153 = (v6378 * v6187)
  t154 = (v6407 & v6403)
  t155 = (0x14 + v6097)
  t156 = (v6416 & v6403)
  t157 = (v6425 >> 0x24)
  t158 = zext<?>(v6442)
  t159 = zext<?>(v6445)
  t160 = (v6446 << 0x24)
  t161 = (v6463 ^ v6461)
  t162 = (v6467 * v6461)
  t163 = (v6478 >> 0x3c)
  t164 = (v6487 >> 0x20)
  t165 = (v6489 >> (zext<64>(extract<7:0>(v6480)) & 0x3f))
  t166 = (v6454 | v6418)
  t167 = (v6496 ^ v6474)
  t168 = (v6510 * v6461)
  t169 = (v6523 ^ v6521)
  t170 = (v6527 * v6521)
  t171 = (v6538 >> 0x3c)
  t172 = (v6547 >> 0x20)
  t173 = (v6549 >> (zext<64>(extract<7:0>(v6540)) & 0x3f))
  t174 = (v6556 ^ v6534)
  t175 = (v6563 * v6521)
  t176 = (v6517 ^ v6570)
  t177 = (v6583 ^ v6574)
  t178 = (v6594 ^ v6592)
  t179 = (v6598 * v6592)
  t180 = (v6609 >> 0x3c)
  t181 = (v6618 >> 0x20)
  t182 = (v6620 >> (zext<64>(extract<7:0>(v6611)) & 0x3f))
  t183 = (v6627 ^ v6605)
  t184 = (v6634 * v6592)
  t185 = (v6641 ^ v6581)
  t186 = (v6665 ^ v6645)
  t187 = (v6674 - v6503)
  t188 = (v6503 - v6401)
  t189 = (v6667 | v6585)
  t190 = concat(0x0, ((v6704 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6708)
  t192 = (v6720 ^ v6718)
  t193 = (v6733 * v6718)
  t194 = (v6744 >> 0x3c)
  t195 = (v6753 >> 0x20)
  t196 = (v6755 >> (zext<64>(extract<7:0>(v6746)) & 0x3f))
  t197 = (v6762 ^ v6740)
  t198 = (v6769 * v6718)
  t199 = (v6776 ^ v6652)
  t200 = concat(0x0, ((v6795 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6810)
  t202 = (v6676 * v6811)
  t203 = (v6818 + v6684)
  t204 = (v6833 * v6187)
  t205 = (v6860 ^ v6138)
  t206 = (v6873 - v6862)
  t207 = (v6900 + v6892)
  t208 = (v6862 + v6349)
  t209 = (v6918 + v6910)
  t210 = (v6902 * v6811)
  t211 = (v6920 + v6928)
  t212 = (v6932 * v6187)
  t213 = (0x4 + v6596)
  t214 = (v6944 & v6946)
  t215 = zext<?>(v6963)
  t216 = (v6964 << 0x24)
  t217 = (v6974 | v6948)
  t218 = (v6869 - v6981)
  t219 = (v6981 - v6856)
  t220 = (v10793 * v10786)
  t221 = (v10795 + v7011)
  t222 = (v10799 * v10807)
  t223 = (v10817 ^ v10819)
  t224 = (v10830 - v10821)
  t225 = (v10840 + v10832)
  t226 = (v10842 * v10786)
  t227 = (v10821 + v6349)
  t228 = (v10862 + v10854)
  t229 = (v10864 + v10850)
  t230 = (v10872 * v10807)
  t231 = (v10886 ^ v10819)
  t232 = (v10906 - v10888)
  t233 = (v10916 + v10908)
  t234 = (v15952 + v15950)
  t235 = (v15962 + v15954)
  t236 = (v15972 * v15941)
  t237 = (v15964 + v15974)
  t238 = (v15986 ^ v15988)
  t239 = (v15997 - v15990)
  t240 = (v16007 + v15999)
  t241 = (v15990 + v15950)
  t242 = (v16025 + v16017)
  t243 = (v16009 * v15941)
  t244 = (v16027 + v16035)
  t245 = (v15978 * v16047)
  t246 = (v16039 * v16047)
  t247 = concat(0x0, (((~(v16206) & ~(v16210)) == 1) ? 0x1 : 0x0))
  t248 = (v16229 ^ v16225)
  t249 = (v16231 * v16225)
  t250 = (v16242 >> 0x3c)
  t251 = (v16251 >> 0x20)
  t252 = (v16253 >> (zext<64>(extract<7:0>(v16244)) & 0x3f))
  t253 = (v16269 ^ v16267)
  t254 = (v16271 * v16267)
  t255 = (v16282 >> 0x3c)
  t256 = (v16291 >> 0x20)
  t257 = (v16293 >> (zext<64>(extract<7:0>(v16284)) & 0x3f))
  t258 = (v16309 ^ v16307)
  t259 = (v16311 * v16307)
  t260 = (v16322 >> 0x3c)
  t261 = (v16331 >> 0x20)
  t262 = (v16333 >> (zext<64>(extract<7:0>(v16324)) & 0x3f))
  t263 = (v16227 ^ v16347)
  t264 = (v16349 * v16347)
  t265 = (v16360 >> 0x3c)
  t266 = (v16369 >> 0x20)
  t267 = (v16371 >> (zext<64>(extract<7:0>(v16362)) & 0x3f))
  t268 = (v16397 * v15948)
  t269 = (v16450 * v16212)
  t270 = (v16473 - v16458)
  t271 = (v16409 + v16481)
  t272 = (v16489 + 0xffffffffffffffc0)
  t273 = (v16505 ^ v16507)
  t274 = (v16516 ^ v16507)
  t275 = (v16518 + v6125)
  t276 = (v16525 - v16509)
  t277 = (v16554 + v16533)
  t278 = (v16260 ^ v16238)
  t279 = (v16564 * v16571)
  t280 = (v16300 ^ v16278)
  t281 = (v16577 * v16584)
  t282 = (v16573 ^ v16586)
  t283 = (v16597 + v16590)
  t284 = (v16340 ^ v16318)
  t285 = (v16607 * v16614)
  t286 = (v16616 ^ v16586)
  t287 = (v16627 ^ v16620)
  t288 = (v16378 ^ v16356)
  t289 = (v16636 * v16643)
  t290 = (v16645 ^ v16586)
  t291 = (v16656 ^ v16649)
  t292 = (v16497 * v16665)
  t293 = (v16556 * v16665)
  t294 = (v16686 + v16541)
  t295 = (v16682 + v16688)
  t296 = (v16658 | v16629)
  t297 = concat(0x0, ((v16738 == 1) ? 0x1 : 0x0))
  t298 = (v16744 ^ v16742)
  t299 = (v16746 * v16742)
  t300 = (v16757 >> 0x3c)
  t301 = (v16766 >> 0x20)
  t302 = (v16768 >> (zext<64>(extract<7:0>(v16759)) & 0x3f))
  t303 = (v16775 ^ v16753)
  t304 = (v16782 * v16742)
  t305 = (v16789 ^ v16586)
  t306 = concat(0x0, ((v16815 == 1) ? 0x1 : 0x0))
  t307 = (v16823 ^ v16819)
  t308 = (v16825 * v16819)
  t309 = (v16836 >> 0x3c)
  t310 = (v16845 >> 0x20)
  t311 = (v16847 >> (zext<64>(extract<7:0>(v16838)) & 0x3f))
  t312 = (v16863 ^ v16861)
  t313 = (v16867 * v16861)
  t314 = (v16878 >> 0x3c)
  t315 = (v16887 >> 0x20)
  t316 = (v16889 >> (zext<64>(extract<7:0>(v16880)) & 0x3f))
  t317 = zext<?>(v16903)
  t318 = (v16904 * v16599)
  t319 = (v16854 ^ v16832)
  t320 = (v16928 * v16819)
  t321 = (v16896 ^ v16874)
  t322 = (v16939 * v16861)
  t323 = zext<?>(v16950)
  t324 = zext<?>(v16955)
  t325 = (v16974 - v16915)
  t326 = (v16976 * v16956)
  t327 = (v16935 ^ v16946)
  t328 = concat(0x0, ((v17023 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v17027)
  t330 = (v17039 ^ v17037)
  t331 = (v17041 * v17037)
  t332 = (v17052 >> 0x3c)
  t333 = (v17061 >> 0x20)
  t334 = (v17063 >> (zext<64>(extract<7:0>(v17054)) & 0x3f))
  t335 = (v17070 ^ v17048)
  t336 = (v17077 * v17037)
  t337 = (v17084 ^ v17006)
  t338 = concat(0x0, ((v17123 == 1) ? 0x1 : 0x0))
  t339 = (v17142 ^ v17140)
  t340 = (v17144 * v17140)
  t341 = (v17155 >> 0x3c)
  t342 = (v17164 >> 0x20)
  t343 = (v17166 >> (zext<64>(extract<7:0>(v17157)) & 0x3f))
  t344 = concat(extract<63:8>(v17180), (((v17023 == 1) ? 0x1 : 0x0) & ((v17123 == 1) ? 0x1 : 0x0)))
  t345 = zext<?>(v17189)
  t346 = concat(extract<63:8>(v17190), ((((~(v16206) & ~(v16210)) == 1) ? 0x1 : 0x0) & (((v17023 == 1) ? 0x1 : 0x0) & ((v17123 == 1) ? 0x1 : 0x0))))
  t347 = (v17173 ^ v17151)
  t348 = (v17203 * v17140)
  t349 = (v17210 ^ v17095)
  t350 = concat(0x0, ((v17236 == 1) ? 0x1 : 0x0))
  t351 = (v16865 ^ v17247)
  t352 = (v17249 * v17247)
  t353 = (v17271 >> 0x3c)
  t354 = (v17256 >> 0x20)
  t355 = (v17280 >> (zext<64>(extract<7:0>(v17273)) & 0x3f))
  t356 = zext<?>(v18398)
  t357 = concat(0x0, ((((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0) & v6235))
  t358 = zext<?>(v18422)
  t359 = (v18485 ^ v17256)
  t360 = (v18487 * v18494)
  t361 = (v18496 ^ v17006)
  t362 = (v18520 + v18522)
  t363 = (v18522 + v16984)
  t364 = (v18507 - v18543)
  t365 = (v18570 + v18562)
  t366 = zext<?>(v18739)
  t367 = (v18758 * v18740)
  t368 = (v18775 + v18760)
  t369 = (v18796 - v18777)
  t370 = (v18811 + v18803)
  t371 = (v18813 + v18821)
  t372 = (v18833 * v18423)
  t373 = (v19061 ^ v19057)
  t374 = (v19063 * v19057)
  t375 = (v19085 >> 0x3c)
  t376 = (v19070 >> 0x20)
  t377 = (v19094 >> (zext<64>(extract<7:0>(v19087)) & 0x3f))
  t378 = zext<?>(v19110)
  t379 = concat(extract<63:8>(v19111), (extract<7:0>(v19108) ^ 0xaf))
  t380 = concat(extract<63:8>(v19111), ((extract<7:0>(v19108) ^ 0xaf) + 0x8a))
  t381 = (v19150 ^ v19148)
  t382 = (v19152 * v19148)
  t383 = (v19163 >> 0x3c)
  t384 = (v19172 >> 0x20)
  t385 = (v19174 >> (zext<64>(extract<7:0>(v19165)) & 0x3f))
  t386 = (v19188 ^ v19201)
  t387 = (v19203 * v19201)
  t388 = (v19210 >> 0x3c)
  t389 = (v19214 >> 0x20)
  t390 = (v19234 >> (zext<64>(extract<7:0>(v19227)) & 0x3f))
  t391 = zext<?>(v19284)
  t392 = concat(extract<63:8>(v19285), ~(extract<7:0>(v19108)))
  t393 = zext<?>(v19290)
  t394 = (v19293 - v19295)
  t395 = (v19297 - v19037)
  t396 = (v19313 + v19305)
  t397 = (v19295 + v19037)
  t398 = (v19361 - v19353)
  t399 = (v19101 ^ v19070)
  t400 = (v19371 * v19378)
  t401 = (v19380 ^ v6581)
  t402 = (v19402 - v19295)
  t403 = (v19404 - v19351)
  t404 = (v19462 + v19454)
  t405 = (v19472 + v18524)
  t406 = (v19474 + v18760)
  t407 = (v19482 + v19351)
  t408 = zext<?>(v19516)
  t409 = (v19464 * v19517)
  t410 = (v19506 + v19530)
  t411 = (v19532 + v19540)
  t412 = (v19542 + v19524)
  t413 = zext<?>(v19569)
  t414 = (v19577 | v19570)
  t415 = (v19579 | v19528)
  t416 = (v19590 * v19623)
  t417 = (v19679 ^ v6138)
  t418 = (v19688 - v19681)
  t419 = (v19698 + v19690)
  t420 = (v19708 + v19681)
  t421 = (v19700 * v19647)
  t422 = (v19710 + v19718)
  t423 = (v19741 | v16956)
  t424 = (v19743 * v19761)
  t425 = (v19767 * v19763)
  t426 = (v19763 * v19773)
  t427 = (v19775 + v16059)
  t428 = (v19791 + v19769)
  t429 = (v19795 * v18423)
  t430 = (v19779 + v19803)
  t431 = (v19769 - v19803)
  t432 = (v19181 ^ v19159)
  t433 = (v19837 * v19844)
  t434 = (v19241 ^ v19210)
  t435 = (v19850 * v19857)
  t436 = (v19859 ^ v19846)
  t437 = (v19870 ^ v19863)
  t438 = (v19879 + v19872)
  t439 = (v19829 + v19815)
  t440 = (v19915 & v19917)
  t441 = (v19761 + v19881)
  t442 = (v19926 & v19917)
  t443 = (v19881 >> 0x24)
  t444 = zext<?>(v19963)
  t445 = (v19964 << 0x24)
  t446 = (v19972 | v19934)
  t447 = (v19986 * v19979)
  t448 = (v19988 + v19911)
  t449 = (v19992 + v19815)
  t450 = (v20008 * v19528)
  t451 = (v20016 + v19901)
  t452 = (v20337 * v19623)
  t453 = (v20467 - v16509)
  t454 = (v20469 + v20477)
  t455 = (v20498 * v20479)
  t456 = extract<63:56>(v2048)
  t457 = extract<55:48>(v2048)
  t458 = extract<47:40>(v2048)
  t459 = extract<39:32>(v2048)
  t460 = extract<31:24>(v2048)
  t461 = extract<23:16>(v2048)
  t462 = extract<15:8>(v2048)
  t463 = extract<63:56>(v2050)
  t464 = extract<55:48>(v2050)
  t465 = extract<47:40>(v2050)
  t466 = extract<39:32>(v2050)
  t467 = extract<31:24>(v2050)
  t468 = extract<23:16>(v2050)
  t469 = extract<15:8>(v2050)
  t470 = extract<63:56>(v2054)
  t471 = extract<55:48>(v2054)
  t472 = extract<47:40>(v2054)
  t473 = extract<39:32>(v2054)
  t474 = extract<31:24>(v2054)
  t475 = extract<23:16>(v2054)
  t476 = extract<15:8>(v2054)
  t477 = extract<63:56>(v2058)
  t478 = extract<55:48>(v2058)
  t479 = extract<47:40>(v2058)
  t480 = extract<39:32>(v2058)
  t481 = extract<31:24>(v2058)
  t482 = extract<23:16>(v2058)
  t483 = extract<15:8>(v2058)
  t484 = extract<63:56>(v2056)
  t485 = extract<55:48>(v2056)
  t486 = extract<47:40>(v2056)
  t487 = extract<39:32>(v2056)
  t488 = extract<31:24>(v2056)
  t489 = extract<23:16>(v2056)
  t490 = extract<15:8>(v2056)
  t491 = extract<63:56>(v2051)
  t492 = extract<55:48>(v2051)
  t493 = extract<47:40>(v2051)
  t494 = extract<39:32>(v2051)
  t495 = extract<31:24>(v2051)
  t496 = extract<23:16>(v2051)
  t497 = extract<15:8>(v2051)
  t498 = extract<63:56>(v2053)
  t499 = extract<55:48>(v2053)
  t500 = extract<47:40>(v2053)
  t501 = extract<39:32>(v2053)
  t502 = extract<31:24>(v2053)
  t503 = extract<23:16>(v2053)
  t504 = extract<15:8>(v2053)
  t505 = extract<63:56>(v2055)
  t506 = extract<55:48>(v2055)
  t507 = extract<47:40>(v2055)
  t508 = extract<39:32>(v2055)
  t509 = extract<31:24>(v2055)
  t510 = extract<23:16>(v2055)
  t511 = extract<15:8>(v2055)
  t512 = extract<63:56>(v2057)
  t513 = extract<55:48>(v2057)
  t514 = extract<47:40>(v2057)
  t515 = extract<39:32>(v2057)
  t516 = extract<31:24>(v2057)
  t517 = extract<23:16>(v2057)
  t518 = extract<15:8>(v2057)
  t519 = extract<63:56>(v2403)
  t520 = extract<55:48>(v2403)
  t521 = extract<47:40>(v2403)
  t522 = extract<39:32>(v2403)
  t523 = extract<31:24>(v2403)
  t524 = extract<23:16>(v2403)
  t525 = extract<15:8>(v2403)
  t526 = extract<63:56>(v2059)
  t527 = extract<55:48>(v2059)
  t528 = extract<47:40>(v2059)
  t529 = extract<39:32>(v2059)
  t530 = extract<31:24>(v2059)
  t531 = extract<23:16>(v2059)
  t532 = extract<15:8>(v2059)
  t533 = extract<63:56>(v2049)
  t534 = extract<55:48>(v2049)
  t535 = extract<47:40>(v2049)
  t536 = extract<39:32>(v2049)
  t537 = extract<31:24>(v2049)
  t538 = extract<23:16>(v2049)
  t539 = extract<15:8>(v2049)
  t540 = extract<63:56>(v3833)
  t541 = extract<55:48>(v3833)
  t542 = extract<47:40>(v3833)
  t543 = extract<39:32>(v3833)
  t544 = extract<31:24>(v3833)
  t545 = extract<23:16>(v3833)
  t546 = extract<15:8>(v3833)
  t547 = (v4027 - v4034)
  t548 = (((v3954 == 1) ? 0x1 : 0x0) & 0x1)
  t549 = zext<?>(v4093)
  t550 = (extract<31:0>(v4051) & v4094)
  t551 = (v4459 - v4466)
  t552 = (0x1 & ((v4397 == 1) ? 0x1 : 0x0))
  t553 = zext<?>(v4485)
  t554 = (extract<31:0>(v4483) & v4486)
  t555 = extract<63:56>(v4637)
  t556 = extract<55:48>(v4637)
  t557 = extract<47:40>(v4637)
  t558 = extract<39:32>(v4637)
  t559 = extract<31:24>(v4637)
  t560 = extract<23:16>(v4637)
  t561 = extract<15:8>(v4637)
  t562 = extract<63:56>(v4750)
  t563 = extract<55:48>(v4750)
  t564 = extract<47:40>(v4750)
  t565 = extract<39:32>(v4750)
  t566 = extract<31:24>(v4750)
  t567 = extract<23:16>(v4750)
  t568 = extract<15:8>(v4750)
  t569 = extract<63:56>(v4796)
  t570 = extract<55:48>(v4796)
  t571 = extract<47:40>(v4796)
  t572 = extract<39:32>(v4796)
  t573 = extract<31:24>(v4796)
  t574 = extract<23:16>(v4796)
  t575 = extract<15:8>(v4796)
  t576 = extract<63:56>(v4869)
  t577 = extract<55:48>(v4869)
  t578 = extract<47:40>(v4869)
  t579 = extract<39:32>(v4869)
  t580 = extract<31:24>(v4869)
  t581 = extract<23:16>(v4869)
  t582 = extract<15:8>(v4869)
  t583 = concat(v4770, v4771, v4772, v4773, v4774, v4775, v4776, v4777, v4759, v4760, v4761, v4762, v4763, v4764, v4765, v4766)
  t584 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t585 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t586 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t587 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t588 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v4805, v4806, v4807, v4808, v4809, v4810, v4811, v4812)
  t589 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t590 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t591 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t592 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t593 = extract<63:56>(v6002)
  t594 = extract<55:48>(v6002)
  t595 = extract<47:40>(v6002)
  t596 = extract<39:32>(v6002)
  t597 = extract<31:24>(v6002)
  t598 = extract<23:16>(v6002)
  t599 = extract<15:8>(v6002)
  t600 = extract<63:56>(v6023)
  t601 = extract<55:48>(v6023)
  t602 = extract<47:40>(v6023)
  t603 = extract<39:32>(v6023)
  t604 = extract<31:24>(v6023)
  t605 = extract<23:16>(v6023)
  t606 = extract<15:8>(v6023)
  t607 = extract<63:56>(v4944)
  t608 = extract<55:48>(v4944)
  t609 = extract<47:40>(v4944)
  t610 = extract<39:32>(v4944)
  t611 = extract<31:24>(v4944)
  t612 = extract<23:16>(v4944)
  t613 = extract<15:8>(v4944)
  t614 = extract<63:56>(v6084)
  t615 = extract<55:48>(v6084)
  t616 = extract<47:40>(v6084)
  t617 = extract<39:32>(v6084)
  t618 = extract<31:24>(v6084)
  t619 = extract<23:16>(v6084)
  t620 = extract<15:8>(v6084)
  t621 = extract<63:56>(v6099)
  t622 = extract<55:48>(v6099)
  t623 = extract<47:40>(v6099)
  t624 = extract<39:32>(v6099)
  t625 = extract<31:24>(v6099)
  t626 = extract<23:16>(v6099)
  t627 = extract<15:8>(v6099)
  t628 = (v6138 - v6140)
  t629 = (v6138 - v6170)
  t630 = extract<63:56>(v6138)
  t631 = extract<55:48>(v6138)
  t632 = extract<47:40>(v6138)
  t633 = extract<39:32>(v6138)
  t634 = extract<31:24>(v6138)
  t635 = extract<23:16>(v6138)
  t636 = extract<15:8>(v6138)
  t637 = extract<63:56>(v6262)
  t638 = extract<55:48>(v6262)
  t639 = extract<47:40>(v6262)
  t640 = extract<39:32>(v6262)
  t641 = extract<31:24>(v6262)
  t642 = extract<23:16>(v6262)
  t643 = extract<15:8>(v6262)
  t644 = extract<63:56>(v6275)
  t645 = extract<55:48>(v6275)
  t646 = extract<47:40>(v6275)
  t647 = extract<39:32>(v6275)
  t648 = extract<31:24>(v6275)
  t649 = extract<23:16>(v6275)
  t650 = extract<15:8>(v6275)
  t651 = extract<63:56>(v6314)
  t652 = extract<55:48>(v6314)
  t653 = extract<47:40>(v6314)
  t654 = extract<39:32>(v6314)
  t655 = extract<31:24>(v6314)
  t656 = extract<23:16>(v6314)
  t657 = extract<15:8>(v6314)
  t658 = extract<63:56>(v6240)
  t659 = extract<55:48>(v6240)
  t660 = extract<47:40>(v6240)
  t661 = extract<39:32>(v6240)
  t662 = extract<31:24>(v6240)
  t663 = extract<23:16>(v6240)
  t664 = extract<15:8>(v6240)
  t665 = extract<63:56>(v6208)
  t666 = extract<55:48>(v6208)
  t667 = extract<47:40>(v6208)
  t668 = extract<39:32>(v6208)
  t669 = extract<31:24>(v6208)
  t670 = extract<23:16>(v6208)
  t671 = extract<15:8>(v6208)
  t672 = (v6418 - v6409)
  t673 = extract<31:0>(v6427)
  t674 = (v6442 + zext<?>(v6436))
  t675 = extract<63:56>(v6581)
  t676 = extract<55:48>(v6581)
  t677 = extract<47:40>(v6581)
  t678 = extract<39:32>(v6581)
  t679 = extract<31:24>(v6581)
  t680 = extract<23:16>(v6581)
  t681 = extract<15:8>(v6581)
  t682 = extract<31:0>(v6706)
  t683 = ((v6704 == 1) ? 0x1 : 0x0)
  t684 = extract<63:56>(v6596)
  t685 = extract<55:48>(v6596)
  t686 = extract<47:40>(v6596)
  t687 = extract<39:32>(v6596)
  t688 = extract<31:24>(v6596)
  t689 = extract<23:16>(v6596)
  t690 = extract<15:8>(v6596)
  t691 = (v6780 - v6787)
  t692 = ((v6795 == 1) ? 0x1 : 0x0)
  t693 = extract<31:0>(v6799)
  t694 = (v6708 & extract<31:0>(v6799))
  t695 = extract<63:56>(v6811)
  t696 = extract<55:48>(v6811)
  t697 = extract<47:40>(v6811)
  t698 = extract<39:32>(v6811)
  t699 = extract<31:24>(v6810)
  t700 = extract<23:16>(v6810)
  t701 = extract<15:8>(v6810)
  t702 = (v6948 - v6409)
  t703 = (extract<31:0>(v6427) + zext<?>(v6957))
  t704 = extract<63:56>(v6992)
  t705 = extract<55:48>(v6992)
  t706 = extract<47:40>(v6992)
  t707 = extract<39:32>(v6992)
  t708 = extract<31:24>(v6992)
  t709 = extract<23:16>(v6992)
  t710 = extract<15:8>(v6992)
  t711 = extract<63:56>(v7011)
  t712 = extract<55:48>(v7011)
  t713 = extract<47:40>(v7011)
  t714 = extract<39:32>(v7011)
  t715 = extract<31:24>(v7011)
  t716 = extract<23:16>(v7011)
  t717 = extract<15:8>(v7011)
  t718 = extract<63:56>(v10888)
  t719 = extract<55:48>(v10888)
  t720 = extract<47:40>(v10888)
  t721 = extract<39:32>(v10888)
  t722 = extract<31:24>(v10888)
  t723 = extract<23:16>(v10888)
  t724 = extract<15:8>(v10888)
  t725 = extract<63:56>(v10918)
  t726 = extract<55:48>(v10918)
  t727 = extract<47:40>(v10918)
  t728 = extract<39:32>(v10918)
  t729 = extract<31:24>(v10918)
  t730 = extract<23:16>(v10918)
  t731 = extract<15:8>(v10918)
  t732 = extract<63:56>(v11810)
  t733 = extract<55:48>(v11810)
  t734 = extract<47:40>(v11810)
  t735 = extract<39:32>(v11810)
  t736 = (v15988 - v16195)
  t737 = extract<63:56>(v16458)
  t738 = extract<55:48>(v16458)
  t739 = extract<47:40>(v16458)
  t740 = extract<39:32>(v16458)
  t741 = extract<31:24>(v16458)
  t742 = extract<23:16>(v16458)
  t743 = extract<15:8>(v16458)
  t744 = extract<63:56>(v16509)
  t745 = extract<55:48>(v16509)
  t746 = extract<47:40>(v16509)
  t747 = extract<39:32>(v16509)
  t748 = extract<31:24>(v16509)
  t749 = extract<23:16>(v16509)
  t750 = extract<15:8>(v16509)
  t751 = extract<63:56>(v16667)
  t752 = extract<55:48>(v16667)
  t753 = extract<47:40>(v16667)
  t754 = extract<39:32>(v16667)
  t755 = extract<31:24>(v16667)
  t756 = extract<23:16>(v16667)
  t757 = extract<15:8>(v16667)
  t758 = extract<63:56>(v16688)
  t759 = extract<55:48>(v16688)
  t760 = extract<47:40>(v16688)
  t761 = extract<39:32>(v16688)
  t762 = extract<31:24>(v16688)
  t763 = extract<23:16>(v16688)
  t764 = extract<15:8>(v16688)
  t765 = extract<63:56>(v16707)
  t766 = extract<55:48>(v16707)
  t767 = extract<47:40>(v16707)
  t768 = extract<39:32>(v16707)
  t769 = extract<31:24>(v16707)
  t770 = extract<23:16>(v16707)
  t771 = extract<15:8>(v16707)
  t772 = (v16793 - v16800)
  t773 = (extract<31:0>(v16817) & extract<31:0>(v16740))
  t774 = extract<63:56>(v16911)
  t775 = extract<55:48>(v16911)
  t776 = extract<47:40>(v16911)
  t777 = extract<39:32>(v16911)
  t778 = extract<31:24>(v16911)
  t779 = extract<23:16>(v16911)
  t780 = extract<15:8>(v16911)
  t781 = extract<31:0>(v16507)
  t782 = (v16950 & extract<31:0>(v16953))
  t783 = extract<63:56>(v16956)
  t784 = extract<55:48>(v16956)
  t785 = extract<47:40>(v16956)
  t786 = extract<39:32>(v16956)
  t787 = extract<31:24>(v16955)
  t788 = extract<23:16>(v16955)
  t789 = extract<15:8>(v16955)
  t790 = extract<63:56>(v16984)
  t791 = extract<55:48>(v16984)
  t792 = extract<47:40>(v16984)
  t793 = extract<39:32>(v16984)
  t794 = extract<31:24>(v16984)
  t795 = extract<23:16>(v16984)
  t796 = extract<15:8>(v16984)
  t797 = (v16999 - v17008)
  t798 = extract<31:0>(v17025)
  t799 = extract<63:56>(v17006)
  t800 = extract<55:48>(v17006)
  t801 = extract<47:40>(v17006)
  t802 = extract<39:32>(v17006)
  t803 = extract<31:24>(v17006)
  t804 = extract<23:16>(v17006)
  t805 = extract<15:8>(v17006)
  t806 = (v17088 - v17108)
  t807 = extract<31:0>(v16953)
  t808 = (v17214 - v17221)
  t809 = extract<31:0>(v17238)
  t810 = extract<63:56>(v17256)
  t811 = extract<55:48>(v17256)
  t812 = extract<47:40>(v17256)
  t813 = extract<39:32>(v17256)
  t814 = extract<31:24>(v17256)
  t815 = extract<23:16>(v17256)
  t816 = extract<15:8>(v17256)
  t817 = extract<63:56>(v17287)
  t818 = extract<55:48>(v17287)
  t819 = extract<47:40>(v17287)
  t820 = extract<39:32>(v17287)
  t821 = extract<31:24>(v17287)
  t822 = extract<23:16>(v17287)
  t823 = extract<15:8>(v17287)
  t824 = ((((~(v16206) & ~(v16210)) == 1) ? 0x1 : 0x0) & (((v17023 == 1) ? 0x1 : 0x0) & ((v17123 == 1) ? 0x1 : 0x0)))
  t825 = zext<?>(v18397)
  t826 = extract<63:56>(v18399)
  t827 = extract<55:48>(v18399)
  t828 = extract<47:40>(v18399)
  t829 = extract<39:32>(v18399)
  t830 = extract<31:24>(v18398)
  t831 = extract<23:16>(v18398)
  t832 = extract<15:8>(v18398)
  t833 = ((((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0) & v6235)
  t834 = zext<?>(v18421)
  t835 = extract<63:56>(v18423)
  t836 = extract<55:48>(v18423)
  t837 = extract<47:40>(v18423)
  t838 = extract<39:32>(v18423)
  t839 = extract<31:24>(v18422)
  t840 = extract<23:16>(v18422)
  t841 = extract<15:8>(v18422)
  t842 = extract<63:56>(v18500)
  t843 = extract<55:48>(v18500)
  t844 = extract<47:40>(v18500)
  t845 = extract<39:32>(v18500)
  t846 = extract<31:24>(v18500)
  t847 = extract<23:16>(v18500)
  t848 = extract<15:8>(v18500)
  t849 = extract<63:56>(v18524)
  t850 = extract<55:48>(v18524)
  t851 = extract<47:40>(v18524)
  t852 = extract<39:32>(v18524)
  t853 = extract<31:24>(v18524)
  t854 = extract<23:16>(v18524)
  t855 = extract<15:8>(v18524)
  t856 = extract<63:56>(v18543)
  t857 = extract<55:48>(v18543)
  t858 = extract<47:40>(v18543)
  t859 = extract<39:32>(v18543)
  t860 = extract<31:24>(v18543)
  t861 = extract<23:16>(v18543)
  t862 = extract<15:8>(v18543)
  t863 = extract<63:56>(v18572)
  t864 = extract<55:48>(v18572)
  t865 = extract<47:40>(v18572)
  t866 = extract<39:32>(v18572)
  t867 = extract<31:24>(v18572)
  t868 = extract<23:16>(v18572)
  t869 = extract<15:8>(v18572)
  t870 = (v18398 & extract<31:0>(v17238))
  t871 = extract<63:56>(v18740)
  t872 = extract<55:48>(v18740)
  t873 = extract<47:40>(v18740)
  t874 = extract<39:32>(v18740)
  t875 = extract<31:24>(v18739)
  t876 = extract<23:16>(v18739)
  t877 = extract<15:8>(v18739)
  t878 = extract<63:56>(v18760)
  t879 = extract<55:48>(v18760)
  t880 = extract<47:40>(v18760)
  t881 = extract<39:32>(v18760)
  t882 = extract<31:24>(v18760)
  t883 = extract<23:16>(v18760)
  t884 = extract<15:8>(v18760)
  t885 = extract<63:56>(v18777)
  t886 = extract<55:48>(v18777)
  t887 = extract<47:40>(v18777)
  t888 = extract<39:32>(v18777)
  t889 = extract<31:24>(v18777)
  t890 = extract<23:16>(v18777)
  t891 = extract<15:8>(v18777)
  t892 = extract<63:56>(v19070)
  t893 = extract<55:48>(v19070)
  t894 = extract<47:40>(v19070)
  t895 = extract<39:32>(v19070)
  t896 = extract<31:24>(v19070)
  t897 = extract<23:16>(v19070)
  t898 = extract<15:8>(v19070)
  t899 = extract<31:0>(v19108)
  t900 = extract<63:56>(v19059)
  t901 = extract<55:48>(v19059)
  t902 = extract<47:40>(v19059)
  t903 = extract<39:32>(v19059)
  t904 = extract<31:24>(v19059)
  t905 = extract<23:16>(v19059)
  t906 = extract<15:8>(v19059)
  t907 = extract<63:56>(v19210)
  t908 = extract<55:48>(v19210)
  t909 = extract<47:40>(v19210)
  t910 = extract<39:32>(v19210)
  t911 = extract<31:24>(v19210)
  t912 = extract<23:16>(v19210)
  t913 = extract<15:8>(v19210)
  t914 = ~(extract<7:0>(v19108))
  t915 = zext<?>(v19289)
  t916 = extract<63:56>(v19384)
  t917 = extract<55:48>(v19384)
  t918 = extract<47:40>(v19384)
  t919 = extract<39:32>(v19384)
  t920 = extract<31:24>(v19384)
  t921 = extract<23:16>(v19384)
  t922 = extract<15:8>(v19384)
  t923 = (v6810 & extract<31:0>(v19419))
  t924 = extract<63:56>(v19550)
  t925 = extract<55:48>(v19550)
  t926 = extract<47:40>(v19550)
  t927 = extract<39:32>(v19550)
  t928 = extract<31:24>(v19550)
  t929 = extract<23:16>(v19550)
  t930 = extract<15:8>(v19550)
  t931 = (v19290 & 0x1)
  t932 = extract<63:56>(v19528)
  t933 = extract<55:48>(v19528)
  t934 = extract<47:40>(v19528)
  t935 = extract<39:32>(v19528)
  t936 = extract<31:24>(v19516)
  t937 = extract<23:16>(v19516)
  t938 = extract<15:8>(v19516)
  t939 = extract<63:56>(v19623)
  t940 = extract<55:48>(v19623)
  t941 = extract<47:40>(v19623)
  t942 = extract<39:32>(v19623)
  t943 = extract<31:24>(v19623)
  t944 = extract<23:16>(v19623)
  t945 = extract<15:8>(v19623)
  t946 = extract<63:56>(v19660)
  t947 = extract<55:48>(v19660)
  t948 = extract<47:40>(v19660)
  t949 = extract<39:32>(v19660)
  t950 = extract<31:24>(v19660)
  t951 = extract<23:16>(v19660)
  t952 = extract<15:8>(v19660)
  t953 = extract<63:56>(v19722)
  t954 = extract<55:48>(v19722)
  t955 = extract<47:40>(v19722)
  t956 = extract<39:32>(v19722)
  t957 = extract<31:24>(v19722)
  t958 = extract<23:16>(v19722)
  t959 = extract<15:8>(v19722)
  t960 = extract<63:56>(v19743)
  t961 = extract<55:48>(v19743)
  t962 = extract<47:40>(v19743)
  t963 = extract<39:32>(v19743)
  t964 = extract<31:24>(v19743)
  t965 = extract<23:16>(v19743)
  t966 = extract<15:8>(v19743)
  t967 = (v19934 - v19919)
  t968 = ((extract<31:0>(v19948) + 0x7ff) + zext<?>(v19957))
  t969 = extract<63:56>(v20020)
  t970 = extract<55:48>(v20020)
  t971 = extract<47:40>(v20020)
  t972 = extract<39:32>(v20020)
  t973 = extract<31:24>(v20020)
  t974 = extract<23:16>(v20020)
  t975 = extract<15:8>(v20020)
  t976 = extract<63:56>(v20349)
  t977 = extract<55:48>(v20349)
  t978 = extract<47:40>(v20349)
  t979 = extract<39:32>(v20349)
  t980 = extract<31:24>(v20349)
  t981 = extract<23:16>(v20349)
  t982 = extract<15:8>(v20349)
  t983 = extract<63:56>(v20479)
  t984 = extract<55:48>(v20479)
  t985 = extract<47:40>(v20479)
  t986 = extract<39:32>(v20479)
  t987 = extract<31:24>(v20479)
  t988 = extract<23:16>(v20479)
  t989 = extract<15:8>(v20479)
  t990 = extract<63:56>(v20500)
  t991 = extract<55:48>(v20500)
  t992 = extract<47:40>(v20500)
  t993 = extract<39:32>(v20500)
  t994 = extract<31:24>(v20500)
  t995 = extract<23:16>(v20500)
  t996 = extract<15:8>(v20500)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d90570: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ac5e7: mov rbp, rsp
    rbp = v2770;

    // 0x1410ac5ee: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1410ac61b: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1410ac63f: imul r11, r14
    r11 = v2855;

    // 0x1410ac650: mov rsi, rbx
    rsi = v2833;

    // 0x1410ac661: mov rax, rsi
    rax = v2879;

    // 0x1410ac667: mov rdi, rax
    rdi = v2890;

    // 0x1410ac66a: mov r8, rdx
    r8 = v2891;

    // 0x1410ac680: mov rax, rcx
    rax = v2899;

    // 0x1410ac689: add rax, rdi
    rax = v2895;

    // 0x1410ac6bd: mov rcx, rax
    rcx = v2927;

    // 0x1410ac6c8: mov r9, rax
    r9 = v2927;

    // 0x1410ac6fc: mov r13, rax
    r13 = v2927;

    // 0x1410ac75f: mov r10, rax
    r10 = v3276;

    // 0x1410ac770: mov rdi, rbx
    rdi = v2833;

    // 0x1410ac773: xor rdi, rax
    rdi = v3296;

    // 0x1410ac77a: mov rcx, rdi
    rcx = v3307;

    // 0x1410ac781: mov rsi, rdi
    rsi = v3307;

    // 0x1410ac795: mov r9, rbx
    r9 = v2833;

    // 0x1410ac798: xor r9, r8
    r9 = v3336;

    // 0x1410ac79f: mov rcx, r9
    rcx = v3347;

    // 0x1410ac7a6: mov rdx, r9
    rdx = v3347;

    // 0x1410ac7d8: mov rdi, rbx
    rdi = v2833;

    // 0x1410ac7db: xor rdi, rsi
    rdi = v3415;

    // 0x1410ac7e2: mov rcx, rdi
    rcx = v3426;

    // 0x1410ac7e9: mov r8, rdi
    r8 = v3426;

    // 0x1410ac814: mov r8, rbx
    r8 = v2833;

    // 0x1410ac81b: xor r8, rsi
    r8 = v3482;

    // 0x1410ac822: mov rcx, r8
    rcx = v3504;

    // 0x1410ac829: mov r9, r8
    r9 = v3504;

    // 0x1410ac85d: mov r8, rbx
    r8 = v2833;

    // 0x1410ac860: xor r8, rdi
    r8 = v3576;

    // 0x1410ac867: mov rcx, r8
    rcx = v3587;

    // 0x1410ac86e: mov r9, r8
    r9 = v3587;

    // 0x1410ac878: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x1410ac899: mov r9, rdx
    r9 = v3653;

    // 0x1410ac8a6: mov r8, rbx
    r8 = v3616;

    // 0x1410ac8a9: mov r15, rbx
    r15 = v3616;

    // 0x1410ac8ac: xor r8, rdx
    r8 = t1;

    // 0x1410ac8af: imul r8, rdx
    r8 = t2;

    // 0x1410ac8b3: mov rcx, r8
    rcx = v3670;

    // 0x1410ac8b6: shr rcx, 0x3c
    rcx = t3;

    // 0x1410ac8ba: mov rdi, r8
    rdi = v3670;

    // 0x1410ac8bd: shr rdi, 0x20
    rdi = t4;

    // 0x1410ac8c1: shr rdi, cl
    rdi = t5;

    // 0x1410ac8c4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1410ac8cc: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1410ac8d1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1410ac8ee: mov r10, r9
    r10 = v3740;

    // 0x1410ac8f5: xor rdi, r8
    rdi = t6;

    // 0x1410ac8f8: imul rdi, rdx
    rdi = t7;

    // 0x1410ac906: mov r8, r15
    r8 = v3661;

    // 0x1410ac909: xor r8, rsi
    r8 = t8;

    // 0x1410ac90c: imul r8, rsi
    r8 = t9;

    // 0x1410ac910: mov rcx, r8
    rcx = v3782;

    // 0x1410ac913: shr rcx, 0x3c
    rcx = t10;

    // 0x1410ac917: mov rdx, r8
    rdx = v3782;

    // 0x1410ac91a: shr rdx, 0x20
    rdx = t11;

    // 0x1410ac91e: shr rdx, cl
    rdx = t12;

    // 0x1410ac921: xor rdx, r8
    rdx = t13;

    // 0x1410ac924: imul rdx, rsi
    rdx = t14;

    // 0x1410ac928: xor rdi, rdx
    rdi = t15;

    // 0x1410ac935: mov r8, r15
    r8 = v3661;

    // 0x1410ac938: mov r11, r15
    r11 = v3661;

    // 0x1410ac93b: xor r8, rsi
    r8 = t16;

    // 0x1410ac93e: imul r8, rsi
    r8 = t17;

    // 0x1410ac942: mov rcx, r8
    rcx = v3842;

    // 0x1410ac945: shr rcx, 0x3c
    rcx = t18;

    // 0x1410ac949: mov r9, r8
    r9 = v3842;

    // 0x1410ac94c: shr r9, 0x20
    r9 = t19;

    // 0x1410ac950: shr r9, cl
    r9 = t20;

    // 0x1410ac95d: xor rcx, rdi
    rcx = t21;

    // 0x1410ac960: xor r9, r8
    r9 = t22;

    // 0x1410ac963: imul r9, rsi
    r9 = t23;

    // 0x1410ac967: xor r9, rdx
    r9 = t24;

    // 0x1410ac974: xor rsi, r9
    rsi = t25;

    // 0x1410ac97e: mov r10, qword ptr [rbp - 8]
    r10 = v2792;

    // 0x1410ac98f: sub r15, rax
    r15 = v3922;

    // 0x1410ac99a: imul r15, rdi
    r15 = v3924;

    // 0x1410ac99e: or rsi, rcx
    rsi = t26;

    // 0x1410ac9a1: sete sil
    rsi = t27;

    // 0x1410ac9af: mov r8, r11
    r8 = v3833;

    // 0x1410ac9b6: xor r8, rdi
    r8 = t28;

    // 0x1410ac9b9: imul r8, rdi
    r8 = t29;

    // 0x1410ac9bd: mov rcx, r8
    rcx = v3980;

    // 0x1410ac9c0: shr rcx, 0x3c
    rcx = t30;

    // 0x1410ac9c4: mov r9, r8
    r9 = v3980;

    // 0x1410ac9c7: shr r9, 0x20
    r9 = t31;

    // 0x1410ac9cb: shr r9, cl
    r9 = t32;

    // 0x1410ac9ce: and sil, r14b
    rsi = t33;

    // 0x1410ac9d1: xor r9, r8
    r9 = t34;

    // 0x1410ac9d4: imul r9, rdi
    r9 = t35;

    // 0x1410ac9d8: xor r9, rdx
    r9 = t36;

    // 0x1410ac9eb: sete r14b
    r14 = t37;

    // 0x1410ac9f9: mov r8, r11
    r8 = v3833;

    // 0x1410ac9fc: xor r8, rdi
    r8 = t38;

    // 0x1410ac9ff: imul r8, rdi
    r8 = t39;

    // 0x1410aca03: mov rcx, r8
    rcx = v4064;

    // 0x1410aca06: shr rcx, 0x3c
    rcx = t40;

    // 0x1410aca0a: mov r9, r8
    r9 = v4064;

    // 0x1410aca0d: shr r9, 0x20
    r9 = t41;

    // 0x1410aca11: shr r9, cl
    r9 = t42;

    // 0x1410aca14: movzx ecx, sil
    rcx = t43;

    // 0x1410aca18: and r14d, ecx
    r14 = t44;

    // 0x1410aca1b: xor r9, r8
    r9 = t45;

    // 0x1410aca1e: imul r9, rdi
    r9 = t46;

    // 0x1410aca22: xor r9, rdx
    r9 = t47;

    // 0x1410aca25: add r15, rax
    r15 = v3945;

    // 0x1410aca28: sub r9, r15
    r9 = t48;

    // 0x1410aca35: add r8, r9
    r8 = t49;

    // 0x1410aca38: imul r8, r14
    r8 = t50;

    // 0x1410aca4b: mov r11, r10
    r11 = v3913;

    // 0x1410aca5b: mov r9, rbx
    r9 = v3712;

    // 0x1410aca5e: xor r9, rsi
    r9 = t51;

    // 0x1410aca61: imul r9, rsi
    r9 = t52;

    // 0x1410aca65: mov rcx, r9
    rcx = v4185;

    // 0x1410aca68: shr rcx, 0x3c
    rcx = t53;

    // 0x1410aca6c: mov rax, r9
    rax = v4185;

    // 0x1410aca6f: shr rax, 0x20
    rax = t54;

    // 0x1410aca73: shr rax, cl
    rax = t55;

    // 0x1410aca83: sub rdi, r8
    rdi = t56;

    // 0x1410aca86: xor rax, r9
    rax = t57;

    // 0x1410aca89: imul rax, rsi
    rax = t58;

    // 0x1410aca97: mov r13, rbx
    r13 = v3712;

    // 0x1410aca9a: xor r13, r9
    r13 = t59;

    // 0x1410aca9d: imul r13, r9
    r13 = t60;

    // 0x1410acaa1: mov rcx, r13
    rcx = v4254;

    // 0x1410acaa4: shr rcx, 0x3c
    rcx = t61;

    // 0x1410acaa8: mov rsi, r13
    rsi = v4254;

    // 0x1410acaab: shr rsi, 0x20
    rsi = t62;

    // 0x1410acaaf: shr rsi, cl
    rsi = t63;

    // 0x1410acab2: xor rsi, r13
    rsi = t64;

    // 0x1410acab5: imul rsi, r9
    rsi = t65;

    // 0x1410acab9: xor rsi, rax
    rsi = t66;

    // 0x1410acac6: mov r10, rbx
    r10 = v3712;

    // 0x1410acac9: xor r10, r9
    r10 = t67;

    // 0x1410acacc: imul r10, r9
    r10 = t68;

    // 0x1410acad0: mov rcx, r10
    rcx = v4312;

    // 0x1410acad3: shr rcx, 0x3c
    rcx = t69;

    // 0x1410acad7: mov r13, r10
    r13 = v4312;

    // 0x1410acada: shr r13, 0x20
    r13 = t70;

    // 0x1410acade: shr r13, cl
    r13 = t71;

    // 0x1410acaeb: xor rcx, rsi
    rcx = t72;

    // 0x1410acaee: xor r13, r10
    r13 = t73;

    // 0x1410acaf1: imul r13, r9
    r13 = t74;

    // 0x1410acaf5: xor r13, rax
    r13 = t75;

    // 0x1410acb02: xor rsi, r13
    rsi = t76;

    // 0x1410acb0f: imul rdi, r9
    rdi = v4224;

    // 0x1410acb13: or rsi, rcx
    rsi = t77;

    // 0x1410acb16: sete sil
    rsi = t78;

    // 0x1410acb24: mov r11, rbx
    r11 = v3712;

    // 0x1410acb27: xor r11, r10
    r11 = t79;

    // 0x1410acb2a: imul r11, r10
    r11 = t80;

    // 0x1410acb2e: mov rcx, r11
    rcx = v4412;

    // 0x1410acb31: shr rcx, 0x3c
    rcx = t81;

    // 0x1410acb35: mov r13, r11
    r13 = v4412;

    // 0x1410acb38: shr r13, 0x20
    r13 = t82;

    // 0x1410acb3c: shr r13, cl
    r13 = t83;

    // 0x1410acb3f: xor r13, r11
    r13 = t84;

    // 0x1410acb42: imul r13, r10
    r13 = t85;

    // 0x1410acb46: and dl, sil
    rdx = t86;

    // 0x1410acb49: xor r13, rax
    r13 = t87;

    // 0x1410acb5b: sete sil
    rsi = t88;

    // 0x1410acb5f: movzx r10d, dl
    r10 = t89;

    // 0x1410acb6d: xor rbx, r11
    rbx = t90;

    // 0x1410acb70: imul rbx, r11
    rbx = t91;

    // 0x1410acb74: mov rcx, rbx
    rcx = v4498;

    // 0x1410acb77: shr rcx, 0x3c
    rcx = t92;

    // 0x1410acb7b: mov rdx, rbx
    rdx = v4498;

    // 0x1410acb7e: shr rdx, 0x20
    rdx = t93;

    // 0x1410acb82: shr rdx, cl
    rdx = t94;

    // 0x1410acb85: and esi, r10d
    rsi = t95;

    // 0x1410acb88: xor rdx, rbx
    rdx = t96;

    // 0x1410acb8b: imul rdx, r11
    rdx = t97;

    // 0x1410acb8f: xor rdx, rax
    rdx = t98;

    // 0x1410acb9c: add rcx, rdx
    rcx = t99;

    // 0x1410acb9f: sub rdx, r15
    rdx = t100;

    // 0x1410acba2: sub rdx, r8
    rdx = t101;

    // 0x1410acba5: sub rdx, rdi
    rdx = t102;

    // 0x1410acbb2: add r10, rdx
    r10 = t103;

    // 0x1410acbb5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3699;

    // 0x1410acbbc: add r15, r8
    r15 = t104;

    // 0x1410acbbf: add r15, rdi
    r15 = t105;

    // 0x1410acbcc: add rax, r15
    rax = t106;

    // 0x1410acbcf: imul r10, rsi
    r10 = t107;

    // 0x1410acbd3: add rax, r10
    rax = t108;

    // 0x1410acbe0: mov r11, qword ptr [rbp - 8]
    r11 = v2792;

    // 0x1410acbe7: mov r15, qword ptr [rbp - 0x30]
    r15 = v3714;

    // 0x1410acbee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3833;

    // 0x1410acbf2: sub rdx, rdi
    rdx = t109;

    // 0x1410acbff: add r8, rdx
    r8 = t110;

    // 0x1410acc02: or r14, qword ptr [rbp - 0x18]
    r14 = t111;

    // 0x1410acc06: or r9, rsi
    r9 = t112;

    // 0x1410acc13: imul rdx, r14
    rdx = t113;

    // 0x1410acc28: imul r10, r14
    r10 = t114;

    // 0x1410acc2c: mov r13, r10
    r13 = v4716;

    // 0x1410acc2f: or r14, r9
    r14 = t115;

    // 0x1410acc32: or r14, qword ptr [rbp - 0x20]
    r14 = v4722;

    // 0x1410acc43: imul r8, r14
    r8 = t116;

    // 0x1410acc47: add r10, r8
    r10 = t117;

    // 0x1410acc53: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x1410acc57: mov r8, qword ptr [rbp - 0x38]
    r8 = v3276;

    // 0x1410acc5e: imul rdi, r14
    rdi = t118;

    // 0x1410acc62: add rdi, r8
    rdi = t119;

    // 0x1410acc8f: imul rcx, rsi
    rcx = t120;

    // 0x1410acc93: mov r8, rbx
    r8 = v4597;

    // 0x1410acca6: add rsi, rcx
    rsi = t121;

    // 0x1410accbb: add rcx, r13
    rcx = t122;

    // 0x1410accbe: imul rcx, r9
    rcx = t123;

    // 0x1410accc2: add rdx, r15
    rdx = t124;

    // 0x1410accc5: add rdx, rcx
    rdx = t125;

    // 0x1410accd2: add rcx, rdx
    rcx = t126;

    // 0x1410accd5: add rcx, rax
    rcx = t127;

    // 0x1410accdc: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v4826;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v4869;

    // 0x14038d534: mov rsp, r12
    rsp = v2673;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;
    zmm0 = t134;
    zmm0 = t135;
    zmm0 = t136;
    zmm0 = t137;

    // 0x14038d56b: mov r12, rsp
    r12 = v4966;

    // 0x14021e6ef: mov rax, qword ptr [r12]
    rax = v4637;

    // 0x14021e6fd: add rcx, rax
    rcx = t138;

    // 0x14021e70e: add rdx, rax
    rdx = t139;

    // 0x14021e719: add rcx, qword ptr [r12 + 0xc0]
    rcx = t140;

    // 0x14021e72b: add rax, rcx
    rax = t141;

    // 0x14255c8d7: mov rbp, rsp
    rbp = v6062;

    // 0x14255c8da: sub rsp, 0x360
    rsp = 0x7fff001fea80;

    // 0x14255c8e1: mov rax, qword ptr [r12]
    rax = v6002;

    // 0x14255c8ec: mov r8, qword ptr [r12 + 8]
    r8 = v4750;

    // 0x14255c8f1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14255c91b: mov r11, qword ptr [r12 + 0x198]
    r11 = v6023;

    // 0x14255c932: setb cl
    rcx = t142;

    // 0x14255c94c: seta r10b
    r10 = t143;

    // 0x14255c95a: xor rcx, r11
    rcx = t144;

    // 0x14255c96a: add rax, rcx
    rax = t145;

    // 0x14255c97e: xor rcx, r11
    rcx = t146;

    // 0x14255c98f: add rdx, rcx
    rdx = t147;

    // 0x14255c992: mov rcx, rax
    rcx = v6208;

    // 0x14255c995: sub rcx, r9
    rcx = t148;

    // 0x14255c998: imul rcx, r10
    rcx = t149;

    // 0x14255c99c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14255c9ab: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v4796;

    // 0x14255c9d8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14255c9f5: xor rcx, r11
    rcx = t150;

    // 0x14255c9f8: mov rdx, rsi
    rdx = v6125;

    // 0x14255ca02: add rcx, rdx
    rcx = t151;

    // 0x14255ca0f: add rdx, rcx
    rdx = t152;

    // 0x14255ca12: imul rdx, r10
    rdx = t153;

    // 0x14255ca1a: mov r11, r9
    r11 = v6216;

    // 0x14255ca27: mov rcx, r8
    rcx = v6097;

    // 0x14255ca2a: mov r13, r8
    r13 = v6097;

    // 0x14255ca2d: and r13, rdx
    r13 = t154;

    // 0x14255ca30: lea rsi, [r8 + 0x14]
    rsi = t155;

    // 0x14255ca34: and rsi, rdx
    rsi = t156;

    // 0x14255ca37: mov rax, r8
    rax = v6097;

    // 0x14255ca3a: shr rax, 0x24
    rax = t157;

    // 0x14255ca41: mov edx, eax
    rdx = t158;

    // 0x14255ca43: adc edx, 0
    rdx = t159;

    // 0x14255ca46: shl rdx, 0x24
    rdx = t160;

    // 0x14255ca54: mov r9, rcx
    r9 = v6405;

    // 0x14255ca57: mov rbx, rcx
    rbx = v6405;

    // 0x14255ca5a: xor r9, r8
    r9 = t161;

    // 0x14255ca5d: imul r9, r8
    r9 = t162;

    // 0x14255ca61: mov rcx, r9
    rcx = v6474;

    // 0x14255ca64: shr rcx, 0x3c
    rcx = t163;

    // 0x14255ca68: mov rdi, r9
    rdi = v6474;

    // 0x14255ca6b: shr rdi, 0x20
    rdi = t164;

    // 0x14255ca6f: shr rdi, cl
    rdi = t165;

    // 0x14255ca72: or rdx, rsi
    rdx = t166;

    // 0x14255ca75: xor rdi, r9
    rdi = t167;

    // 0x14255ca78: imul rdi, r8
    rdi = t168;

    // 0x14255ca86: mov r8, rbx
    r8 = v6465;

    // 0x14255ca89: mov r14, rbx
    r14 = v6465;

    // 0x14255ca8c: xor r8, rsi
    r8 = t169;

    // 0x14255ca8f: imul r8, rsi
    r8 = t170;

    // 0x14255ca93: mov rcx, r8
    rcx = v6534;

    // 0x14255ca96: shr rcx, 0x3c
    rcx = t171;

    // 0x14255ca9a: mov r9, r8
    r9 = v6534;

    // 0x14255ca9d: shr r9, 0x20
    r9 = t172;

    // 0x14255caa1: shr r9, cl
    r9 = t173;

    // 0x14255caa4: xor r9, r8
    r9 = t174;

    // 0x14255caa7: imul r9, rsi
    r9 = t175;

    // 0x14255caab: xor rdi, r9
    rdi = t176;

    // 0x14255caae: mov rbx, r9
    rbx = v6570;

    // 0x14255cabb: xor r8, rdi
    r8 = t177;

    // 0x14255cac8: mov rdi, r14
    rdi = v6525;

    // 0x14255cacb: mov r15, r14
    r15 = v6525;

    // 0x14255cace: xor rdi, rsi
    rdi = t178;

    // 0x14255cad1: imul rdi, rsi
    rdi = t179;

    // 0x14255cad5: mov rcx, rdi
    rcx = v6605;

    // 0x14255cad8: shr rcx, 0x3c
    rcx = t180;

    // 0x14255cadc: mov r9, rdi
    r9 = v6605;

    // 0x14255cadf: shr r9, 0x20
    r9 = t181;

    // 0x14255cae3: shr r9, cl
    r9 = t182;

    // 0x14255cae6: xor r9, rdi
    r9 = t183;

    // 0x14255cae9: imul r9, rsi
    r9 = t184;

    // 0x14255caed: xor r9, rbx
    r9 = t185;

    // 0x14255caf0: mov r14, rbx
    r14 = v6581;

    // 0x14255cb04: xor rcx, r9
    rcx = t186;

    // 0x14255cb0e: sub rsi, rdx
    rsi = t187;

    // 0x14255cb11: sub rdx, r11
    rdx = t188;

    // 0x14255cb16: or rcx, r8
    rcx = t189;

    // 0x14255cb19: sete dil
    rdi = t190;

    // 0x14255cb1d: mov ebx, edi
    rbx = t191;

    // 0x14255cb2f: mov r8, r15
    r8 = v6596;

    // 0x14255cb36: xor r8, rdi
    r8 = t192;

    // 0x14255cb39: imul r8, rdi
    r8 = t193;

    // 0x14255cb3d: mov rcx, r8
    rcx = v6740;

    // 0x14255cb40: shr rcx, 0x3c
    rcx = t194;

    // 0x14255cb44: mov r9, r8
    r9 = v6740;

    // 0x14255cb47: shr r9, 0x20
    r9 = t195;

    // 0x14255cb4b: shr r9, cl
    r9 = t196;

    // 0x14255cb4e: xor r9, r8
    r9 = t197;

    // 0x14255cb51: imul r9, rdi
    r9 = t198;

    // 0x14255cb55: xor r9, r14
    r9 = t199;

    // 0x14255cb6a: sete cl
    rcx = t200;

    // 0x14255cb73: mov edi, ebx
    rdi = t191;

    // 0x14255cb75: and edi, ecx
    rdi = t201;

    // 0x14255cb77: imul rsi, rdi
    rsi = t202;

    // 0x14255cb82: add rsi, rdx
    rsi = t203;

    // 0x14255cb8c: imul rsi, r10
    rsi = t204;

    // 0x14255cb90: mov r8, r11
    r8 = v6401;

    // 0x14255cba3: xor rcx, qword ptr [rbp - 0x60]
    rcx = t205;

    // 0x14255cbae: mov rdx, r11
    rdx = v6869;

    // 0x14255cbbf: sub rdx, rcx
    rdx = t206;

    // 0x14255cbcc: add rsi, rdx
    rsi = t207;

    // 0x14255cbcf: add rcx, qword ptr [rbp - 0x20]
    rcx = t208;

    // 0x14255cbdd: add rdx, rcx
    rdx = t209;

    // 0x14255cbe0: imul rsi, rdi
    rsi = t210;

    // 0x14255cbe4: add rdx, rsi
    rdx = t211;

    // 0x14255cbe7: imul rdx, r10
    rdx = t212;

    // 0x14255cbeb: lea rcx, [r15 + 4]
    rcx = t213;

    // 0x14255cbf9: and rcx, rsi
    rcx = t214;

    // 0x14255cbff: adc eax, 0
    rax = t215;

    // 0x14255cc08: shl rax, 0x24
    rax = t216;

    // 0x14255cc0c: or rax, rcx
    rax = t217;

    // 0x14255cc19: sub r11, rax
    r11 = t218;

    // 0x14255cc20: sub rax, r8
    rax = t219;

    // 0x14255cc80: mov rcx, r12
    rcx = v7041;

    // 0x14255cc87: mov rdx, r13
    rdx = v7063;

    // 0x14255cc9b: mov rsi, rcx
    rsi = v7235;

    // 0x14255ccb6: mov rax, r12
    rax = v7041;

    // 0x14255ccbd: mov rcx, r13
    rcx = v7063;

    // 0x14255ccef: mov rcx, r12
    rcx = v7041;

    // 0x14255ccf6: mov rax, r13
    rax = v7063;

    // 0x14255cd1d: mov rcx, r12
    rcx = v7041;

    // 0x14255cd24: mov rsi, r13
    rsi = v7063;

    // 0x14255cd5f: mov rax, r11
    rax = v7569;

    // 0x14255cd6b: mov rcx, r10
    rcx = v7580;

    // 0x14255cd7b: mov rsi, rdx
    rsi = v7601;

    // 0x14255cd90: mov rax, r13
    rax = v7063;

    // 0x14255cda1: mov rax, r12
    rax = v7041;

    // 0x14255cdb4: mov rax, r11
    rax = v7569;

    // 0x14255cdbb: mov rdx, r13
    rdx = v7063;

    // 0x14255cdc6: mov r8, r10
    r8 = v7580;

    // 0x14255cdcd: mov rdx, r12
    rdx = v7041;

    // 0x14255ce16: mov rax, rcx
    rax = v7860;

    // 0x14255ce21: or r9, rax
    r9 = v7875;

    // 0x14255ce83: or r9, rax
    r9 = v8022;

    // 0x14255ce9b: mov r8, rax
    r8 = v8073;

    // 0x14255ce9e: mov rdi, rax
    rdi = v8073;

    // 0x14255ceb9: or r9, r8
    r9 = v8090;

    // 0x14255cf2d: or r9, rax
    r9 = v8274;

    // 0x14255cf30: mov rcx, r11
    rcx = v7569;

    // 0x14255cf37: mov rdi, r10
    rdi = v7580;

    // 0x14255cf47: mov rcx, rax
    rcx = v8325;

    // 0x14255cf62: or r9, rcx
    r9 = v8340;

    // 0x14255cf70: mov rcx, r11
    rcx = v7569;

    // 0x14255cf77: mov rdx, r10
    rdx = v7580;

    // 0x14255cfad: or r9, rax
    r9 = v8467;

    // 0x14255cfb9: mov rax, rcx
    rax = v8500;

    // 0x14255cfbc: mov rdx, rcx
    rdx = v8500;

    // 0x14255cfd4: or r9, rax
    r9 = v8517;

    // 0x14255d015: or r9, rax
    r9 = v8623;

    // 0x14255d022: mov rdx, r9
    rdx = v8639;

    // 0x14255d02c: xor rdx, rax
    rdx = v8646;

    // 0x14255d033: mov rcx, rdx
    rcx = v8668;

    // 0x14255d03a: mov rsi, rdx
    rsi = v8668;

    // 0x14255d04b: mov rdi, rsi
    rdi = v8704;

    // 0x14255d058: xor r9, rax
    r9 = v8710;

    // 0x14255d05f: mov rcx, r9
    rcx = v8719;

    // 0x14255d066: mov rsi, r9
    rsi = v8719;

    // 0x14255d06d: shr rsi, cl
    rsi = v8734;

    // 0x14255d07a: mov r9, rdi
    r9 = v8708;

    // 0x14255d0b1: mov rdi, r12
    rdi = v7041;

    // 0x14255d0b8: mov rdx, r13
    rdx = v7063;

    // 0x14255d17d: mov rcx, r10
    rcx = v7580;

    // 0x14255d184: mov rsi, r11
    rsi = v7569;

    // 0x14255d1b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7643;

    // 0x14255d1bf: mov r8, qword ptr [rbp - 0x158]
    r8 = v7670;

    // 0x14255d1e3: mov rcx, r8
    rcx = v9315;

    // 0x14255d1eb: mov rdi, rcx
    rdi = v9380;

    // 0x14255d1f8: mov rax, qword ptr [rbp - 0x80]
    rax = v7714;

    // 0x14255d234: mov rcx, rsi
    rcx = v9494;

    // 0x14255d242: or rdx, rcx
    rdx = v9509;

    // 0x14255d289: or rdx, rax
    rdx = v9615;

    // 0x14255d28c: mov rcx, r13
    rcx = v7063;

    // 0x14255d293: mov rax, r12
    rax = v7041;

    // 0x14255d2a1: mov rcx, rsi
    rcx = v9666;

    // 0x14255d2a4: mov rdi, rsi
    rdi = v9666;

    // 0x14255d2bf: or rdx, rcx
    rdx = v9683;

    // 0x14255d304: or rdx, rax
    rdx = v9808;

    // 0x14255d307: mov rcx, r11
    rcx = v7569;

    // 0x14255d30e: mov rax, r10
    rax = v7580;

    // 0x14255d31c: mov rcx, rsi
    rcx = v9859;

    // 0x14255d31f: mov r8, rsi
    r8 = v9859;

    // 0x14255d337: or rdx, rcx
    rdx = v9876;

    // 0x14255d342: mov rcx, r11
    rcx = v7569;

    // 0x14255d349: mov rsi, r10
    rsi = v7580;

    // 0x14255d382: or rdx, rax
    rdx = v10005;

    // 0x14255d385: mov rcx, r10
    rcx = v7580;

    // 0x14255d38c: mov rax, r11
    rax = v7569;

    // 0x14255d398: mov rcx, rsi
    rcx = v10054;

    // 0x14255d3b3: or rdx, rcx
    rdx = v10069;

    // 0x14255d3e8: mov rcx, rdx
    rcx = v10085;

    // 0x14255d3f8: or rcx, rax
    rcx = v10187;

    // 0x14255d405: mov rdx, rcx
    rdx = v10205;

    // 0x14255d408: mov r8, rcx
    r8 = v10205;

    // 0x14255d40b: xor rdx, rax
    rdx = v10212;

    // 0x14255d412: mov rcx, rdx
    rcx = v10225;

    // 0x14255d419: mov r10, rdx
    r10 = v10225;

    // 0x14255d42d: mov rdi, r8
    rdi = v10216;

    // 0x14255d430: mov r11, r8
    r11 = v10216;

    // 0x14255d433: xor rdi, rsi
    rdi = v10254;

    // 0x14255d43a: mov rcx, rdi
    rcx = v10267;

    // 0x14255d441: mov r8, rdi
    r8 = v10267;

    // 0x14255d47b: mov rdx, r11
    rdx = v10258;

    // 0x14255d47e: mov rdi, r11
    rdi = v10258;

    // 0x14255d485: xor rdx, rax
    rdx = v10341;

    // 0x14255d48c: mov rcx, rdx
    rcx = v10365;

    // 0x14255d493: mov rsi, rdx
    rsi = v10365;

    // 0x14255d4a7: mov r12, r10
    r12 = v10303;

    // 0x14255d4d4: mov r11, qword ptr [rbp - 0x90]
    r11 = v8639;

    // 0x14255d4db: mov rdx, r11
    rdx = v10457;

    // 0x14255d4de: xor rdx, rax
    rdx = v10455;

    // 0x14255d4e5: mov rcx, rdx
    rcx = v10468;

    // 0x14255d4ec: mov rsi, rdx
    rsi = v10468;

    // 0x14255d4fd: mov r10, r9
    r10 = v8766;

    // 0x14255d51c: mov r8, rcx
    r8 = v10545;

    // 0x14255d530: xor rdi, rax
    rdi = v10560;

    // 0x14255d537: mov rcx, rdi
    rcx = v10569;

    // 0x14255d53e: mov rsi, rdi
    rsi = v10569;

    // 0x14255d564: mov r9, rcx
    r9 = v10633;

    // 0x14255d578: mov rdx, r11
    rdx = v10457;

    // 0x14255d57b: xor rdx, rax
    rdx = v10648;

    // 0x14255d582: mov rcx, rdx
    rcx = v10659;

    // 0x14255d589: mov rsi, rdx
    rsi = v10659;

    // 0x14255d5b9: or rbx, qword ptr [rbp - 0x108]
    rbx = v6811;

    // 0x14255d5cb: or rbx, rax
    rbx = v10743;

    // 0x14255d5ce: mov rax, r9
    rax = v10635;

    // 0x14255d5d1: or rax, r8
    rax = v10547;

    // 0x14255d5d4: or rax, rcx
    rax = v10723;

    // 0x14255d5d7: or rax, rbx
    rax = v10763;

    // 0x14255d5da: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6992;

    // 0x14255d5de: imul rcx, rax
    rcx = t220;

    // 0x14255d5e2: add rcx, qword ptr [rbp - 0x58]
    rcx = t221;

    // 0x14255d5e6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6187;

    // 0x14255d5ed: imul rcx, r8
    rcx = t222;

    // 0x14255d5f8: movdqu xmm0, xmmword ptr [rcx + r9]
    zmm0 = 0x0;

    // 0x14255d608: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6138;

    // 0x14255d60c: xor rcx, rdi
    rcx = t223;

    // 0x14255d60f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6873;

    // 0x14255d616: mov rdx, r10
    rdx = v10828;

    // 0x14255d619: sub rdx, rcx
    rdx = t224;

    // 0x14255d626: add rsi, rdx
    rsi = t225;

    // 0x14255d629: imul rsi, rax
    rsi = t226;

    // 0x14255d62d: add rcx, qword ptr [rbp - 0x20]
    rcx = t227;

    // 0x14255d63b: add rax, rcx
    rax = t228;

    // 0x14255d63e: add rax, rsi
    rax = t229;

    // 0x14255d641: imul rax, r8
    rax = t230;

    // 0x14255d645: movdqu xmm1, xmmword ptr [rax + r9]
    zmm1 = 0x0;

    // 0x14255d655: xor rcx, rdi
    rcx = t231;

    // 0x14255d65f: mov rax, r10
    rax = v10828;

    // 0x14255d662: sub rax, rcx
    rax = t232;

    // 0x14255d66f: add rcx, rax
    rcx = t233;

    // 0x14255d688: mov r9, qword ptr [rbp - 0x40]
    r9 = v7601;

    // 0x14255d6b1: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x14255d6b6: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x14255d6c0: mov rcx, r8
    rcx = v11012;

    // 0x14255d6cc: mov rax, r15
    rax = v11023;

    // 0x14255d6dc: mov rdi, rsi
    rdi = v11044;

    // 0x14255d6f8: mov rcx, r8
    rcx = v11012;

    // 0x14255d6ff: mov rsi, r15
    rsi = v11023;

    // 0x14255d72b: mov rcx, r9
    rcx = v11077;

    // 0x14255d737: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7860;

    // 0x14255d747: mov rax, qword ptr [rbp - 0x290]
    rax = v8009;

    // 0x14255d75a: mov rax, qword ptr [rbp - 0xe0]
    rax = v8073;

    // 0x14255d765: or rcx, rax
    rcx = v11267;

    // 0x14255d768: mov rax, qword ptr [rbp - 0x2a0]
    rax = v8261;

    // 0x14255d780: or rcx, rax
    rcx = v11283;

    // 0x14255d783: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8325;

    // 0x14255d79b: or rcx, rdx
    rcx = v11308;

    // 0x14255d79e: mov rax, qword ptr [rbp - 0x2b8]
    rax = v8454;

    // 0x14255d7b6: or rcx, rax
    rcx = v11333;

    // 0x14255d7b9: mov rax, qword ptr [rbp - 0x68]
    rax = v8500;

    // 0x14255d7ce: or rcx, rax
    rcx = v11358;

    // 0x14255d7d1: mov rax, qword ptr [rbp - 0x298]
    rax = v8610;

    // 0x14255d7df: or rcx, rax
    rcx = v11383;

    // 0x14255d7e2: mov r13, rcx
    r13 = v11397;

    // 0x14255d7e5: mov rdx, r8
    rdx = v11012;

    // 0x14255d7f1: mov rsi, rax
    rsi = v11415;

    // 0x14255d7f4: mov r10, rax
    r10 = v11415;

    // 0x14255d7ff: mov rax, r15
    rax = v11023;

    // 0x14255d80b: mov rcx, r9
    rcx = v11448;

    // 0x14255d81e: mov rdi, rsi
    rdi = v11482;

    // 0x14255d821: mov r11, rsi
    r11 = v11482;

    // 0x14255d83c: or r13, rdi
    r13 = v11488;

    // 0x14255d83f: mov rsi, r10
    rsi = v11419;

    // 0x14255d84a: mov rdi, r8
    rdi = v11012;

    // 0x14255d851: mov r10, r9
    r10 = v11448;

    // 0x14255d858: mov rsi, r15
    rsi = v11023;

    // 0x14255d89e: or r13, rcx
    r13 = v11633;

    // 0x14255d8ab: mov rbx, r13
    rbx = v11660;

    // 0x14255d8b2: xor rbx, r11
    rbx = v11667;

    // 0x14255d8b9: mov rcx, rbx
    rcx = v11689;

    // 0x14255d8c0: mov r10, rbx
    r10 = v11689;

    // 0x14255d8d4: xor r13, r14
    r13 = v11718;

    // 0x14255d8db: mov rcx, r13
    rcx = v11727;

    // 0x14255d8e2: mov r12, r13
    r12 = v11727;

    // 0x14255d919: or rcx, qword ptr [rbp - 0x108]
    rcx = v6811;

    // 0x14255d94c: mov rdx, r9
    rdx = v11448;

    // 0x14255d94f: mov rax, r9
    rax = v11448;

    // 0x14255d956: mov r9, qword ptr [rbp - 0x58]
    r9 = v11415;

    // 0x14255d95a: mov rcx, r9
    rcx = v11932;

    // 0x14255d980: mov rax, rdx
    rax = v11921;

    // 0x14255d983: mov r12, rdx
    r12 = v11921;

    // 0x14255d98a: mov rdx, r9
    rdx = v11932;

    // 0x14255d98d: mov r13, r9
    r13 = v11932;

    // 0x14255d9c1: mov rax, r12
    rax = v11999;

    // 0x14255d9c8: mov rdx, r9
    rdx = v11932;

    // 0x14255d9e6: mov rdi, r15
    rdi = v11023;

    // 0x14255d9ed: mov rsi, r8
    rsi = v11012;

    // 0x14255d9f9: mov rax, r15
    rax = v11023;

    // 0x14255da00: mov r10, r12
    r10 = v11999;

    // 0x14255da07: mov rcx, r8
    rcx = v11012;

    // 0x14255da0e: mov r11, r9
    r11 = v11932;

    // 0x14255da72: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7235;

    // 0x14255da7d: or rdx, r10
    rdx = v12374;

    // 0x14255da80: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v7350;

    // 0x14255da98: or rdx, r10
    rdx = v12390;

    // 0x14255daa2: mov rdi, r9
    rdi = v12421;

    // 0x14255daba: or rdx, rdi
    rdx = v12436;

    // 0x14255dafe: or rdx, rax
    rdx = v12552;

    // 0x14255db01: mov rax, rsi
    rax = v12529;

    // 0x14255db04: mov r9, rsi
    r9 = v12529;

    // 0x14255db1f: or rdx, rax
    rdx = v12590;

    // 0x14255db70: or rdx, rax
    rdx = v12723;

    // 0x14255db73: mov rax, r13
    rax = v12010;

    // 0x14255db7a: mov r10, r12
    r10 = v11999;

    // 0x14255db84: mov rcx, r12
    rcx = v11999;

    // 0x14255db90: mov rax, rsi
    rax = v12785;

    // 0x14255db93: mov r11, rsi
    r11 = v12785;

    // 0x14255dbae: or rdx, rax
    rdx = v12802;

    // 0x14255dbb1: mov r12, r8
    r12 = v11012;

    // 0x14255dbb8: mov rax, r15
    rax = v11023;

    // 0x14255dbc4: mov r9, r8
    r9 = v11012;

    // 0x14255dbcb: mov rdi, r13
    rdi = v12010;

    // 0x14255dbd2: mov rsi, r15
    rsi = v11023;

    // 0x14255dc12: or rdx, rcx
    rdx = v12958;

    // 0x14255dc1f: mov r11, rdx
    r11 = v12974;

    // 0x14255dc29: xor r11, r10
    r11 = v12981;

    // 0x14255dc30: mov rcx, r11
    rcx = v13003;

    // 0x14255dc37: mov rdi, r11
    rdi = v13003;

    // 0x14255dc4b: xor rdx, rbx
    rdx = v13032;

    // 0x14255dc52: mov rcx, rdx
    rcx = v13041;

    // 0x14255dc59: mov r14, rdx
    r14 = v13041;

    // 0x14255dcf9: mov r9, rax
    r9 = v13322;

    // 0x14255dd41: mov rax, qword ptr [rbp - 0xc8]
    rax = v9666;

    // 0x14255dd56: mov rax, qword ptr [rbp - 0x158]
    rax = v9795;

    // 0x14255dd6b: mov r10, r13
    r10 = v12010;

    // 0x14255dd74: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v11999;

    // 0x14255dd8a: mov r12, rsi
    r12 = v13542;

    // 0x14255de06: mov rax, qword ptr [rbp - 0x70]
    rax = v9859;

    // 0x14255de0e: or r14, rax
    r14 = v13756;

    // 0x14255de11: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9992;

    // 0x14255de29: or r14, rcx
    r14 = v13772;

    // 0x14255de3f: mov rdi, rax
    rdi = v13821;

    // 0x14255de5a: or r14, rdi
    r14 = v13836;

    // 0x14255de9e: or r14, rcx
    r14 = v13954;

    // 0x14255dea1: mov rax, qword ptr [rbp - 0xd0]
    rax = v10054;

    // 0x14255deb9: or r14, rax
    r14 = v13979;

    // 0x14255debc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10174;

    // 0x14255ded4: or r14, rcx
    r14 = v14004;

    // 0x14255ded7: mov r10, qword ptr [rbp - 0x58]
    r10 = v11415;

    // 0x14255defa: mov rdi, rax
    rdi = v14079;

    // 0x14255df15: or r14, rdi
    r14 = v14083;

    // 0x14255df1b: mov rdx, r10
    rdx = v14027;

    // 0x14255df24: mov r15, r13
    r15 = v13521;

    // 0x14255df68: or r14, rax
    r14 = v14210;

    // 0x14255df75: mov r10, r14
    r10 = v14237;

    // 0x14255df78: xor r10, r8
    r10 = v14244;

    // 0x14255df7f: mov rcx, r10
    rcx = v14255;

    // 0x14255df86: mov rdi, r10
    rdi = v14255;

    // 0x14255df9a: mov r12, r14
    r12 = v14237;

    // 0x14255df9d: xor r12, r11
    r12 = v14284;

    // 0x14255dfa4: mov rcx, r12
    rcx = v14295;

    // 0x14255dfab: mov r13, r12
    r13 = v14295;

    // 0x14255dfe9: mov r10, r14
    r10 = v14237;

    // 0x14255dfec: xor r10, r8
    r10 = v14383;

    // 0x14255dff3: mov rcx, r10
    rcx = v14394;

    // 0x14255dffa: mov r11, r10
    r11 = v14394;

    // 0x14255e031: xor r14, r8
    r14 = v14471;

    // 0x14255e038: mov rcx, r14
    rcx = v14480;

    // 0x14255e03f: mov r12, r14
    r12 = v14480;

    // 0x14255e113: mov rax, r8
    rax = v14638;

    // 0x14255e11a: or rbx, rax
    rbx = v14829;

    // 0x14255e12b: mov r10, rdx
    r10 = v14119;

    // 0x14255e16f: or rbx, rax
    rbx = v14955;

    // 0x14255e172: mov rax, qword ptr [rbp - 0xb8]
    rax = v9325;

    // 0x14255e18a: or rbx, rax
    rbx = v14980;

    // 0x14255e18d: mov rax, qword ptr [rbp - 0x160]
    rax = v9444;

    // 0x14255e1a5: or rbx, rax
    rbx = v15005;

    // 0x14255e1a8: mov rax, qword ptr [rbp - 0x138]
    rax = v9494;

    // 0x14255e1c0: or rbx, rax
    rbx = v15030;

    // 0x14255e1c3: mov rax, qword ptr [rbp - 0x150]
    rax = v9602;

    // 0x14255e1db: or rbx, rax
    rbx = v15055;

    // 0x14255e1f1: mov rcx, rdi
    rcx = v15106;

    // 0x14255e1f4: mov rdx, rdi
    rdx = v15106;

    // 0x14255e20f: or rbx, rcx
    rbx = v15123;

    // 0x14255e21a: mov rdi, r10
    rdi = v14871;

    // 0x14255e233: mov rcx, rdi
    rcx = v15170;

    // 0x14255e259: or rbx, rax
    rbx = v15252;

    // 0x14255e266: mov rsi, rbx
    rsi = v15268;

    // 0x14255e269: xor rsi, rax
    rsi = v15275;

    // 0x14255e270: mov rcx, rsi
    rcx = v15286;

    // 0x14255e277: mov r9, rsi
    r9 = v15286;

    // 0x14255e28b: mov r14, rbx
    r14 = v15268;

    // 0x14255e28e: xor r14, rdi
    r14 = v15315;

    // 0x14255e295: mov rcx, r14
    rcx = v15326;

    // 0x14255e29c: mov r15, r14
    r15 = v15326;

    // 0x14255e2d5: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v12974;

    // 0x14255e2dc: mov rdi, r11
    rdi = v15405;

    // 0x14255e2df: xor rdi, rax
    rdi = v15403;

    // 0x14255e2e6: mov rcx, rdi
    rcx = v15416;

    // 0x14255e2ed: mov r14, rdi
    r14 = v15416;

    // 0x14255e2f4: shr r14, cl
    r14 = v15431;

    // 0x14255e2fe: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v13088;

    // 0x14255e326: mov r13, qword ptr [rbp - 0x40]
    r13 = v11660;

    // 0x14255e32a: mov rdi, r13
    rdi = v15486;

    // 0x14255e32d: xor rdi, rax
    rdi = v15484;

    // 0x14255e334: mov rcx, rdi
    rcx = v15497;

    // 0x14255e33b: mov r14, rdi
    r14 = v15497;

    // 0x14255e34c: mov rsi, qword ptr [rbp - 0x200]
    rsi = v11774;

    // 0x14255e372: mov r14, rbx
    r14 = v15268;

    // 0x14255e375: xor r14, rdi
    r14 = v15565;

    // 0x14255e37c: mov rcx, r14
    rcx = v15576;

    // 0x14255e383: mov r12, r14
    r12 = v15576;

    // 0x14255e38a: shr r12, cl
    r12 = v15591;

    // 0x14255e3b5: xor rbx, rdi
    rbx = v15642;

    // 0x14255e3bc: mov rcx, rbx
    rcx = v15651;

    // 0x14255e3c3: mov r14, rbx
    r14 = v15651;

    // 0x14255e3f5: mov r14, r13
    r14 = v15486;

    // 0x14255e3f8: xor r14, rdi
    r14 = v15717;

    // 0x14255e3ff: mov rcx, r14
    rcx = v15728;

    // 0x14255e406: mov rbx, r14
    rbx = v15728;

    // 0x14255e437: xor r11, rbx
    r11 = v15794;

    // 0x14255e43e: mov rcx, r11
    rcx = v15803;

    // 0x14255e445: mov r14, r11
    r14 = v15803;

    // 0x14255e46b: or rdi, rax
    rdi = v15563;

    // 0x14255e46e: or rdi, qword ptr [rbp - 0x208]
    rdi = v11810;

    // 0x14255e475: or rdi, qword ptr [rbp - 0x1d8]
    rdi = v15876;

    // 0x14255e47c: mov rax, qword ptr [rbp - 0x170]
    rax = v14544;

    // 0x14255e483: or rax, qword ptr [rbp - 0x1d0]
    rax = v14458;

    // 0x14255e48a: or rax, rdi
    rax = v15883;

    // 0x14255e48d: or r15, r10
    r15 = v15401;

    // 0x14255e490: or r15, r9
    r15 = v15715;

    // 0x14255e493: or r15, rax
    r15 = v15899;

    // 0x14255e496: or r8, qword ptr [rbp - 0x1f8]
    r8 = v13127;

    // 0x14255e49d: or r8, rdx
    r8 = v15867;

    // 0x14255e4a0: or r8, r15
    r8 = v15920;

    // 0x14255e4a3: mov rbx, r8
    rbx = v15941;

    // 0x14255e4a6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6349;

    // 0x14255e4aa: mov rax, qword ptr [rbp - 0x240]
    rax = v10888;

    // 0x14255e4b1: add rax, rdx
    rax = t234;

    // 0x14255e4be: add r15, rax
    r15 = t235;

    // 0x14255e4c1: mov rax, qword ptr [rbp - 0x130]
    rax = v10918;

    // 0x14255e4c8: imul rax, r8
    rax = t236;

    // 0x14255e4cc: add r15, rax
    r15 = t237;

    // 0x14255e4d9: mov r10, qword ptr [rbp - 0x60]
    r10 = v6138;

    // 0x14255e4dd: xor rax, r10
    rax = t238;

    // 0x14255e4e0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6873;

    // 0x14255e4e7: sub rsi, rax
    rsi = t239;

    // 0x14255e4f4: add rcx, rsi
    rcx = t240;

    // 0x14255e4f7: add rax, rdx
    rax = t241;

    // 0x14255e504: add rdi, rax
    rdi = t242;

    // 0x14255e507: imul rcx, r8
    rcx = t243;

    // 0x14255e50b: add rdi, rcx
    rdi = t244;

    // 0x14255e50e: mov rax, qword ptr [rbp - 0xa8]
    rax = v6187;

    // 0x14255e515: imul r15, rax
    r15 = t245;

    // 0x14255e519: imul rdi, rax
    rdi = t246;

    // 0x14255e539: mov rdx, rcx
    rdx = v16059;

    // 0x14255e53c: mov r8, rcx
    r8 = v16059;

    // 0x14255e554: mov rsi, rdx
    rsi = v16113;

    // 0x14255e55e: mov rsi, r8
    rsi = v16076;

    // 0x14255e599: seta cl
    rcx = t247;

    // 0x14255e5ad: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6099;

    // 0x14255e5b4: mov r10, rsi
    r10 = v16227;

    // 0x14255e5b7: xor r10, rcx
    r10 = t248;

    // 0x14255e5ba: imul r10, rcx
    r10 = t249;

    // 0x14255e5be: mov rcx, r10
    rcx = v16238;

    // 0x14255e5c1: shr rcx, 0x3c
    rcx = t250;

    // 0x14255e5c5: mov r11, r10
    r11 = v16238;

    // 0x14255e5c8: shr r11, 0x20
    r11 = t251;

    // 0x14255e5cc: shr r11, cl
    r11 = t252;

    // 0x14255e5d9: mov r8, rsi
    r8 = v16227;

    // 0x14255e5dc: xor r8, rcx
    r8 = t253;

    // 0x14255e5df: imul r8, rcx
    r8 = t254;

    // 0x14255e5e3: mov rcx, r8
    rcx = v16278;

    // 0x14255e5e6: shr rcx, 0x3c
    rcx = t255;

    // 0x14255e5ea: mov r14, r8
    r14 = v16278;

    // 0x14255e5ed: shr r14, 0x20
    r14 = t256;

    // 0x14255e5f1: shr r14, cl
    r14 = t257;

    // 0x14255e5fe: mov r12, rsi
    r12 = v16227;

    // 0x14255e601: xor r12, rcx
    r12 = t258;

    // 0x14255e604: imul r12, rcx
    r12 = t259;

    // 0x14255e608: mov rcx, r12
    rcx = v16318;

    // 0x14255e60b: shr rcx, 0x3c
    rcx = t260;

    // 0x14255e60f: mov r13, r12
    r13 = v16318;

    // 0x14255e612: shr r13, 0x20
    r13 = t261;

    // 0x14255e616: shr r13, cl
    r13 = t262;

    // 0x14255e623: xor rsi, rax
    rsi = t263;

    // 0x14255e626: imul rsi, rax
    rsi = t264;

    // 0x14255e62a: mov rcx, rsi
    rcx = v16356;

    // 0x14255e62d: shr rcx, 0x3c
    rcx = t265;

    // 0x14255e631: mov rax, rsi
    rax = v16356;

    // 0x14255e634: shr rax, 0x20
    rax = t266;

    // 0x14255e638: shr rax, cl
    rax = t267;

    // 0x14255e63b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6112;

    // 0x14255e650: imul rcx, rbx
    rcx = t268;

    // 0x14255e654: mov rbx, rcx
    rbx = v16405;

    // 0x14255e67b: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t269;

    // 0x14255e68d: sub rdx, rcx
    rdx = t270;

    // 0x14255e690: add rbx, rdx
    rbx = t271;

    // 0x14255e693: add rbx, -0x40
    rbx = t272;

    // 0x14255e6a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v6138;

    // 0x14255e6a5: xor rdx, r15
    rdx = t273;

    // 0x14255e6b2: xor rcx, r15
    rcx = t274;

    // 0x14255e6b5: add rcx, qword ptr [rbp - 0x250]
    rcx = t275;

    // 0x14255e6bc: sub rcx, rdx
    rcx = t276;

    // 0x14255e6bf: mov r9, rdx
    r9 = v16509;

    // 0x14255e6d3: add rdi, rcx
    rdi = t277;

    // 0x14255e6d6: xor r11, r10
    r11 = t278;

    // 0x14255e6e3: imul r11, rcx
    r11 = t279;

    // 0x14255e6e7: xor r14, r8
    r14 = t280;

    // 0x14255e6f4: imul r14, rcx
    r14 = t281;

    // 0x14255e6f8: xor r11, r14
    r11 = t282;

    // 0x14255e705: add r8, r11
    r8 = t283;

    // 0x14255e708: xor r13, r12
    r13 = t284;

    // 0x14255e715: imul r13, rcx
    r13 = t285;

    // 0x14255e719: xor r13, r14
    r13 = t286;

    // 0x14255e726: xor rcx, r13
    rcx = t287;

    // 0x14255e729: xor rax, rsi
    rax = t288;

    // 0x14255e736: imul rax, rdx
    rax = t289;

    // 0x14255e73a: xor rax, r14
    rax = t290;

    // 0x14255e747: xor rdx, rax
    rdx = t291;

    // 0x14255e74a: mov rax, qword ptr [rbp - 0xa8]
    rax = v6187;

    // 0x14255e751: imul rbx, rax
    rbx = t292;

    // 0x14255e75c: imul rdi, rax
    rdi = t293;

    // 0x14255e76a: add rax, r9
    rax = t294;

    // 0x14255e774: add rdi, rax
    rdi = t295;

    // 0x14255e780: or rdx, rcx
    rdx = t296;

    // 0x14255e783: sete sil
    rsi = t297;

    // 0x14255e791: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6099;

    // 0x14255e798: xor rdx, rax
    rdx = t298;

    // 0x14255e79b: imul rdx, rax
    rdx = t299;

    // 0x14255e79f: mov rcx, rdx
    rcx = v16753;

    // 0x14255e7a2: shr rcx, 0x3c
    rcx = t300;

    // 0x14255e7a6: mov r9, rdx
    r9 = v16753;

    // 0x14255e7a9: shr r9, 0x20
    r9 = t301;

    // 0x14255e7ad: shr r9, cl
    r9 = t302;

    // 0x14255e7b0: xor r9, rdx
    r9 = t303;

    // 0x14255e7b3: imul r9, rax
    r9 = t304;

    // 0x14255e7b7: xor r9, r14
    r9 = t305;

    // 0x14255e7c9: sete dil
    rdi = t306;

    // 0x14255e7d7: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6275;

    // 0x14255e7de: mov r9, rbx
    r9 = v16821;

    // 0x14255e7e1: xor r9, rdx
    r9 = t307;

    // 0x14255e7e4: imul r9, rdx
    r9 = t308;

    // 0x14255e7e8: mov rcx, r9
    rcx = v16832;

    // 0x14255e7eb: shr rcx, 0x3c
    rcx = t309;

    // 0x14255e7ef: mov rax, r9
    rax = v16832;

    // 0x14255e7f2: shr rax, 0x20
    rax = t310;

    // 0x14255e7f6: shr rax, cl
    rax = t311;

    // 0x14255e803: mov r11, rbx
    r11 = v16821;

    // 0x14255e806: mov r14, rbx
    r14 = v16821;

    // 0x14255e809: xor r11, r10
    r11 = t312;

    // 0x14255e80c: imul r11, r10
    r11 = t313;

    // 0x14255e810: mov rcx, r11
    rcx = v16874;

    // 0x14255e813: shr rcx, 0x3c
    rcx = t314;

    // 0x14255e817: mov rbx, r11
    rbx = v16874;

    // 0x14255e81a: shr rbx, 0x20
    rbx = t315;

    // 0x14255e81e: shr rbx, cl
    rbx = t316;

    // 0x14255e821: and edi, esi
    rdi = t317;

    // 0x14255e823: imul rdi, r8
    rdi = t318;

    // 0x14255e827: mov rsi, rdi
    rsi = v16911;

    // 0x14255e82e: xor rax, r9
    rax = t319;

    // 0x14255e831: imul rax, rdx
    rax = t320;

    // 0x14255e835: xor rbx, r11
    rbx = t321;

    // 0x14255e838: imul rbx, r10
    rbx = t322;

    // 0x14255e83c: mov edx, r15d
    rdx = t323;

    // 0x14255e83f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16212;

    // 0x14255e846: and edx, edi
    rdx = t324;

    // 0x14255e859: sub rcx, rsi
    rcx = t325;

    // 0x14255e85c: imul rcx, rdx
    rcx = t326;

    // 0x14255e867: xor rax, rbx
    rax = t327;

    // 0x14255e86a: mov r8, rbx
    r8 = v16946;

    // 0x14255e87c: sete dl
    rdx = t328;

    // 0x14255e87f: mov ebx, edx
    rbx = t329;

    // 0x14255e891: mov rdx, r14
    rdx = v16865;

    // 0x14255e894: xor rdx, rax
    rdx = t330;

    // 0x14255e897: imul rdx, rax
    rdx = t331;

    // 0x14255e89b: mov rcx, rdx
    rcx = v17048;

    // 0x14255e89e: shr rcx, 0x3c
    rcx = t332;

    // 0x14255e8a2: mov rsi, rdx
    rsi = v17048;

    // 0x14255e8a5: shr rsi, 0x20
    rsi = t333;

    // 0x14255e8a9: shr rsi, cl
    rsi = t334;

    // 0x14255e8ac: xor rsi, rdx
    rsi = t335;

    // 0x14255e8af: imul rsi, rax
    rsi = t336;

    // 0x14255e8b3: xor rsi, r8
    rsi = t337;

    // 0x14255e8b6: mov r9, r8
    r9 = v17006;

    // 0x14255e8cf: sete cl
    rcx = t338;

    // 0x14255e8d2: mov r8, rcx
    r8 = v17125;

    // 0x14255e8e6: mov rdx, r14
    rdx = v16865;

    // 0x14255e8e9: xor rdx, rax
    rdx = t339;

    // 0x14255e8ec: imul rdx, rax
    rdx = t340;

    // 0x14255e8f0: mov rcx, rdx
    rcx = v17151;

    // 0x14255e8f3: shr rcx, 0x3c
    rcx = t341;

    // 0x14255e8f7: mov rsi, rdx
    rsi = v17151;

    // 0x14255e8fa: shr rsi, 0x20
    rsi = t342;

    // 0x14255e8fe: shr rsi, cl
    rsi = t343;

    // 0x14255e901: mov ecx, ebx
    rcx = t329;

    // 0x14255e903: and cl, r8b
    rcx = t344;

    // 0x14255e906: mov ebx, edi
    rbx = t345;

    // 0x14255e908: and bl, cl
    rbx = t346;

    // 0x14255e90d: xor rsi, rdx
    rsi = t347;

    // 0x14255e910: imul rsi, rax
    rsi = t348;

    // 0x14255e914: xor rsi, r9
    rsi = t349;

    // 0x14255e926: sete cl
    rcx = t350;

    // 0x14255e939: xor r14, rax
    r14 = t351;

    // 0x14255e93c: imul r14, rax
    r14 = t352;

    // 0x14255e947: mov rcx, r14
    rcx = v17256;

    // 0x14255e94a: shr rcx, 0x3c
    rcx = t353;

    // 0x14255e94e: shr r14, 0x20
    r14 = t354;

    // 0x14255e952: shr r14, cl
    r14 = t355;

    // 0x14255e95c: mov r8, qword ptr [rbp - 0x30]
    r8 = v12421;

    // 0x14255e96b: mov rax, qword ptr [rbp - 0xe8]
    rax = v12539;

    // 0x14255e980: mov rax, qword ptr [rbp - 0x1b0]
    rax = v12529;

    // 0x14255e98b: or r8, rax
    r8 = v17349;

    // 0x14255e98e: mov rax, qword ptr [rbp - 0xe0]
    rax = v12710;

    // 0x14255e9a6: or r8, rax
    r8 = v17365;

    // 0x14255e9a9: mov rax, qword ptr [rbp - 0x198]
    rax = v12785;

    // 0x14255e9c1: or r8, rax
    r8 = v17390;

    // 0x14255e9c4: mov rax, qword ptr [rbp - 0xd8]
    rax = v12945;

    // 0x14255e9dc: or r8, rax
    r8 = v17415;

    // 0x14255e9df: mov rax, qword ptr [rbp - 0x48]
    rax = v11044;

    // 0x14255e9f4: or r8, rax
    r8 = v17440;

    // 0x14255e9f7: mov rax, qword ptr [rbp - 0xf0]
    rax = v11177;

    // 0x14255ea0f: or r8, rax
    r8 = v17465;

    // 0x14255ea1f: add r8, qword ptr [rbp - 0xf8]
    r8 = v11488;

    // 0x14255ea33: add r8, qword ptr [rbp - 0x1c0]
    r8 = v11633;

    // 0x14255ea44: mov rdi, r8
    rdi = v17514;

    // 0x14255ea47: mov rdx, r8
    rdx = v17514;

    // 0x14255ea4a: xor rdi, rax
    rdi = v17522;

    // 0x14255ea58: mov rcx, rdi
    rcx = v17535;

    // 0x14255ea70: xor r8, rax
    r8 = v17573;

    // 0x14255ea7e: mov rcx, r8
    rcx = v17582;

    // 0x14255ea93: mov r8, qword ptr [rbp - 0x28]
    r8 = v14638;

    // 0x14255eaaa: mov rax, qword ptr [rbp - 0x128]
    rax = v14942;

    // 0x14255eab7: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v15106;

    // 0x14255ead4: mov rax, qword ptr [rbp - 0x68]
    rax = v15239;

    // 0x14255eb03: mov rax, qword ptr [rbp - 0x190]
    rax = v13322;

    // 0x14255eb0e: or r8, rax
    r8 = v17773;

    // 0x14255eb14: mov rax, qword ptr [rbp - 0x78]
    rax = v13424;

    // 0x14255eb1c: or r8, rax
    r8 = v17796;

    // 0x14255eb1f: mov rax, qword ptr [rbp - 0x188]
    rax = v13542;

    // 0x14255eb2d: or r8, rax
    r8 = v17812;

    // 0x14255eb33: mov rax, qword ptr [rbp - 0xc8]
    rax = v13716;

    // 0x14255eb3e: or r8, rax
    r8 = v17842;

    // 0x14255eb41: mov rax, qword ptr [rbp - 0x180]
    rax = v13821;

    // 0x14255eb4f: or r8, rax
    r8 = v17858;

    // 0x14255eb55: mov rax, qword ptr [rbp - 0x70]
    rax = v13941;

    // 0x14255eb5d: or r8, rax
    r8 = v17888;

    // 0x14255eb63: add r8, qword ptr [rbp - 0x178]
    r8 = v14083;

    // 0x14255eb6d: add r8, qword ptr [rbp - 0x2e8]
    r8 = v14210;

    // 0x14255eb7e: mov rsi, r8
    rsi = v17924;

    // 0x14255eb81: mov r14, r8
    r14 = v17924;

    // 0x14255eb84: xor rsi, rax
    rsi = v17932;

    // 0x14255eb92: mov rcx, rsi
    rcx = v17945;

    // 0x14255eb9d: shr rsi, cl
    rsi = v17969;

    // 0x14255ebb1: mov rsi, r8
    rsi = v17924;

    // 0x14255ebb4: xor rsi, rax
    rsi = v17994;

    // 0x14255ebc2: mov rcx, rsi
    rcx = v18005;

    // 0x14255ebe1: mov r9, qword ptr [rbp - 0x90]
    r9 = v8639;

    // 0x14255ebe8: xor r9, rcx
    r9 = v18054;

    // 0x14255ebf6: mov rcx, r9
    rcx = v18065;

    // 0x14255ec0e: mov rax, qword ptr [rbp - 0x80]
    rax = v10258;

    // 0x14255ec12: xor rax, rcx
    rax = v18103;

    // 0x14255ec1d: mov rcx, rax
    rcx = v18114;

    // 0x14255ec28: shr rax, cl
    rax = v18138;

    // 0x14255ec3c: mov r15, rdx
    r15 = v17526;

    // 0x14255ec3f: xor r15, rax
    r15 = v18163;

    // 0x14255ec4d: mov rcx, r15
    rcx = v18174;

    // 0x14255ec65: mov r11, rdx
    r11 = v17526;

    // 0x14255ec68: xor r11, rax
    r11 = v18212;

    // 0x14255ec76: mov rcx, r11
    rcx = v18223;

    // 0x14255ec8e: mov rsi, r8
    rsi = v17924;

    // 0x14255ec91: xor rsi, rax
    rsi = v18261;

    // 0x14255ec9f: mov rcx, rsi
    rcx = v18272;

    // 0x14255ecb7: mov r13, r8
    r13 = v17924;

    // 0x14255ecba: xor r13, rax
    r13 = v18310;

    // 0x14255ecc1: mov rcx, r13
    rcx = v18321;

    // 0x14255ecc8: mov r12, r13
    r12 = v18321;

    // 0x14255ecdc: xor r14, rax
    r14 = v18350;

    // 0x14255ece7: mov rcx, r14
    rcx = v18359;

    // 0x14255ecf5: movzx eax, byte ptr [rbp - 0x40]
    rax = t356;

    // 0x14255ecfd: mov rax, qword ptr [rbp - 0xa8]
    rax = v6187;

    // 0x14255ed04: and al, byte ptr [rbp - 0x60]
    rax = t357;

    // 0x14255ed07: movzx eax, al
    rax = t358;

    // 0x14255ed18: xor rdx, rcx
    rdx = v18436;

    // 0x14255ed1f: mov rcx, rdx
    rcx = v18445;

    // 0x14255ed2a: mov r10, rdx
    r10 = v18445;

    // 0x14255ed34: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v17287;

    // 0x14255ed3b: xor rcx, qword ptr [rbp - 0x2d0]
    rcx = t359;

    // 0x14255ed4c: imul rcx, rdx
    rcx = t360;

    // 0x14255ed50: xor rcx, qword ptr [rbp - 0x2d8]
    rcx = t361;

    // 0x14255ed57: mov rdx, rcx
    rdx = v18500;

    // 0x14255ed61: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v6084;

    // 0x14255ed68: mov rax, qword ptr [rbp - 0x20]
    rax = v16911;

    // 0x14255ed6c: add rcx, rax
    rcx = t362;

    // 0x14255ed76: add rax, qword ptr [rbp - 0xa0]
    rax = t363;

    // 0x14255ed81: sub rdx, rax
    rdx = t364;

    // 0x14255ed8e: add rax, rdx
    rax = t365;

    // 0x14255edaa: mov rax, rdi
    rax = v18600;

    // 0x14255edad: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v17613;

    // 0x14255edc9: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v17976;

    // 0x14255ede5: mov rdx, rcx
    rdx = v18632;

    // 0x14255ede8: mov rdi, qword ptr [rbp - 0x190]
    rdi = v18036;

    // 0x14255ee19: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v18145;

    // 0x14255ee56: mov rdx, qword ptr [rbp - 0x58]
    rdx = v18399;

    // 0x14255ee5a: and edx, dword ptr [rbp - 0x130]
    rdx = t366;

    // 0x14255ee64: mov r8, qword ptr [rbp - 0x48]
    r8 = v18572;

    // 0x14255ee68: imul r8, rdx
    r8 = t367;

    // 0x14255ee70: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18543;

    // 0x14255ee74: add rdx, r8
    rdx = t368;

    // 0x14255ee7e: sub rax, rdx
    rax = t369;

    // 0x14255ee8b: add rdx, rax
    rdx = t370;

    // 0x14255ee91: add rdx, rcx
    rdx = t371;

    // 0x14255ee94: mov rax, rdx
    rax = v18825;

    // 0x14255ef06: or r9, rcx
    r9 = v18857;

    // 0x14255ef4c: or rsi, rcx
    rsi = v18951;

    // 0x14255ef4f: or rsi, r9
    rsi = v18922;

    // 0x14255ef52: or rsi, rdx
    rsi = v18886;

    // 0x14255ef77: imul rax, qword ptr [rbp - 0x40]
    rax = t372;

    // 0x14255ef7f: or rcx, rsi
    rcx = v19001;

    // 0x14255ef90: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6596;

    // 0x14255ef94: mov r13, rdx
    r13 = v19059;

    // 0x14255ef97: xor r13, rcx
    r13 = t373;

    // 0x14255ef9a: imul r13, rcx
    r13 = t374;

    // 0x14255efa2: mov rcx, r13
    rcx = v19070;

    // 0x14255efa5: shr rcx, 0x3c
    rcx = t375;

    // 0x14255efa9: shr r13, 0x20
    r13 = t376;

    // 0x14255efad: shr r13, cl
    r13 = t377;

    // 0x14255efb0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6138;

    // 0x14255efb4: mov ecx, edi
    rcx = t378;

    // 0x14255efb6: xor cl, 0xaf
    rcx = t379;

    // 0x14255efb9: add cl, 0x8a
    rcx = t380;

    // 0x14255efbc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16413;

    // 0x14255efd1: mov r10, rdx
    r10 = v19059;

    // 0x14255efd4: xor r10, rcx
    r10 = t381;

    // 0x14255efd7: imul r10, rcx
    r10 = t382;

    // 0x14255efdb: mov rcx, r10
    rcx = v19159;

    // 0x14255efde: shr rcx, 0x3c
    rcx = t383;

    // 0x14255efe2: mov r8, r10
    r8 = v19159;

    // 0x14255efe5: shr r8, 0x20
    r8 = t384;

    // 0x14255efe9: shr r8, cl
    r8 = t385;

    // 0x14255efec: mov rcx, rdx
    rcx = v19059;

    // 0x14255f000: xor rcx, rdx
    rcx = t386;

    // 0x14255f003: imul rcx, rdx
    rcx = t387;

    // 0x14255f007: mov r11, rcx
    r11 = v19210;

    // 0x14255f00e: shr rcx, 0x3c
    rcx = t388;

    // 0x14255f012: shr r11, 0x20
    r11 = t389;

    // 0x14255f016: shr r11, cl
    r11 = t390;

    // 0x14255f019: mov rcx, qword ptr [rbp - 0x288]
    rcx = v10442;

    // 0x14255f026: mov rdx, qword ptr [rbp - 0x230]
    rdx = v10750;

    // 0x14255f02f: mov rcx, qword ptr [rbp - 0x278]
    rcx = v10633;

    // 0x14255f042: mov ecx, edi
    rcx = t391;

    // 0x14255f044: not cl
    rcx = t392;

    // 0x14255f046: movzx esi, cl
    rsi = t393;

    // 0x14255f049: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v18699;

    // 0x14255f050: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18777;

    // 0x14255f054: sub rbx, rdx
    rbx = t394;

    // 0x14255f057: sub rbx, rax
    rbx = t395;

    // 0x14255f064: add r14, rbx
    r14 = t396;

    // 0x14255f067: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6187;

    // 0x14255f06e: mov rdi, r15
    rdi = v19055;

    // 0x14255f07c: lea rbx, [rdx + rax]
    rbx = t397;

    // 0x14255f080: mov rcx, rax
    rcx = v19037;

    // 0x14255f083: add rbx, r14
    rbx = v19349;

    // 0x14255f090: sub r15, rbx
    r15 = t398;

    // 0x14255f093: xor r13, qword ptr [rbp - 0x30]
    r13 = t399;

    // 0x14255f0a1: imul r13, rax
    r13 = t400;

    // 0x14255f0a5: xor r13, qword ptr [rbp - 0x238]
    r13 = t401;

    // 0x14255f0b3: mov rax, r13
    rax = v19384;

    // 0x14255f0b6: sub rax, rdx
    rax = t402;

    // 0x14255f0bc: mov r13, r12
    r13 = v19323;

    // 0x14255f0c3: mov r12, r9
    r12 = v19412;

    // 0x14255f0cd: sub rax, rcx
    rax = t403;

    // 0x14255f0d0: sub rax, r14
    rax = v19438;

    // 0x14255f0d3: sub rax, r15
    rax = v19446;

    // 0x14255f0e0: add rdx, rax
    rdx = t404;

    // 0x14255f0e3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v16984;

    // 0x14255f0ea: add rbx, qword ptr [rbp - 0xf8]
    rbx = t405;

    // 0x14255f0f1: add rbx, qword ptr [rbp - 0x48]
    rbx = t406;

    // 0x14255f0f5: add rbx, rcx
    rbx = t407;

    // 0x14255f0f8: add rbx, r14
    rbx = v19490;

    // 0x14255f0fb: add rbx, r15
    rbx = v19498;

    // 0x14255f0fe: mov rax, qword ptr [rbp - 0x108]
    rax = v6811;

    // 0x14255f105: and eax, r13d
    rax = t408;

    // 0x14255f108: imul rdx, rax
    rdx = t409;

    // 0x14255f10c: mov r14, rax
    r14 = v19517;

    // 0x14255f119: add rbx, rax
    rbx = t410;

    // 0x14255f123: add rbx, rax
    rbx = t411;

    // 0x14255f126: add rbx, rdx
    rbx = t412;

    // 0x14255f130: and esi, 1
    rsi = t413;

    // 0x14255f133: mov rax, qword ptr [rbp - 0x168]
    rax = v6157;

    // 0x14255f13a: or rax, rsi
    rax = t414;

    // 0x14255f13d: mov r9, qword ptr [rbp - 0x90]
    r9 = v19059;

    // 0x14255f144: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19130;

    // 0x14255f148: sub r9, rcx
    r9 = v19586;

    // 0x14255f14b: or rdi, r12
    rdi = v19425;

    // 0x14255f14e: or rax, r14
    rax = t415;

    // 0x14255f158: or rax, rdi
    rax = v19605;

    // 0x14255f15b: mov r15, rdi
    r15 = v19598;

    // 0x14255f162: imul r9, rax
    r9 = t416;

    // 0x14255f166: mov rdx, rax
    rdx = v19623;

    // 0x14255f170: add r9, rcx
    r9 = v19643;

    // 0x14255f184: xor rax, qword ptr [rbp - 0x60]
    rax = t417;

    // 0x14255f188: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6099;

    // 0x14255f18f: sub rsi, rax
    rsi = t418;

    // 0x14255f19c: add rcx, rsi
    rcx = t419;

    // 0x14255f1a9: add rsi, rax
    rsi = t420;

    // 0x14255f1ac: imul rcx, rdx
    rcx = t421;

    // 0x14255f1b0: add rsi, rcx
    rsi = t422;

    // 0x14255f1b7: mov rax, qword ptr [rbp - 0x58]
    rax = v18740;

    // 0x14255f1bb: or rax, qword ptr [rbp - 0x110]
    rax = t423;

    // 0x14255f1c9: mov r9, qword ptr [rbp - 0x88]
    r9 = v6112;

    // 0x14255f1d0: imul rax, r9
    rax = t424;

    // 0x14255f1de: imul rcx, rax
    rcx = t425;

    // 0x14255f1ec: imul rax, rbx
    rax = t426;

    // 0x14255f1f0: add rax, qword ptr [rbp - 0x170]
    rax = t427;

    // 0x14255f209: add rdi, rcx
    rdi = t428;

    // 0x14255f20c: imul rdi, qword ptr [rbp - 0x40]
    rdi = t429;

    // 0x14255f211: add rax, rdi
    rax = t430;

    // 0x14255f214: sub rcx, rdi
    rcx = t431;

    // 0x14255f228: xor r8, r10
    r8 = t432;

    // 0x14255f235: imul r8, rsi
    r8 = t433;

    // 0x14255f239: xor r11, qword ptr [rbp - 0x50]
    r11 = t434;

    // 0x14255f247: imul r11, rsi
    r11 = t435;

    // 0x14255f24b: xor r11, r8
    r11 = t436;

    // 0x14255f258: xor rsi, r11
    rsi = t437;

    // 0x14255f265: add r8, rsi
    r8 = t438;

    // 0x14255f268: add rdi, rcx
    rdi = t439;

    // 0x14255f26f: add rax, rdi
    rax = v19807;

    // 0x14255f272: mov r10, r9
    r10 = v19761;

    // 0x14255f279: mov rsi, r8
    rsi = v19881;

    // 0x14255f286: and rsi, r11
    rsi = t440;

    // 0x14255f289: add r9, r8
    r9 = t441;

    // 0x14255f28c: and r9, r11
    r9 = t442;

    // 0x14255f293: shr r8, 0x24
    r8 = t443;

    // 0x14255f29a: adc r8d, r10d
    r8 = t444;

    // 0x14255f29d: shl r8, 0x24
    r8 = t445;

    // 0x14255f2a1: or r8, r9
    r8 = t446;

    // 0x14255f2ae: imul rsi, r8
    rsi = t447;

    // 0x14255f2b2: add rsi, rdx
    rsi = t448;

    // 0x14255f2b5: add rsi, rcx
    rsi = t449;

    // 0x14255f2b8: sub rsi, rdi
    rsi = v20000;

    // 0x14255f2bb: imul rsi, r14
    rsi = t450;

    // 0x14255f2bf: add rsi, rax
    rsi = t451;

    // 0x14255f2c9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16413;

    // 0x14255f2cd: mov rax, rdx
    rax = v20039;

    // 0x14255f2e1: mov r8, rdx
    r8 = v20039;

    // 0x14255f2e4: and rsi, r11
    rsi = v19917;

    // 0x14255f2f1: mov rax, r8
    rax = v20063;

    // 0x14255f300: mov rax, qword ptr [rbp - 0x128]
    rax = v14942;

    // 0x14255f31b: mov rax, r8
    rax = v20150;

    // 0x14255f31e: xor rax, rdi
    rax = v20152;

    // 0x14255f325: mov rcx, rax
    rcx = v20163;

    // 0x14255f32c: mov r9, rax
    r9 = v20163;

    // 0x14255f340: mov rbx, r8
    rbx = v20150;

    // 0x14255f343: xor rbx, r11
    rbx = v20192;

    // 0x14255f34a: mov rcx, rbx
    rcx = v20203;

    // 0x14255f351: mov r10, rbx
    r10 = v20203;

    // 0x14255f365: mov r15, r8
    r15 = v20150;

    // 0x14255f368: xor r15, r14
    r15 = v20232;

    // 0x14255f36f: mov rcx, r15
    rcx = v20243;

    // 0x14255f376: mov r12, r15
    r12 = v20243;

    // 0x14255f38a: xor r8, r13
    r8 = v20272;

    // 0x14255f391: mov rcx, r8
    rcx = v20281;

    // 0x14255f398: mov rsi, r8
    rsi = v20281;

    // 0x14255f3ad: add rdx, qword ptr [rbp - 0x38]
    rdx = v20099;

    // 0x14255f3b1: mov rcx, qword ptr [rbp - 0x248]
    rcx = v6262;

    // 0x14255f3b8: sub rcx, rdx
    rcx = v20335;

    // 0x14255f3bb: imul rcx, qword ptr [rbp - 0x168]
    rcx = t452;

    // 0x14255f3c3: add rcx, rdx
    rcx = v20345;

    // 0x14255f402: or rcx, rax
    rcx = v20399;

    // 0x14255f41c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6275;

    // 0x14255f423: sub rdx, qword ptr [rbp - 0x138]
    rdx = t453;

    // 0x14255f434: add rdx, rsi
    rdx = t454;

    // 0x14255f43e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v19743;

    // 0x14255f445: imul rsi, rdx
    rsi = t455;

    // 0x14255f44d: or rax, rcx
    rax = v20433;

    // 0x14255f457: mov rax, qword ptr [rbp - 0xc8]
    rax = v13716;

    // 0x14255f471: mov rdi, rdx
    rdi = v20543;

    // 0x14255f474: xor rdi, rsi
    rdi = v20545;

    // 0x14255f47b: mov rcx, rdi
    rcx = v20556;

    // 0x14255f482: mov rax, rdi
    rax = v20556;

    // 0x14255f496: mov r9, rdx
    r9 = v20543;

    // 0x14255f499: xor r9, r8
    r9 = v20585;

    // 0x14255f4a0: mov rcx, r9
    rcx = v20596;

    // 0x14255f4a7: mov r10, r9
    r10 = v20596;

    // 0x14255f4bb: mov rbx, rdx
    rbx = v20543;

    // 0x14255f4be: xor rbx, r11
    rbx = v20625;

    // 0x14255f4c5: mov rcx, rbx
    rcx = v20636;

    // 0x14255f4cc: mov r14, rbx
    r14 = v20636;

    // 0x14255f4e0: xor rdx, r15
    rdx = v20665;

    // 0x14255f4e7: mov rcx, rdx
    rcx = v20674;

    // 0x14255f4ee: mov r12, rdx
    r12 = v20674;

    // 0x14255f52d: or rsi, rcx
    rsi = v20734;

    // 0x14255f54a: or rax, rsi
    rax = v20768;

    // 0x14255f558: mov rax, qword ptr [rbp - 0x2f0]
    rax = v14197;

    // 0x14255f575: mov rsi, rdx
    rsi = v20846;

    // 0x14255f578: xor rsi, rax
    rsi = v20848;

    // 0x14255f57f: mov rcx, rsi
    rcx = v20859;

    // 0x14255f586: mov rdi, rsi
    rdi = v20859;

    // 0x14255f59a: mov r10, rdx
    r10 = v20846;

    // 0x14255f59d: xor r10, r9
    r10 = v20888;

    // 0x14255f5a4: mov rcx, r10
    rcx = v20899;

    // 0x14255f5ab: mov r8, r10
    r8 = v20899;

    // 0x14255f5bf: mov rbx, rdx
    rbx = v20846;

    // 0x14255f5c2: xor rbx, r11
    rbx = v20928;

    // 0x14255f5c9: mov rcx, rbx
    rcx = v20939;

    // 0x14255f5d0: mov r14, rbx
    r14 = v20939;

    // 0x14255f5e4: xor rdx, r15
    rdx = v20968;

    // 0x14255f5eb: mov rcx, rdx
    rcx = v20977;

    // 0x14255f5f2: mov r12, rdx
    r12 = v20977;

    // 0x14255f631: or rcx, rax
    rcx = v21037;

    // 0x14255f65c: or rax, rcx
    rax = v21071;

    // 0x14255f662: mov rsi, rdx
    rsi = v21129;

    // 0x14255f66c: mov rax, qword ptr [rbp - 0x68]
    rax = v15239;

    // 0x14255f687: mov r9, r8
    r9 = v21161;

    // 0x14255f68a: xor r9, rax
    r9 = v21163;

    // 0x14255f691: mov rcx, r9
    rcx = v21174;

    // 0x14255f698: mov r10, r9
    r10 = v21174;

    // 0x14255f6ac: mov rbx, r8
    rbx = v21161;

    // 0x14255f6af: xor rbx, rcx
    rbx = v21203;

    // 0x14255f6b6: mov rcx, rbx
    rcx = v21214;

    // 0x14255f6bd: mov r11, rbx
    r11 = v21214;

    // 0x14255f6d1: mov r15, r8
    r15 = v21161;

    // 0x14255f6d4: xor r15, r14
    r15 = v21243;

    // 0x14255f6db: mov rcx, r15
    rcx = v21254;

    // 0x14255f6e2: mov rdx, r15
    rdx = v21254;

    // 0x14255f6f6: xor r8, r12
    r8 = v21283;

    // 0x14255f6fd: mov rcx, r8
    rcx = v21292;

    // 0x14255f704: mov r13, r8
    r13 = v21292;

    // 0x14255f75a: or rcx, rax
    rcx = v21370;

    // 0x14255f776: or rax, rcx
    rax = v21404;

    // 0x14255f79e: mov rsi, r10
    rsi = v21482;

    // 0x14255f7a1: xor rsi, r9
    rsi = v21484;

    // 0x14255f7a8: mov rcx, rsi
    rcx = v21495;

    // 0x14255f7af: mov rax, rsi
    rax = v21495;

    // 0x14255f7c3: mov rbx, r10
    rbx = v21482;

    // 0x14255f7c6: xor rbx, r11
    rbx = v21524;

    // 0x14255f7cd: mov rcx, rbx
    rcx = v21535;

    // 0x14255f7d4: mov r14, rbx
    r14 = v21535;

    // 0x14255f7e8: mov r12, r10
    r12 = v21482;

    // 0x14255f7eb: xor r12, r15
    r12 = v21564;

    // 0x14255f7f2: mov rcx, r12
    rcx = v21575;

    // 0x14255f7f9: mov rdx, r12
    rdx = v21575;

    // 0x14255f80d: xor r10, r13
    r10 = v21604;

    // 0x14255f814: mov rcx, r10
    rcx = v21613;

    // 0x14255f81b: mov r8, r10
    r8 = v21613;

    // 0x14255f865: or rsi, rcx
    rsi = v21683;

    // 0x14255f882: or rax, rsi
    rax = v21717;

    // 0x14255f890: mov rax, qword ptr [rbp - 0xd8]
    rax = v12945;

    // 0x14255f8ab: mov rax, r8
    rax = v21795;

    // 0x14255f8ae: xor rax, rcx
    rax = v21797;

    // 0x14255f8b5: mov rcx, rax
    rcx = v21808;

    // 0x14255f8bc: mov r9, rax
    r9 = v21808;

    // 0x14255f8d0: mov r14, r8
    r14 = v21795;

    // 0x14255f8d3: xor r14, rcx
    r14 = v21837;

    // 0x14255f8da: mov rcx, r14
    rcx = v21848;

    // 0x14255f8e1: mov r10, r14
    r10 = v21848;

    // 0x14255f8f5: mov r12, r8
    r12 = v21795;

    // 0x14255f8f8: xor r12, r15
    r12 = v21877;

    // 0x14255f8ff: mov rcx, r12
    rcx = v21888;

    // 0x14255f906: mov r13, r12
    r13 = v21888;

    // 0x14255f91a: xor r8, rdx
    r8 = v21917;

    // 0x14255f921: mov rcx, r8
    rcx = v21926;

    // 0x14255f928: mov rsi, r8
    rsi = v21926;

    // 0x14255f984: or rcx, rax
    rcx = v22006;

    // 0x14255f9a0: or rax, rcx
    rax = v22040;

    // 0x14255f9c9: mov r8, rdi
    r8 = v22118;

    // 0x14255f9cc: xor r8, rax
    r8 = v22120;

    // 0x14255f9d3: mov rcx, r8
    rcx = v22131;

    // 0x14255f9da: mov r9, r8
    r9 = v22131;

    // 0x14255f9ee: mov r14, rdi
    r14 = v22118;

    // 0x14255f9f1: xor r14, r11
    r14 = v22160;

    // 0x14255f9f8: mov rcx, r14
    rcx = v22171;

    // 0x14255f9ff: mov r10, r14
    r10 = v22171;

    // 0x14255fa13: mov r12, rdi
    r12 = v22118;

    // 0x14255fa16: xor r12, r15
    r12 = v22200;

    // 0x14255fa1d: mov rcx, r12
    rcx = v22211;

    // 0x14255fa24: mov r13, r12
    r13 = v22211;

    // 0x14255fa41: xor rdi, rdx
    rdi = v22256;

    // 0x14255fa48: mov rcx, rdi
    rcx = v22265;

    // 0x14255fa4f: mov rbx, rdi
    rbx = v22265;

    // 0x14255fa8e: or rcx, rax
    rcx = v22325;

    // 0x14255faaa: or rax, rcx
    rax = v22359;

    // 0x14255fab4: mov rax, qword ptr [rbp - 0x308]
    rax = v11620;

    // 0x14255fad1: mov r8, rdi
    r8 = v22437;

    // 0x14255fad4: xor r8, rax
    r8 = v22439;

    // 0x14255fadb: mov rcx, r8
    rcx = v22450;

    // 0x14255fae2: mov r9, r8
    r9 = v22450;

    // 0x14255fae9: shr r9, cl
    r9 = v22465;

    // 0x14255faf6: mov rbx, rdi
    rbx = v22437;

    // 0x14255faf9: xor rbx, r11
    rbx = v22479;

    // 0x14255fb00: mov rcx, rbx
    rcx = v22490;

    // 0x14255fb07: mov r10, rbx
    r10 = v22490;

    // 0x14255fb1b: mov rdx, rdi
    rdx = v22437;

    // 0x14255fb1e: xor rdx, r14
    rdx = v22519;

    // 0x14255fb25: mov rcx, rdx
    rcx = v22530;

    // 0x14255fb2c: mov r15, rdx
    r15 = v22530;

    // 0x14255fb40: xor rdi, r12
    rdi = v22559;

    // 0x14255fb47: mov rcx, rdi
    rcx = v22568;

    // 0x14255fb4e: mov r13, rdi
    r13 = v22568;

    // 0x14255fb8d: or rcx, rax
    rcx = v22628;

    // 0x14255fba7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v22407;

    // 0x14255fbae: or rax, rcx
    rax = v22662;

    // 0x14255fbca: mov rax, qword ptr [rbp - 0xe0]
    rax = v12710;

    // 0x14255fbe4: mov r8, rsi
    r8 = v22767;

    // 0x14255fbe7: xor r8, rdi
    r8 = v22769;

    // 0x14255fbee: mov rcx, r8
    rcx = v22780;

    // 0x14255fbf5: mov rax, r8
    rax = v22780;

    // 0x14255fc09: mov r10, rsi
    r10 = v22767;

    // 0x14255fc0c: xor r10, r9
    r10 = v22809;

    // 0x14255fc13: mov rcx, r10
    rcx = v22820;

    // 0x14255fc1a: mov r11, r10
    r11 = v22820;

    // 0x14255fc2e: mov rdx, rsi
    rdx = v22767;

    // 0x14255fc31: xor rdx, r14
    rdx = v22849;

    // 0x14255fc38: mov rcx, rdx
    rcx = v22860;

    // 0x14255fc3f: mov r15, rdx
    r15 = v22860;

    // 0x14255fc53: xor rsi, r12
    rsi = v22889;

    // 0x14255fc5a: mov rcx, rsi
    rcx = v22898;

    // 0x14255fc61: mov r13, rsi
    r13 = v22898;

    // 0x14255fca0: or rdx, rcx
    rdx = v22958;

    // 0x14255fcbc: or rax, rdx
    rax = v22992;

    // 0x14255fcc2: mov rax, rcx
    rax = v23040;

    // 0x14255fcd3: mov r13, qword ptr [rbp - 0xd0]
    r13 = v14684;

    // 0x14255fcda: mov rsi, r13
    rsi = v23057;

    // 0x14255fcdd: xor rsi, rcx
    rsi = v23055;

    // 0x14255fce4: mov rcx, rsi
    rcx = v23068;

    // 0x14255fceb: mov rdi, rsi
    rdi = v23068;

    // 0x14255fcff: mov r9, r13
    r9 = v23057;

    // 0x14255fd02: xor r9, r8
    r9 = v23097;

    // 0x14255fd09: mov rcx, r9
    rcx = v23108;

    // 0x14255fd10: mov r10, r9
    r10 = v23108;

    // 0x14255fd24: mov r14, r13
    r14 = v23057;

    // 0x14255fd27: xor r14, r11
    r14 = v23137;

    // 0x14255fd2e: mov rcx, r14
    rcx = v23148;

    // 0x14255fd35: mov r15, r14
    r15 = v23148;

    // 0x14255fd49: xor r13, rdx
    r13 = v23177;

    // 0x14255fd50: mov rcx, r13
    rcx = v23186;

    // 0x14255fd57: mov r12, r13
    r12 = v23186;

    // 0x14255fdb0: or rcx, rax
    rcx = v23273;

    // 0x14255fdcc: or rax, rcx
    rax = v23307;

    // 0x14255fddb: mov rax, qword ptr [rbp - 0x78]
    rax = v13424;

    // 0x14255fdf2: mov rsi, rdi
    rsi = v23383;

    // 0x14255fdf5: xor rsi, rax
    rsi = v23385;

    // 0x14255fdfc: mov rcx, rsi
    rcx = v23396;

    // 0x14255fe03: mov r8, rsi
    r8 = v23396;

    // 0x14255fe17: mov r11, rdi
    r11 = v23383;

    // 0x14255fe1a: xor r11, r10
    r11 = v23425;

    // 0x14255fe21: mov rcx, r11
    rcx = v23436;

    // 0x14255fe28: mov r9, r11
    r9 = v23436;

    // 0x14255fe3c: mov rdx, rdi
    rdx = v23383;

    // 0x14255fe3f: xor rdx, rbx
    rdx = v23465;

    // 0x14255fe46: mov rcx, rdx
    rcx = v23476;

    // 0x14255fe4d: mov r14, rdx
    r14 = v23476;

    // 0x14255fe61: xor rdi, r15
    rdi = v23505;

    // 0x14255fe68: mov rcx, rdi
    rcx = v23514;

    // 0x14255fe6f: mov r12, rdi
    r12 = v23514;

    // 0x14255feae: or rcx, rax
    rcx = v23574;

    // 0x14255fecb: shl ebx, 9
    rbx = 0x200;

    // 0x14255fed0: or rax, rcx
    rax = v23608;

    // 0x14255feda: mov rax, qword ptr [rbp - 0x70]
    rax = v13941;

    // 0x14255fee7: movabs r10, 0x2eb765b965a8a4a9
    r10 = 0x2eb765b965a8a4a9;

    // 0x14255fef1: mov rdx, rax
    rdx = v23691;

    // 0x14255fef4: xor rdx, r10
    rdx = v23693;

    // 0x14255fef7: imul rdx, r10
    rdx = 0x4da7d747e1b8f791;

    // 0x14255fefb: mov rcx, rdx
    rcx = v23704;

    // 0x14255ff02: mov r9, rdx
    r9 = v23704;

    // 0x14255ff16: mov r11, rax
    r11 = v23691;

    // 0x14255ff19: xor r11, rcx
    r11 = v23733;

    // 0x14255ff1c: imul r11, rcx
    r11 = 0x38dedefd5b32e669;

    // 0x14255ff20: mov rcx, r11
    rcx = v23744;

    // 0x14255ff27: mov r14, r11
    r14 = v23744;

    // 0x14255ff2e: shr r14, cl
    r14 = 0x71bdbdf;

    // 0x14255ff31: movabs r15, 0x2468b32d549cc54d
    r15 = 0x2468b32d549cc54d;

    // 0x14255ff3b: mov r8, rax
    r8 = v23691;

    // 0x14255ff3e: xor r8, r15
    r8 = v23773;

    // 0x14255ff41: imul r8, r15
    r8 = 0xd8e4c8d95e79929;

    // 0x14255ff45: mov rcx, r8
    rcx = v23784;

    // 0x14255ff4c: mov r12, r8
    r12 = v23784;

    // 0x14255ff53: shr r12, cl
    r12 = v23799;

    // 0x14255ff56: movabs r13, 0x71ddd451b15c56ed
    r13 = 0x71ddd451b15c56ed;

    // 0x14255ff60: xor rax, r13
    rax = v23813;

    // 0x14255ff63: imul rax, r13
    rax = 0xf67a5b7c51dc1769;

    // 0x14255ff67: mov rcx, rax
    rcx = v23822;

    // 0x14255ff6a: shr rcx, 0x3c
    rcx = 0xf;

    // 0x14255ff6e: mov rsi, rax
    rsi = v23822;

    // 0x14255ff75: shr rsi, cl
    rsi = 0x1ecf4;

    // 0x14255ff7b: or edi, ebx
    rdi = 0x600;

    // 0x14255ff7d: xor r9, rdx
    r9 = 0x4da7d747e5628ae5;

    // 0x14043fc31: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x14043fc36;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t470;
    *(uint8_t*)0x7fff001fee96 = t471;
    *(uint8_t*)0x7fff001fee95 = t472;
    *(uint8_t*)0x7fff001fee94 = t473;
    *(uint8_t*)0x7fff001fee93 = t474;
    *(uint8_t*)0x7fff001fee92 = t475;
    *(uint8_t*)0x7fff001fee91 = t476;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t477;
    *(uint8_t*)0x7fff001feece = t478;
    *(uint8_t*)0x7fff001feecd = t479;
    *(uint8_t*)0x7fff001feecc = t480;
    *(uint8_t*)0x7fff001feecb = t481;
    *(uint8_t*)0x7fff001feeca = t482;
    *(uint8_t*)0x7fff001feec9 = t483;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t491;
    *(uint8_t*)0x7fff001fef2e = t492;
    *(uint8_t*)0x7fff001fef2d = t493;
    *(uint8_t*)0x7fff001fef2c = t494;
    *(uint8_t*)0x7fff001fef2b = t495;
    *(uint8_t*)0x7fff001fef2a = t496;
    *(uint8_t*)0x7fff001fef29 = t497;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t498;
    *(uint8_t*)0x7fff001fef3e = t499;
    *(uint8_t*)0x7fff001fef3d = t500;
    *(uint8_t*)0x7fff001fef3c = t501;
    *(uint8_t*)0x7fff001fef3b = t502;
    *(uint8_t*)0x7fff001fef3a = t503;
    *(uint8_t*)0x7fff001fef39 = t504;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t505;
    *(uint8_t*)0x7fff001fef46 = t506;
    *(uint8_t*)0x7fff001fef45 = t507;
    *(uint8_t*)0x7fff001fef44 = t508;
    *(uint8_t*)0x7fff001fef43 = t509;
    *(uint8_t*)0x7fff001fef42 = t510;
    *(uint8_t*)0x7fff001fef41 = t511;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t512;
    *(uint8_t*)0x7fff001fef66 = t513;
    *(uint8_t*)0x7fff001fef65 = t514;
    *(uint8_t*)0x7fff001fef64 = t515;
    *(uint8_t*)0x7fff001fef63 = t516;
    *(uint8_t*)0x7fff001fef62 = t517;
    *(uint8_t*)0x7fff001fef61 = t518;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t526;
    *(uint8_t*)0x7fff001fef9e = t527;
    *(uint8_t*)0x7fff001fef9d = t528;
    *(uint8_t*)0x7fff001fef9c = t529;
    *(uint8_t*)0x7fff001fef9b = t530;
    *(uint8_t*)0x7fff001fef9a = t531;
    *(uint8_t*)0x7fff001fef99 = t532;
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
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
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

    // 0x14043fc40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d90581: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d90592: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410ac5e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t512;
    *(uint8_t*)0x7fff001fee36 = t513;
    *(uint8_t*)0x7fff001fee35 = t514;
    *(uint8_t*)0x7fff001fee34 = t515;
    *(uint8_t*)0x7fff001fee33 = t516;
    *(uint8_t*)0x7fff001fee32 = t517;
    *(uint8_t*)0x7fff001fee31 = t518;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410ac5f6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1410ac614: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xac5a81a56ce29f36;

    // 0x1410ac6d9: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac6e0: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x47693e;

    // 0x1410ac71f: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac730: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac73d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x7d71c8;

    // 0x1410ac762: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3276;

    // 0x1410ac817: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1410ac893: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf35975f300a1bdc9;

    // 0x1410ac8c8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3699;

    // 0x1410ac8d9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3714;

    // 0x1410ac8e7: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fedef = 0x30;
    *(uint8_t*)0x7fff001fedee = 0x51;
    *(uint8_t*)0x7fff001feded = 0x7e;
    *(uint8_t*)0x7fff001fedec = 0xb8;
    *(uint8_t*)0x7fff001fedeb = 0xe4;
    *(uint8_t*)0x7fff001fedea = 0x47;
    *(uint8_t*)0x7fff001fede9 = 0x69;
    *(uint64_t*)0x7fff001fede8 = v3283;

    // 0x1410ac8f1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3740;

    // 0x1410ac996: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3932;

    // 0x1410ac9b2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v3833;

    // 0x1410ac9e8: cmp r9, rcx
    *(bytes<0>*)<sym> = t547;

    // 0x1410aca14: movzx ecx, sil
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x1410aca18: and r14d, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x1410aca48: cmp r10, rax
    *(bytes<0>*)<sym> = 0x12949b7e7dc7b482;

    // 0x1410acb58: cmp r13, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x1410acb5f: movzx r10d, dl
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x1410acb85: and esi, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x1410acc4a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v4637;

    // 0x1410acc4e: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v4750;

    // 0x1410acc65: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t569;
    *(uint8_t*)0x7fff001fef36 = t570;
    *(uint8_t*)0x7fff001fef35 = t571;
    *(uint8_t*)0x7fff001fef34 = t572;
    *(uint8_t*)0x7fff001fef33 = t573;
    *(uint8_t*)0x7fff001fef32 = t574;
    *(uint8_t*)0x7fff001fef31 = t575;
    *(uint64_t*)0x7fff001fef30 = v4796;

    // 0x1410acc87: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v4826;

    // 0x1410acca9: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t576;
    *(uint8_t*)0x7fff001fefe6 = t577;
    *(uint8_t*)0x7fff001fefe5 = t578;
    *(uint8_t*)0x7fff001fefe4 = t579;
    *(uint8_t*)0x7fff001fefe3 = t580;
    *(uint8_t*)0x7fff001fefe2 = t581;
    *(uint8_t*)0x7fff001fefe1 = t582;
    *(uint64_t*)0x7fff001fefe0 = v4869;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v4948;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t583;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v4770;
    *(uint8_t*)0x7fff001fee06 = v4771;
    *(uint8_t*)0x7fff001fee05 = v4772;
    *(uint8_t*)0x7fff001fee04 = v4773;
    *(uint8_t*)0x7fff001fee03 = v4774;
    *(uint8_t*)0x7fff001fee02 = v4775;
    *(uint8_t*)0x7fff001fee01 = v4776;
    *(uint8_t*)0x7fff001fedff = v4759;
    *(uint8_t*)0x7fff001fedfe = v4760;
    *(uint8_t*)0x7fff001fedfd = v4761;
    *(uint8_t*)0x7fff001fedfc = v4762;
    *(uint8_t*)0x7fff001fedfb = v4763;
    *(uint8_t*)0x7fff001fedfa = v4764;
    *(uint8_t*)0x7fff001fedf9 = v4765;
    *(uint128_t*)0x7fff001fedf8 = v4981;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t584;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v2143;
    *(uint8_t*)0x7fff001fee36 = v2144;
    *(uint8_t*)0x7fff001fee35 = v2145;
    *(uint8_t*)0x7fff001fee34 = v2146;
    *(uint8_t*)0x7fff001fee33 = v2147;
    *(uint8_t*)0x7fff001fee32 = v2148;
    *(uint8_t*)0x7fff001fee31 = v2149;
    *(uint8_t*)0x7fff001fee2f = v2124;
    *(uint8_t*)0x7fff001fee2e = v2125;
    *(uint8_t*)0x7fff001fee2d = v2126;
    *(uint8_t*)0x7fff001fee2c = v2127;
    *(uint8_t*)0x7fff001fee2b = v2128;
    *(uint8_t*)0x7fff001fee2a = v2129;
    *(uint8_t*)0x7fff001fee29 = v2130;
    *(uint128_t*)0x7fff001fee28 = v5096;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x4;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t585;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v2184;
    *(uint8_t*)0x7fff001fee56 = v2185;
    *(uint8_t*)0x7fff001fee55 = v2186;
    *(uint8_t*)0x7fff001fee54 = v2187;
    *(uint8_t*)0x7fff001fee53 = v2188;
    *(uint8_t*)0x7fff001fee52 = v2189;
    *(uint8_t*)0x7fff001fee51 = v2190;
    *(uint8_t*)0x7fff001fee4f = v2165;
    *(uint8_t*)0x7fff001fee4e = v2166;
    *(uint8_t*)0x7fff001fee4d = v2167;
    *(uint8_t*)0x7fff001fee4c = v2168;
    *(uint8_t*)0x7fff001fee4b = v2169;
    *(uint8_t*)0x7fff001fee4a = v2170;
    *(uint8_t*)0x7fff001fee49 = v2171;
    *(uint128_t*)0x7fff001fee48 = v5173;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t586;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v2233;
    *(uint8_t*)0x7fff001fee86 = v2234;
    *(uint8_t*)0x7fff001fee85 = v2235;
    *(uint8_t*)0x7fff001fee84 = v2236;
    *(uint8_t*)0x7fff001fee83 = v2237;
    *(uint8_t*)0x7fff001fee82 = v2238;
    *(uint8_t*)0x7fff001fee81 = v2239;
    *(uint8_t*)0x7fff001fee80 = v2240;
    *(uint8_t*)0x7fff001fee7f = v2214;
    *(uint8_t*)0x7fff001fee7e = v2215;
    *(uint8_t*)0x7fff001fee7d = v2216;
    *(uint8_t*)0x7fff001fee7c = v2217;
    *(uint8_t*)0x7fff001fee7b = v2218;
    *(uint8_t*)0x7fff001fee7a = v2219;
    *(uint8_t*)0x7fff001fee79 = v2220;
    *(uint128_t*)0x7fff001fee78 = v5288;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x7f;
    *(uint8_t*)0x7fff001feea4 = 0xff;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x1f;
    *(uint8_t*)0x7fff001feea1 = 0xf0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x3d;
    *(uint128_t*)0x7fff001feeb8 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t587;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2450;
    *(uint8_t*)0x7fff001feee6 = v2451;
    *(uint8_t*)0x7fff001feee5 = v2452;
    *(uint8_t*)0x7fff001feee4 = v2453;
    *(uint8_t*)0x7fff001feee3 = v2454;
    *(uint8_t*)0x7fff001feee2 = v2455;
    *(uint8_t*)0x7fff001feee1 = v2456;
    *(uint8_t*)0x7fff001feee0 = v2457;
    *(uint8_t*)0x7fff001feedf = v2431;
    *(uint8_t*)0x7fff001feede = v2432;
    *(uint8_t*)0x7fff001feedd = v2433;
    *(uint8_t*)0x7fff001feedc = v2434;
    *(uint8_t*)0x7fff001feedb = v2435;
    *(uint8_t*)0x7fff001feeda = v2436;
    *(uint8_t*)0x7fff001feed9 = v2437;
    *(uint128_t*)0x7fff001feed8 = v5517;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t588;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2472;
    *(uint8_t*)0x7fff001feef6 = v2473;
    *(uint8_t*)0x7fff001feef5 = v2474;
    *(uint8_t*)0x7fff001feef4 = v2475;
    *(uint8_t*)0x7fff001feef3 = v2476;
    *(uint8_t*)0x7fff001feef2 = v2477;
    *(uint8_t*)0x7fff001feef1 = v2478;
    *(uint8_t*)0x7fff001feeef = v4805;
    *(uint8_t*)0x7fff001feeee = v4806;
    *(uint8_t*)0x7fff001feeed = v4807;
    *(uint8_t*)0x7fff001feeec = v4808;
    *(uint8_t*)0x7fff001feeeb = v4809;
    *(uint8_t*)0x7fff001feeea = v4810;
    *(uint8_t*)0x7fff001feee9 = v4811;
    *(uint128_t*)0x7fff001feee8 = v5556;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t589;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2494;
    *(uint8_t*)0x7fff001fef06 = v2495;
    *(uint8_t*)0x7fff001fef05 = v2496;
    *(uint8_t*)0x7fff001fef04 = v2497;
    *(uint8_t*)0x7fff001fef03 = v2498;
    *(uint8_t*)0x7fff001fef02 = v2499;
    *(uint8_t*)0x7fff001fef01 = v2500;
    *(uint8_t*)0x7fff001feeff = v2483;
    *(uint8_t*)0x7fff001feefe = v2484;
    *(uint8_t*)0x7fff001feefd = v2485;
    *(uint8_t*)0x7fff001feefc = v2486;
    *(uint8_t*)0x7fff001feefb = v2487;
    *(uint8_t*)0x7fff001feefa = v2488;
    *(uint8_t*)0x7fff001feef9 = v2489;
    *(uint128_t*)0x7fff001feef8 = v5595;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t590;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v2535;
    *(uint8_t*)0x7fff001fef26 = v2536;
    *(uint8_t*)0x7fff001fef25 = v2537;
    *(uint8_t*)0x7fff001fef24 = v2538;
    *(uint8_t*)0x7fff001fef23 = v2539;
    *(uint8_t*)0x7fff001fef22 = v2540;
    *(uint8_t*)0x7fff001fef21 = v2541;
    *(uint8_t*)0x7fff001fef20 = v2542;
    *(uint8_t*)0x7fff001fef1f = v2524;
    *(uint8_t*)0x7fff001fef1e = v2525;
    *(uint8_t*)0x7fff001fef1d = v2526;
    *(uint8_t*)0x7fff001fef1c = v2527;
    *(uint8_t*)0x7fff001fef1b = v2528;
    *(uint8_t*)0x7fff001fef1a = v2529;
    *(uint8_t*)0x7fff001fef19 = v2530;
    *(uint128_t*)0x7fff001fef18 = v5672;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v2595;
    *(uint8_t*)0x7fff001fef56 = v2596;
    *(uint8_t*)0x7fff001fef55 = v2597;
    *(uint8_t*)0x7fff001fef54 = v2598;
    *(uint8_t*)0x7fff001fef53 = v2599;
    *(uint8_t*)0x7fff001fef52 = v2600;
    *(uint8_t*)0x7fff001fef51 = v2601;
    *(uint8_t*)0x7fff001fef4f = v2584;
    *(uint8_t*)0x7fff001fef4e = v2585;
    *(uint8_t*)0x7fff001fef4d = v2586;
    *(uint8_t*)0x7fff001fef4c = v2587;
    *(uint8_t*)0x7fff001fef4b = v2588;
    *(uint8_t*)0x7fff001fef4a = v2589;
    *(uint8_t*)0x7fff001fef49 = v2590;
    *(uint128_t*)0x7fff001fef48 = v5787;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t592;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v2644;
    *(uint8_t*)0x7fff001fef76 = v2645;
    *(uint8_t*)0x7fff001fef75 = v2646;
    *(uint8_t*)0x7fff001fef74 = v2647;
    *(uint8_t*)0x7fff001fef73 = v2648;
    *(uint8_t*)0x7fff001fef72 = v2649;
    *(uint8_t*)0x7fff001fef71 = v2650;
    *(uint8_t*)0x7fff001fef6f = v2625;
    *(uint8_t*)0x7fff001fef6e = v2626;
    *(uint8_t*)0x7fff001fef6d = v2627;
    *(uint8_t*)0x7fff001fef6c = v2628;
    *(uint8_t*)0x7fff001fef6b = v2629;
    *(uint8_t*)0x7fff001fef6a = v2630;
    *(uint8_t*)0x7fff001fef69 = v2631;
    *(uint128_t*)0x7fff001fef68 = v5864;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0xffffffffffffffb80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14021e700: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedff = t593;
    *(uint8_t*)0x7fff001fedfe = t594;
    *(uint8_t*)0x7fff001fedfd = t595;
    *(uint8_t*)0x7fff001fedfc = t596;
    *(uint8_t*)0x7fff001fedfb = t597;
    *(uint8_t*)0x7fff001fedfa = t598;
    *(uint8_t*)0x7fff001fedf9 = t599;
    *(uint64_t*)0x7fff001fedf8 = v6002;

    // 0x14021e711: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef97 = t600;
    *(uint8_t*)0x7fff001fef96 = t601;
    *(uint8_t*)0x7fff001fef95 = t602;
    *(uint8_t*)0x7fff001fef94 = t603;
    *(uint8_t*)0x7fff001fef93 = t604;
    *(uint8_t*)0x7fff001fef92 = t605;
    *(uint8_t*)0x7fff001fef91 = t606;
    *(uint64_t*)0x7fff001fef90 = v6023;

    // 0x14255c8d6: push rbp
    *(uint8_t*)0x7fff001fede7 = t607;
    *(uint8_t*)0x7fff001fede6 = t608;
    *(uint8_t*)0x7fff001fede5 = t609;
    *(uint8_t*)0x7fff001fede4 = t610;
    *(uint8_t*)0x7fff001fede3 = t611;
    *(uint8_t*)0x7fff001fede2 = t612;
    *(uint8_t*)0x7fff001fede1 = t613;
    *(uint64_t*)0x7fff001fede0 = v4944;

    // 0x14255c8e5: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb1f = t614;
    *(uint8_t*)0x7fff001feb1e = t615;
    *(uint8_t*)0x7fff001feb1d = t616;
    *(uint8_t*)0x7fff001feb1c = t617;
    *(uint8_t*)0x7fff001feb1b = t618;
    *(uint8_t*)0x7fff001feb1a = t619;
    *(uint8_t*)0x7fff001feb19 = t620;
    *(uint64_t*)0x7fff001feb18 = v6084;

    // 0x14255c8f6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fece7 = t621;
    *(uint8_t*)0x7fff001fece6 = t622;
    *(uint8_t*)0x7fff001fece5 = t623;
    *(uint8_t*)0x7fff001fece4 = t624;
    *(uint8_t*)0x7fff001fece3 = t625;
    *(uint8_t*)0x7fff001fece2 = t626;
    *(uint8_t*)0x7fff001fece1 = t627;
    *(uint64_t*)0x7fff001fece0 = v6099;

    // 0x14255c905: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v6112;

    // 0x14255c914: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x1;
    *(uint8_t*)0x7fff001feb93 = 0x40;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x3d;
    *(uint64_t*)0x7fff001feb90 = v6125;

    // 0x14255c92f: cmp r11, rax
    *(bytes<0>*)<sym> = t628;

    // 0x14255c935: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fec78 = v6157;

    // 0x14255c949: cmp r11, rax
    *(bytes<0>*)<sym> = t629;

    // 0x14255c981: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fed87 = t630;
    *(uint8_t*)0x7fff001fed86 = t631;
    *(uint8_t*)0x7fff001fed85 = t632;
    *(uint8_t*)0x7fff001fed84 = t633;
    *(uint8_t*)0x7fff001fed83 = t634;
    *(uint8_t*)0x7fff001fed82 = t635;
    *(uint8_t*)0x7fff001fed81 = t636;
    *(uint64_t*)0x7fff001fed80 = v6138;

    // 0x14255c9a4: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001feb9f = t637;
    *(uint8_t*)0x7fff001feb9e = t638;
    *(uint8_t*)0x7fff001feb9d = t639;
    *(uint8_t*)0x7fff001feb9c = t640;
    *(uint8_t*)0x7fff001feb9b = t641;
    *(uint8_t*)0x7fff001feb9a = t642;
    *(uint8_t*)0x7fff001feb99 = t643;
    *(uint64_t*)0x7fff001feb98 = v6262;

    // 0x14255c9b3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed4f = t644;
    *(uint8_t*)0x7fff001fed4e = t645;
    *(uint8_t*)0x7fff001fed4d = t646;
    *(uint8_t*)0x7fff001fed4c = t647;
    *(uint8_t*)0x7fff001fed4b = t648;
    *(uint8_t*)0x7fff001fed4a = t649;
    *(uint8_t*)0x7fff001fed49 = t650;
    *(uint64_t*)0x7fff001fed48 = v6275;

    // 0x14255c9c2: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v6288;

    // 0x14255c9d1: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6301;

    // 0x14255c9e0: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaaf = t651;
    *(uint8_t*)0x7fff001feaae = t652;
    *(uint8_t*)0x7fff001feaad = t653;
    *(uint8_t*)0x7fff001feaac = t654;
    *(uint8_t*)0x7fff001feaab = t655;
    *(uint8_t*)0x7fff001feaaa = t656;
    *(uint8_t*)0x7fff001feaa9 = t657;
    *(uint64_t*)0x7fff001feaa8 = v6314;

    // 0x14255c9e7: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001fefff = t658;
    *(uint8_t*)0x7fff001feffe = t659;
    *(uint8_t*)0x7fff001feffd = t660;
    *(uint8_t*)0x7fff001feffc = t661;
    *(uint8_t*)0x7fff001feffb = t662;
    *(uint8_t*)0x7fff001feffa = t663;
    *(uint8_t*)0x7fff001feff9 = t664;
    *(uint64_t*)0x7fff001feff8 = v6240;

    // 0x14255c9fe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fedc0 = v6349;

    // 0x14255ca16: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x140377d1f = t665;
    *(uint8_t*)0x140377d1e = t666;
    *(uint8_t*)0x140377d1d = t667;
    *(uint8_t*)0x140377d1c = t668;
    *(uint8_t*)0x140377d1b = t669;
    *(uint8_t*)0x140377d1a = t670;
    *(uint8_t*)0x140377d19 = t671;
    *(uint64_t*)0x140377d18 = v6208;

    // 0x14255ca3e: cmp rsi, r13
    *(bytes<0>*)<sym> = t672;

    // 0x14255ca41: mov edx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x14255ca43: adc edx, 0
    *(bytes<0>*)<sym> = t674;

    // 0x14255caf3: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febaf = t675;
    *(uint8_t*)0x7fff001febae = t676;
    *(uint8_t*)0x7fff001febad = t677;
    *(uint8_t*)0x7fff001febac = t678;
    *(uint8_t*)0x7fff001febab = t679;
    *(uint8_t*)0x7fff001febaa = t680;
    *(uint8_t*)0x7fff001feba9 = t681;
    *(uint64_t*)0x7fff001feba8 = v6581;

    // 0x14255cb1d: mov ebx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x14255cb1f: mov dword ptr [rbp - 0x264], edi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = t683;
    *(uint32_t*)0x7fff001feb7c = t682;

    // 0x14255cb32: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fed97 = t684;
    *(uint8_t*)0x7fff001fed96 = t685;
    *(uint8_t*)0x7fff001fed95 = t686;
    *(uint8_t*)0x7fff001fed94 = t687;
    *(uint8_t*)0x7fff001fed93 = t688;
    *(uint8_t*)0x7fff001fed92 = t689;
    *(uint8_t*)0x7fff001fed91 = t690;
    *(uint64_t*)0x7fff001fed90 = v6596;

    // 0x14255cb62: cmp r9, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x14255cb6d: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = t692;
    *(uint32_t*)0x7fff001feb80 = t693;

    // 0x14255cb75: and edi, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x14255cb7b: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fecdf = t695;
    *(uint8_t*)0x7fff001fecde = t696;
    *(uint8_t*)0x7fff001fecdd = t697;
    *(uint8_t*)0x7fff001fecdc = t698;
    *(uint8_t*)0x7fff001fecdb = t699;
    *(uint8_t*)0x7fff001fecda = t700;
    *(uint8_t*)0x7fff001fecd9 = t701;
    *(uint64_t*)0x7fff001fecd8 = v6811;

    // 0x14255cb85: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6187;

    // 0x14255cbb8: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed20 = v6873;

    // 0x14255cbfc: cmp rcx, r13
    *(bytes<0>*)<sym> = t702;

    // 0x14255cbff: adc eax, 0
    *(bytes<0>*)<sym> = t703;

    // 0x14255cc1c: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fed9f = t704;
    *(uint8_t*)0x7fff001fed9e = t705;
    *(uint8_t*)0x7fff001fed9d = t706;
    *(uint8_t*)0x7fff001fed9c = t707;
    *(uint8_t*)0x7fff001fed9b = t708;
    *(uint8_t*)0x7fff001fed9a = t709;
    *(uint8_t*)0x7fff001fed99 = t710;
    *(uint64_t*)0x7fff001fed98 = v6992;

    // 0x14255cc23: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fed8f = t711;
    *(uint8_t*)0x7fff001fed8e = t712;
    *(uint8_t*)0x7fff001fed8d = t713;
    *(uint8_t*)0x7fff001fed8c = t714;
    *(uint8_t*)0x7fff001fed8b = t715;
    *(uint8_t*)0x7fff001fed8a = t716;
    *(uint8_t*)0x7fff001fed89 = t717;
    *(uint64_t*)0x7fff001fed88 = v7011;

    // 0x14255cc27: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x7f;
    *(uint8_t*)0x7fff001feab4 = 0xff;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x1f;
    *(uint8_t*)0x7fff001feab1 = 0xed;
    *(uint64_t*)0x7fff001feab0 = v5979;

    // 0x14255cc4d: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14255cc66: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cc6c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cc76: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14255cc9e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fecf8 = v7235;

    // 0x14255ccac: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v7259;

    // 0x14255ccc9: mov byte ptr [rbp - 0x16], bl
    *(uint8_t*)0x7fff001fedca = 0x0;

    // 0x14255cccc: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ccd0: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255ccda: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v7350;

    // 0x14255cd2f: mov dword ptr [rbp - 0xf8], edi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14255cd35: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cd3b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cd46: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14255cd7e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001feda0 = v7601;

    // 0x14255cd97: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed28 = v7643;

    // 0x14255cda8: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fec88 = v7670;

    // 0x14255cdc2: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fed60 = v7714;

    // 0x14255cdd4: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fec80 = v7743;

    // 0x14255cde0: mov byte ptr [rbp - 0x13], dl
    *(uint8_t*)0x7fff001fedcd = 0x0;

    // 0x14255cde3: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cdeb: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cdf9: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x14255ce19: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fed68 = v7860;

    // 0x14255ce54: mov byte ptr [rbp - 0xd], cl
    *(uint8_t*)0x7fff001fedd3 = 0x0;

    // 0x14255ce57: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255ce5d: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255ce6b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v8009;

    // 0x14255cea1: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed00 = v8073;

    // 0x14255cec2: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x14255ced1: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14255cee4: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x14255cf01: mov byte ptr [rbp - 0xe], dil
    *(uint8_t*)0x7fff001fedd2 = 0x0;

    // 0x14255cf05: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cf0a: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cf15: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v8261;

    // 0x14255cf4a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed08 = v8325;

    // 0x14255cf80: mov byte ptr [rbp - 0x10], al
    *(uint8_t*)0x7fff001fedd0 = 0x0;

    // 0x14255cf83: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cf89: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cf95: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v8454;

    // 0x14255cfbf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fed78 = v8500;

    // 0x14255cfe3: mov byte ptr [rbp - 0x12], cl
    *(uint8_t*)0x7fff001fedce = 0x0;

    // 0x14255cfe6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255cfec: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255cffd: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8610;

    // 0x14255d025: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001fed50 = v8639;

    // 0x14255d087: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d08e: mov byte ptr [rbp - 9], r15b
    *(uint8_t*)0x7fff001fedd7 = 0x0;

    // 0x14255d0a6: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14255d0c3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d0ca: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d0d4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001feda8 = v8900;

    // 0x14255d102: mov dword ptr [rbp - 0x110], edi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14255d10e: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v9003;

    // 0x14255d127: mov byte ptr [rbp - 0xb], dil
    *(uint8_t*)0x7fff001fedd5 = 0x0;

    // 0x14255d12b: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d130: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d13b: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x14255d164: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14255d18f: mov byte ptr [rbp - 0xc], dil
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x14255d193: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d199: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d1a4: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x14255d1ce: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed28 = v9325;

    // 0x14255d1f3: mov byte ptr [rbp - 0x15], cl
    *(uint8_t*)0x7fff001fedcb = 0x0;

    // 0x14255d1f6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d1fe: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d20d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9444;

    // 0x14255d237: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001feca8 = v9494;

    // 0x14255d255: mov byte ptr [rbp - 0x11], cl
    *(uint8_t*)0x7fff001fedcf = 0x0;

    // 0x14255d258: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d25e: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d271: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9602;

    // 0x14255d2a7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed18 = v9666;

    // 0x14255d2d6: mov byte ptr [rbp - 0x14], cl
    *(uint8_t*)0x7fff001fedcc = 0x0;

    // 0x14255d2d9: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d2df: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d2ec: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v9795;

    // 0x14255d322: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fed70 = v9859;

    // 0x14255d356: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fedd6 = 0x0;

    // 0x14255d359: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d35f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d36a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9992;

    // 0x14255d39b: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed10 = v10054;

    // 0x14255d3c7: mov byte ptr [rbp - 0xf], cl
    *(uint8_t*)0x7fff001fedd1 = 0x0;

    // 0x14255d3ca: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d3d0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d3dd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10174;

    // 0x14255d466: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d46d: mov byte ptr [rbp - 8], r14b
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x14255d481: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fed60 = v10258;

    // 0x14255d4aa: mov qword ptr [rbp - 0x220], r10
    *(uint64_t*)0x7fff001febc0 = v10303;

    // 0x14255d4bd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d4c3: mov qword ptr [rbp - 0x288], rbx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v10442;

    // 0x14255d500: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feae7 = 0x75;
    *(uint8_t*)0x7fff001feae6 = 0xa;
    *(uint8_t*)0x7fff001feae5 = 0x62;
    *(uint8_t*)0x7fff001feae4 = 0xe2;
    *(uint8_t*)0x7fff001feae3 = 0xa;
    *(uint8_t*)0x7fff001feae2 = 0xaa;
    *(uint8_t*)0x7fff001feae1 = 0x4b;
    *(uint64_t*)0x7fff001feae0 = v8766;

    // 0x14255d516: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d51f: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v10545;

    // 0x14255d55e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d567: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10633;

    // 0x14255d5a9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d5af: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10723;

    // 0x14255d5c4: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001febb0 = v10750;

    // 0x14255d658: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001feba7 = t718;
    *(uint8_t*)0x7fff001feba6 = t719;
    *(uint8_t*)0x7fff001feba5 = t720;
    *(uint8_t*)0x7fff001feba4 = t721;
    *(uint8_t*)0x7fff001feba3 = t722;
    *(uint8_t*)0x7fff001feba2 = t723;
    *(uint8_t*)0x7fff001feba1 = t724;
    *(uint64_t*)0x7fff001feba0 = v10888;

    // 0x14255d672: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fecb7 = t725;
    *(uint8_t*)0x7fff001fecb6 = t726;
    *(uint8_t*)0x7fff001fecb5 = t727;
    *(uint8_t*)0x7fff001fecb4 = t728;
    *(uint8_t*)0x7fff001fecb3 = t729;
    *(uint8_t*)0x7fff001fecb2 = t730;
    *(uint8_t*)0x7fff001fecb1 = t731;
    *(uint64_t*)0x7fff001fecb0 = v10918;

    // 0x14255d693: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v10963;

    // 0x14255d6df: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fed98 = v11044;

    // 0x14255d70b: mov byte ptr [rbp - 0x228], bl
    *(uint8_t*)0x7fff001febb8 = 0x0;

    // 0x14255d711: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d716: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d721: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11177;

    // 0x14255d7f7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fed88 = v11415;

    // 0x14255d828: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fece8 = v11488;

    // 0x14255d863: mov qword ptr [rbp - 0x210], r11
    *(uint64_t*)0x7fff001febd0 = v11560;

    // 0x14255d86a: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d870: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d87f: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v11620;

    // 0x14255d88a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec20 = v11633;

    // 0x14255d8ae: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001feda0 = v11660;

    // 0x14255d8fa: mov qword ptr [rbp - 0x200], r12
    *(uint64_t*)0x7fff001febe0 = v11774;

    // 0x14255d90e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d920: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001febdf = t732;
    *(uint8_t*)0x7fff001febde = t733;
    *(uint8_t*)0x7fff001febdd = t734;
    *(uint8_t*)0x7fff001febdc = t735;
    *(uint8_t*)0x7fff001febdb = t699;
    *(uint8_t*)0x7fff001febda = t700;
    *(uint8_t*)0x7fff001febd9 = t701;
    *(uint64_t*)0x7fff001febd8 = v11810;

    // 0x14255d935: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d93b: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d976: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v11977;

    // 0x14255d998: mov dword ptr [rbp - 0x1e8], edi
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x14255d99e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255d9a3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255d9ad: mov dword ptr [rbp - 0x254], eax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x14255da18: mov dword ptr [rbp - 0x25c], ebx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x14255da1e: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255da24: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255da32: mov dword ptr [rbp - 0x258], edx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x14255da5a: mov dword ptr [rbp - 0x1b8], r14d
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x14255daa5: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fedb0 = v12421;

    // 0x14255daca: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fedd9 = 0x0;

    // 0x14255dacd: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dad2: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dae6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12539;

    // 0x14255db07: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec30 = v12529;

    // 0x14255db41: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x14255db44: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255db4a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255db58: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12710;

    // 0x14255db7d: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11999;

    // 0x14255db96: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec48 = v12785;

    // 0x14255dbe3: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001feddd = 0x0;

    // 0x14255dbe6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dbec: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dbfa: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed08 = v12945;

    // 0x14255dc22: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001febf0 = v12974;

    // 0x14255dc71: mov qword ptr [rbp - 0x1e0], r14
    *(uint64_t*)0x7fff001fec00 = v13088;

    // 0x14255dc88: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dc8f: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001febe8 = v13127;

    // 0x14255dc9f: mov qword ptr [rbp - 0x1a0], r12
    *(uint64_t*)0x7fff001fec40 = v13149;

    // 0x14255dcb0: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dcb6: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dcbf: mov qword ptr [rbp - 0x1a8], r9
    *(uint64_t*)0x7fff001fec38 = v13224;

    // 0x14255dcd1: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13259;

    // 0x14255dcfc: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001fec50 = v13322;

    // 0x14255dd1c: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fedda = 0x0;

    // 0x14255dd1f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dd23: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255dd2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13424;

    // 0x14255dd8d: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001fec58 = v13542;

    // 0x14255ddc8: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14255ddd7: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x14255ddda: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dde1: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255ddef: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed18 = v13716;

    // 0x14255de42: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fec60 = v13821;

    // 0x14255de70: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001feddb = 0x0;

    // 0x14255de74: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255de7b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255de89: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13941;

    // 0x14255df01: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fec68 = v14083;

    // 0x14255df2d: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v14139;

    // 0x14255df34: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255df3b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255df49: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v14197;

    // 0x14255df54: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v14210;

    // 0x14255dfd2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255dfd8: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint64_t*)0x7fff001fec08 = v14370;

    // 0x14255e01a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e020: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec10 = v14458;

    // 0x14255e05f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e065: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fec70 = v14544;

    // 0x14255e07e: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e085: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255e095: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fedb8 = v14638;

    // 0x14255e0b6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14684;

    // 0x14255e13e: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001feddf = 0x0;

    // 0x14255e142: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e149: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255e157: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fecb8 = v14942;

    // 0x14255e1f7: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v15106;

    // 0x14255e230: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e239: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14255e244: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fed78 = v15239;

    // 0x14255e2c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e315: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e362: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e3a4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e3e4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e426: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e465: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255e53f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fec77 = 0xaf;
    *(uint8_t*)0x7fff001fec76 = 0xd5;
    *(uint8_t*)0x7fff001fec75 = 0x36;
    *(uint8_t*)0x7fff001fec74 = 0x61;
    *(uint8_t*)0x7fff001fec73 = 0x25;
    *(uint8_t*)0x7fff001fec72 = 0x3f;
    *(uint8_t*)0x7fff001fec71 = 0x30;
    *(uint64_t*)0x7fff001fec70 = v16059;

    // 0x14255e54c: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x53f3000;

    // 0x14255e565: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ea9b309;

    // 0x14255e596: cmp r10, rax
    *(bytes<0>*)<sym> = t736;

    // 0x14255e59c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16212;

    // 0x14255e662: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001feda8 = v16413;

    // 0x14255e66a: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v16426;

    // 0x14255e671: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001febe7 = 0xaf;
    *(uint8_t*)0x7fff001febe6 = 0xd5;
    *(uint8_t*)0x7fff001febe5 = 0x36;
    *(uint8_t*)0x7fff001febe4 = 0x61;
    *(uint8_t*)0x7fff001febe3 = 0x25;
    *(uint8_t*)0x7fff001febe2 = 0x3f;
    *(uint8_t*)0x7fff001febe1 = 0x30;
    *(uint64_t*)0x7fff001febe0 = v16188;

    // 0x14255e683: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001febef = t737;
    *(uint8_t*)0x7fff001febee = t738;
    *(uint8_t*)0x7fff001febed = t739;
    *(uint8_t*)0x7fff001febec = t740;
    *(uint8_t*)0x7fff001febeb = t741;
    *(uint8_t*)0x7fff001febea = t742;
    *(uint8_t*)0x7fff001febe9 = t743;
    *(uint64_t*)0x7fff001febe8 = v16458;

    // 0x14255e6c2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecaf = t744;
    *(uint8_t*)0x7fff001fecae = t745;
    *(uint8_t*)0x7fff001fecad = t746;
    *(uint8_t*)0x7fff001fecac = t747;
    *(uint8_t*)0x7fff001fecab = t748;
    *(uint8_t*)0x7fff001fecaa = t749;
    *(uint8_t*)0x7fff001feca9 = t750;
    *(uint64_t*)0x7fff001feca8 = v16509;

    // 0x14255e755: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001febf7 = t751;
    *(uint8_t*)0x7fff001febf6 = t752;
    *(uint8_t*)0x7fff001febf5 = t753;
    *(uint8_t*)0x7fff001febf4 = t754;
    *(uint8_t*)0x7fff001febf3 = t755;
    *(uint8_t*)0x7fff001febf2 = t756;
    *(uint8_t*)0x7fff001febf1 = t757;
    *(uint64_t*)0x7fff001febf0 = v16667;

    // 0x14255e76d: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001febdf = t758;
    *(uint8_t*)0x7fff001febde = t759;
    *(uint8_t*)0x7fff001febdd = t760;
    *(uint8_t*)0x7fff001febdc = t761;
    *(uint8_t*)0x7fff001febdb = t762;
    *(uint8_t*)0x7fff001febda = t763;
    *(uint8_t*)0x7fff001febd9 = t764;
    *(uint64_t*)0x7fff001febd8 = v16688;

    // 0x14255e777: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec07 = t765;
    *(uint8_t*)0x7fff001fec06 = t766;
    *(uint8_t*)0x7fff001fec05 = t767;
    *(uint8_t*)0x7fff001fec04 = t768;
    *(uint8_t*)0x7fff001fec03 = t769;
    *(uint8_t*)0x7fff001fec02 = t770;
    *(uint8_t*)0x7fff001fec01 = t771;
    *(uint64_t*)0x7fff001fec00 = v16707;

    // 0x14255e7c6: cmp r9, rax
    *(bytes<0>*)<sym> = t772;

    // 0x14255e821: and edi, esi
    *(bytes<0>*)<sym> = t773;

    // 0x14255e82a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fedc7 = t774;
    *(uint8_t*)0x7fff001fedc6 = t775;
    *(uint8_t*)0x7fff001fedc5 = t776;
    *(uint8_t*)0x7fff001fedc4 = t777;
    *(uint8_t*)0x7fff001fedc3 = t778;
    *(uint8_t*)0x7fff001fedc2 = t779;
    *(uint8_t*)0x7fff001fedc1 = t780;
    *(uint64_t*)0x7fff001fedc0 = v16911;

    // 0x14255e83c: mov edx, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x14255e846: and edx, edi
    *(bytes<0>*)<sym> = t782;

    // 0x14255e848: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fecd7 = t783;
    *(uint8_t*)0x7fff001fecd6 = t784;
    *(uint8_t*)0x7fff001fecd5 = t785;
    *(uint8_t*)0x7fff001fecd4 = t786;
    *(uint8_t*)0x7fff001fecd3 = t787;
    *(uint8_t*)0x7fff001fecd2 = t788;
    *(uint8_t*)0x7fff001fecd1 = t789;
    *(uint64_t*)0x7fff001fecd0 = v16956;

    // 0x14255e860: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed47 = t790;
    *(uint8_t*)0x7fff001fed46 = t791;
    *(uint8_t*)0x7fff001fed45 = t792;
    *(uint8_t*)0x7fff001fed44 = t793;
    *(uint8_t*)0x7fff001fed43 = t794;
    *(uint8_t*)0x7fff001fed42 = t795;
    *(uint8_t*)0x7fff001fed41 = t796;
    *(uint64_t*)0x7fff001fed40 = v16984;

    // 0x14255e879: cmp rax, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x14255e87f: mov ebx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x14255e881: mov dword ptr [rbp - 0x1d8], edx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint32_t*)0x7fff001fec08 = t798;

    // 0x14255e8b9: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb0f = t799;
    *(uint8_t*)0x7fff001feb0e = t800;
    *(uint8_t*)0x7fff001feb0d = t801;
    *(uint8_t*)0x7fff001feb0c = t802;
    *(uint8_t*)0x7fff001feb0b = t803;
    *(uint8_t*)0x7fff001feb0a = t804;
    *(uint8_t*)0x7fff001feb09 = t805;
    *(uint64_t*)0x7fff001feb08 = v17006;

    // 0x14255e8cc: cmp rsi, rax
    *(bytes<0>*)<sym> = t806;

    // 0x14255e8d5: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v17125;

    // 0x14255e906: mov ebx, edi
    *(bytes<0>*)<sym> = t807;

    // 0x14255e923: cmp rsi, rax
    *(bytes<0>*)<sym> = t808;

    // 0x14255e929: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = t809;

    // 0x14255e940: mov qword ptr [rbp - 0x2d0], r14
    *(uint8_t*)0x7fff001feb17 = t810;
    *(uint8_t*)0x7fff001feb16 = t811;
    *(uint8_t*)0x7fff001feb15 = t812;
    *(uint8_t*)0x7fff001feb14 = t813;
    *(uint8_t*)0x7fff001feb13 = t814;
    *(uint8_t*)0x7fff001feb12 = t815;
    *(uint8_t*)0x7fff001feb11 = t816;
    *(uint64_t*)0x7fff001feb10 = v17256;

    // 0x14255e955: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed2f = t817;
    *(uint8_t*)0x7fff001fed2e = t818;
    *(uint8_t*)0x7fff001fed2d = t819;
    *(uint8_t*)0x7fff001fed2c = t820;
    *(uint8_t*)0x7fff001fed2b = t821;
    *(uint8_t*)0x7fff001fed2a = t822;
    *(uint8_t*)0x7fff001fed29 = t823;
    *(uint64_t*)0x7fff001fed28 = v17287;

    // 0x14255ea51: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec27 = 0xdb;
    *(uint8_t*)0x7fff001fec26 = 0xba;
    *(uint8_t*)0x7fff001fec25 = 0xd3;
    *(uint8_t*)0x7fff001fec24 = 0x43;
    *(uint8_t*)0x7fff001fec23 = 0xce;
    *(uint8_t*)0x7fff001fec22 = 0xaf;
    *(uint8_t*)0x7fff001fec21 = 0xc1;
    *(uint64_t*)0x7fff001fec20 = v17535;

    // 0x14255ea77: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec2f = 0x2c;
    *(uint8_t*)0x7fff001fec2e = 0xf1;
    *(uint8_t*)0x7fff001fec2d = 0xe3;
    *(uint8_t*)0x7fff001fec2c = 0xbf;
    *(uint8_t*)0x7fff001fec2b = 0x1f;
    *(uint8_t*)0x7fff001fec2a = 0x10;
    *(uint8_t*)0x7fff001fec29 = 0x1f;
    *(uint64_t*)0x7fff001fec28 = v17582;

    // 0x14255ea8c: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xb;
    *(uint8_t*)0x7fff001fec32 = 0x3c;
    *(uint8_t*)0x7fff001fec31 = 0x78;
    *(uint64_t*)0x7fff001fec30 = v17613;

    // 0x14255eb8b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec3f = 0xf;
    *(uint8_t*)0x7fff001fec3e = 0x1f;
    *(uint8_t*)0x7fff001fec3d = 0x87;
    *(uint8_t*)0x7fff001fec3c = 0xb0;
    *(uint8_t*)0x7fff001fec3b = 0x3e;
    *(uint8_t*)0x7fff001fec3a = 0xad;
    *(uint8_t*)0x7fff001fec39 = 0x51;
    *(uint64_t*)0x7fff001fec38 = v17945;

    // 0x14255eba0: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0xf;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0x87;
    *(uint64_t*)0x7fff001fec40 = v17976;

    // 0x14255ebbb: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec4f = 0x1c;
    *(uint8_t*)0x7fff001fec4e = 0xe9;
    *(uint8_t*)0x7fff001fec4d = 0x44;
    *(uint8_t*)0x7fff001fec4c = 0x49;
    *(uint8_t*)0x7fff001fec4b = 0xa5;
    *(uint8_t*)0x7fff001fec4a = 0xeb;
    *(uint8_t*)0x7fff001fec49 = 0xe9;
    *(uint64_t*)0x7fff001fec48 = v18005;

    // 0x14255ebd0: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0xe;
    *(uint8_t*)0x7fff001fec52 = 0x74;
    *(uint8_t*)0x7fff001fec51 = 0xa2;
    *(uint64_t*)0x7fff001fec50 = v18036;

    // 0x14255ebef: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001fed50 = v18065;

    // 0x14255ec19: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fed60 = v18114;

    // 0x14255ec2b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed20 = v18145;

    // 0x14255ec46: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fec5f = 0xe1;
    *(uint8_t*)0x7fff001fec5e = 0x66;
    *(uint8_t*)0x7fff001fec5d = 0x45;
    *(uint8_t*)0x7fff001fec5c = 0xca;
    *(uint8_t*)0x7fff001fec5b = 0x13;
    *(uint8_t*)0x7fff001fec5a = 0x18;
    *(uint8_t*)0x7fff001fec59 = 0x46;
    *(uint64_t*)0x7fff001fec58 = v18174;

    // 0x14255ec6f: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fec67 = 0xf4;
    *(uint8_t*)0x7fff001fec66 = 0x84;
    *(uint8_t*)0x7fff001fec65 = 0x48;
    *(uint8_t*)0x7fff001fec64 = 0x30;
    *(uint8_t*)0x7fff001fec63 = 0xf3;
    *(uint8_t*)0x7fff001fec62 = 0xd8;
    *(uint8_t*)0x7fff001fec61 = 0xcc;
    *(uint64_t*)0x7fff001fec60 = v18223;

    // 0x14255ec98: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fec6f = 0x3a;
    *(uint8_t*)0x7fff001fec6e = 0xc5;
    *(uint8_t*)0x7fff001fec6d = 0x62;
    *(uint8_t*)0x7fff001fec6c = 0x99;
    *(uint8_t*)0x7fff001fec6b = 0xa1;
    *(uint8_t*)0x7fff001fec6a = 0x6f;
    *(uint8_t*)0x7fff001fec69 = 0xe6;
    *(uint64_t*)0x7fff001fec68 = v18272;

    // 0x14255ece3: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fedb8 = v18359;

    // 0x14255ecf5: movzx eax, byte ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t824;
    *(bytes<0>*)<sym> = t825;

    // 0x14255ecf9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fed8f = t826;
    *(uint8_t*)0x7fff001fed8e = t827;
    *(uint8_t*)0x7fff001fed8d = t828;
    *(uint8_t*)0x7fff001fed8c = t829;
    *(uint8_t*)0x7fff001fed8b = t830;
    *(uint8_t*)0x7fff001fed8a = t831;
    *(uint8_t*)0x7fff001fed89 = t832;
    *(uint64_t*)0x7fff001fed88 = v18399;

    // 0x14255ed07: movzx eax, al
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x14255ed0a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001feda7 = t835;
    *(uint8_t*)0x7fff001feda6 = t836;
    *(uint8_t*)0x7fff001feda5 = t837;
    *(uint8_t*)0x7fff001feda4 = t838;
    *(uint8_t*)0x7fff001feda3 = t839;
    *(uint8_t*)0x7fff001feda2 = t840;
    *(uint8_t*)0x7fff001feda1 = t841;
    *(uint64_t*)0x7fff001feda0 = v18423;

    // 0x14255ed22: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fedb0 = v18445;

    // 0x14255ed5a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed2f = t842;
    *(uint8_t*)0x7fff001fed2e = t843;
    *(uint8_t*)0x7fff001fed2d = t844;
    *(uint8_t*)0x7fff001fed2c = t845;
    *(uint8_t*)0x7fff001fed2b = t846;
    *(uint8_t*)0x7fff001fed2a = t847;
    *(uint8_t*)0x7fff001fed29 = t848;
    *(uint64_t*)0x7fff001fed28 = v18500;

    // 0x14255ed6f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fecef = t849;
    *(uint8_t*)0x7fff001fecee = t850;
    *(uint8_t*)0x7fff001feced = t851;
    *(uint8_t*)0x7fff001fecec = t852;
    *(uint8_t*)0x7fff001feceb = t853;
    *(uint8_t*)0x7fff001fecea = t854;
    *(uint8_t*)0x7fff001fece9 = t855;
    *(uint64_t*)0x7fff001fece8 = v18524;

    // 0x14255ed7d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedc7 = t856;
    *(uint8_t*)0x7fff001fedc6 = t857;
    *(uint8_t*)0x7fff001fedc5 = t858;
    *(uint8_t*)0x7fff001fedc4 = t859;
    *(uint8_t*)0x7fff001fedc3 = t860;
    *(uint8_t*)0x7fff001fedc2 = t861;
    *(uint8_t*)0x7fff001fedc1 = t862;
    *(uint64_t*)0x7fff001fedc0 = v18543;

    // 0x14255ed91: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fed9f = t863;
    *(uint8_t*)0x7fff001fed9e = t864;
    *(uint8_t*)0x7fff001fed9d = t865;
    *(uint8_t*)0x7fff001fed9c = t866;
    *(uint8_t*)0x7fff001fed9b = t867;
    *(uint8_t*)0x7fff001fed9a = t868;
    *(uint8_t*)0x7fff001fed99 = t869;
    *(uint64_t*)0x7fff001fed98 = v18572;

    // 0x14255ee46: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed27 = 0x62;
    *(uint8_t*)0x7fff001fed26 = 0x89;
    *(uint8_t*)0x7fff001fed25 = 0xd4;
    *(uint8_t*)0x7fff001fed24 = 0xb9;
    *(uint8_t*)0x7fff001fed23 = 0x11;
    *(uint8_t*)0x7fff001fed22 = 0x7c;
    *(uint8_t*)0x7fff001fed21 = 0x1c;
    *(uint64_t*)0x7fff001fed20 = v18699;

    // 0x14255ee5a: and edx, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t870;

    // 0x14255ee60: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fed8f = t871;
    *(uint8_t*)0x7fff001fed8e = t872;
    *(uint8_t*)0x7fff001fed8d = t873;
    *(uint8_t*)0x7fff001fed8c = t874;
    *(uint8_t*)0x7fff001fed8b = t875;
    *(uint8_t*)0x7fff001fed8a = t876;
    *(uint8_t*)0x7fff001fed89 = t877;
    *(uint64_t*)0x7fff001fed88 = v18740;

    // 0x14255ee6c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fed9f = t878;
    *(uint8_t*)0x7fff001fed9e = t879;
    *(uint8_t*)0x7fff001fed9d = t880;
    *(uint8_t*)0x7fff001fed9c = t881;
    *(uint8_t*)0x7fff001fed9b = t882;
    *(uint8_t*)0x7fff001fed9a = t883;
    *(uint8_t*)0x7fff001fed99 = t884;
    *(uint64_t*)0x7fff001fed98 = v18760;

    // 0x14255ee77: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fedc7 = t885;
    *(uint8_t*)0x7fff001fedc6 = t886;
    *(uint8_t*)0x7fff001fedc5 = t887;
    *(uint8_t*)0x7fff001fedc4 = t888;
    *(uint8_t*)0x7fff001fedc3 = t889;
    *(uint8_t*)0x7fff001fedc2 = t890;
    *(uint8_t*)0x7fff001fedc1 = t891;
    *(uint64_t*)0x7fff001fedc0 = v18777;

    // 0x14255ef9e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fedb7 = t892;
    *(uint8_t*)0x7fff001fedb6 = t893;
    *(uint8_t*)0x7fff001fedb5 = t894;
    *(uint8_t*)0x7fff001fedb4 = t895;
    *(uint8_t*)0x7fff001fedb3 = t896;
    *(uint8_t*)0x7fff001fedb2 = t897;
    *(uint8_t*)0x7fff001fedb1 = t898;
    *(uint64_t*)0x7fff001fedb0 = v19070;

    // 0x14255efb4: mov ecx, edi
    *(bytes<0>*)<sym> = t899;

    // 0x14255efc3: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19130;

    // 0x14255efef: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fed57 = t900;
    *(uint8_t*)0x7fff001fed56 = t901;
    *(uint8_t*)0x7fff001fed55 = t902;
    *(uint8_t*)0x7fff001fed54 = t903;
    *(uint8_t*)0x7fff001fed53 = t904;
    *(uint8_t*)0x7fff001fed52 = t905;
    *(uint8_t*)0x7fff001fed51 = t906;
    *(uint64_t*)0x7fff001fed50 = v19059;

    // 0x14255f00a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fed97 = t907;
    *(uint8_t*)0x7fff001fed96 = t908;
    *(uint8_t*)0x7fff001fed95 = t909;
    *(uint8_t*)0x7fff001fed94 = t910;
    *(uint8_t*)0x7fff001fed93 = t911;
    *(uint8_t*)0x7fff001fed92 = t912;
    *(uint8_t*)0x7fff001fed91 = t913;
    *(uint64_t*)0x7fff001fed90 = v19210;

    // 0x14255f042: mov ecx, edi
    *(bytes<0>*)<sym> = t899;

    // 0x14255f046: movzx esi, cl
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x14255f078: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19327;

    // 0x14255f0ac: mov qword ptr [rbp - 0x238], r13
    *(uint8_t*)0x7fff001febaf = t916;
    *(uint8_t*)0x7fff001febae = t917;
    *(uint8_t*)0x7fff001febad = t918;
    *(uint8_t*)0x7fff001febac = t919;
    *(uint8_t*)0x7fff001febab = t920;
    *(uint8_t*)0x7fff001febaa = t921;
    *(uint8_t*)0x7fff001feba9 = t922;
    *(uint64_t*)0x7fff001feba8 = v19384;

    // 0x14255f0c6: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19412;

    // 0x14255f105: and eax, r13d
    *(bytes<0>*)<sym> = t923;

    // 0x14255f129: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed47 = t924;
    *(uint8_t*)0x7fff001fed46 = t925;
    *(uint8_t*)0x7fff001fed45 = t926;
    *(uint8_t*)0x7fff001fed44 = t927;
    *(uint8_t*)0x7fff001fed43 = t928;
    *(uint8_t*)0x7fff001fed42 = t929;
    *(uint8_t*)0x7fff001fed41 = t930;
    *(uint64_t*)0x7fff001fed40 = v19550;

    // 0x14255f130: and esi, 1
    *(bytes<0>*)<sym> = t931;

    // 0x14255f151: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fecdf = t932;
    *(uint8_t*)0x7fff001fecde = t933;
    *(uint8_t*)0x7fff001fecdd = t934;
    *(uint8_t*)0x7fff001fecdc = t935;
    *(uint8_t*)0x7fff001fecdb = t936;
    *(uint8_t*)0x7fff001fecda = t937;
    *(uint8_t*)0x7fff001fecd9 = t938;
    *(uint64_t*)0x7fff001fecd8 = v19528;

    // 0x14255f15e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19598;

    // 0x14255f169: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fec7f = t939;
    *(uint8_t*)0x7fff001fec7e = t940;
    *(uint8_t*)0x7fff001fec7d = t941;
    *(uint8_t*)0x7fff001fec7c = t942;
    *(uint8_t*)0x7fff001fec7b = t943;
    *(uint8_t*)0x7fff001fec7a = t944;
    *(uint8_t*)0x7fff001fec79 = t945;
    *(uint64_t*)0x7fff001fec78 = v19623;

    // 0x14255f173: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fed57 = t946;
    *(uint8_t*)0x7fff001fed56 = t947;
    *(uint8_t*)0x7fff001fed55 = t948;
    *(uint8_t*)0x7fff001fed54 = t949;
    *(uint8_t*)0x7fff001fed53 = t950;
    *(uint8_t*)0x7fff001fed52 = t951;
    *(uint8_t*)0x7fff001fed51 = t952;
    *(uint64_t*)0x7fff001fed50 = v19660;

    // 0x14255f1b3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fed9f = t953;
    *(uint8_t*)0x7fff001fed9e = t954;
    *(uint8_t*)0x7fff001fed9d = t955;
    *(uint8_t*)0x7fff001fed9c = t956;
    *(uint8_t*)0x7fff001fed9b = t957;
    *(uint8_t*)0x7fff001fed9a = t958;
    *(uint8_t*)0x7fff001fed99 = t959;
    *(uint64_t*)0x7fff001fed98 = v19722;

    // 0x14255f1c2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fece7 = t960;
    *(uint8_t*)0x7fff001fece6 = t961;
    *(uint8_t*)0x7fff001fece5 = t962;
    *(uint8_t*)0x7fff001fece4 = t963;
    *(uint8_t*)0x7fff001fece3 = t964;
    *(uint8_t*)0x7fff001fece2 = t965;
    *(uint8_t*)0x7fff001fece1 = t966;
    *(uint64_t*)0x7fff001fece0 = v19743;

    // 0x14255f297: cmp r9, rsi
    *(bytes<0>*)<sym> = t967;

    // 0x14255f29a: adc r8d, r10d
    *(bytes<0>*)<sym> = t968;

    // 0x14255f2c2: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001febc7 = t969;
    *(uint8_t*)0x7fff001febc6 = t970;
    *(uint8_t*)0x7fff001febc5 = t971;
    *(uint8_t*)0x7fff001febc4 = t972;
    *(uint8_t*)0x7fff001febc3 = t973;
    *(uint8_t*)0x7fff001febc2 = t974;
    *(uint8_t*)0x7fff001febc1 = t975;
    *(uint64_t*)0x7fff001febc0 = v20020;

    // 0x14255f2e9: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255f2f7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001feda8 = v20099;

    // 0x14255f2fb: cmp rsi, rax
    *(bytes<0>*)<sym> = v20065;

    // 0x14255f3c6: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001feb9f = t976;
    *(uint8_t*)0x7fff001feb9e = t977;
    *(uint8_t*)0x7fff001feb9d = t978;
    *(uint8_t*)0x7fff001feb9c = t979;
    *(uint8_t*)0x7fff001feb9b = t980;
    *(uint8_t*)0x7fff001feb9a = t981;
    *(uint8_t*)0x7fff001feb99 = t982;
    *(uint64_t*)0x7fff001feb98 = v20349;

    // 0x14255f437: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed4f = t983;
    *(uint8_t*)0x7fff001fed4e = t984;
    *(uint8_t*)0x7fff001fed4d = t985;
    *(uint8_t*)0x7fff001fed4c = t986;
    *(uint8_t*)0x7fff001fed4b = t987;
    *(uint8_t*)0x7fff001fed4a = t988;
    *(uint8_t*)0x7fff001fed49 = t989;
    *(uint64_t*)0x7fff001fed48 = v20479;

    // 0x14255f449: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedaf = t990;
    *(uint8_t*)0x7fff001fedae = t991;
    *(uint8_t*)0x7fff001fedad = t992;
    *(uint8_t*)0x7fff001fedac = t993;
    *(uint8_t*)0x7fff001fedab = t994;
    *(uint8_t*)0x7fff001fedaa = t995;
    *(uint8_t*)0x7fff001feda9 = t996;
    *(uint64_t*)0x7fff001feda8 = v20500;

    // 0x14255f551: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20816;

    // 0x14255f665: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v21129;

    // 0x14255f718: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fed90 = 0x7;

    // 0x14255f77d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21452;

    // 0x14255f889: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v21765;

    // 0x14255f9a6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22088;

    // 0x14255fab0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22407;

    // 0x14255fbb9: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v22714;

    // 0x14255fcc5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23040;

    // 0x14255fd6b: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint32_t*)0x7fff001fed10 = 0x1ff;

    // 0x14255fdd5: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14255fed7: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;
```
