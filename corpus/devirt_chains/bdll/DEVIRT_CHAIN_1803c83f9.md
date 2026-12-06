# Devirtualized pseudocode — chain bdll_1803c83f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c83f9` |
| seed | `0xc4da02f559c09281` |
| insns_emulated | `2019` |
| expected_insns | `2478` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1832 |
| raw mem_writes | 1803 |
| stmts after lifting | 3635 |
| constant-only writes before fold | 1678 |
| constant-only writes after fold  | 1678 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 1256 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x4
   r13 = 0x0
   rsp = 0x7fff001feee0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2863)
    t2 = zext<?>(v2866)
    t3 = zext<?>(v2874)
    t4 = zext<?>(v2877)
    t5 = (v2885 >> 0x16)
    t6 = zext<?>(v2894)
    t7 = zext<?>(v2897)
    t8 = zext<?>(v2913)
    t9 = zext<?>(v2922)
   t10 = (v2914 << 0x16)
   t11 = (v2878 | v2930)
   t12 = (v2944 >> 0x2c)
   t13 = zext<?>(v2961)
   t14 = (v2962 << 0x2c)
   t15 = (v2977 & v2937)
   t16 = (v2979 | v2970)
   t17 = concat(extract<63:8>(v2970), 0x1)
   t18 = (v3055 - v2986)
   t19 = (v3304 ^ v3302)
   t20 = (v3306 * v3302)
   t21 = (v3317 >> 0x3c)
   t22 = (v3326 >> 0x20)
   t23 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t24 = (v3335 ^ v3313)
   t25 = (v3361 * v3302)
   t26 = (v3374 ^ v3372)
   t27 = (v3376 * v3372)
   t28 = (v3387 >> 0x3c)
   t29 = (v3396 >> 0x20)
   t30 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
   t31 = (v3405 ^ v3383)
   t32 = (v3412 * v3372)
   t33 = (v3368 ^ v3419)
   t34 = (v3430 + v3423)
   t35 = (v3442 ^ v3440)
   t36 = (v3444 * v3440)
   t37 = (v3455 >> 0x3c)
   t38 = (v3464 >> 0x20)
   t39 = (v3466 >> (zext<64>(extract<7:0>(v3457)) & 0x3f))
   t40 = (v3473 ^ v3451)
   t41 = (v3480 * v3440)
   t42 = (v3487 ^ v3419)
   t43 = (v3500 ^ v3498)
   t44 = (v3502 * v3498)
   t45 = (v3513 >> 0x3c)
   t46 = (v3522 >> 0x20)
   t47 = (v3524 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t48 = (v3538 ^ v3491)
   t49 = (v3531 ^ v3509)
   t50 = (v3547 * v3498)
   t51 = (v3554 ^ v3419)
   t52 = (v3565 ^ v3558)
   t53 = (v3567 | v3540)
   t54 = concat(0x0, ((v3586 == 1) ? 0x1 : 0x0))
   t55 = (v3095 ^ v3590)
   t56 = (v3592 * v3590)
   t57 = (v3603 >> 0x3c)
   t58 = (v3612 >> 0x20)
   t59 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t60 = (v3621 ^ v3599)
   t61 = (v3628 * v3590)
   t62 = (v3635 ^ v3419)
   t63 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3709)
   t65 = (v3710 * v3432)
   t66 = (v3912 - v3717)
   t67 = (v3922 + v3717)
   t68 = (v4141 - v4133)
   t69 = (v4151 + v4143)
   t70 = (v4384 - v4173)
   t71 = (v4586 - v4394)
   t72 = (v4588 - v4409)
   t73 = (v4617 + v4609)
   t74 = (v4665 ^ v4663)
   t75 = (v4667 * v4663)
   t76 = (v4678 >> 0x3c)
   t77 = (v4687 >> 0x20)
   t78 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t79 = (v4696 ^ v4674)
   t80 = (v4712 ^ v4710)
   t81 = (v4714 * v4710)
   t82 = (v4725 >> 0x3c)
   t83 = (v4734 >> 0x20)
   t84 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t85 = (v4703 * v4663)
   t86 = (v4743 ^ v4721)
   t87 = (v4754 * v4710)
   t88 = (v4761 ^ v4750)
   t89 = (v4774 ^ v4772)
   t90 = (v4776 * v4772)
   t91 = (v4787 >> 0x3c)
   t92 = (v4796 >> 0x20)
   t93 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t94 = (v4812 ^ v4765)
   t95 = (v4805 ^ v4783)
   t96 = (v4821 * v4772)
   t97 = (v4828 ^ v4750)
   t98 = (v4839 ^ v4832)
   t99 = (v4841 | v4814)
  t100 = (v4857 ^ v4855)
  t101 = (v4859 * v4855)
  t102 = (v4870 >> 0x3c)
  t103 = (v4879 >> 0x20)
  t104 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
  t105 = (v4888 ^ v4866)
  t106 = (v4895 * v4855)
  t107 = (v4902 ^ v4750)
  t108 = (v4913 ^ v4906)
  t109 = (v4931 + v4596)
  t110 = (v4941 - v4933)
  t111 = (v4915 | v4848)
  t112 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
  t113 = (v2818 ^ v4984)
  t114 = (v4986 * v4984)
  t115 = (v4997 >> 0x3c)
  t116 = (v5006 >> 0x20)
  t117 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
  t118 = zext<?>(v5039)
  t119 = (v5015 ^ v4993)
  t120 = (v5047 * v4984)
  t121 = (v5054 ^ v4750)
  t122 = (v5065 - v4394)
  t123 = (v5067 - v4409)
  t124 = (v5083 - v4964)
  t125 = (v5099 + v5091)
  t126 = (v4933 + v2805)
  t127 = (v5109 + v4964)
  t128 = (v5125 + v5117)
  t129 = (v5101 * v5040)
  t130 = (v5127 + v5135)
  t131 = (v5182 - v5184)
  t132 = (v5186 + v5173)
  t133 = (v5202 + v5194)
  t134 = (v5220 - v5184)
  t135 = (v5224 - v5214)
  t136 = (v5240 + v5232)
  t137 = (v5184 + v5256)
  t138 = (v5040 | v4951)
  t139 = (v5299 | v5292)
  t140 = -(v5256)
  t141 = (v5308 * v5301)
  t142 = (v5316 + v5264)
  t143 = (v5339 - v5332)
  t144 = (v5349 + v5341)
  t145 = concat(extract<63:8>(v5320), 0x1)
  t146 = concat(extract<63:8>(v5320), 0x0)
  t147 = (v5351 * v5448)
  t148 = (v5424 + v5455)
  t149 = (v5478 - v5392)
  t150 = (v5480 * v5448)
  t151 = (v5488 + v5392)
  t152 = (v5511 - v5513)
  t153 = (v5301 | v5212)
  t154 = (v5530 * v5515)
  t155 = (v5539 + v5513)
  t156 = (v5566 * v5448)
  t157 = (v5597 * v5448)
  t158 = (v5603 + v5599)
  t159 = (v5605 * v5613)
  t160 = (v5676 - v5674)
  t161 = (v5678 + v5667)
  t162 = (v5686 - v5694)
  t163 = (v5704 + v5696)
  t164 = (v5714 + v5694)
  t165 = (v5726 - v5718)
  t166 = (v5058 - v5718)
  t167 = (v5740 - v5736)
  t168 = (v5756 + v5748)
  t169 = (v5758 * v5040)
  t170 = (v5718 + v5674)
  t171 = (v5770 + v5736)
  t172 = (v5786 + v5778)
  t173 = (v5788 + v5766)
  t174 = (v5968 * v5272)
  t175 = (v6004 + v5976)
  t176 = (v6020 + v6012)
  t177 = (v6022 + v5150)
  t178 = concat(0x0, (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0))
  t179 = (v6184 ^ v6127)
  t180 = (v6186 + v6165)
  t181 = (v6201 + v6193)
  t182 = (v6211 ^ v6127)
  t183 = (v6125 + v6213)
  t184 = -(v6220)
  t185 = (v6228 + v6063)
  t186 = (v6236 + 0xfffffffffffffed8)
  t187 = (v6252 + v6244)
  t188 = (v6203 * v6148)
  t189 = (v6213 + v6780)
  t190 = (v6790 + v6782)
  t191 = (v6792 + v6834)
  t192 = (v6838 * v6846)
  t193 = concat(0x0, (((~(v6888) & ~(v6892)) == 1) ? 0x1 : 0x0))
  t194 = (v6898 ^ v6127)
  t195 = (v6900 + v6780)
  t196 = (v6915 + v6907)
  t197 = (v6917 * v6896)
  t198 = (v6957 - v6925)
  t199 = (v6959 - v6940)
  t200 = (v6940 + v6925)
  t201 = (v6967 * v6846)
  t202 = zext<?>(v6991)
  t203 = zext<?>(v6996)
  t204 = (v7004 >> 0x1c)
  t205 = concat(0x0, ((v7024 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7032)
  t207 = (v7041 << 0x1c)
  t208 = (v6997 | v7043)
  t209 = (v7057 >> 0x38)
  t210 = concat(extract<63:8>(v7033), ((v7071 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((v7024 == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((v7024 == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7059)))
  t213 = zext<?>(v7091)
  t214 = (v7092 << 0x38)
  t215 = (v7050 & v7101)
  t216 = (v7103 - v6925)
  t217 = (v7110 + v7094)
  t218 = (v7118 * v6944)
  t219 = (v7126 + v6925)
  t220 = (v7151 - v7130)
  t221 = (v7198 * v6846)
  t222 = concat(0x7fff001fec, ((v6867 == 1) ? 0x1 : 0x0))
  t223 = concat(0x7fff001fec, (((v6867 == 1) ? 0x1 : 0x0) | (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0)))
  t224 = zext<?>(v7973)
  t225 = (v7953 * v7974)
  t226 = (v7993 ^ v7995)
  t227 = (v7997 + v6165)
  t228 = (v8012 + v8004)
  t229 = (v8081 ^ v7995)
  t230 = (v8090 + v8083)
  t231 = (v8092 & v6086)
  t232 = (v8014 * v7961)
  t233 = (v8146 ^ v8142)
  t234 = (v8148 * v8142)
  t235 = (v8159 >> 0x3c)
  t236 = (v8168 >> 0x20)
  t237 = (v8170 >> (zext<64>(extract<7:0>(v8161)) & 0x3f))
  t238 = (v8177 ^ v8155)
  t239 = (v8193 ^ v8191)
  t240 = (v8197 * v8191)
  t241 = (v8208 >> 0x3c)
  t242 = (v8217 >> 0x20)
  t243 = (v8219 >> (zext<64>(extract<7:0>(v8210)) & 0x3f))
  t244 = (v8184 * v8142)
  t245 = (v8226 ^ v8204)
  t246 = (v8237 * v8191)
  t247 = (v8244 ^ v8233)
  t248 = (v8257 ^ v8255)
  t249 = (v8259 * v8255)
  t250 = (v8270 >> 0x3c)
  t251 = (v8279 >> 0x20)
  t252 = (v8281 >> (zext<64>(extract<7:0>(v8272)) & 0x3f))
  t253 = (v8295 + v8248)
  t254 = (v8288 ^ v8266)
  t255 = (v8305 * v8255)
  t256 = (v8312 ^ v8233)
  t257 = (v8323 ^ v8316)
  t258 = (v8334 ^ v8332)
  t259 = (v8336 * v8332)
  t260 = (v8347 >> 0x3c)
  t261 = (v8356 >> 0x20)
  t262 = (v8358 >> (zext<64>(extract<7:0>(v8349)) & 0x3f))
  t263 = (v8365 ^ v8343)
  t264 = (v8372 * v8332)
  t265 = (v8379 ^ v8233)
  t266 = (v8390 ^ v8383)
  t267 = (v8392 | v8325)
  t268 = concat(0x0, ((v8411 == 1) ? 0x1 : 0x0))
  t269 = (v8428 ^ v8426)
  t270 = (v8430 * v8426)
  t271 = (v8441 >> 0x3c)
  t272 = (v8450 >> 0x20)
  t273 = (v8452 >> (zext<64>(extract<7:0>(v8443)) & 0x3f))
  t274 = (v8459 ^ v8437)
  t275 = (v8466 * v8426)
  t276 = (v8473 ^ v8233)
  t277 = (v8484 ^ v8477)
  t278 = concat(0x0, ((v8491 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v8508)
  t280 = (v8297 * v8516)
  t281 = (v8920 - v8718)
  t282 = (v8930 + v8922)
  t283 = zext<?>(v9010)
  t284 = zext<?>(v9015)
  t285 = (v9034 - v8944)
  t286 = (v9036 * v9016)
  t287 = (v8944 + v9044)
  t288 = (v9003 - v9048)
  t289 = (v9100 + v9050)
  t290 = zext<?>(v9340)
  t291 = zext<?>(v9348)
  t292 = zext<?>(v9400)
  t293 = (v9102 * v9408)
  t294 = zext<?>(v9572)
  t295 = concat(extract<63:8>(v9573), ((((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9575)))
  t296 = concat(0x0, (0x1 & (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0)))
  t297 = zext<?>(v9594)
  t298 = zext<?>(v9609)
  t299 = (v9595 | v9610)
  t300 = (v9048 + v9566)
  t301 = (v9649 - v9641)
  t302 = (v9651 * v9623)
  t303 = (v9829 - v8944)
  t304 = (v9831 - v9044)
  t305 = (v9839 - v9566)
  t306 = (v9847 - v9659)
  t307 = (v9863 + v9855)
  t308 = (v9641 + v6073)
  t309 = (v9873 + v9659)
  t310 = (v9889 + v9881)
  t311 = zext<?>(v9933)
  t312 = concat(extract<63:8>(v9934), (extract<7:0>(v9575) ^ 0xfd))
  t313 = concat(extract<63:8>(v9934), ((extract<7:0>(v9575) ^ 0xfd) + 0x54))
  t314 = -(v9971)
  t315 = (v9973 * v9610)
  t316 = (v9985 >> (zext<64>(((extract<7:0>(v9575) ^ 0xfd) + 0x54)) & 0x3f))
  t317 = (v9987 - v9971)
  t318 = (v10005 - v9981)
  t319 = (v10013 * v9595)
  t320 = (v10021 + v9981)
  t321 = (v10025 + v9971)
  t322 = -(v10025)
  t323 = (v10059 ^ v10055)
  t324 = (v10061 * v10055)
  t325 = (v10072 >> 0x3c)
  t326 = (v10081 >> 0x20)
  t327 = (v10083 >> (zext<64>(extract<7:0>(v10074)) & 0x3f))
  t328 = (v10057 ^ v10097)
  t329 = (v10099 * v10097)
  t330 = (v10110 >> 0x3c)
  t331 = (v10119 >> 0x20)
  t332 = (v10121 >> (zext<64>(extract<7:0>(v10112)) & 0x3f))
  t333 = (v10090 ^ v10068)
  t334 = (v10135 * v10055)
  t335 = (v10128 ^ v10106)
  t336 = (v10146 * v10097)
  t337 = (v10153 ^ v10142)
  t338 = (v10164 ^ v10157)
  t339 = (v10173 - v10166)
  t340 = (v10183 + v10175)
  t341 = (v10200 | v8406)
  t342 = concat(0x0, ((v10207 == 0) ? 0x1 : 0x0))
  t343 = (v10218 * v10185)
  t344 = (v10224 ^ v9575)
  t345 = (v10166 + v10220)
  t346 = (v10226 - v10233)
  t347 = (v10289 + v10241)
  t348 = (v10291 * v10366)
  t349 = (v10233 + v10368)
  t350 = (v10374 - v10381)
  t351 = (v10391 + v10383)
  t352 = (v10401 ^ v9575)
  t353 = (v10403 - v10233)
  t354 = (v10393 * v9401)
  t355 = (v10410 - v10368)
  t356 = (v10422 - v10418)
  t357 = (v10438 + v10430)
  t358 = (v10368 + v10220)
  t359 = (v10185 - v10448)
  t360 = (v10456 - v10418)
  t361 = (v10418 + v10381)
  t362 = (v10440 * v9623)
  t363 = (v10464 - v10480)
  t364 = (v10472 + v10480)
  t365 = (v10500 + v10492)
  t366 = (v10522 - v6262)
  t367 = (v10598 ^ v10157)
  t368 = (v10607 - v10600)
  t369 = (v10617 + v10609)
  t370 = (v10638 * v10619)
  t371 = (v10655 ^ v9575)
  t372 = (v10600 + v10640)
  t373 = (v10657 - v10666)
  t374 = (v10693 + v10674)
  t375 = (v10695 * v10366)
  t376 = (v10666 + v10705)
  t377 = (v10722 - v10729)
  t378 = (v10750 + v10742)
  t379 = (v10211 * v10773)
  t380 = -(v10792)
  t381 = (v10810 * v10703)
  t382 = (v10824 + v10818)
  t383 = (v10818 + v10792)
  t384 = (v10866 ^ v10664)
  t385 = (v10868 + v6331)
  t386 = (v10937 - v10883)
  t387 = (v10970 * v10978)
  t388 = (v10984 + v10980)
  t389 = (v11050 - v11048)
  t390 = (v11052 + v11060)
  t391 = (v10752 * v11105)
  t392 = (v11062 * v11105)
  t393 = (v11097 * v11105)
  t394 = (v11105 | v11023)
  t395 = zext<?>(v11126)
  t396 = (v11127 | v11119)
  t397 = (v11134 * v10524)
  t398 = (v11147 - v11145)
  t399 = (v11149 - v11141)
  t400 = (v11157 * v11165)
  t401 = (v11167 + v11141)
  t402 = (v11145 + v11171)
  t403 = -(v11171)
  t404 = (v11222 ^ v6127)
  t405 = (v11224 - v10666)
  t406 = (v11231 - v11239)
  t407 = (v11241 - v11107)
  t408 = (v11257 + v11249)
  t409 = (v11239 + v10640)
  t410 = (v11275 - v11267)
  t411 = (v11277 - v11107)
  t412 = (v11107 + v10729)
  t413 = (v11259 * v11165)
  t414 = (v11285 - v11301)
  t415 = (v11293 + v11301)
  t416 = (v11323 + v11315)
  t417 = -(v11048)
  t418 = (v11358 - v11111)
  t419 = (v11366 * v9610)
  t420 = (v11378 - v11048)
  t421 = (v11380 - v11111)
  t422 = (v11388 - v11374)
  t423 = (v11396 * v9595)
  t424 = (v11410 - v10845)
  t425 = (v11420 + v11111)
  t426 = (v11412 - v11111)
  t427 = (v11422 + v11374)
  t428 = (v11430 - v11374)
  t429 = (v11438 + v11408)
  t430 = (v11446 - v11408)
  t431 = (v11495 - v11115)
  t432 = (v11541 * v11543)
  t433 = (v11543 + v11549)
  t434 = (v11557 * v11119)
  t435 = (v11549 - v11565)
  t436 = (v11601 + v11593)
  t437 = (v11603 * v11587)
  t438 = (v11521 * v11615)
  t439 = (v11622 + v11505)
  t440 = (v11698 - v11700)
  t441 = (v11702 + v9811)
  t442 = (v11726 + v11718)
  t443 = (v11744 + v11736)
  t444 = (v11779 + v11777)
  t445 = (v11789 + v11781)
  t446 = (v11593 - v11611)
  t447 = (v11826 + v11818)
  t448 = (v11545 + v11777)
  t449 = (v11848 + v11565)
  t450 = (v11856 + v11611)
  t451 = (v11864 + v9914)
  t452 = (v11882 + v11872)
  t453 = zext<?>(v12108)
  t454 = (v12115 * v12113)
  t455 = (v12121 >> 0x20)
  t456 = (v12130 >> 0x3c)
  t457 = (v12123 >> (zext<64>(extract<7:0>(v12132)) & 0x3f))
  t458 = (v12139 ^ v12117)
  t459 = (v12148 * v12113)
  t460 = (v12155 ^ v11942)
  t461 = (v12173 * v12159)
  t462 = (v12179 ^ v12175)
  t463 = (v12188 * v12159)
  t464 = (v12194 ^ v12190)
  t465 = (v12203 * v12159)
  t466 = (v12209 ^ v12205)
  t467 = (v12218 * v12159)
  t468 = zext<?>(v12231)
  t469 = (v12181 ^ v12232)
  t470 = (v12234 * v12196)
  t471 = (v12253 ^ v12245)
  t472 = zext<?>(v12271)
  t473 = (v12241 ^ v12272)
  t474 = (v12274 * v12196)
  t475 = (v12245 + v12211)
  t476 = (v12293 ^ v12285)
  t477 = zext<?>(v12311)
  t478 = (v12281 ^ v12312)
  t479 = (v12314 * v12196)
  t480 = (v12285 + v12211)
  t481 = (v12333 ^ v12325)
  t482 = zext<?>(v12351)
  t483 = (v12321 ^ v12352)
  t484 = (v12354 * v12196)
  t485 = (v12325 + v12211)
  t486 = (v12373 ^ v12365)
  t487 = (v12220 ^ v12146)
  t488 = zext<?>(v12407)
  t489 = (v12450 * v12159)
  t490 = (v12456 ^ v11942)
  t491 = (v12469 ^ v12452)
  t492 = (v12483 * v12159)
  t493 = (v12489 ^ v12485)
  t494 = (v12498 * v12159)
  t495 = (v12504 - v12500)
  t496 = (v12612 * v12610)
  t497 = (v12618 >> 0x20)
  t498 = (v12627 >> 0x3c)
  t499 = (v12620 >> (zext<64>(extract<7:0>(v12629)) & 0x3f))
  t500 = (v12636 ^ v12614)
  t501 = (v12643 * v12610)
  t502 = (v12650 ^ v12608)
  t503 = (v12661 * v12654)
  t504 = -(v12663)
  t505 = (v12679 * v12654)
  t506 = -(v12681)
  t507 = (v12697 * v12654)
  t508 = -(v12699)
  t509 = (v12715 * v12654)
  t510 = -(v12717)
  t511 = (v12733 * v12654)
  t512 = (v12739 ^ v12608)
  t513 = (v12741 ^ v12735)
  t514 = (v12755 * v12654)
  t515 = (v12761 - v12757)
  t516 = (v12825 * v12823)
  t517 = (v12831 >> 0x20)
  t518 = (v12840 >> 0x3c)
  t519 = (v12833 >> (zext<64>(extract<7:0>(v12842)) & 0x3f))
  t520 = (v12849 ^ v12827)
  t521 = (v12856 * v12823)
  t522 = (v12863 ^ v12748)
  t523 = (v12874 * v12867)
  t524 = (v12880 ^ v12876)
  t525 = (v12889 * v12867)
  t526 = (v12895 ^ v12891)
  t527 = (v12904 * v12867)
  t528 = (v12910 ^ v12906)
  t529 = extract<63:56>(v2059)
  t530 = extract<55:48>(v2059)
  t531 = extract<47:40>(v2059)
  t532 = extract<39:32>(v2059)
  t533 = extract<31:24>(v2059)
  t534 = extract<23:16>(v2059)
  t535 = extract<15:8>(v2059)
  t536 = extract<63:56>(v2050)
  t537 = extract<55:48>(v2050)
  t538 = extract<47:40>(v2050)
  t539 = extract<39:32>(v2050)
  t540 = extract<31:24>(v2050)
  t541 = extract<23:16>(v2050)
  t542 = extract<15:8>(v2050)
  t543 = extract<63:56>(v2056)
  t544 = extract<55:48>(v2056)
  t545 = extract<47:40>(v2056)
  t546 = extract<39:32>(v2056)
  t547 = extract<31:24>(v2056)
  t548 = extract<23:16>(v2056)
  t549 = extract<15:8>(v2056)
  t550 = extract<63:56>(v2048)
  t551 = extract<55:48>(v2048)
  t552 = extract<47:40>(v2048)
  t553 = extract<39:32>(v2048)
  t554 = extract<31:24>(v2048)
  t555 = extract<23:16>(v2048)
  t556 = extract<15:8>(v2048)
  t557 = extract<63:56>(v2049)
  t558 = extract<55:48>(v2049)
  t559 = extract<47:40>(v2049)
  t560 = extract<39:32>(v2049)
  t561 = extract<31:24>(v2049)
  t562 = extract<23:16>(v2049)
  t563 = extract<15:8>(v2049)
  t564 = extract<63:56>(v2055)
  t565 = extract<55:48>(v2055)
  t566 = extract<47:40>(v2055)
  t567 = extract<39:32>(v2055)
  t568 = extract<31:24>(v2055)
  t569 = extract<23:16>(v2055)
  t570 = extract<15:8>(v2055)
  t571 = extract<63:56>(v2054)
  t572 = extract<55:48>(v2054)
  t573 = extract<47:40>(v2054)
  t574 = extract<39:32>(v2054)
  t575 = extract<31:24>(v2054)
  t576 = extract<23:16>(v2054)
  t577 = extract<15:8>(v2054)
  t578 = extract<63:56>(v2051)
  t579 = extract<55:48>(v2051)
  t580 = extract<47:40>(v2051)
  t581 = extract<39:32>(v2051)
  t582 = extract<31:24>(v2051)
  t583 = extract<23:16>(v2051)
  t584 = extract<15:8>(v2051)
  t585 = extract<63:56>(v2247)
  t586 = extract<55:48>(v2247)
  t587 = extract<47:40>(v2247)
  t588 = extract<39:32>(v2247)
  t589 = extract<31:24>(v2247)
  t590 = extract<23:16>(v2247)
  t591 = extract<15:8>(v2247)
  t592 = extract<63:56>(v2058)
  t593 = extract<55:48>(v2058)
  t594 = extract<47:40>(v2058)
  t595 = extract<39:32>(v2058)
  t596 = extract<31:24>(v2058)
  t597 = extract<23:16>(v2058)
  t598 = extract<15:8>(v2058)
  t599 = extract<63:56>(v2053)
  t600 = extract<55:48>(v2053)
  t601 = extract<47:40>(v2053)
  t602 = extract<39:32>(v2053)
  t603 = extract<31:24>(v2053)
  t604 = extract<23:16>(v2053)
  t605 = extract<15:8>(v2053)
  t606 = extract<63:56>(v2057)
  t607 = extract<55:48>(v2057)
  t608 = extract<47:40>(v2057)
  t609 = extract<39:32>(v2057)
  t610 = extract<31:24>(v2057)
  t611 = extract<23:16>(v2057)
  t612 = extract<15:8>(v2057)
  t613 = extract<63:56>(v2820)
  t614 = extract<55:48>(v2820)
  t615 = extract<47:40>(v2820)
  t616 = extract<39:32>(v2820)
  t617 = extract<31:24>(v2820)
  t618 = extract<23:16>(v2820)
  t619 = extract<15:8>(v2820)
  t620 = extract<63:56>(v2846)
  t621 = extract<55:48>(v2846)
  t622 = extract<47:40>(v2846)
  t623 = extract<39:32>(v2846)
  t624 = extract<31:24>(v2846)
  t625 = extract<23:16>(v2846)
  t626 = extract<15:8>(v2846)
  t627 = extract<31:0>(v2818)
  t628 = (v2863 & 0x3fffff)
  t629 = extract<31:0>((0x50 + v2818))
  t630 = (v2874 & 0x3fffff)
  t631 = extract<31:0>(v2887)
  t632 = (v2894 & 0x3fffff)
  t633 = (v2877 - v2866)
  t634 = (extract<31:0>(v2887) + zext<?>(v2907))
  t635 = (0x3fffff & v2913)
  t636 = (v2922 - v2897)
  t637 = (extract<31:0>(v2946) + zext<?>(v2955))
  t638 = extract<63:56>(v3069)
  t639 = extract<55:48>(v3069)
  t640 = extract<47:40>(v3069)
  t641 = extract<39:32>(v3069)
  t642 = extract<31:24>(v3069)
  t643 = extract<23:16>(v3069)
  t644 = extract<15:8>(v3069)
  t645 = extract<63:56>(v3082)
  t646 = extract<55:48>(v3082)
  t647 = extract<47:40>(v3082)
  t648 = extract<39:32>(v3082)
  t649 = extract<31:24>(v3082)
  t650 = extract<23:16>(v3082)
  t651 = extract<15:8>(v3082)
  t652 = extract<63:56>(v3099)
  t653 = extract<55:48>(v3099)
  t654 = extract<47:40>(v3099)
  t655 = extract<39:32>(v3099)
  t656 = extract<31:24>(v3099)
  t657 = extract<23:16>(v3099)
  t658 = extract<15:8>(v3099)
  t659 = extract<63:56>(v3112)
  t660 = extract<55:48>(v3112)
  t661 = extract<47:40>(v3112)
  t662 = extract<39:32>(v3112)
  t663 = extract<31:24>(v3112)
  t664 = extract<23:16>(v3112)
  t665 = extract<15:8>(v3112)
  t666 = extract<63:56>(v3125)
  t667 = extract<55:48>(v3125)
  t668 = extract<47:40>(v3125)
  t669 = extract<39:32>(v3125)
  t670 = extract<31:24>(v3125)
  t671 = extract<23:16>(v3125)
  t672 = extract<15:8>(v3125)
  t673 = (v3639 - v3646)
  t674 = (extract<31:0>(v3665) & extract<31:0>(v3588))
  t675 = extract<63:56>(v4394)
  t676 = extract<55:48>(v4394)
  t677 = extract<47:40>(v4394)
  t678 = extract<39:32>(v4394)
  t679 = extract<31:24>(v4394)
  t680 = extract<23:16>(v4394)
  t681 = extract<15:8>(v4394)
  t682 = extract<63:56>(v5024)
  t683 = extract<55:48>(v5024)
  t684 = extract<47:40>(v5024)
  t685 = extract<39:32>(v5024)
  t686 = extract<31:24>(v5024)
  t687 = extract<23:16>(v5024)
  t688 = extract<15:8>(v5024)
  t689 = (0x1 & extract<31:0>(v4982))
  t690 = extract<63:56>(v5040)
  t691 = extract<55:48>(v5040)
  t692 = extract<47:40>(v5040)
  t693 = extract<39:32>(v5040)
  t694 = extract<31:24>(v5039)
  t695 = extract<23:16>(v5039)
  t696 = extract<15:8>(v5039)
  t697 = extract<63:56>(v5150)
  t698 = extract<55:48>(v5150)
  t699 = extract<47:40>(v5150)
  t700 = extract<39:32>(v5150)
  t701 = extract<31:24>(v5150)
  t702 = extract<23:16>(v5150)
  t703 = extract<15:8>(v5150)
  t704 = extract<63:56>(v5272)
  t705 = extract<55:48>(v5272)
  t706 = extract<47:40>(v5272)
  t707 = extract<39:32>(v5272)
  t708 = extract<31:24>(v5272)
  t709 = extract<23:16>(v5272)
  t710 = extract<15:8>(v5272)
  t711 = extract<63:56>(v5396)
  t712 = extract<55:48>(v5396)
  t713 = extract<47:40>(v5396)
  t714 = extract<39:32>(v5396)
  t715 = extract<31:24>(v5396)
  t716 = extract<23:16>(v5396)
  t717 = extract<15:8>(v5396)
  t718 = extract<63:56>(v5320)
  t719 = extract<55:48>(v5320)
  t720 = extract<47:40>(v5320)
  t721 = extract<39:32>(v5320)
  t722 = extract<31:24>(v5320)
  t723 = extract<23:16>(v5320)
  t724 = extract<15:8>(v5320)
  t725 = extract<63:56>(v5459)
  t726 = extract<55:48>(v5459)
  t727 = extract<47:40>(v5459)
  t728 = extract<39:32>(v5459)
  t729 = extract<31:24>(v5459)
  t730 = extract<23:16>(v5459)
  t731 = extract<15:8>(v5459)
  t732 = extract<63:56>(v5492)
  t733 = extract<55:48>(v5492)
  t734 = extract<47:40>(v5492)
  t735 = extract<39:32>(v5492)
  t736 = extract<31:24>(v5492)
  t737 = extract<23:16>(v5492)
  t738 = extract<15:8>(v5492)
  t739 = extract<63:56>(v5543)
  t740 = extract<55:48>(v5543)
  t741 = extract<47:40>(v5543)
  t742 = extract<39:32>(v5543)
  t743 = extract<31:24>(v5543)
  t744 = extract<23:16>(v5543)
  t745 = extract<15:8>(v5543)
  t746 = extract<63:56>(v5578)
  t747 = extract<55:48>(v5578)
  t748 = extract<47:40>(v5578)
  t749 = extract<39:32>(v5578)
  t750 = extract<31:24>(v5578)
  t751 = extract<23:16>(v5578)
  t752 = extract<15:8>(v5578)
  t753 = extract<63:56>(v5615)
  t754 = extract<55:48>(v5615)
  t755 = extract<47:40>(v5615)
  t756 = extract<39:32>(v5615)
  t757 = extract<31:24>(v5615)
  t758 = extract<23:16>(v5615)
  t759 = extract<15:8>(v5615)
  t760 = extract<63:56>(v5796)
  t761 = extract<55:48>(v5796)
  t762 = extract<47:40>(v5796)
  t763 = extract<39:32>(v5796)
  t764 = extract<31:24>(v5796)
  t765 = extract<23:16>(v5796)
  t766 = extract<15:8>(v5796)
  t767 = extract<63:56>(v6046)
  t768 = extract<55:48>(v6046)
  t769 = extract<47:40>(v6046)
  t770 = extract<39:32>(v6046)
  t771 = extract<31:24>(v6046)
  t772 = extract<23:16>(v6046)
  t773 = extract<15:8>(v6046)
  t774 = extract<63:56>(v6073)
  t775 = extract<55:48>(v6073)
  t776 = extract<47:40>(v6073)
  t777 = extract<39:32>(v6073)
  t778 = extract<31:24>(v6073)
  t779 = extract<23:16>(v6073)
  t780 = extract<15:8>(v6073)
  t781 = extract<63:56>(v6086)
  t782 = extract<55:48>(v6086)
  t783 = extract<47:40>(v6086)
  t784 = extract<39:32>(v6086)
  t785 = extract<31:24>(v6086)
  t786 = extract<23:16>(v6086)
  t787 = extract<15:8>(v6086)
  t788 = extract<63:56>(v6099)
  t789 = extract<55:48>(v6099)
  t790 = extract<47:40>(v6099)
  t791 = extract<39:32>(v6099)
  t792 = extract<31:24>(v6099)
  t793 = extract<23:16>(v6099)
  t794 = extract<15:8>(v6099)
  t795 = (v6127 - v6129)
  t796 = extract<63:56>(v6262)
  t797 = extract<55:48>(v6262)
  t798 = extract<47:40>(v6262)
  t799 = extract<39:32>(v6262)
  t800 = extract<31:24>(v6262)
  t801 = extract<23:16>(v6262)
  t802 = extract<15:8>(v6262)
  t803 = extract<63:56>(v6279)
  t804 = extract<55:48>(v6279)
  t805 = extract<47:40>(v6279)
  t806 = extract<39:32>(v6279)
  t807 = extract<31:24>(v6279)
  t808 = extract<23:16>(v6279)
  t809 = extract<15:8>(v6279)
  t810 = extract<63:56>(v6292)
  t811 = extract<55:48>(v6292)
  t812 = extract<47:40>(v6292)
  t813 = extract<39:32>(v6292)
  t814 = extract<31:24>(v6292)
  t815 = extract<23:16>(v6292)
  t816 = extract<15:8>(v6292)
  t817 = extract<63:56>(v6305)
  t818 = extract<55:48>(v6305)
  t819 = extract<47:40>(v6305)
  t820 = extract<39:32>(v6305)
  t821 = extract<31:24>(v6305)
  t822 = extract<23:16>(v6305)
  t823 = extract<15:8>(v6305)
  t824 = extract<63:56>(v6318)
  t825 = extract<55:48>(v6318)
  t826 = extract<47:40>(v6318)
  t827 = extract<39:32>(v6318)
  t828 = extract<31:24>(v6318)
  t829 = extract<23:16>(v6318)
  t830 = extract<15:8>(v6318)
  t831 = extract<63:56>(v6331)
  t832 = extract<55:48>(v6331)
  t833 = extract<47:40>(v6331)
  t834 = extract<39:32>(v6331)
  t835 = extract<31:24>(v6331)
  t836 = extract<23:16>(v6331)
  t837 = extract<15:8>(v6331)
  t838 = extract<63:56>(v6127)
  t839 = extract<55:48>(v6127)
  t840 = extract<47:40>(v6127)
  t841 = extract<39:32>(v6127)
  t842 = extract<31:24>(v6127)
  t843 = extract<23:16>(v6127)
  t844 = extract<15:8>(v6127)
  t845 = (v6127 - v6852)
  t846 = (v6127 - v6877)
  t847 = extract<31:0>((0x8 + v6989))
  t848 = (v6991 & 0xfffffff)
  t849 = (v6996 - 0x8)
  t850 = (extract<31:0>(v7008) + extract<31:0>(v7030))
  t851 = (v7032 & 0xfffffff)
  t852 = ((((v7024 == 1) ? 0x1 : 0x0) & ((v7071 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7059))
  t853 = zext<?>(v7090)
  t854 = (((v6867 == 1) ? 0x1 : 0x0) | (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0))
  t855 = zext<?>(v7972)
  t856 = extract<63:56>(v8119)
  t857 = extract<55:48>(v8119)
  t858 = extract<47:40>(v8119)
  t859 = extract<39:32>(v8119)
  t860 = extract<31:24>(v8119)
  t861 = extract<23:16>(v8119)
  t862 = extract<15:8>(v8119)
  t863 = extract<63:56>(v8406)
  t864 = extract<55:48>(v8406)
  t865 = extract<47:40>(v8406)
  t866 = extract<39:32>(v8406)
  t867 = extract<31:24>(v8406)
  t868 = extract<23:16>(v8406)
  t869 = extract<15:8>(v8406)
  t870 = extract<63:56>(v8486)
  t871 = extract<55:48>(v8486)
  t872 = extract<47:40>(v8486)
  t873 = extract<39:32>(v8486)
  t874 = extract<31:24>(v8486)
  t875 = extract<23:16>(v8486)
  t876 = extract<15:8>(v8486)
  t877 = (extract<31:0>(v8506) & extract<31:0>(v8424))
  t878 = extract<63:56>(v8509)
  t879 = extract<55:48>(v8509)
  t880 = extract<47:40>(v8509)
  t881 = extract<39:32>(v8509)
  t882 = extract<31:24>(v8508)
  t883 = extract<23:16>(v8508)
  t884 = extract<15:8>(v8508)
  t885 = extract<31:0>(v7995)
  t886 = (v9010 & extract<31:0>(v9013))
  t887 = extract<63:56>(v9016)
  t888 = extract<55:48>(v9016)
  t889 = extract<47:40>(v9016)
  t890 = extract<39:32>(v9016)
  t891 = extract<31:24>(v9015)
  t892 = extract<23:16>(v9015)
  t893 = extract<15:8>(v9015)
  t894 = (0x1 & extract<31:0>(v9013))
  t895 = (v9340 & 0x1)
  t896 = (v9348 & 0x1)
  t897 = extract<63:56>(v9401)
  t898 = extract<55:48>(v9401)
  t899 = extract<47:40>(v9401)
  t900 = extract<39:32>(v9401)
  t901 = extract<31:24>(v9400)
  t902 = extract<23:16>(v9400)
  t903 = extract<15:8>(v9400)
  t904 = extract<31:0>(v9570)
  t905 = (0x1 & (((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0))
  t906 = zext<?>(v9593)
  t907 = extract<63:56>(v9595)
  t908 = extract<55:48>(v9595)
  t909 = extract<47:40>(v9595)
  t910 = extract<39:32>(v9595)
  t911 = extract<31:24>(v9594)
  t912 = extract<23:16>(v9594)
  t913 = extract<15:8>(v9594)
  t914 = ((((~(v6140) & ~(v6144)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9575))
  t915 = zext<?>(v9608)
  t916 = extract<63:56>(v9610)
  t917 = extract<55:48>(v9610)
  t918 = extract<47:40>(v9610)
  t919 = extract<39:32>(v9610)
  t920 = extract<31:24>(v9609)
  t921 = extract<23:16>(v9609)
  t922 = extract<15:8>(v9609)
  t923 = extract<63:56>(v9623)
  t924 = extract<55:48>(v9623)
  t925 = extract<47:40>(v9623)
  t926 = extract<39:32>(v9623)
  t927 = extract<31:24>(v9623)
  t928 = extract<23:16>(v9623)
  t929 = extract<15:8>(v9623)
  t930 = extract<63:56>(v9914)
  t931 = extract<55:48>(v9914)
  t932 = extract<47:40>(v9914)
  t933 = extract<39:32>(v9914)
  t934 = extract<31:24>(v9914)
  t935 = extract<23:16>(v9914)
  t936 = extract<15:8>(v9914)
  t937 = extract<31:0>(v9575)
  t938 = extract<63:56>(v9987)
  t939 = extract<55:48>(v9987)
  t940 = extract<47:40>(v9987)
  t941 = extract<39:32>(v9987)
  t942 = extract<31:24>(v9987)
  t943 = extract<23:16>(v9987)
  t944 = extract<15:8>(v9987)
  t945 = extract<63:56>(v10524)
  t946 = extract<55:48>(v10524)
  t947 = extract<47:40>(v10524)
  t948 = extract<39:32>(v10524)
  t949 = extract<31:24>(v10524)
  t950 = extract<23:16>(v10524)
  t951 = extract<15:8>(v10524)
  t952 = extract<63:56>(v10561)
  t953 = extract<55:48>(v10561)
  t954 = extract<47:40>(v10561)
  t955 = extract<39:32>(v10561)
  t956 = extract<31:24>(v10561)
  t957 = extract<23:16>(v10561)
  t958 = extract<15:8>(v10561)
  t959 = extract<63:56>(v10047)
  t960 = extract<55:48>(v10047)
  t961 = extract<47:40>(v10047)
  t962 = extract<39:32>(v10047)
  t963 = extract<31:24>(v10047)
  t964 = extract<23:16>(v10047)
  t965 = extract<15:8>(v10047)
  t966 = extract<63:56>(v10514)
  t967 = extract<55:48>(v10514)
  t968 = extract<47:40>(v10514)
  t969 = extract<39:32>(v10514)
  t970 = extract<31:24>(v10514)
  t971 = extract<23:16>(v10514)
  t972 = extract<15:8>(v10514)
  t973 = extract<63:56>(v10619)
  t974 = extract<55:48>(v10619)
  t975 = extract<47:40>(v10619)
  t976 = extract<39:32>(v10619)
  t977 = extract<31:24>(v10619)
  t978 = extract<23:16>(v10619)
  t979 = extract<15:8>(v10619)
  t980 = extract<63:56>(v10640)
  t981 = extract<55:48>(v10640)
  t982 = extract<47:40>(v10640)
  t983 = extract<39:32>(v10640)
  t984 = extract<31:24>(v10640)
  t985 = extract<23:16>(v10640)
  t986 = extract<15:8>(v10640)
  t987 = extract<63:56>(v10666)
  t988 = extract<55:48>(v10666)
  t989 = extract<47:40>(v10666)
  t990 = extract<39:32>(v10666)
  t991 = extract<31:24>(v10666)
  t992 = extract<23:16>(v10666)
  t993 = extract<15:8>(v10666)
  t994 = extract<63:56>(v10705)
  t995 = extract<55:48>(v10705)
  t996 = extract<47:40>(v10705)
  t997 = extract<39:32>(v10705)
  t998 = extract<31:24>(v10705)
  t999 = extract<23:16>(v10705)
  t1000 = extract<15:8>(v10705)
  t1001 = extract<63:56>(v10729)
  t1002 = extract<55:48>(v10729)
  t1003 = extract<47:40>(v10729)
  t1004 = extract<39:32>(v10729)
  t1005 = extract<31:24>(v10729)
  t1006 = extract<23:16>(v10729)
  t1007 = extract<15:8>(v10729)
  t1008 = extract<63:56>(v10773)
  t1009 = extract<55:48>(v10773)
  t1010 = extract<47:40>(v10773)
  t1011 = extract<39:32>(v10773)
  t1012 = extract<31:24>(v10773)
  t1013 = extract<23:16>(v10773)
  t1014 = extract<15:8>(v10773)
  t1015 = extract<63:56>(v10826)
  t1016 = extract<55:48>(v10826)
  t1017 = extract<47:40>(v10826)
  t1018 = extract<39:32>(v10826)
  t1019 = extract<31:24>(v10826)
  t1020 = extract<23:16>(v10826)
  t1021 = extract<15:8>(v10826)
  t1022 = extract<63:56>(v10845)
  t1023 = extract<55:48>(v10845)
  t1024 = extract<47:40>(v10845)
  t1025 = extract<39:32>(v10845)
  t1026 = extract<31:24>(v10845)
  t1027 = extract<23:16>(v10845)
  t1028 = extract<15:8>(v10845)
  t1029 = extract<63:56>(v10875)
  t1030 = extract<55:48>(v10875)
  t1031 = extract<47:40>(v10875)
  t1032 = extract<39:32>(v10875)
  t1033 = extract<31:24>(v10875)
  t1034 = extract<23:16>(v10875)
  t1035 = extract<15:8>(v10875)
  t1036 = extract<63:56>(v10918)
  t1037 = extract<55:48>(v10918)
  t1038 = extract<47:40>(v10918)
  t1039 = extract<39:32>(v10918)
  t1040 = extract<31:24>(v10918)
  t1041 = extract<23:16>(v10918)
  t1042 = extract<15:8>(v10918)
  t1043 = (0x1 & v8508)
  t1044 = extract<63:56>(v11201)
  t1045 = extract<55:48>(v11201)
  t1046 = extract<47:40>(v11201)
  t1047 = extract<39:32>(v11201)
  t1048 = extract<31:24>(v11201)
  t1049 = extract<23:16>(v11201)
  t1050 = extract<15:8>(v11201)
  t1051 = extract<63:56>(v11337)
  t1052 = extract<55:48>(v11337)
  t1053 = extract<47:40>(v11337)
  t1054 = extract<39:32>(v11337)
  t1055 = extract<31:24>(v11337)
  t1056 = extract<23:16>(v11337)
  t1057 = extract<15:8>(v11337)
  t1058 = extract<63:56>(v11474)
  t1059 = extract<55:48>(v11474)
  t1060 = extract<47:40>(v11474)
  t1061 = extract<39:32>(v11474)
  t1062 = extract<31:24>(v11474)
  t1063 = extract<23:16>(v11474)
  t1064 = extract<15:8>(v11474)
  t1065 = extract<63:56>(v11626)
  t1066 = extract<55:48>(v11626)
  t1067 = extract<47:40>(v11626)
  t1068 = extract<39:32>(v11626)
  t1069 = extract<31:24>(v11626)
  t1070 = extract<23:16>(v11626)
  t1071 = extract<15:8>(v11626)
  t1072 = extract<63:56>(v11758)
  t1073 = extract<55:48>(v11758)
  t1074 = extract<47:40>(v11758)
  t1075 = extract<39:32>(v11758)
  t1076 = extract<31:24>(v11758)
  t1077 = extract<23:16>(v11758)
  t1078 = extract<15:8>(v11758)
  t1079 = extract<63:56>(v11799)
  t1080 = extract<55:48>(v11799)
  t1081 = extract<47:40>(v11799)
  t1082 = extract<39:32>(v11799)
  t1083 = extract<31:24>(v11799)
  t1084 = extract<23:16>(v11799)
  t1085 = extract<15:8>(v11799)
  t1086 = extract<63:56>(v11948)
  t1087 = extract<55:48>(v11948)
  t1088 = extract<47:40>(v11948)
  t1089 = extract<39:32>(v11948)
  t1090 = extract<31:24>(v11948)
  t1091 = extract<23:16>(v11948)
  t1092 = extract<15:8>(v11948)
  t1093 = extract<63:56>(v11952)
  t1094 = extract<55:48>(v11952)
  t1095 = extract<47:40>(v11952)
  t1096 = extract<39:32>(v11952)
  t1097 = extract<31:24>(v11952)
  t1098 = extract<23:16>(v11952)
  t1099 = extract<15:8>(v11952)
  t1100 = extract<63:56>(v11972)
  t1101 = extract<55:48>(v11972)
  t1102 = extract<47:40>(v11972)
  t1103 = extract<39:32>(v11972)
  t1104 = extract<31:24>(v11972)
  t1105 = extract<23:16>(v11972)
  t1106 = extract<15:8>(v11972)
  t1107 = extract<63:56>(v11968)
  t1108 = extract<55:48>(v11968)
  t1109 = extract<47:40>(v11968)
  t1110 = extract<39:32>(v11968)
  t1111 = extract<31:24>(v11968)
  t1112 = extract<23:16>(v11968)
  t1113 = extract<15:8>(v11968)
  t1114 = extract<63:56>(v11926)
  t1115 = extract<55:48>(v11926)
  t1116 = extract<47:40>(v11926)
  t1117 = extract<39:32>(v11926)
  t1118 = extract<31:24>(v11926)
  t1119 = extract<23:16>(v11926)
  t1120 = extract<15:8>(v11926)
  t1121 = extract<63:56>(v11982)
  t1122 = extract<55:48>(v11982)
  t1123 = extract<47:40>(v11982)
  t1124 = extract<39:32>(v11982)
  t1125 = extract<31:24>(v11982)
  t1126 = extract<23:16>(v11982)
  t1127 = extract<15:8>(v11982)
  t1128 = extract<63:56>(v11960)
  t1129 = extract<55:48>(v11960)
  t1130 = extract<47:40>(v11960)
  t1131 = extract<39:32>(v11960)
  t1132 = extract<31:24>(v11960)
  t1133 = extract<23:16>(v11960)
  t1134 = extract<15:8>(v11960)
  t1135 = extract<31:0>(v11932)
  t1136 = extract<31:24>(v11932)
  t1137 = extract<23:16>(v11932)
  t1138 = extract<15:8>(v11932)
  t1139 = extract<7:0>(v11932)
  t1140 = zext<?>(v12170)
  t1141 = (v12255 - v12146)
  t1142 = zext<?>(v12169)
  t1143 = (v12295 - v12146)
  t1144 = zext<?>(v12168)
  t1145 = (v12335 - v12146)
  t1146 = zext<?>(v12167)
  t1147 = (v12375 - v12146)
  t1148 = extract<31:0>(v12400)
  t1149 = extract<31:24>(v11954)
  t1150 = extract<23:16>(v11954)
  t1151 = extract<15:8>(v11954)
  t1152 = extract<7:0>(v11954)
  t1153 = extract<31:0>(v11954)
  t1154 = extract<63:56>(v11942)
  t1155 = extract<55:48>(v11942)
  t1156 = extract<47:40>(v11942)
  t1157 = extract<39:32>(v11942)
  t1158 = extract<31:24>(v11942)
  t1159 = extract<23:16>(v11942)
  t1160 = extract<15:8>(v11942)
  t1161 = extract<63:56>(v12361)
  t1162 = extract<55:48>(v12361)
  t1163 = extract<47:40>(v12361)
  t1164 = extract<39:32>(v12361)
  t1165 = extract<31:24>(v12361)
  t1166 = extract<23:16>(v12361)
  t1167 = extract<15:8>(v12361)
  t1168 = extract<63:56>(v12400)
  t1169 = extract<55:48>(v12400)
  t1170 = extract<47:40>(v12400)
  t1171 = extract<39:32>(v12400)
  t1172 = extract<31:24>(v12400)
  t1173 = extract<23:16>(v12400)
  t1174 = extract<15:8>(v12400)
  t1175 = extract<63:56>(v12159)
  t1176 = extract<55:48>(v12159)
  t1177 = extract<47:40>(v12159)
  t1178 = extract<39:32>(v12159)
  t1179 = extract<31:24>(v12159)
  t1180 = extract<23:16>(v12159)
  t1181 = extract<15:8>(v12159)
  t1182 = extract<63:56>(v12211)
  t1183 = extract<55:48>(v12211)
  t1184 = extract<47:40>(v12211)
  t1185 = extract<39:32>(v12211)
  t1186 = extract<31:24>(v12211)
  t1187 = extract<23:16>(v12211)
  t1188 = extract<15:8>(v12211)
  t1189 = extract<63:56>(v12111)
  t1190 = extract<55:48>(v12111)
  t1191 = extract<47:40>(v12111)
  t1192 = extract<39:32>(v12111)
  t1193 = extract<31:24>(v12111)
  t1194 = extract<23:16>(v12111)
  t1195 = extract<15:8>(v12111)
  t1196 = extract<63:56>(v12606)
  t1197 = extract<55:48>(v12606)
  t1198 = extract<47:40>(v12606)
  t1199 = extract<39:32>(v12606)
  t1200 = extract<31:24>(v12606)
  t1201 = extract<23:16>(v12606)
  t1202 = extract<15:8>(v12606)
  t1203 = extract<63:56>(v12608)
  t1204 = extract<55:48>(v12608)
  t1205 = extract<47:40>(v12608)
  t1206 = extract<39:32>(v12608)
  t1207 = extract<31:24>(v12608)
  t1208 = extract<23:16>(v12608)
  t1209 = extract<15:8>(v12608)
  t1210 = (v12897 & v12882)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180021b4d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810006e9: mov rbp, rsp
    rbp = v2783;

    // 0x1810006f3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810006fb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181000700: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181000709: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181000712: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18100071e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18100072b: mov edx, r15d
    rdx = t1;

    // 0x18100072e: and edx, ecx
    rdx = t2;

    // 0x181000730: lea eax, [r15 + 0x50]
    rax = t3;

    // 0x181000734: and eax, ecx
    rax = t4;

    // 0x181000736: mov rsi, r15
    rsi = v2818;

    // 0x181000739: shr rsi, 0x16
    rsi = t5;

    // 0x18100073d: mov edi, esi
    rdi = t6;

    // 0x18100073f: and edi, ecx
    rdi = t7;

    // 0x181000743: adc esi, 0
    rsi = t8;

    // 0x181000746: and ecx, esi
    rcx = t9;

    // 0x181000748: shl rsi, 0x16
    rsi = t10;

    // 0x18100074c: or rax, rsi
    rax = t11;

    // 0x18100074f: mov rdx, r15
    rdx = v2818;

    // 0x181000752: shr rdx, 0x2c
    rdx = t12;

    // 0x181000758: adc edx, 0
    rdx = t13;

    // 0x18100075b: shl rdx, 0x2c
    rdx = t14;

    // 0x181000769: and rsi, rax
    rsi = t15;

    // 0x18100076c: or rsi, rdx
    rsi = t16;

    // 0x18100077c: seta dl
    rdx = t17;

    // 0x1810007b3: mov r9, rdi
    r9 = v3053;

    // 0x1810007b6: sub r9, rsi
    r9 = t18;

    // 0x1810007b9: imul r9, rcx
    r9 = v3057;

    // 0x1810007bd: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810007cc: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810007db: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810007e3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810007eb: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1810007fa: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181000806: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x181000815: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181000821: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x181000841: mov rsi, rdi
    rsi = v3053;

    // 0x181000847: mov r9, rdi
    r9 = v3177;

    // 0x18100085a: imul r10, rcx
    r10 = v3197;

    // 0x181000885: sub rsi, r11
    rsi = v3175;

    // 0x181000888: mov r14, r11
    r14 = v3164;

    // 0x181000892: imul rsi, rcx
    rsi = v3263;

    // 0x181000896: imul r10, rcx
    r10 = v3255;

    // 0x18100089d: mov r11, r9
    r11 = v3292;

    // 0x1810008aa: mov r8, rdx
    r8 = v3095;

    // 0x1810008ad: xor r8, rdi
    r8 = t19;

    // 0x1810008b0: imul r8, rdi
    r8 = t20;

    // 0x1810008b4: mov rcx, r8
    rcx = v3313;

    // 0x1810008b7: shr rcx, 0x3c
    rcx = t21;

    // 0x1810008bb: mov r9, r8
    r9 = v3313;

    // 0x1810008be: shr r9, 0x20
    r9 = t22;

    // 0x1810008c2: shr r9, cl
    r9 = t23;

    // 0x1810008cf: xor r9, r8
    r9 = t24;

    // 0x1810008d2: imul r9, rdi
    r9 = t25;

    // 0x1810008e0: mov r10, rdx
    r10 = v3095;

    // 0x1810008e3: xor r10, rdi
    r10 = t26;

    // 0x1810008e6: imul r10, rdi
    r10 = t27;

    // 0x1810008ea: mov rcx, r10
    rcx = v3383;

    // 0x1810008ed: shr rcx, 0x3c
    rcx = t28;

    // 0x1810008f1: mov r8, r10
    r8 = v3383;

    // 0x1810008f4: shr r8, 0x20
    r8 = t29;

    // 0x1810008f8: shr r8, cl
    r8 = t30;

    // 0x1810008fb: xor r8, r10
    r8 = t31;

    // 0x1810008fe: imul r8, rdi
    r8 = t32;

    // 0x181000902: xor r9, r8
    r9 = t33;

    // 0x18100090f: add rdi, r9
    rdi = t34;

    // 0x18100091c: mov r11, rdx
    r11 = v3095;

    // 0x18100091f: xor r11, r10
    r11 = t35;

    // 0x181000922: imul r11, r10
    r11 = t36;

    // 0x181000926: mov rcx, r11
    rcx = v3451;

    // 0x181000929: shr rcx, 0x3c
    rcx = t37;

    // 0x18100092d: mov r9, r11
    r9 = v3451;

    // 0x181000930: shr r9, 0x20
    r9 = t38;

    // 0x181000934: shr r9, cl
    r9 = t39;

    // 0x181000937: xor r9, r11
    r9 = t40;

    // 0x18100093a: imul r9, r10
    r9 = t41;

    // 0x18100093e: xor r9, r8
    r9 = t42;

    // 0x18100094b: mov r11, rdx
    r11 = v3095;

    // 0x18100094e: xor r11, r10
    r11 = t43;

    // 0x181000951: imul r11, r10
    r11 = t44;

    // 0x181000955: mov rcx, r11
    rcx = v3509;

    // 0x181000958: shr rcx, 0x3c
    rcx = t45;

    // 0x18100095c: mov rbx, r11
    rbx = v3509;

    // 0x18100095f: shr rbx, 0x20
    rbx = t46;

    // 0x181000963: shr rbx, cl
    rbx = t47;

    // 0x181000970: xor rcx, r9
    rcx = t48;

    // 0x181000973: xor rbx, r11
    rbx = t49;

    // 0x181000976: imul rbx, r10
    rbx = t50;

    // 0x18100097a: xor rbx, r8
    rbx = t51;

    // 0x181000987: xor r9, rbx
    r9 = t52;

    // 0x18100098c: or r9, rcx
    r9 = t53;

    // 0x18100098f: sete bl
    rbx = t54;

    // 0x18100099c: xor rdx, r9
    rdx = t55;

    // 0x18100099f: imul rdx, r9
    rdx = t56;

    // 0x1810009a3: mov rcx, rdx
    rcx = v3599;

    // 0x1810009a6: shr rcx, 0x3c
    rcx = t57;

    // 0x1810009aa: mov r10, rdx
    r10 = v3599;

    // 0x1810009ad: shr r10, 0x20
    r10 = t58;

    // 0x1810009b1: shr r10, cl
    r10 = t59;

    // 0x1810009b4: xor r10, rdx
    r10 = t60;

    // 0x1810009b7: imul r10, r9
    r10 = t61;

    // 0x1810009bb: xor r10, r8
    r10 = t62;

    // 0x1810009d1: sete dl
    rdx = t63;

    // 0x1810009de: mov r9, rcx
    r9 = v3663;

    // 0x1810009e1: mov r10, rcx
    r10 = v3663;

    // 0x1810009e4: xor r9, rsi
    r9 = v3667;

    // 0x1810009eb: mov rcx, r9
    rcx = v3680;

    // 0x1810009f2: mov r8, r9
    r8 = v3680;

    // 0x1810009f9: shr r8, cl
    r8 = v3695;

    // 0x1810009fc: and edx, ebx
    rdx = t64;

    // 0x1810009fe: imul rdx, rdi
    rdx = t65;

    // 0x181000a13: mov r9, r10
    r9 = v3671;

    // 0x181000a16: xor r9, rdi
    r9 = v3732;

    // 0x181000a1d: mov rcx, r9
    rcx = v3743;

    // 0x181000a24: mov rsi, r9
    rsi = v3743;

    // 0x181000a2b: shr rsi, cl
    rsi = v3758;

    // 0x181000a42: mov r9, r10
    r9 = v3671;

    // 0x181000a45: mov r11, r10
    r11 = v3671;

    // 0x181000a48: xor r9, rdi
    r9 = v3790;

    // 0x181000a4f: mov rcx, r9
    rcx = v3803;

    // 0x181000a56: mov r10, r9
    r10 = v3803;

    // 0x181000a6d: mov rbx, rcx
    rbx = v3834;

    // 0x181000aa8: sub r8, rdx
    r8 = t66;

    // 0x181000aab: imul r8, rcx
    r8 = v3914;

    // 0x181000aaf: mov rcx, rbx
    rcx = v3841;

    // 0x181000ac2: mov r9, r11
    r9 = v3794;

    // 0x181000acc: xor r9, rdi
    r9 = v3937;

    // 0x181000ad3: mov rcx, r9
    rcx = v3959;

    // 0x181000ada: mov r10, r9
    r10 = v3959;

    // 0x181000b06: mov r10, rcx
    r10 = v4040;

    // 0x181000b16: mov r9, r11
    r9 = v3794;

    // 0x181000b19: xor r9, rdi
    r9 = v4046;

    // 0x181000b20: mov rcx, r9
    rcx = v4057;

    // 0x181000b27: mov r11, r9
    r11 = v4057;

    // 0x181000b49: add r8, rdx
    r8 = t67;

    // 0x181000b4c: mov rax, r11
    rax = v4115;

    // 0x181000b4f: sub rax, r8
    rax = t68;

    // 0x181000b5c: add rcx, rax
    rcx = t69;

    // 0x181000b63: add rcx, r8
    rcx = v4133;

    // 0x181000b66: mov r10, rcx
    r10 = v4165;

    // 0x181000b73: mov r9, qword ptr [rbp - 0x40]
    r9 = v3138;

    // 0x181000b77: mov rax, r9
    rax = v4177;

    // 0x181000b7a: xor rax, rsi
    rax = v4175;

    // 0x181000b81: mov rcx, rax
    rcx = v4188;

    // 0x181000b88: mov rdx, rax
    rdx = v4188;

    // 0x181000b9f: mov r8, r9
    r8 = v4177;

    // 0x181000ba2: xor r8, rdi
    r8 = v4224;

    // 0x181000ba9: mov rcx, r8
    rcx = v4235;

    // 0x181000bb0: mov rax, r8
    rax = v4235;

    // 0x181000bd2: mov rdi, r9
    rdi = v4177;

    // 0x181000bd5: xor rdi, rsi
    rdi = v4286;

    // 0x181000bdc: mov rcx, rdi
    rcx = v4297;

    // 0x181000be3: mov r8, rdi
    r8 = v4297;

    // 0x181000c28: sub r12, r10
    r12 = t70;

    // 0x181000c2b: mov r11, r10
    r11 = v4173;

    // 0x181000c36: imul r12, rsi
    r12 = v4386;

    // 0x181000c4a: mov rdi, r9
    rdi = v4177;

    // 0x181000c4d: xor rdi, rsi
    rdi = v4422;

    // 0x181000c54: mov rcx, rdi
    rcx = v4433;

    // 0x181000c5b: mov r8, rdi
    r8 = v4433;

    // 0x181000c84: mov r10, rsi
    r10 = v4504;

    // 0x181000c91: mov rdi, r9
    rdi = v4177;

    // 0x181000c94: xor rdi, rsi
    rdi = v4508;

    // 0x181000c9b: mov rcx, rdi
    rcx = v4519;

    // 0x181000ca2: mov r8, rdi
    r8 = v4519;

    // 0x181000cc0: mov rax, r8
    rax = v4579;

    // 0x181000cc3: sub rax, r11
    rax = t71;

    // 0x181000cc6: mov r14, r11
    r14 = v4394;

    // 0x181000ccd: sub rax, r12
    rax = t72;

    // 0x181000cda: add r9, rax
    r9 = t73;

    // 0x181000cf1: mov rdi, r13
    rdi = v2859;

    // 0x181000d06: mov rsi, r15
    rsi = v2818;

    // 0x181000d09: xor rsi, rax
    rsi = t74;

    // 0x181000d0c: imul rsi, rax
    rsi = t75;

    // 0x181000d10: mov rcx, rsi
    rcx = v4674;

    // 0x181000d13: shr rcx, 0x3c
    rcx = t76;

    // 0x181000d17: mov rdx, rsi
    rdx = v4674;

    // 0x181000d1a: shr rdx, 0x20
    rdx = t77;

    // 0x181000d1e: shr rdx, cl
    rdx = t78;

    // 0x181000d21: xor rdx, rsi
    rdx = t79;

    // 0x181000d2e: mov r13, r15
    r13 = v2818;

    // 0x181000d31: xor r13, r10
    r13 = t80;

    // 0x181000d34: imul r13, r10
    r13 = t81;

    // 0x181000d38: mov rcx, r13
    rcx = v4721;

    // 0x181000d3b: shr rcx, 0x3c
    rcx = t82;

    // 0x181000d3f: mov rsi, r13
    rsi = v4721;

    // 0x181000d42: shr rsi, 0x20
    rsi = t83;

    // 0x181000d46: shr rsi, cl
    rsi = t84;

    // 0x181000d49: imul rdx, rax
    rdx = t85;

    // 0x181000d4d: xor rsi, r13
    rsi = t86;

    // 0x181000d50: imul rsi, r10
    rsi = t87;

    // 0x181000d54: xor rsi, rdx
    rsi = t88;

    // 0x181000d61: mov r10, r15
    r10 = v2818;

    // 0x181000d64: xor r10, rax
    r10 = t89;

    // 0x181000d67: imul r10, rax
    r10 = t90;

    // 0x181000d6b: mov rcx, r10
    rcx = v4783;

    // 0x181000d6e: shr rcx, 0x3c
    rcx = t91;

    // 0x181000d72: mov r13, r10
    r13 = v4783;

    // 0x181000d75: shr r13, 0x20
    r13 = t92;

    // 0x181000d79: shr r13, cl
    r13 = t93;

    // 0x181000d86: xor rcx, rsi
    rcx = t94;

    // 0x181000d89: xor r13, r10
    r13 = t95;

    // 0x181000d8c: imul r13, rax
    r13 = t96;

    // 0x181000d90: xor r13, rdx
    r13 = t97;

    // 0x181000d9d: xor r10, r13
    r10 = t98;

    // 0x181000da0: or r10, rcx
    r10 = t99;

    // 0x181000dad: mov rsi, r15
    rsi = v2818;

    // 0x181000db0: xor rsi, rax
    rsi = t100;

    // 0x181000db3: imul rsi, rax
    rsi = t101;

    // 0x181000db7: mov rcx, rsi
    rcx = v4866;

    // 0x181000dba: shr rcx, 0x3c
    rcx = t102;

    // 0x181000dbe: mov r13, rsi
    r13 = v4866;

    // 0x181000dc1: shr r13, 0x20
    r13 = t103;

    // 0x181000dc5: shr r13, cl
    r13 = t104;

    // 0x181000dc8: xor r13, rsi
    r13 = t105;

    // 0x181000dcb: imul r13, rax
    r13 = t106;

    // 0x181000dcf: xor r13, rdx
    r13 = t107;

    // 0x181000ddc: xor rcx, r13
    rcx = t108;

    // 0x181000de5: lea rax, [r12 + r9]
    rax = v4409;

    // 0x181000de9: add rax, r14
    rax = t109;

    // 0x181000df6: sub rsi, rax
    rsi = t110;

    // 0x181000e01: imul rsi, rdi
    rsi = v4943;

    // 0x181000e08: or rcx, r10
    rcx = t111;

    // 0x181000e0b: sete r13b
    r13 = t112;

    // 0x181000e19: xor r15, rdi
    r15 = t113;

    // 0x181000e1c: imul r15, rdi
    r15 = t114;

    // 0x181000e20: mov rcx, r15
    rcx = v4993;

    // 0x181000e23: shr rcx, 0x3c
    rcx = t115;

    // 0x181000e27: mov r10, r15
    r10 = v4993;

    // 0x181000e2a: shr r10, 0x20
    r10 = t116;

    // 0x181000e2e: shr r10, cl
    r10 = t117;

    // 0x181000e3b: mov r14, qword ptr [rbp - 0x10]
    r14 = v3112;

    // 0x181000e3f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3217;

    // 0x181000e47: and r11d, r13d
    r11 = t118;

    // 0x181000e4a: xor r10, r15
    r10 = t119;

    // 0x181000e4d: imul r10, rdi
    r10 = t120;

    // 0x181000e51: xor r10, rdx
    r10 = t121;

    // 0x181000e54: mov rcx, r10
    rcx = v5058;

    // 0x181000e57: sub rcx, qword ptr [rbp - 0x60]
    rcx = t122;

    // 0x181000e5b: sub rcx, r12
    rcx = t123;

    // 0x181000e5e: sub rcx, r9
    rcx = v5075;

    // 0x181000e61: sub rcx, rsi
    rcx = t124;

    // 0x181000e6e: add rdx, rcx
    rdx = t125;

    // 0x181000e71: add rax, qword ptr [rbp - 0x58]
    rax = t126;

    // 0x181000e75: add rax, rsi
    rax = t127;

    // 0x181000e82: add rcx, rax
    rcx = t128;

    // 0x181000e85: imul rdx, r11
    rdx = t129;

    // 0x181000e8d: add rcx, rdx
    rcx = t130;

    // 0x181000e9e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2859;

    // 0x181000ea5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2833;

    // 0x181000ea9: mov rdx, rsi
    rdx = v5180;

    // 0x181000eac: mov r9, qword ptr [rbp - 0x28]
    r9 = v2820;

    // 0x181000eb0: sub rdx, r9
    rdx = t131;

    // 0x181000eb3: add rdx, rax
    rdx = t132;

    // 0x181000ec0: add rax, rdx
    rax = t133;

    // 0x181000ec3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3894;

    // 0x181000ec7: imul rax, r15
    rax = v5204;

    // 0x181000ed9: sub rdx, r9
    rdx = t134;

    // 0x181000edc: sub rdx, rax
    rdx = t135;

    // 0x181000ee9: add rsi, rdx
    rsi = t136;

    // 0x181000eec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4086;

    // 0x181000ef4: add rsi, rax
    rsi = v5214;

    // 0x181000ef7: add r9, rsi
    r9 = t137;

    // 0x181000efa: or r11, qword ptr [rbp - 0x38]
    r11 = t138;

    // 0x181000f02: mov r14, qword ptr [rbp - 0x48]
    r14 = v4396;

    // 0x181000f06: or r14, qword ptr [rbp - 0x18]
    r14 = v5290;

    // 0x181000f0a: mov rdi, r11
    rdi = v5272;

    // 0x181000f0d: or rdi, r14
    rdi = t139;

    // 0x181000f10: neg rsi
    rsi = t140;

    // 0x181000f13: imul rsi, rdi
    rsi = t141;

    // 0x181000f17: add rsi, r9
    rsi = t142;

    // 0x181000f24: mov rax, rcx
    rax = v5171;

    // 0x181000f2a: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2846;

    // 0x181000f31: sub rbx, r11
    rbx = t143;

    // 0x181000f3e: add r9, rbx
    r9 = t144;

    // 0x181000f41: mov r12, qword ptr [rbp - 0x80]
    r12 = v4022;

    // 0x181000f66: mov rax, qword ptr [rbp - 0xb0]
    rax = v3342;

    // 0x181000f6d: mov r13, qword ptr [r13 + rax]
    r13 = v5024;

    // 0x181000f72: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x181000f76: mov rax, qword ptr [rbp - 0x10]
    rax = v5150;

    // 0x181000f83: setne sil
    rsi = t145;

    // 0x181000f94: or sil, cl
    rsi = t145;

    // 0x181000f97: and sil, bl
    rsi = t146;

    // 0x181000f9e: or rsi, rdi
    rsi = v5301;

    // 0x181000fa1: imul r9, rsi
    r9 = t147;

    // 0x181000fa5: add rax, r9
    rax = t148;

    // 0x181000fad: mov rax, qword ptr [rbp - 0xc0]
    rax = v3069;

    // 0x181000fb4: sub rax, r13
    rax = t149;

    // 0x181000fb7: imul rax, rsi
    rax = t150;

    // 0x181000fbb: add rax, r13
    rax = t151;

    // 0x181000fc6: mov rax, qword ptr [rbp - 0xc8]
    rax = v3082;

    // 0x181000fcd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3151;

    // 0x181000fd4: sub rax, r9
    rax = t152;

    // 0x181000fd7: or rdi, r15
    rdi = t153;

    // 0x181000fda: or rdi, rdx
    rdi = v5523;

    // 0x181000fdd: mov rbx, rdx
    rbx = v5250;

    // 0x181000fe0: imul rdi, rax
    rdi = t154;

    // 0x181000fe4: add rdi, r9
    rdi = t155;

    // 0x181000fef: mov rax, qword ptr [rbp - 0xd0]
    rax = v3099;

    // 0x181000ff6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3164;

    // 0x181000ffd: sub rax, rdi
    rax = v5562;

    // 0x181001000: imul rax, rsi
    rax = t156;

    // 0x181001004: add rax, rdi
    rax = v5574;

    // 0x181001019: imul rax, rsi
    rax = t157;

    // 0x181001027: add rdi, rax
    rdi = t158;

    // 0x18100102a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3125;

    // 0x181001031: imul rdi, r9
    rdi = t159;

    // 0x18100103d: mov rax, qword ptr [rbp - 0x40]
    rax = v3138;

    // 0x181001041: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3794;

    // 0x181001048: sub rax, rcx
    rax = v5630;

    // 0x18100104f: add rax, rcx
    rax = v5632;

    // 0x181001068: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x18100106c: mov rsi, r9
    rsi = v5613;

    // 0x18100106f: sub rsi, rdi
    rsi = t160;

    // 0x181001072: add rsi, rax
    rsi = t161;

    // 0x181001075: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4115;

    // 0x18100107c: sub rsi, rcx
    rsi = t162;

    // 0x181001089: add rax, rsi
    rax = t163;

    // 0x18100108c: imul rax, r14
    rax = v5706;

    // 0x181001090: add rax, rcx
    rax = t164;

    // 0x18100109d: sub rdx, rax
    rdx = t165;

    // 0x1810010a0: imul rdx, qword ptr [rbp - 0x38]
    rdx = v5728;

    // 0x1810010a5: sub r10, rax
    r10 = t166;

    // 0x1810010a8: sub r10, rdx
    r10 = t167;

    // 0x1810010b5: add rsi, r10
    rsi = t168;

    // 0x1810010b8: imul rsi, qword ptr [rbp - 0x20]
    rsi = t169;

    // 0x1810010bd: add rax, rdi
    rax = t170;

    // 0x1810010c0: add rax, rdx
    rax = t171;

    // 0x1810010cd: add rdx, rax
    rdx = t172;

    // 0x1810010d0: add rdx, rsi
    rdx = t173;

    // 0x1810010db: mov r9, qword ptr [rbp - 0x50]
    r9 = v2833;

    // 0x1810010ef: mov rsi, rdi
    rsi = v5674;

    // 0x181001102: mov r8, qword ptr [rbp - 0x18]
    r8 = v4550;

    // 0x18100110a: add rdx, rax
    rdx = v5847;

    // 0x18100111f: imul rdx, r15
    rdx = v5880;

    // 0x181001134: imul rcx, r15
    rcx = v5888;

    // 0x181001149: sub rcx, rsi
    rcx = v5896;

    // 0x181001159: imul rax, qword ptr [rbp - 0x48]
    rax = v5924;

    // 0x181001172: sub rcx, rdi
    rcx = v5936;

    // 0x181001182: imul r8, qword ptr [rbp - 0x28]
    r8 = t174;

    // 0x18100118a: add rdx, rsi
    rdx = v5980;

    // 0x181001190: add rdx, rdi
    rdx = v5996;

    // 0x181001193: add rdx, r8
    rdx = t175;

    // 0x1810011a0: add rax, rdx
    rax = t176;

    // 0x1810011a3: add rax, qword ptr [rbp - 0x10]
    rax = t177;

    // 0x1810011ae: pop rbp
    rbp = v2057;

    // 0x180e51c68: mov rbp, rsp
    rbp = v6051;

    // 0x180e51c72: mov rax, qword ptr [r12]
    rax = v5396;

    // 0x180e51c7d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e51c86: mov rax, qword ptr [r12 + 0x38]
    rax = v5320;

    // 0x180e51c92: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e51c9e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e51ca6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v5796;

    // 0x180e51cbd: seta dl
    rdx = t178;

    // 0x180e51cc0: mov r9, rdx
    r9 = v6146;

    // 0x180e51cce: mov rdx, rcx
    rdx = v6125;

    // 0x180e51ce2: xor rax, rdi
    rax = t179;

    // 0x180e51ce5: add rax, rdx
    rax = t180;

    // 0x180e51cf2: add rdx, rax
    rdx = t181;

    // 0x180e51cff: xor rax, rdi
    rax = t182;

    // 0x180e51d02: add rcx, rax
    rcx = t183;

    // 0x180e51d05: neg rcx
    rcx = t184;

    // 0x180e51d08: add rcx, rbp
    rcx = t185;

    // 0x180e51d0b: add rcx, -0x128
    rcx = t186;

    // 0x180e51d1c: add rsi, rcx
    rsi = t187;

    // 0x180e51d1f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5459;

    // 0x180e51d2b: imul rdx, r9
    rdx = t188;

    // 0x180e51d2f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5492;

    // 0x180e51d3e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5578;

    // 0x180e51d4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e51d5c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180e51d6b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v5615;

    // 0x180e51d77: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5646;

    // 0x180e51d8a: mov rcx, r9
    rcx = v6357;

    // 0x180e51d91: mov rdx, r9
    rdx = v6357;

    // 0x180e51daa: sub r10, r9
    r10 = v6387;

    // 0x180e51dc6: mov r11, r9
    r11 = v6357;

    // 0x180e51dde: mov r15, r9
    r15 = v6357;

    // 0x180e51de1: xor r15, rdx
    r15 = v6483;

    // 0x180e51de8: mov rcx, r15
    rcx = v6494;

    // 0x180e51def: mov r10, r15
    r10 = v6494;

    // 0x180e51e0a: mov r13, r9
    r13 = v6357;

    // 0x180e51e0d: xor r13, r12
    r13 = v6534;

    // 0x180e51e14: mov rcx, r13
    rcx = v6545;

    // 0x180e51e1b: mov r14, r13
    r14 = v6545;

    // 0x180e51e51: mov r15, r9
    r15 = v6357;

    // 0x180e51e54: xor r15, r10
    r15 = v6612;

    // 0x180e51e5b: mov rcx, r15
    rcx = v6634;

    // 0x180e51e62: mov r12, r15
    r12 = v6634;

    // 0x180e51e8d: mov r12, r9
    r12 = v6357;

    // 0x180e51e90: xor r12, r15
    r12 = v6690;

    // 0x180e51e97: mov rcx, r12
    rcx = v6701;

    // 0x180e51e9e: mov r13, r12
    r13 = v6701;

    // 0x180e51ecb: mov r9, qword ptr [rbp - 0x28]
    r9 = v6165;

    // 0x180e51ecf: add rax, r9
    rax = t189;

    // 0x180e51edc: add rcx, rax
    rcx = t190;

    // 0x180e51eef: imul rsi, rax
    rsi = v6254;

    // 0x180e51ef3: add rcx, rsi
    rcx = t191;

    // 0x180e51ef6: mov r12, qword ptr [rbp - 0x10]
    r12 = v6146;

    // 0x180e51efa: imul rcx, r12
    rcx = t192;

    // 0x180e51f25: seta dl
    rdx = t193;

    // 0x180e51f28: mov r10, rdx
    r10 = v6894;

    // 0x180e51f35: xor rax, rdi
    rax = t194;

    // 0x180e51f38: add rax, r9
    rax = t195;

    // 0x180e51f45: add rdx, rax
    rdx = t196;

    // 0x180e51f57: imul rdx, r10
    rdx = t197;

    // 0x180e51f5b: mov r9, r10
    r9 = v6896;

    // 0x180e51f62: mov rax, qword ptr [rbp - 0xd8]
    rax = v6318;

    // 0x180e51f69: sub rax, r14
    rax = t198;

    // 0x180e51f6c: sub rax, rdx
    rax = t199;

    // 0x180e51f6f: add rdx, r14
    rdx = t200;

    // 0x180e51f72: imul rax, r12
    rax = t201;

    // 0x180e51f7a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6086;

    // 0x180e51f7e: lea r11d, [rcx + 8]
    r11 = t202;

    // 0x180e51f87: and r11d, ebx
    r11 = t203;

    // 0x180e51f8a: mov rax, rcx
    rax = v6989;

    // 0x180e51f8d: mov rdi, rcx
    rdi = v6989;

    // 0x180e51f90: shr rax, 0x1c
    rax = t204;

    // 0x180e51f9a: setb cl
    rcx = t205;

    // 0x180e51f9d: add eax, ecx
    rax = t206;

    // 0x180e51f9f: mov rdx, rax
    rdx = v7033;

    // 0x180e51fa2: shl rdx, 0x1c
    rdx = t207;

    // 0x180e51fa6: or r11, rdx
    r11 = t208;

    // 0x180e51fa9: mov rdx, rdi
    rdx = v7006;

    // 0x180e51fac: shr rdx, 0x38
    rdx = t209;

    // 0x180e51fb5: sete al
    rax = t210;

    // 0x180e51fb8: and cl, al
    rcx = t211;

    // 0x180e51fba: add cl, dl
    rcx = t212;

    // 0x180e51fbc: movzx eax, cl
    rax = t213;

    // 0x180e51fbf: shl rax, 0x38
    rax = t214;

    // 0x180e51fcd: and r11, r10
    r11 = t215;

    // 0x180e51fd0: sub r11, r14
    r11 = t216;

    // 0x180e51fd3: add r11, rax
    r11 = t217;

    // 0x180e51fd6: imul r11, r9
    r11 = t218;

    // 0x180e51fda: add r11, r14
    r11 = t219;

    // 0x180e51fdd: mov rdx, rsi
    rdx = v6987;

    // 0x180e51fe0: mov rax, rsi
    rax = v6987;

    // 0x180e51fed: mov rcx, rsi
    rcx = v6987;

    // 0x180e51ffe: sub r15, r11
    r15 = t220;

    // 0x180e52001: add r15, rcx
    r15 = v7190;

    // 0x180e52004: imul r15, r12
    r15 = t221;

    // 0x180e52011: mov r12, rsi
    r12 = v6987;

    // 0x180e5202c: or rdi, rax
    rdi = v7221;

    // 0x180e52032: mov r14, rsi
    r14 = v6987;

    // 0x180e52056: or rdi, rax
    rdi = v7336;

    // 0x180e52072: mov rcx, rdx
    rcx = v7315;

    // 0x180e52075: mov r9, rdx
    r9 = v7315;

    // 0x180e520a5: or r15, rax
    r15 = v7477;

    // 0x180e520aa: mov rax, r9
    rax = v7396;

    // 0x180e520ee: or r15, rax
    r15 = v7621;

    // 0x180e520fb: mov rsi, r15
    rsi = v7628;

    // 0x180e520fe: xor rsi, rdx
    rsi = v7635;

    // 0x180e52105: mov rcx, rsi
    rcx = v7646;

    // 0x180e5210c: mov rax, rsi
    rax = v7646;

    // 0x180e52123: mov r10, r15
    r10 = v7628;

    // 0x180e52126: xor r10, rsi
    r10 = v7682;

    // 0x180e5212d: mov rcx, r10
    rcx = v7693;

    // 0x180e52134: mov r13, r10
    r13 = v7693;

    // 0x180e5216a: mov rdx, r15
    rdx = v7628;

    // 0x180e5216d: xor rdx, rax
    rdx = v7763;

    // 0x180e52174: mov rcx, rdx
    rcx = v7774;

    // 0x180e5217b: mov rsi, rdx
    rsi = v7774;

    // 0x180e521b0: mov rdx, r15
    rdx = v7628;

    // 0x180e521b3: xor rdx, rax
    rdx = v7847;

    // 0x180e521ba: mov rcx, rdx
    rcx = v7858;

    // 0x180e521c1: mov rsi, rdx
    rsi = v7858;

    // 0x180e521f2: imul rax, r11
    rax = v7352;

    // 0x180e521fd: mov rcx, r11
    rcx = v7939;

    // 0x180e5220a: mov r10, qword ptr [rbp - 0x10]
    r10 = v6146;

    // 0x180e5220e: mov al, byte ptr [rbp - 0x30]
    rax = t222;

    // 0x180e52211: or al, r10b
    rax = t223;

    // 0x180e52214: movzx eax, al
    rax = t224;

    // 0x180e52217: imul rcx, rax
    rcx = t225;

    // 0x180e5222c: mov r12, qword ptr [rbp - 0x98]
    r12 = v6127;

    // 0x180e52233: xor rcx, r12
    rcx = t226;

    // 0x180e52236: add rcx, qword ptr [rbp - 0x28]
    rcx = t227;

    // 0x180e52244: add rax, rcx
    rax = t228;

    // 0x180e52247: mov r9, qword ptr [rbp - 0x50]
    r9 = v6927;

    // 0x180e5224b: mov rcx, r9
    rcx = v8022;

    // 0x180e52266: or r8, rcx
    r8 = v8060;

    // 0x180e52273: xor rcx, r12
    rcx = t229;

    // 0x180e52280: add rdx, rcx
    rdx = t230;

    // 0x180e52283: and rdx, qword ptr [rbp - 0x20]
    rdx = t231;

    // 0x180e52287: sub rdx, r8
    rdx = v8100;

    // 0x180e5228a: imul rdx, qword ptr [rbp - 8]
    rdx = v8107;

    // 0x180e5228f: add rdx, r8
    rdx = v8115;

    // 0x180e52292: imul rax, r10
    rax = t232;

    // 0x180e522a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6331;

    // 0x180e522a8: mov rsi, rdi
    rsi = v8144;

    // 0x180e522ab: xor rsi, rdx
    rsi = t233;

    // 0x180e522ae: imul rsi, rdx
    rsi = t234;

    // 0x180e522b2: mov rcx, rsi
    rcx = v8155;

    // 0x180e522b5: shr rcx, 0x3c
    rcx = t235;

    // 0x180e522b9: mov rax, rsi
    rax = v8155;

    // 0x180e522bc: shr rax, 0x20
    rax = t236;

    // 0x180e522c0: shr rax, cl
    rax = t237;

    // 0x180e522c3: xor rax, rsi
    rax = t238;

    // 0x180e522d0: mov r8, rdi
    r8 = v8144;

    // 0x180e522d3: mov r9, rdi
    r9 = v8144;

    // 0x180e522d6: xor r8, rsi
    r8 = t239;

    // 0x180e522d9: imul r8, rsi
    r8 = t240;

    // 0x180e522dd: mov rcx, r8
    rcx = v8204;

    // 0x180e522e0: shr rcx, 0x3c
    rcx = t241;

    // 0x180e522e4: mov rdi, r8
    rdi = v8204;

    // 0x180e522e7: shr rdi, 0x20
    rdi = t242;

    // 0x180e522eb: shr rdi, cl
    rdi = t243;

    // 0x180e522ee: imul rax, rdx
    rax = t244;

    // 0x180e522f2: xor rdi, r8
    rdi = t245;

    // 0x180e522f5: imul rdi, rsi
    rdi = t246;

    // 0x180e522f9: xor rdi, rax
    rdi = t247;

    // 0x180e52306: mov r8, r9
    r8 = v8195;

    // 0x180e52309: xor r8, rsi
    r8 = t248;

    // 0x180e5230c: imul r8, rsi
    r8 = t249;

    // 0x180e52310: mov rcx, r8
    rcx = v8266;

    // 0x180e52313: shr rcx, 0x3c
    rcx = t250;

    // 0x180e52317: mov r10, r8
    r10 = v8266;

    // 0x180e5231a: shr r10, 0x20
    r10 = t251;

    // 0x180e5231e: shr r10, cl
    r10 = t252;

    // 0x180e5232b: add rdx, rdi
    rdx = t253;

    // 0x180e5232e: xor r10, r8
    r10 = t254;

    // 0x180e52331: imul r10, rsi
    r10 = t255;

    // 0x180e52335: xor r10, rax
    r10 = t256;

    // 0x180e52342: xor rsi, r10
    rsi = t257;

    // 0x180e5234f: mov r8, r9
    r8 = v8195;

    // 0x180e52352: xor r8, rdi
    r8 = t258;

    // 0x180e52355: imul r8, rdi
    r8 = t259;

    // 0x180e52359: mov rcx, r8
    rcx = v8343;

    // 0x180e5235c: shr rcx, 0x3c
    rcx = t260;

    // 0x180e52360: mov r10, r8
    r10 = v8343;

    // 0x180e52363: shr r10, 0x20
    r10 = t261;

    // 0x180e52367: shr r10, cl
    r10 = t262;

    // 0x180e5236a: xor r10, r8
    r10 = t263;

    // 0x180e5236d: imul r10, rdi
    r10 = t264;

    // 0x180e52371: xor r10, rax
    r10 = t265;

    // 0x180e5237e: xor rcx, r10
    rcx = t266;

    // 0x180e52383: or rcx, rsi
    rcx = t267;

    // 0x180e5238a: sete dil
    rdi = t268;

    // 0x180e52398: mov r8, r9
    r8 = v8195;

    // 0x180e5239b: xor r8, rsi
    r8 = t269;

    // 0x180e5239e: imul r8, rsi
    r8 = t270;

    // 0x180e523a2: mov rcx, r8
    rcx = v8437;

    // 0x180e523a5: shr rcx, 0x3c
    rcx = t271;

    // 0x180e523a9: mov r10, r8
    r10 = v8437;

    // 0x180e523ac: shr r10, 0x20
    r10 = t272;

    // 0x180e523b0: shr r10, cl
    r10 = t273;

    // 0x180e523b3: xor r10, r8
    r10 = t274;

    // 0x180e523b6: imul r10, rsi
    r10 = t275;

    // 0x180e523ba: xor r10, rax
    r10 = t276;

    // 0x180e523c7: xor rax, r10
    rax = t277;

    // 0x180e523d3: sete al
    rax = t278;

    // 0x180e523d6: and eax, edi
    rax = t279;

    // 0x180e523d8: mov rbx, rax
    rbx = v8509;

    // 0x180e523e9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6344;

    // 0x180e523f0: mov rsi, r8
    rsi = v8531;

    // 0x180e523f3: xor rsi, rdi
    rsi = v8529;

    // 0x180e523fa: mov rcx, rsi
    rcx = v8542;

    // 0x180e52401: mov rax, rsi
    rax = v8542;

    // 0x180e52418: mov r10, r8
    r10 = v8531;

    // 0x180e5241b: mov r11, r8
    r11 = v8531;

    // 0x180e5241e: xor r10, rsi
    r10 = v8578;

    // 0x180e52425: mov rcx, r10
    rcx = v8591;

    // 0x180e5242c: mov r8, r10
    r8 = v8591;

    // 0x180e5244e: mov rdi, r11
    rdi = v8582;

    // 0x180e52451: xor rdi, rsi
    rdi = v8642;

    // 0x180e52458: mov rcx, rdi
    rcx = v8653;

    // 0x180e5245f: mov r10, rdi
    r10 = v8653;

    // 0x180e5248d: imul rdx, rbx
    rdx = t280;

    // 0x180e524a8: mov r8, r11
    r8 = v8582;

    // 0x180e524ab: xor r8, rsi
    r8 = v8749;

    // 0x180e524b2: mov rcx, r8
    rcx = v8760;

    // 0x180e524b9: mov r10, r8
    r10 = v8760;

    // 0x180e524e8: mov r8, rcx
    r8 = v8831;

    // 0x180e524f9: mov rdi, r11
    rdi = v8582;

    // 0x180e524fc: xor rdi, rsi
    rdi = v8851;

    // 0x180e52503: mov rcx, rdi
    rcx = v8862;

    // 0x180e5250a: mov r10, rdi
    r10 = v8862;

    // 0x180e52522: mov rcx, r10
    rcx = v8902;

    // 0x180e52525: sub rcx, rdx
    rcx = t281;

    // 0x180e52532: add rax, rcx
    rax = t282;

    // 0x180e52539: add rax, rdx
    rax = v8718;

    // 0x180e52546: mov rsi, r15
    rsi = v7628;

    // 0x180e52549: xor rsi, rdx
    rsi = v8952;

    // 0x180e52550: mov rcx, rsi
    rcx = v8963;

    // 0x180e52557: mov r8, rsi
    r8 = v8963;

    // 0x180e5255e: shr r8, cl
    r8 = v8978;

    // 0x180e5256b: mov ecx, r12d
    rcx = t283;

    // 0x180e5256e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6896;

    // 0x180e52572: and ecx, r9d
    rcx = t284;

    // 0x180e52586: sub rdx, rax
    rdx = t285;

    // 0x180e52589: imul rdx, rcx
    rdx = t286;

    // 0x180e5258d: lea rbx, [rax + rdx]
    rbx = t287;

    // 0x180e52591: sub r8, rbx
    r8 = t288;

    // 0x180e5259e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v7315;

    // 0x180e525a5: mov r10, r12
    r10 = v9060;

    // 0x180e525a8: xor r10, rsi
    r10 = v9058;

    // 0x180e525af: mov rcx, r10
    rcx = v9071;

    // 0x180e525b6: mov r11, r10
    r11 = v9071;

    // 0x180e525ca: add rdi, r8
    rdi = t289;

    // 0x180e525de: mov r10, r12
    r10 = v9060;

    // 0x180e525e1: mov r13, r12
    r13 = v9060;

    // 0x180e525e4: xor r10, rsi
    r10 = v9121;

    // 0x180e525eb: mov rcx, r10
    rcx = v9134;

    // 0x180e525f2: mov r8, r10
    r8 = v9134;

    // 0x180e5261d: xor r12, rsi
    r12 = v9190;

    // 0x180e52624: mov rcx, r12
    rcx = v9199;

    // 0x180e5262b: mov r11, r12
    r11 = v9199;

    // 0x180e52649: mov r12, r13
    r12 = v9125;

    // 0x180e5264c: xor r12, rsi
    r12 = v9246;

    // 0x180e52653: mov rcx, r12
    rcx = v9257;

    // 0x180e5265a: mov r13, r12
    r13 = v9257;

    // 0x180e52696: and ecx, r9d
    rcx = t290;

    // 0x180e52699: and ecx, dword ptr [rbp - 0x38]
    rcx = t291;

    // 0x180e5269c: mov r11, rcx
    r11 = v9349;

    // 0x180e526a9: mov r9, qword ptr [rbp - 0x78]
    r9 = v6357;

    // 0x180e526ad: mov r10, r9
    r10 = v9360;

    // 0x180e526b0: xor r10, rsi
    r10 = v9358;

    // 0x180e526b7: mov rcx, r10
    rcx = v9371;

    // 0x180e526be: mov r8, r10
    r8 = v9371;

    // 0x180e526c8: and r11d, r14d
    r11 = t292;

    // 0x180e526cb: mov r12, r11
    r12 = v9401;

    // 0x180e526e6: mov r11, r9
    r11 = v9360;

    // 0x180e526e9: xor r11, r10
    r11 = v9432;

    // 0x180e526f0: mov rcx, r11
    rcx = v9443;

    // 0x180e526f7: mov rsi, r11
    rsi = v9443;

    // 0x180e52722: mov r11, r9
    r11 = v9360;

    // 0x180e52725: xor r11, r8
    r11 = v9499;

    // 0x180e5272c: mov rcx, r11
    rcx = v9510;

    // 0x180e52733: mov r14, r11
    r14 = v9510;

    // 0x180e52754: imul rdi, r12
    rdi = t293;

    // 0x180e52758: mov r11, qword ptr [rbp - 0x10]
    r11 = v6146;

    // 0x180e5275c: mov r8d, r11d
    r8 = t294;

    // 0x180e5275f: mov r13, qword ptr [rbp - 0x98]
    r13 = v6127;

    // 0x180e52766: and r8b, r13b
    r8 = t295;

    // 0x180e52769: mov r14, qword ptr [rbp - 8]
    r14 = v6821;

    // 0x180e5276d: and r14b, r11b
    r14 = t296;

    // 0x180e52770: movzx r14d, r14b
    r14 = t297;

    // 0x180e52778: movzx r8d, r8b
    r8 = t298;

    // 0x180e52780: or r14, r8
    r14 = t299;

    // 0x180e52787: add rbx, rdi
    rbx = t300;

    // 0x180e52794: sub r8, rbx
    r8 = t301;

    // 0x180e52797: imul r8, r14
    r8 = t302;

    // 0x180e527af: mov r14, r9
    r14 = v9360;

    // 0x180e527b2: xor r14, r11
    r14 = v9679;

    // 0x180e527b9: mov rcx, r14
    rcx = v9690;

    // 0x180e527c0: mov r12, r14
    r12 = v9690;

    // 0x180e527f2: mov r14, r11
    r14 = v9753;

    // 0x180e527ff: xor r9, r10
    r9 = v9762;

    // 0x180e52806: mov rcx, r9
    rcx = v9771;

    // 0x180e5280d: mov r11, r9
    r11 = v9771;

    // 0x180e52825: mov rcx, r11
    rcx = v9811;

    // 0x180e52828: sub rcx, rax
    rcx = t303;

    // 0x180e5282b: sub rcx, rdx
    rcx = t304;

    // 0x180e5282e: sub rcx, rdi
    rcx = t305;

    // 0x180e52831: sub rcx, r8
    rcx = t306;

    // 0x180e5283e: add rax, rcx
    rax = t307;

    // 0x180e52841: add rbx, qword ptr [rbp - 0xe8]
    rbx = t308;

    // 0x180e52848: add rbx, r8
    rbx = t309;

    // 0x180e52855: add rcx, rbx
    rcx = t310;

    // 0x180e52863: add rcx, rax
    rcx = v9891;

    // 0x180e5286a: mov ecx, r13d
    rcx = t311;

    // 0x180e5286d: xor cl, 0xfd
    rcx = t312;

    // 0x180e52870: add cl, 0x54
    rcx = t313;

    // 0x180e52873: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6927;

    // 0x180e5287e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6086;

    // 0x180e52882: sub rdx, rsi
    rdx = t314;

    // 0x180e52885: imul rdx, qword ptr [rbp - 0x38]
    rdx = t315;

    // 0x180e5288a: mov rax, rsi
    rax = v9971;

    // 0x180e5288d: shr rax, cl
    rax = t316;

    // 0x180e52897: sub rax, rsi
    rax = t317;

    // 0x180e5289a: sub rax, rdx
    rax = t318;

    // 0x180e5289d: imul rax, qword ptr [rbp - 0x40]
    rax = t319;

    // 0x180e528a2: add rax, rdx
    rax = t320;

    // 0x180e528a5: lea rcx, [rax + rsi]
    rcx = t321;

    // 0x180e528a9: neg rax
    rax = t322;

    // 0x180e528b0: add rax, rcx
    rax = v10033;

    // 0x180e528bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v6331;

    // 0x180e528c1: mov r8, r10
    r8 = v10057;

    // 0x180e528c4: xor r8, rdx
    r8 = t323;

    // 0x180e528c7: imul r8, rdx
    r8 = t324;

    // 0x180e528cb: mov rcx, r8
    rcx = v10068;

    // 0x180e528ce: shr rcx, 0x3c
    rcx = t325;

    // 0x180e528d2: mov rdi, r8
    rdi = v10068;

    // 0x180e528d5: shr rdi, 0x20
    rdi = t326;

    // 0x180e528d9: shr rdi, cl
    rdi = t327;

    // 0x180e528e6: xor r10, r9
    r10 = t328;

    // 0x180e528e9: imul r10, r9
    r10 = t329;

    // 0x180e528ed: mov rcx, r10
    rcx = v10106;

    // 0x180e528f0: shr rcx, 0x3c
    rcx = t330;

    // 0x180e528f4: mov rsi, r10
    rsi = v10106;

    // 0x180e528f7: shr rsi, 0x20
    rsi = t331;

    // 0x180e528fb: shr rsi, cl
    rsi = t332;

    // 0x180e528fe: xor rdi, r8
    rdi = t333;

    // 0x180e52901: imul rdi, rdx
    rdi = t334;

    // 0x180e52905: xor rsi, r10
    rsi = t335;

    // 0x180e52908: imul rsi, r9
    rsi = t336;

    // 0x180e5290c: xor rsi, rdi
    rsi = t337;

    // 0x180e52919: xor r8, rsi
    r8 = t338;

    // 0x180e5291c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6099;

    // 0x180e52923: sub rcx, r8
    rcx = t339;

    // 0x180e52930: add rdi, rcx
    rdi = t340;

    // 0x180e52935: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8486;

    // 0x180e52939: or rcx, qword ptr [rbp - 0x68]
    rcx = t341;

    // 0x180e5293d: setne bl
    rbx = t342;

    // 0x180e52940: or rbx, qword ptr [rbp - 0x48]
    rbx = v10209;

    // 0x180e52944: mov r9, rbx
    r9 = v10211;

    // 0x180e52947: imul r9, rdi
    r9 = t343;

    // 0x180e52955: xor rdx, r13
    rdx = t344;

    // 0x180e52958: add r8, r9
    r8 = t345;

    // 0x180e5295b: sub rdx, r8
    rdx = t346;

    // 0x180e52968: mov r12, r15
    r12 = v7628;

    // 0x180e5296b: xor r12, r14
    r12 = v10249;

    // 0x180e52972: mov rcx, r12
    rcx = v10260;

    // 0x180e52979: mov r11, r12
    r11 = v10260;

    // 0x180e5298d: add r10, rdx
    r10 = t347;

    // 0x180e529a1: xor r15, r14
    r15 = v10310;

    // 0x180e529a8: mov rcx, r15
    rcx = v10319;

    // 0x180e529af: mov rdx, r15
    rdx = v10319;

    // 0x180e529c3: mov r15, qword ptr [rbp - 0x110]
    r15 = v9016;

    // 0x180e529ca: imul r10, r15
    r10 = t348;

    // 0x180e529db: lea r11, [r8 + r10]
    r11 = t349;

    // 0x180e529df: sub r14, r11
    r14 = t350;

    // 0x180e529ec: add rcx, r14
    rcx = t351;

    // 0x180e529f9: xor r14, r13
    r14 = t352;

    // 0x180e529fc: sub r14, r8
    r14 = t353;

    // 0x180e529ff: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t354;

    // 0x180e52a07: sub r14, r10
    r14 = t355;

    // 0x180e52a0a: sub r14, rcx
    r14 = t356;

    // 0x180e52a17: add r8, r14
    r8 = t357;

    // 0x180e52a1a: add r10, r9
    r10 = t358;

    // 0x180e52a1d: sub rdi, r10
    rdi = t359;

    // 0x180e52a20: sub rdi, rcx
    rdi = t360;

    // 0x180e52a23: add rcx, r11
    rcx = t361;

    // 0x180e52a26: imul r8, qword ptr [rbp - 8]
    r8 = t362;

    // 0x180e52a2b: sub rdi, r8
    rdi = t363;

    // 0x180e52a2e: add rcx, r8
    rcx = t364;

    // 0x180e52a3b: add r8, rcx
    r8 = t365;

    // 0x180e52a46: add r8, rdi
    r8 = v10502;

    // 0x180e52a49: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6086;

    // 0x180e52a4d: sub rcx, qword ptr [rbp - 0xe0]
    rcx = t366;

    // 0x180e52a5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8809;

    // 0x180e52a63: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5394;

    // 0x180e52a6a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9914;

    // 0x180e52a87: xor rdi, rsi
    rdi = t367;

    // 0x180e52a8a: mov rax, qword ptr [rbp - 0x90]
    rax = v6279;

    // 0x180e52a91: sub rax, rdi
    rax = t368;

    // 0x180e52a9e: add rcx, rax
    rcx = t369;

    // 0x180e52aa8: mov rsi, rbx
    rsi = v10211;

    // 0x180e52aab: imul rsi, rcx
    rsi = t370;

    // 0x180e52ac0: xor rax, r13
    rax = t371;

    // 0x180e52ac3: mov r8, r13
    r8 = v9575;

    // 0x180e52ac6: add rdi, rsi
    rdi = t372;

    // 0x180e52ac9: sub rax, rdi
    rax = t373;

    // 0x180e52ada: add rsi, rax
    rsi = t374;

    // 0x180e52add: mov rcx, r15
    rcx = v10366;

    // 0x180e52ae0: imul rsi, r15
    rsi = t375;

    // 0x180e52af5: lea r9, [rdi + rsi]
    r9 = t376;

    // 0x180e52afd: sub rax, r9
    rax = t377;

    // 0x180e52b0a: add r15, rax
    r15 = t378;

    // 0x180e52b20: mov rax, qword ptr [rbp - 0xb0]
    rax = v6292;

    // 0x180e52b27: sub rax, rsi
    rax = v10771;

    // 0x180e52b31: imul rbx, rax
    rbx = t379;

    // 0x180e52b35: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7980;

    // 0x180e52b39: sub rdx, rsi
    rdx = v10796;

    // 0x180e52b3c: mov rax, rdx
    rax = v10798;

    // 0x180e52b3f: mov rdi, rdx
    rdi = v10798;

    // 0x180e52b42: sub rax, rbx
    rax = t380;

    // 0x180e52b45: imul rax, rcx
    rax = t381;

    // 0x180e52b49: mov r14, rcx
    r14 = v10703;

    // 0x180e52b4c: lea rcx, [rbx + rsi]
    rcx = v10792;

    // 0x180e52b50: add rcx, rax
    rcx = t382;

    // 0x180e52b57: add rax, rbx
    rax = t383;

    // 0x180e52b5a: mov r9, rax
    r9 = v10845;

    // 0x180e52b6e: xor rax, r8
    rax = t384;

    // 0x180e52b71: add rax, qword ptr [rbp - 0x18]
    rax = t385;

    // 0x180e52b75: mov rdx, rax
    rdx = v10875;

    // 0x180e52b7f: mov rax, qword ptr [rbp - 0x80]
    rax = v8902;

    // 0x180e52b97: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6305;

    // 0x180e52b9e: sub rcx, rsi
    rcx = v10916;

    // 0x180e52bb2: sub r12, rdx
    r12 = t386;

    // 0x180e52bb5: mov rax, qword ptr [rbp - 0x48]
    rax = v8831;

    // 0x180e52bd6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8509;

    // 0x180e52bda: imul rbx, rdx
    rbx = t387;

    // 0x180e52be8: add r8, rbx
    r8 = t388;

    // 0x180e52bf7: mov rcx, rdi
    rcx = v10808;

    // 0x180e52bfa: sub rcx, rax
    rcx = v11013;

    // 0x180e52bfd: mov rdi, r14
    rdi = v10822;

    // 0x180e52c04: add rcx, rax
    rcx = v11009;

    // 0x180e52c0b: lea r14, [r9 + rsi]
    r14 = v10853;

    // 0x180e52c0f: mov r8, r13
    r8 = v10762;

    // 0x180e52c12: sub r8, r14
    r8 = t389;

    // 0x180e52c1f: add r8, rax
    r8 = t390;

    // 0x180e52c22: add rsi, rcx
    rsi = v11029;

    // 0x180e52c29: sub r13, rsi
    r13 = v10762;

    // 0x180e52c2f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9401;

    // 0x180e52c36: imul r15, r10
    r15 = t391;

    // 0x180e52c3a: imul r8, r10
    r8 = t392;

    // 0x180e52c3e: imul r13, r10
    r13 = t393;

    // 0x180e52c42: or r10, rdi
    r10 = t394;

    // 0x180e52c45: and r11d, edx
    r11 = t395;

    // 0x180e52c48: or r11, r10
    r11 = t396;

    // 0x180e52c4b: imul r11, qword ptr [rbp - 0x20]
    r11 = t397;

    // 0x180e52c50: mov rax, qword ptr [rbp - 0xe0]
    rax = v6262;

    // 0x180e52c57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6318;

    // 0x180e52c5e: sub rcx, rax
    rcx = t398;

    // 0x180e52c61: sub rcx, r11
    rcx = t399;

    // 0x180e52c64: mov rdi, qword ptr [rbp - 8]
    rdi = v9623;

    // 0x180e52c68: imul rcx, rdi
    rcx = t400;

    // 0x180e52c6c: add rcx, r11
    rcx = t401;

    // 0x180e52c6f: add rax, rcx
    rax = t402;

    // 0x180e52c72: neg rcx
    rcx = t403;

    // 0x180e52c75: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9760;

    // 0x180e52c80: add rcx, rax
    rcx = v11179;

    // 0x180e52c83: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5394;

    // 0x180e52c98: xor rax, qword ptr [rbp - 0x98]
    rax = t404;

    // 0x180e52c9f: sub rax, qword ptr [rbp - 0x60]
    rax = t405;

    // 0x180e52ca3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10705;

    // 0x180e52ca7: sub rax, rsi
    rax = t406;

    // 0x180e52caa: sub rax, r15
    rax = t407;

    // 0x180e52cb7: add rdx, rax
    rdx = t408;

    // 0x180e52cba: add rsi, qword ptr [rbp - 0x88]
    rsi = t409;

    // 0x180e52cc1: mov rax, qword ptr [rbp - 0x90]
    rax = v10619;

    // 0x180e52cc8: sub rax, rsi
    rax = t410;

    // 0x180e52ccb: sub rax, r15
    rax = t411;

    // 0x180e52cce: add r15, qword ptr [rbp - 0x70]
    r15 = t412;

    // 0x180e52cd2: imul rdx, rdi
    rdx = t413;

    // 0x180e52cd6: sub rax, rdx
    rax = t414;

    // 0x180e52cd9: mov rsi, rax
    rsi = v11305;

    // 0x180e52cdc: add r15, rdx
    r15 = t415;

    // 0x180e52ce9: add rax, r15
    rax = t416;

    // 0x180e52cf0: add rax, rsi
    rax = v11325;

    // 0x180e52cfa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9953;

    // 0x180e52cfe: sub rcx, r14
    rcx = t417;

    // 0x180e52d01: sub rcx, r8
    rcx = t418;

    // 0x180e52d04: imul rcx, qword ptr [rbp - 0x38]
    rcx = t419;

    // 0x180e52d09: mov rax, qword ptr [rbp - 0x118]
    rax = v9987;

    // 0x180e52d10: sub rax, r14
    rax = t420;

    // 0x180e52d13: sub rax, r8
    rax = t421;

    // 0x180e52d16: sub rax, rcx
    rax = t422;

    // 0x180e52d19: imul rax, qword ptr [rbp - 0x40]
    rax = t423;

    // 0x180e52d1e: mov rdi, rax
    rdi = v11404;

    // 0x180e52d21: mov rax, qword ptr [rbp - 0xb0]
    rax = v10773;

    // 0x180e52d28: sub rax, qword ptr [rbp - 0x100]
    rax = t424;

    // 0x180e52d2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10826;

    // 0x180e52d33: add rdx, r8
    rdx = t425;

    // 0x180e52d36: sub rax, r8
    rax = t426;

    // 0x180e52d39: add rdx, rcx
    rdx = t427;

    // 0x180e52d3c: sub rax, rcx
    rax = t428;

    // 0x180e52d3f: add rdx, rdi
    rdx = t429;

    // 0x180e52d42: sub rax, rdi
    rax = t430;

    // 0x180e52d49: add rax, rdx
    rax = v11454;

    // 0x180e52d53: mov rax, qword ptr [rbp - 0xb8]
    rax = v10918;

    // 0x180e52d5a: sub rax, qword ptr [rbp - 0x30]
    rax = v11493;

    // 0x180e52d5e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11070;

    // 0x180e52d62: add rsi, r13
    rsi = v11115;

    // 0x180e52d65: sub rax, r13
    rax = t431;

    // 0x180e52d68: mov r9, rax
    r9 = v11513;

    // 0x180e52d6b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6344;

    // 0x180e52d72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6987;

    // 0x180e52d79: sub rcx, rdi
    rcx = v11525;

    // 0x180e52d80: mov r14, rcx
    r14 = v11535;

    // 0x180e52d83: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8509;

    // 0x180e52d91: imul rcx, r8
    rcx = t432;

    // 0x180e52d95: sub rbx, qword ptr [rbp - 0x18]
    rbx = v10980;

    // 0x180e52d99: add r8, rbx
    r8 = t433;

    // 0x180e52d9c: imul r8, r10
    r8 = t434;

    // 0x180e52da0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7315;

    // 0x180e52da7: sub r15, rdi
    r15 = v11569;

    // 0x180e52daa: sub r15, r14
    r15 = v11571;

    // 0x180e52dad: mov rdx, qword ptr [rbp - 8]
    rdx = v9623;

    // 0x180e52db5: sub rbx, r8
    rbx = t435;

    // 0x180e52dc2: add rax, rbx
    rax = t436;

    // 0x180e52dc5: imul rax, rdx
    rax = t437;

    // 0x180e52dc9: or rdx, r11
    rdx = v11587;

    // 0x180e52dcc: imul r9, rdx
    r9 = t438;

    // 0x180e52dd0: add r9, rsi
    r9 = t439;

    // 0x180e52dd3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5394;

    // 0x180e52de1: mov rdx, r15
    rdx = v11589;

    // 0x180e52de4: add rdx, r14
    rdx = v11539;

    // 0x180e52de7: add rdi, rdx
    rdi = v11649;

    // 0x180e52df1: add rdx, rdi
    rdx = v11657;

    // 0x180e52dfb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6073;

    // 0x180e52e02: mov rdx, r9
    rdx = v11696;

    // 0x180e52e05: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10875;

    // 0x180e52e0c: sub rdx, rsi
    rdx = t440;

    // 0x180e52e0f: add rdx, qword ptr [rbp - 0x78]
    rdx = t441;

    // 0x180e52e13: sub rdx, r12
    rdx = v11710;

    // 0x180e52e20: add rdi, rdx
    rdi = t442;

    // 0x180e52e23: add r12, rsi
    r12 = v11700;

    // 0x180e52e30: add rdx, r12
    rdx = t443;

    // 0x180e52e37: add rdx, rdi
    rdx = v11746;

    // 0x180e52e41: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6112;

    // 0x180e52e48: mov rdi, r9
    rdi = v11696;

    // 0x180e52e4b: add rdi, rsi
    rdi = t444;

    // 0x180e52e58: add rdx, rdi
    rdx = t445;

    // 0x180e52e5b: add rdx, qword ptr [rbp - 0x80]
    rdx = v11791;

    // 0x180e52e66: sub rbx, rax
    rbx = t446;

    // 0x180e52e73: add rdx, rbx
    rdx = t447;

    // 0x180e52e7a: add rcx, rsi
    rcx = t448;

    // 0x180e52e7d: add rcx, qword ptr [rbp - 0x18]
    rcx = v11840;

    // 0x180e52e81: add rcx, r8
    rcx = t449;

    // 0x180e52e84: add rcx, rax
    rcx = t450;

    // 0x180e52e87: add rcx, qword ptr [rbp - 0x10]
    rcx = t451;

    // 0x180e52e95: add rax, rdx
    rax = v11880;

    // 0x180e52e98: add rax, rcx
    rax = t452;

    // 0x180e52e9b: mov r12, r13
    r12 = v11634;

    // 0x180e52ea5: pop rbp
    rbp = v6046;

    // 0x1803ad584: mov rsp, r12
    rsp = v11898;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10047;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10514;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11201;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11337;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5543;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11474;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11626;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5615;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11677;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180097f90: mov ebp, r8d
    rbp = t453;

    // 0x180097f93: mov rbx, rcx
    rbx = v11940;

    // 0x180097fa0: mov r8, rdx
    r8 = v11942;

    // 0x180097fa3: imul r8, r10
    r8 = t454;

    // 0x180097fa7: mov rsi, r8
    rsi = v12117;

    // 0x180097faa: shr rsi, 0x20
    rsi = t455;

    // 0x180097fae: mov rcx, r8
    rcx = v12117;

    // 0x180097fb1: shr rcx, 0x3c
    rcx = t456;

    // 0x180097fb5: shr rsi, cl
    rsi = t457;

    // 0x180097fc2: xor rsi, r8
    rsi = t458;

    // 0x180097fc5: imul rsi, r10
    rsi = t459;

    // 0x180097fc9: xor rsi, rdx
    rsi = t460;

    // 0x180097fda: imul rcx, rsi
    rcx = t461;

    // 0x180097fe8: xor r14, rcx
    r14 = t462;

    // 0x180097ff5: imul r8, rsi
    r8 = t463;

    // 0x180098003: xor rcx, r8
    rcx = t464;

    // 0x180098010: imul r8, rsi
    r8 = t465;

    // 0x18009801e: xor rdi, r8
    rdi = t466;

    // 0x18009802b: imul r12, rsi
    r12 = t467;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t468;

    // 0x180098038: xor r14, r8
    r14 = t469;

    // 0x18009803b: imul r14, rcx
    r14 = t470;

    // 0x18009803f: add r10, rdi
    r10 = v12211;

    // 0x180098042: mov r8, r12
    r8 = v12220;

    // 0x180098045: xor r8, r10
    r8 = t471;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t472;

    // 0x180098038: xor r14, r8
    r14 = t473;

    // 0x18009803b: imul r14, rcx
    r14 = t474;

    // 0x18009803f: add r10, rdi
    r10 = t475;

    // 0x180098042: mov r8, r12
    r8 = v12220;

    // 0x180098045: xor r8, r10
    r8 = t476;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t477;

    // 0x180098038: xor r14, r8
    r14 = t478;

    // 0x18009803b: imul r14, rcx
    r14 = t479;

    // 0x18009803f: add r10, rdi
    r10 = t480;

    // 0x180098042: mov r8, r12
    r8 = v12220;

    // 0x180098045: xor r8, r10
    r8 = t481;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t482;

    // 0x180098038: xor r14, r8
    r14 = t483;

    // 0x18009803b: imul r14, rcx
    r14 = t484;

    // 0x18009803f: add r10, rdi
    r10 = t485;

    // 0x180098042: mov r8, r12
    r8 = v12220;

    // 0x180098045: xor r8, r10
    r8 = t486;

    // 0x180098054: xor r12, rax
    r12 = t487;

    // 0x180098057: mov ecx, r12d
    rcx = t488;

    // 0x18009805d: mov r13, qword ptr [rbx + 8]
    r13 = 0x0;

    // 0x1800980a8: imul rax, rsi
    rax = t489;

    // 0x1800980bb: xor rcx, rdx
    rcx = t490;

    // 0x1800980be: xor rcx, rax
    rcx = t491;

    // 0x1800980cb: imul rax, rsi
    rax = t492;

    // 0x1800980d9: xor rdx, rax
    rdx = t493;

    // 0x1800980e6: imul rax, rsi
    rax = t494;

    // 0x1800980f1: sub r8, rax
    r8 = t495;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12491;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12476;

    // 0x180185aad: mov rdx, rcx
    rdx = v12476;

    // 0x180185ab0: imul rdx, rax
    rdx = t496;

    // 0x180185ab4: mov r15, rdx
    r15 = v12614;

    // 0x180185ab7: shr r15, 0x20
    r15 = t497;

    // 0x180185abb: mov rcx, rdx
    rcx = v12614;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t498;

    // 0x180185ac2: shr r15, cl
    r15 = t499;

    // 0x180185ac5: xor r15, rdx
    r15 = t500;

    // 0x180185ac8: imul r15, rax
    r15 = t501;

    // 0x180185acc: xor r15, rbx
    r15 = t502;

    // 0x180185ad9: imul rax, r15
    rax = t503;

    // 0x180185ae4: neg rax
    rax = t504;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t505;

    // 0x180185b00: neg rax
    rax = t506;

    // 0x180185b11: imul rax, r15
    rax = t507;

    // 0x180185b1c: neg rax
    rax = t508;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t509;

    // 0x180185b38: neg rax
    rax = t510;

    // 0x180185b49: imul rax, r15
    rax = t511;

    // 0x180185b57: xor r8, rbx
    r8 = t512;

    // 0x180185b5a: xor r8, rax
    r8 = t513;

    // 0x180185b67: imul rax, r15
    rax = t514;

    // 0x180185b72: sub r9, rax
    r9 = t515;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feee0;

    // 0x18000fb79: mov r11, rdx
    r11 = v12731;

    // 0x18000fb7c: mov r9, rcx
    r9 = v12695;

    // 0x18000fb89: mov rdx, r8
    rdx = v12748;

    // 0x18000fb8c: imul rdx, rax
    rdx = t516;

    // 0x18000fb90: mov r10, rdx
    r10 = v12827;

    // 0x18000fb93: shr r10, 0x20
    r10 = t517;

    // 0x18000fb97: mov rcx, rdx
    rcx = v12827;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t518;

    // 0x18000fb9e: shr r10, cl
    r10 = t519;

    // 0x18000fba1: xor r10, rdx
    r10 = t520;

    // 0x18000fba4: imul r10, rax
    r10 = t521;

    // 0x18000fba8: xor r10, r8
    r10 = t522;

    // 0x18000fbb5: imul rax, r10
    rax = t523;

    // 0x18000fbc3: xor rcx, rax
    rcx = t524;

    // 0x18000fbd0: imul rax, r10
    rax = t525;

    // 0x18000fbde: xor r8, rax
    r8 = t526;

    // 0x18000fbeb: imul rax, r10
    rax = t527;

    // 0x18000fbf9: xor rsi, rax
    rsi = t528;

    // 0x18000fbfc: mov r10, rcx
    r10 = v12882;

    // 0x18000fc04: mov rax, r10
    rax = v12919;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t529;
    *(uint8_t*)0x7fff001fee4e = t530;
    *(uint8_t*)0x7fff001fee4d = t531;
    *(uint8_t*)0x7fff001fee4c = t532;
    *(uint8_t*)0x7fff001fee4b = t533;
    *(uint8_t*)0x7fff001fee4a = t534;
    *(uint8_t*)0x7fff001fee49 = t535;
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
    *(uint8_t*)0x7fff001fee7f = t536;
    *(uint8_t*)0x7fff001fee7e = t537;
    *(uint8_t*)0x7fff001fee7d = t538;
    *(uint8_t*)0x7fff001fee7c = t539;
    *(uint8_t*)0x7fff001fee7b = t540;
    *(uint8_t*)0x7fff001fee7a = t541;
    *(uint8_t*)0x7fff001fee79 = t542;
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
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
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
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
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
    *(uint8_t*)0x7fff001feee7 = t564;
    *(uint8_t*)0x7fff001feee6 = t565;
    *(uint8_t*)0x7fff001feee5 = t566;
    *(uint8_t*)0x7fff001feee4 = t567;
    *(uint8_t*)0x7fff001feee3 = t568;
    *(uint8_t*)0x7fff001feee2 = t569;
    *(uint8_t*)0x7fff001feee1 = t570;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t571;
    *(uint8_t*)0x7fff001feefe = t572;
    *(uint8_t*)0x7fff001feefd = t573;
    *(uint8_t*)0x7fff001feefc = t574;
    *(uint8_t*)0x7fff001feefb = t575;
    *(uint8_t*)0x7fff001feefa = t576;
    *(uint8_t*)0x7fff001feef9 = t577;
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
    *(uint8_t*)0x7fff001fef0f = t578;
    *(uint8_t*)0x7fff001fef0e = t579;
    *(uint8_t*)0x7fff001fef0d = t580;
    *(uint8_t*)0x7fff001fef0c = t581;
    *(uint8_t*)0x7fff001fef0b = t582;
    *(uint8_t*)0x7fff001fef0a = t583;
    *(uint8_t*)0x7fff001fef09 = t584;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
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
    *(uint8_t*)0x7fff001fef7f = t599;
    *(uint8_t*)0x7fff001fef7e = t600;
    *(uint8_t*)0x7fff001fef7d = t601;
    *(uint8_t*)0x7fff001fef7c = t602;
    *(uint8_t*)0x7fff001fef7b = t603;
    *(uint8_t*)0x7fff001fef7a = t604;
    *(uint8_t*)0x7fff001fef79 = t605;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t606;
    *(uint8_t*)0x7fff001fefbe = t607;
    *(uint8_t*)0x7fff001fefbd = t608;
    *(uint8_t*)0x7fff001fefbc = t609;
    *(uint8_t*)0x7fff001fefbb = t610;
    *(uint8_t*)0x7fff001fefba = t611;
    *(uint8_t*)0x7fff001fefb9 = t612;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c8410: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021b5e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180021b6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180021b81: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810006e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t606;
    *(uint8_t*)0x7fff001fee36 = t607;
    *(uint8_t*)0x7fff001fee35 = t608;
    *(uint8_t*)0x7fff001fee34 = t609;
    *(uint8_t*)0x7fff001fee33 = t610;
    *(uint8_t*)0x7fff001fee32 = t611;
    *(uint8_t*)0x7fff001fee31 = t612;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810006f7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x181000705: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t613;
    *(uint8_t*)0x7fff001fee0e = t614;
    *(uint8_t*)0x7fff001fee0d = t615;
    *(uint8_t*)0x7fff001fee0c = t616;
    *(uint8_t*)0x7fff001fee0b = t617;
    *(uint8_t*)0x7fff001fee0a = t618;
    *(uint8_t*)0x7fff001fee09 = t619;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x18100070e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x181000717: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v2846;

    // 0x18100072b: mov edx, r15d
    *(bytes<0>*)<sym> = t627;

    // 0x18100072e: and edx, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x181000730: lea eax, [r15 + 0x50]
    *(bytes<0>*)<sym> = t629;

    // 0x181000734: and eax, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x18100073d: mov edi, esi
    *(bytes<0>*)<sym> = t631;

    // 0x18100073f: and edi, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x181000741: cmp eax, edx
    *(bytes<0>*)<sym> = t633;

    // 0x181000743: adc esi, 0
    *(bytes<0>*)<sym> = t634;

    // 0x181000746: and ecx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x181000756: cmp ecx, edi
    *(bytes<0>*)<sym> = t636;

    // 0x181000758: adc edx, 0
    *(bytes<0>*)<sym> = t637;

    // 0x181000779: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2f8c0d42cdb2e906;

    // 0x18100078e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5594f99096b6f2e8;

    // 0x18100079e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5594f99096b6f2e7;

    // 0x1810007c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t638;
    *(uint8_t*)0x7fff001fed76 = t639;
    *(uint8_t*)0x7fff001fed75 = t640;
    *(uint8_t*)0x7fff001fed74 = t641;
    *(uint8_t*)0x7fff001fed73 = t642;
    *(uint8_t*)0x7fff001fed72 = t643;
    *(uint8_t*)0x7fff001fed71 = t644;
    *(uint64_t*)0x7fff001fed70 = v3069;

    // 0x1810007d4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t645;
    *(uint8_t*)0x7fff001fed6e = t646;
    *(uint8_t*)0x7fff001fed6d = t647;
    *(uint8_t*)0x7fff001fed6c = t648;
    *(uint8_t*)0x7fff001fed6b = t649;
    *(uint8_t*)0x7fff001fed6a = t650;
    *(uint8_t*)0x7fff001fed69 = t651;
    *(uint64_t*)0x7fff001fed68 = v3082;

    // 0x1810007f3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t652;
    *(uint8_t*)0x7fff001fed66 = t653;
    *(uint8_t*)0x7fff001fed65 = t654;
    *(uint8_t*)0x7fff001fed64 = t655;
    *(uint8_t*)0x7fff001fed63 = t656;
    *(uint8_t*)0x7fff001fed62 = t657;
    *(uint8_t*)0x7fff001fed61 = t658;
    *(uint64_t*)0x7fff001fed60 = v3099;

    // 0x181000802: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t659;
    *(uint8_t*)0x7fff001fee26 = t660;
    *(uint8_t*)0x7fff001fee25 = t661;
    *(uint8_t*)0x7fff001fee24 = t662;
    *(uint8_t*)0x7fff001fee23 = t663;
    *(uint8_t*)0x7fff001fee22 = t664;
    *(uint8_t*)0x7fff001fee21 = t665;
    *(uint64_t*)0x7fff001fee20 = v3112;

    // 0x18100080e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t666;
    *(uint8_t*)0x7fff001fed5e = t667;
    *(uint8_t*)0x7fff001fed5d = t668;
    *(uint8_t*)0x7fff001fed5c = t669;
    *(uint8_t*)0x7fff001fed5b = t670;
    *(uint8_t*)0x7fff001fed5a = t671;
    *(uint8_t*)0x7fff001fed59 = t672;
    *(uint64_t*)0x7fff001fed58 = v3125;

    // 0x18100081d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3138;

    // 0x181000829: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3151;

    // 0x181000864: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x18100088b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3164;

    // 0x1810008c8: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3342;

    // 0x1810009ca: cmp r10, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x1810009fc: and edx, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x181000a70: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3834;

    // 0x181000a8e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3874;

    // 0x181000a9a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3894;

    // 0x181000ac5: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3794;

    // 0x181000aff: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4022;

    // 0x181000b34: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4086;

    // 0x181000b42: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4115;

    // 0x181000c1a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x181000c32: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4396;

    // 0x181000c7d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81d210ab9056207b;

    // 0x181000cb2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4550;

    // 0x181000cc9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t675;
    *(uint8_t*)0x7fff001fedd6 = t676;
    *(uint8_t*)0x7fff001fedd5 = t677;
    *(uint8_t*)0x7fff001fedd4 = t678;
    *(uint8_t*)0x7fff001fedd3 = t679;
    *(uint8_t*)0x7fff001fedd2 = t680;
    *(uint8_t*)0x7fff001fedd1 = t681;
    *(uint64_t*)0x7fff001fedd0 = v4394;

    // 0x181000cee: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c93b3ff744e430;

    // 0x181000cf4: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2859;

    // 0x181000dfd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4951;

    // 0x181000e43: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001fed4f = t682;
    *(uint8_t*)0x7fff001fed4e = t683;
    *(uint8_t*)0x7fff001fed4d = t684;
    *(uint8_t*)0x7fff001fed4c = t685;
    *(uint8_t*)0x7fff001fed4b = t686;
    *(uint8_t*)0x7fff001fed4a = t687;
    *(uint8_t*)0x7fff001fed49 = t688;
    *(uint64_t*)0x7fff001fed48 = v5024;

    // 0x181000e47: and r11d, r13d
    *(bytes<0>*)<sym> = t689;

    // 0x181000e89: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t690;
    *(uint8_t*)0x7fff001fee16 = t691;
    *(uint8_t*)0x7fff001fee15 = t692;
    *(uint8_t*)0x7fff001fee14 = t693;
    *(uint8_t*)0x7fff001fee13 = t694;
    *(uint8_t*)0x7fff001fee12 = t695;
    *(uint8_t*)0x7fff001fee11 = t696;
    *(uint64_t*)0x7fff001fee10 = v5040;

    // 0x181000e90: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t697;
    *(uint8_t*)0x7fff001fee26 = t698;
    *(uint8_t*)0x7fff001fee25 = t699;
    *(uint8_t*)0x7fff001fee24 = t700;
    *(uint8_t*)0x7fff001fee23 = t701;
    *(uint8_t*)0x7fff001fee22 = t702;
    *(uint8_t*)0x7fff001fee21 = t703;
    *(uint64_t*)0x7fff001fee20 = v5150;

    // 0x181000efe: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t704;
    *(uint8_t*)0x7fff001fee0e = t705;
    *(uint8_t*)0x7fff001fee0d = t706;
    *(uint8_t*)0x7fff001fee0c = t707;
    *(uint8_t*)0x7fff001fee0b = t708;
    *(uint8_t*)0x7fff001fee0a = t709;
    *(uint8_t*)0x7fff001fee09 = t710;
    *(uint64_t*)0x7fff001fee08 = v5272;

    // 0x181000f7a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t711;
    *(uint8_t*)0x7fff001fee46 = t712;
    *(uint8_t*)0x7fff001fee45 = t713;
    *(uint8_t*)0x7fff001fee44 = t714;
    *(uint8_t*)0x7fff001fee43 = t715;
    *(uint8_t*)0x7fff001fee42 = t716;
    *(uint8_t*)0x7fff001fee41 = t717;
    *(uint64_t*)0x7fff001fee40 = v5396;

    // 0x181000f7e: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t718;
    *(uint8_t*)0x7fff001fee7e = t719;
    *(uint8_t*)0x7fff001fee7d = t720;
    *(uint8_t*)0x7fff001fee7c = t721;
    *(uint8_t*)0x7fff001fee7b = t722;
    *(uint8_t*)0x7fff001fee7a = t723;
    *(uint8_t*)0x7fff001fee79 = t724;
    *(uint64_t*)0x7fff001fee78 = v5320;

    // 0x181000fa8: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t725;
    *(uint8_t*)0x7fff001feebe = t726;
    *(uint8_t*)0x7fff001feebd = t727;
    *(uint8_t*)0x7fff001feebc = t728;
    *(uint8_t*)0x7fff001feebb = t729;
    *(uint8_t*)0x7fff001feeba = t730;
    *(uint8_t*)0x7fff001feeb9 = t731;
    *(uint64_t*)0x7fff001feeb8 = v5459;

    // 0x181000fbe: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t732;
    *(uint8_t*)0x7fff001feec6 = t733;
    *(uint8_t*)0x7fff001feec5 = t734;
    *(uint8_t*)0x7fff001feec4 = t735;
    *(uint8_t*)0x7fff001feec3 = t736;
    *(uint8_t*)0x7fff001feec2 = t737;
    *(uint8_t*)0x7fff001feec1 = t738;
    *(uint64_t*)0x7fff001feec0 = v5492;

    // 0x181000fe7: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t739;
    *(uint8_t*)0x7fff001feee6 = t740;
    *(uint8_t*)0x7fff001feee5 = t741;
    *(uint8_t*)0x7fff001feee4 = t742;
    *(uint8_t*)0x7fff001feee3 = t743;
    *(uint8_t*)0x7fff001feee2 = t744;
    *(uint8_t*)0x7fff001feee1 = t745;
    *(uint64_t*)0x7fff001feee0 = v5543;

    // 0x181001007: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t746;
    *(uint8_t*)0x7fff001fef0e = t747;
    *(uint8_t*)0x7fff001fef0d = t748;
    *(uint8_t*)0x7fff001fef0c = t749;
    *(uint8_t*)0x7fff001fef0b = t750;
    *(uint8_t*)0x7fff001fef0a = t751;
    *(uint8_t*)0x7fff001fef09 = t752;
    *(uint64_t*)0x7fff001fef08 = v5578;

    // 0x181001035: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t753;
    *(uint8_t*)0x7fff001fef7e = t754;
    *(uint8_t*)0x7fff001fef7d = t755;
    *(uint8_t*)0x7fff001fef7c = t756;
    *(uint8_t*)0x7fff001fef7b = t757;
    *(uint8_t*)0x7fff001fef7a = t758;
    *(uint8_t*)0x7fff001fef79 = t759;
    *(uint64_t*)0x7fff001fef78 = v5615;

    // 0x181001052: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5646;

    // 0x1810010d3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t760;
    *(uint8_t*)0x7fff001fefde = t761;
    *(uint8_t*)0x7fff001fefdd = t762;
    *(uint8_t*)0x7fff001fefdc = t763;
    *(uint8_t*)0x7fff001fefdb = t764;
    *(uint8_t*)0x7fff001fefda = t765;
    *(uint8_t*)0x7fff001fefd9 = t766;
    *(uint64_t*)0x7fff001fefd8 = v5796;

    // 0x18100110d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5861;

    // 0x180e51c67: push rbp
    *(uint8_t*)0x7fff001fee37 = t767;
    *(uint8_t*)0x7fff001fee36 = t768;
    *(uint8_t*)0x7fff001fee35 = t769;
    *(uint8_t*)0x7fff001fee34 = t770;
    *(uint8_t*)0x7fff001fee33 = t771;
    *(uint8_t*)0x7fff001fee32 = t772;
    *(uint8_t*)0x7fff001fee31 = t773;
    *(uint64_t*)0x7fff001fee30 = v6046;

    // 0x180e51c76: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t774;
    *(uint8_t*)0x7fff001fed4e = t775;
    *(uint8_t*)0x7fff001fed4d = t776;
    *(uint8_t*)0x7fff001fed4c = t777;
    *(uint8_t*)0x7fff001fed4b = t778;
    *(uint8_t*)0x7fff001fed4a = t779;
    *(uint8_t*)0x7fff001fed49 = t780;
    *(uint64_t*)0x7fff001fed48 = v6073;

    // 0x180e51c82: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t781;
    *(uint8_t*)0x7fff001fee16 = t782;
    *(uint8_t*)0x7fff001fee15 = t783;
    *(uint8_t*)0x7fff001fee14 = t784;
    *(uint8_t*)0x7fff001fee13 = t785;
    *(uint8_t*)0x7fff001fee12 = t786;
    *(uint8_t*)0x7fff001fee11 = t787;
    *(uint64_t*)0x7fff001fee10 = v6086;

    // 0x180e51c8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t788;
    *(uint8_t*)0x7fff001fedae = t789;
    *(uint8_t*)0x7fff001fedad = t790;
    *(uint8_t*)0x7fff001fedac = t791;
    *(uint8_t*)0x7fff001fedab = t792;
    *(uint8_t*)0x7fff001fedaa = t793;
    *(uint8_t*)0x7fff001feda9 = t794;
    *(uint64_t*)0x7fff001feda8 = v6099;

    // 0x180e51c97: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v6112;

    // 0x180e51cba: cmp rdi, rax
    *(bytes<0>*)<sym> = t795;

    // 0x180e51cc3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6146;

    // 0x180e51cd4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6165;

    // 0x180e51d24: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t796;
    *(uint8_t*)0x7fff001fed56 = t797;
    *(uint8_t*)0x7fff001fed55 = t798;
    *(uint8_t*)0x7fff001fed54 = t799;
    *(uint8_t*)0x7fff001fed53 = t800;
    *(uint8_t*)0x7fff001fed52 = t801;
    *(uint8_t*)0x7fff001fed51 = t802;
    *(uint64_t*)0x7fff001fed50 = v6262;

    // 0x180e51d37: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t803;
    *(uint8_t*)0x7fff001feda6 = t804;
    *(uint8_t*)0x7fff001feda5 = t805;
    *(uint8_t*)0x7fff001feda4 = t806;
    *(uint8_t*)0x7fff001feda3 = t807;
    *(uint8_t*)0x7fff001feda2 = t808;
    *(uint8_t*)0x7fff001feda1 = t809;
    *(uint64_t*)0x7fff001feda0 = v6279;

    // 0x180e51d46: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t810;
    *(uint8_t*)0x7fff001fed86 = t811;
    *(uint8_t*)0x7fff001fed85 = t812;
    *(uint8_t*)0x7fff001fed84 = t813;
    *(uint8_t*)0x7fff001fed83 = t814;
    *(uint8_t*)0x7fff001fed82 = t815;
    *(uint8_t*)0x7fff001fed81 = t816;
    *(uint64_t*)0x7fff001fed80 = v6292;

    // 0x180e51d55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t817;
    *(uint8_t*)0x7fff001fed7e = t818;
    *(uint8_t*)0x7fff001fed7d = t819;
    *(uint8_t*)0x7fff001fed7c = t820;
    *(uint8_t*)0x7fff001fed7b = t821;
    *(uint8_t*)0x7fff001fed7a = t822;
    *(uint8_t*)0x7fff001fed79 = t823;
    *(uint64_t*)0x7fff001fed78 = v6305;

    // 0x180e51d64: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t824;
    *(uint8_t*)0x7fff001fed5e = t825;
    *(uint8_t*)0x7fff001fed5d = t826;
    *(uint8_t*)0x7fff001fed5c = t827;
    *(uint8_t*)0x7fff001fed5b = t828;
    *(uint8_t*)0x7fff001fed5a = t829;
    *(uint8_t*)0x7fff001fed59 = t830;
    *(uint64_t*)0x7fff001fed58 = v6318;

    // 0x180e51d73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t831;
    *(uint8_t*)0x7fff001fee1e = t832;
    *(uint8_t*)0x7fff001fee1d = t833;
    *(uint8_t*)0x7fff001fee1c = t834;
    *(uint8_t*)0x7fff001fee1b = t835;
    *(uint8_t*)0x7fff001fee1a = t836;
    *(uint8_t*)0x7fff001fee19 = t837;
    *(uint64_t*)0x7fff001fee18 = v6331;

    // 0x180e51d7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6344;

    // 0x180e51db0: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e51db7: cmp r10, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e51df9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v5394;

    // 0x180e51e4d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6357;

    // 0x180e51eeb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6821;

    // 0x180e51f08: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t838;
    *(uint8_t*)0x7fff001fed9e = t839;
    *(uint8_t*)0x7fff001fed9d = t840;
    *(uint8_t*)0x7fff001fed9c = t841;
    *(uint8_t*)0x7fff001fed9b = t842;
    *(uint8_t*)0x7fff001fed9a = t843;
    *(uint8_t*)0x7fff001fed99 = t844;
    *(uint64_t*)0x7fff001fed98 = v6127;

    // 0x180e51f0f: cmp rdi, rax
    *(bytes<0>*)<sym> = t845;

    // 0x180e51f22: cmp rdi, rax
    *(bytes<0>*)<sym> = t846;

    // 0x180e51f53: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6927;

    // 0x180e51f5e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6896;

    // 0x180e51f7e: lea r11d, [rcx + 8]
    *(bytes<0>*)<sym> = t847;

    // 0x180e51f87: and r11d, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x180e51f96: cmp r11d, 8
    *(bytes<0>*)<sym> = t849;

    // 0x180e51f9d: add eax, ecx
    *(bytes<0>*)<sym> = t850;

    // 0x180e51fb0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t851;

    // 0x180e51fbc: movzx eax, cl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x180e51ff4: cmp r15, rax
    *(bytes<0>*)<sym> = v7151;

    // 0x180e5201d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x14;

    // 0x180e52035: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6987;

    // 0x180e52040: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e52078: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7315;

    // 0x180e52085: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e5208e: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520b1: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520c6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520cd: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e52159: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e5219c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e521df: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e521ea: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180e52214: movzx eax, al
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x180e5221e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7980;

    // 0x180e52296: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7fff001fed3f = t856;
    *(uint8_t*)0x7fff001fed3e = t857;
    *(uint8_t*)0x7fff001fed3d = t858;
    *(uint8_t*)0x7fff001fed3c = t859;
    *(uint8_t*)0x7fff001fed3b = t860;
    *(uint8_t*)0x7fff001fed3a = t861;
    *(uint8_t*)0x7fff001fed39 = t862;
    *(uint64_t*)0x7fff001fed38 = v8119;

    // 0x180e52386: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t863;
    *(uint8_t*)0x7fff001fedce = t864;
    *(uint8_t*)0x7fff001fedcd = t865;
    *(uint8_t*)0x7fff001fedcc = t866;
    *(uint8_t*)0x7fff001fedcb = t867;
    *(uint8_t*)0x7fff001fedca = t868;
    *(uint8_t*)0x7fff001fedc9 = t869;
    *(uint64_t*)0x7fff001fedc8 = v8406;

    // 0x180e523ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t870;
    *(uint8_t*)0x7fff001fedde = t871;
    *(uint8_t*)0x7fff001feddd = t872;
    *(uint8_t*)0x7fff001feddc = t873;
    *(uint8_t*)0x7fff001feddb = t874;
    *(uint8_t*)0x7fff001fedda = t875;
    *(uint8_t*)0x7fff001fedd9 = t876;
    *(uint64_t*)0x7fff001fedd8 = v8486;

    // 0x180e523d6: and eax, edi
    *(bytes<0>*)<sym> = t877;

    // 0x180e523db: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t878;
    *(uint8_t*)0x7fff001fee0e = t879;
    *(uint8_t*)0x7fff001fee0d = t880;
    *(uint8_t*)0x7fff001fee0c = t881;
    *(uint8_t*)0x7fff001fee0b = t882;
    *(uint8_t*)0x7fff001fee0a = t883;
    *(uint8_t*)0x7fff001fee09 = t884;
    *(uint64_t*)0x7fff001fee08 = v8509;

    // 0x180e52496: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8729;

    // 0x180e524da: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8809;

    // 0x180e524eb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8831;

    // 0x180e5251e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v8902;

    // 0x180e5256b: mov ecx, r12d
    *(bytes<0>*)<sym> = t885;

    // 0x180e52572: and ecx, r9d
    *(bytes<0>*)<sym> = t886;

    // 0x180e52575: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t887;
    *(uint8_t*)0x7fff001fed26 = t888;
    *(uint8_t*)0x7fff001fed25 = t889;
    *(uint8_t*)0x7fff001fed24 = t890;
    *(uint8_t*)0x7fff001fed23 = t891;
    *(uint8_t*)0x7fff001fed22 = t892;
    *(uint8_t*)0x7fff001fed21 = t893;
    *(uint64_t*)0x7fff001fed20 = v9016;

    // 0x180e52696: and ecx, r9d
    *(bytes<0>*)<sym> = t894;

    // 0x180e52699: and ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t895;

    // 0x180e526c8: and r11d, r14d
    *(bytes<0>*)<sym> = t896;

    // 0x180e526ce: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t897;
    *(uint8_t*)0x7fff001fed6e = t898;
    *(uint8_t*)0x7fff001fed6d = t899;
    *(uint8_t*)0x7fff001fed6c = t900;
    *(uint8_t*)0x7fff001fed6b = t901;
    *(uint8_t*)0x7fff001fed6a = t902;
    *(uint8_t*)0x7fff001fed69 = t903;
    *(uint64_t*)0x7fff001fed68 = v9401;

    // 0x180e5275c: mov r8d, r11d
    *(bytes<0>*)<sym> = t904;

    // 0x180e52770: movzx r14d, r14b
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x180e52774: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t907;
    *(uint8_t*)0x7fff001fedf6 = t908;
    *(uint8_t*)0x7fff001fedf5 = t909;
    *(uint8_t*)0x7fff001fedf4 = t910;
    *(uint8_t*)0x7fff001fedf3 = t911;
    *(uint8_t*)0x7fff001fedf2 = t912;
    *(uint8_t*)0x7fff001fedf1 = t913;
    *(uint64_t*)0x7fff001fedf0 = v9595;

    // 0x180e52778: movzx r8d, r8b
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x180e5277c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t916;
    *(uint8_t*)0x7fff001fedfe = t917;
    *(uint8_t*)0x7fff001fedfd = t918;
    *(uint8_t*)0x7fff001fedfc = t919;
    *(uint8_t*)0x7fff001fedfb = t920;
    *(uint8_t*)0x7fff001fedfa = t921;
    *(uint8_t*)0x7fff001fedf9 = t922;
    *(uint64_t*)0x7fff001fedf8 = v9610;

    // 0x180e52783: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t923;
    *(uint8_t*)0x7fff001fee2e = t924;
    *(uint8_t*)0x7fff001fee2d = t925;
    *(uint8_t*)0x7fff001fee2c = t926;
    *(uint8_t*)0x7fff001fee2b = t927;
    *(uint8_t*)0x7fff001fee2a = t928;
    *(uint8_t*)0x7fff001fee29 = t929;
    *(uint64_t*)0x7fff001fee28 = v9623;

    // 0x180e527de: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x59775286d7a4034a;

    // 0x180e52821: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x2d;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0x65;
    *(uint8_t*)0x7fff001fedbb = 0x41;
    *(uint8_t*)0x7fff001fedba = 0xa2;
    *(uint8_t*)0x7fff001fedb9 = 0xed;
    *(uint64_t*)0x7fff001fedb8 = v9811;

    // 0x180e52858: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9760;

    // 0x180e52866: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t930;
    *(uint8_t*)0x7fff001fee26 = t931;
    *(uint8_t*)0x7fff001fee25 = t932;
    *(uint8_t*)0x7fff001fee24 = t933;
    *(uint8_t*)0x7fff001fee23 = t934;
    *(uint8_t*)0x7fff001fee22 = t935;
    *(uint8_t*)0x7fff001fee21 = t936;
    *(uint64_t*)0x7fff001fee20 = v9914;

    // 0x180e5286a: mov ecx, r13d
    *(bytes<0>*)<sym> = t937;

    // 0x180e5287a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9953;

    // 0x180e52890: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t938;
    *(uint8_t*)0x7fff001fed1e = t939;
    *(uint8_t*)0x7fff001fed1d = t940;
    *(uint8_t*)0x7fff001fed1c = t941;
    *(uint8_t*)0x7fff001fed1b = t942;
    *(uint8_t*)0x7fff001fed1a = t943;
    *(uint8_t*)0x7fff001fed19 = t944;
    *(uint64_t*)0x7fff001fed18 = v9987;

    // 0x180e52a54: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t945;
    *(uint8_t*)0x7fff001fee16 = t946;
    *(uint8_t*)0x7fff001fee15 = t947;
    *(uint8_t*)0x7fff001fee14 = t948;
    *(uint8_t*)0x7fff001fee13 = t949;
    *(uint8_t*)0x7fff001fee12 = t950;
    *(uint8_t*)0x7fff001fee11 = t951;
    *(uint64_t*)0x7fff001fee10 = v10524;

    // 0x180e52a6e: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t952;
    *(uint8_t*)0x7fff001fee46 = t953;
    *(uint8_t*)0x7fff001fee45 = t954;
    *(uint8_t*)0x7fff001fee44 = t955;
    *(uint8_t*)0x7fff001fee43 = t956;
    *(uint8_t*)0x7fff001fee42 = t957;
    *(uint8_t*)0x7fff001fee41 = t958;
    *(uint64_t*)0x7fff001fee40 = v10561;

    // 0x180e52a71: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t959;
    *(uint8_t*)0x7fff001fee4e = t960;
    *(uint8_t*)0x7fff001fee4d = t961;
    *(uint8_t*)0x7fff001fee4c = t962;
    *(uint8_t*)0x7fff001fee4b = t963;
    *(uint8_t*)0x7fff001fee4a = t964;
    *(uint8_t*)0x7fff001fee49 = t965;
    *(uint64_t*)0x7fff001fee48 = v10047;

    // 0x180e52a75: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t966;
    *(uint8_t*)0x7fff001fee7e = t967;
    *(uint8_t*)0x7fff001fee7d = t968;
    *(uint8_t*)0x7fff001fee7c = t969;
    *(uint8_t*)0x7fff001fee7b = t970;
    *(uint8_t*)0x7fff001fee7a = t971;
    *(uint8_t*)0x7fff001fee79 = t972;
    *(uint64_t*)0x7fff001fee78 = v10514;

    // 0x180e52aa1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t973;
    *(uint8_t*)0x7fff001feda6 = t974;
    *(uint8_t*)0x7fff001feda5 = t975;
    *(uint8_t*)0x7fff001feda4 = t976;
    *(uint8_t*)0x7fff001feda3 = t977;
    *(uint8_t*)0x7fff001feda2 = t978;
    *(uint8_t*)0x7fff001feda1 = t979;
    *(uint64_t*)0x7fff001feda0 = v10619;

    // 0x180e52aaf: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t980;
    *(uint8_t*)0x7fff001fedae = t981;
    *(uint8_t*)0x7fff001fedad = t982;
    *(uint8_t*)0x7fff001fedac = t983;
    *(uint8_t*)0x7fff001fedab = t984;
    *(uint8_t*)0x7fff001fedaa = t985;
    *(uint8_t*)0x7fff001feda9 = t986;
    *(uint64_t*)0x7fff001feda8 = v10640;

    // 0x180e52acc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t987;
    *(uint8_t*)0x7fff001fedd6 = t988;
    *(uint8_t*)0x7fff001fedd5 = t989;
    *(uint8_t*)0x7fff001fedd4 = t990;
    *(uint8_t*)0x7fff001fedd3 = t991;
    *(uint8_t*)0x7fff001fedd2 = t992;
    *(uint8_t*)0x7fff001fedd1 = t993;
    *(uint64_t*)0x7fff001fedd0 = v10666;

    // 0x180e52ae4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t994;
    *(uint8_t*)0x7fff001fedce = t995;
    *(uint8_t*)0x7fff001fedcd = t996;
    *(uint8_t*)0x7fff001fedcc = t997;
    *(uint8_t*)0x7fff001fedcb = t998;
    *(uint8_t*)0x7fff001fedca = t999;
    *(uint8_t*)0x7fff001fedc9 = t1000;
    *(uint64_t*)0x7fff001fedc8 = v10705;

    // 0x180e52af9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t1001;
    *(uint8_t*)0x7fff001fedc6 = t1002;
    *(uint8_t*)0x7fff001fedc5 = t1003;
    *(uint8_t*)0x7fff001fedc4 = t1004;
    *(uint8_t*)0x7fff001fedc3 = t1005;
    *(uint8_t*)0x7fff001fedc2 = t1006;
    *(uint8_t*)0x7fff001fedc1 = t1007;
    *(uint64_t*)0x7fff001fedc0 = v10729;

    // 0x180e52b2a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1008;
    *(uint8_t*)0x7fff001fed86 = t1009;
    *(uint8_t*)0x7fff001fed85 = t1010;
    *(uint8_t*)0x7fff001fed84 = t1011;
    *(uint8_t*)0x7fff001fed83 = t1012;
    *(uint8_t*)0x7fff001fed82 = t1013;
    *(uint8_t*)0x7fff001fed81 = t1014;
    *(uint64_t*)0x7fff001fed80 = v10773;

    // 0x180e52b53: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1015;
    *(uint8_t*)0x7fff001fedde = t1016;
    *(uint8_t*)0x7fff001feddd = t1017;
    *(uint8_t*)0x7fff001feddc = t1018;
    *(uint8_t*)0x7fff001feddb = t1019;
    *(uint8_t*)0x7fff001fedda = t1020;
    *(uint8_t*)0x7fff001fedd9 = t1021;
    *(uint64_t*)0x7fff001fedd8 = v10826;

    // 0x180e52b5d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1022;
    *(uint8_t*)0x7fff001fed36 = t1023;
    *(uint8_t*)0x7fff001fed35 = t1024;
    *(uint8_t*)0x7fff001fed34 = t1025;
    *(uint8_t*)0x7fff001fed33 = t1026;
    *(uint8_t*)0x7fff001fed32 = t1027;
    *(uint8_t*)0x7fff001fed31 = t1028;
    *(uint64_t*)0x7fff001fed30 = v10845;

    // 0x180e52b78: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1029;
    *(uint8_t*)0x7fff001fed2e = t1030;
    *(uint8_t*)0x7fff001fed2d = t1031;
    *(uint8_t*)0x7fff001fed2c = t1032;
    *(uint8_t*)0x7fff001fed2b = t1033;
    *(uint8_t*)0x7fff001fed2a = t1034;
    *(uint8_t*)0x7fff001fed29 = t1035;
    *(uint64_t*)0x7fff001fed28 = v10875;

    // 0x180e52ba1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1036;
    *(uint8_t*)0x7fff001fed7e = t1037;
    *(uint8_t*)0x7fff001fed7d = t1038;
    *(uint8_t*)0x7fff001fed7c = t1039;
    *(uint8_t*)0x7fff001fed7b = t1040;
    *(uint8_t*)0x7fff001fed7a = t1041;
    *(uint8_t*)0x7fff001fed79 = t1042;
    *(uint64_t*)0x7fff001fed78 = v10918;

    // 0x180e52bc1: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10953;

    // 0x180e52bef: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10994;

    // 0x180e52c07: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11029;

    // 0x180e52c25: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11070;

    // 0x180e52c45: and r11d, edx
    *(bytes<0>*)<sym> = t1043;

    // 0x180e52c8a: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1044;
    *(uint8_t*)0x7fff001feebe = t1045;
    *(uint8_t*)0x7fff001feebd = t1046;
    *(uint8_t*)0x7fff001feebc = t1047;
    *(uint8_t*)0x7fff001feebb = t1048;
    *(uint8_t*)0x7fff001feeba = t1049;
    *(uint8_t*)0x7fff001feeb9 = t1050;
    *(uint64_t*)0x7fff001feeb8 = v11201;

    // 0x180e52cf3: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1051;
    *(uint8_t*)0x7fff001feec6 = t1052;
    *(uint8_t*)0x7fff001feec5 = t1053;
    *(uint8_t*)0x7fff001feec4 = t1054;
    *(uint8_t*)0x7fff001feec3 = t1055;
    *(uint8_t*)0x7fff001feec2 = t1056;
    *(uint8_t*)0x7fff001feec1 = t1057;
    *(uint64_t*)0x7fff001feec0 = v11337;

    // 0x180e52d4c: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1058;
    *(uint8_t*)0x7fff001fef0e = t1059;
    *(uint8_t*)0x7fff001fef0d = t1060;
    *(uint8_t*)0x7fff001fef0c = t1061;
    *(uint8_t*)0x7fff001fef0b = t1062;
    *(uint8_t*)0x7fff001fef0a = t1063;
    *(uint8_t*)0x7fff001fef09 = t1064;
    *(uint64_t*)0x7fff001fef08 = v11474;

    // 0x180e52dda: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1065;
    *(uint8_t*)0x7fff001fef36 = t1066;
    *(uint8_t*)0x7fff001fef35 = t1067;
    *(uint8_t*)0x7fff001fef34 = t1068;
    *(uint8_t*)0x7fff001fef33 = t1069;
    *(uint8_t*)0x7fff001fef32 = t1070;
    *(uint8_t*)0x7fff001fef31 = t1071;
    *(uint64_t*)0x7fff001fef30 = v11626;

    // 0x180e52df4: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11677;

    // 0x180e52e3a: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1072;
    *(uint8_t*)0x7fff001fefde = t1073;
    *(uint8_t*)0x7fff001fefdd = t1074;
    *(uint8_t*)0x7fff001fefdc = t1075;
    *(uint8_t*)0x7fff001fefdb = t1076;
    *(uint8_t*)0x7fff001fefda = t1077;
    *(uint8_t*)0x7fff001fefd9 = t1078;
    *(uint64_t*)0x7fff001fefd8 = v11758;

    // 0x180e52e5f: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1079;
    *(uint8_t*)0x7fff001fefe6 = t1080;
    *(uint8_t*)0x7fff001fefe5 = t1081;
    *(uint8_t*)0x7fff001fefe4 = t1082;
    *(uint8_t*)0x7fff001fefe3 = t1083;
    *(uint8_t*)0x7fff001fefe2 = t1084;
    *(uint8_t*)0x7fff001fefe1 = t1085;
    *(uint64_t*)0x7fff001fefe0 = v11799;

    // 0x1803ad587: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad58c;

    // 0x1803ad594: call 0x180097f80
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad599;

    // 0x180097f80: push r15
    *(uint8_t*)0x7fff001feff7 = t1086;
    *(uint8_t*)0x7fff001feff6 = t1087;
    *(uint8_t*)0x7fff001feff5 = t1088;
    *(uint8_t*)0x7fff001feff4 = t1089;
    *(uint8_t*)0x7fff001feff3 = t1090;
    *(uint8_t*)0x7fff001feff2 = t1091;
    *(uint8_t*)0x7fff001feff1 = t1092;
    *(uint64_t*)0x7fff001feff0 = v11948;

    // 0x180097f82: push r14
    *(uint8_t*)0x7fff001fefef = t1093;
    *(uint8_t*)0x7fff001fefee = t1094;
    *(uint8_t*)0x7fff001fefed = t1095;
    *(uint8_t*)0x7fff001fefec = t1096;
    *(uint8_t*)0x7fff001fefeb = t1097;
    *(uint8_t*)0x7fff001fefea = t1098;
    *(uint8_t*)0x7fff001fefe9 = t1099;
    *(uint64_t*)0x7fff001fefe8 = v11952;

    // 0x180097f84: push r13
    *(uint8_t*)0x7fff001fefe7 = t1100;
    *(uint8_t*)0x7fff001fefe6 = t1101;
    *(uint8_t*)0x7fff001fefe5 = t1102;
    *(uint8_t*)0x7fff001fefe4 = t1103;
    *(uint8_t*)0x7fff001fefe3 = t1104;
    *(uint8_t*)0x7fff001fefe2 = t1105;
    *(uint8_t*)0x7fff001fefe1 = t1106;
    *(uint64_t*)0x7fff001fefe0 = v11972;

    // 0x180097f86: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11962;

    // 0x180097f88: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1107;
    *(uint8_t*)0x7fff001fefd6 = t1108;
    *(uint8_t*)0x7fff001fefd5 = t1109;
    *(uint8_t*)0x7fff001fefd4 = t1110;
    *(uint8_t*)0x7fff001fefd3 = t1111;
    *(uint8_t*)0x7fff001fefd2 = t1112;
    *(uint8_t*)0x7fff001fefd1 = t1113;
    *(uint64_t*)0x7fff001fefd0 = v11968;

    // 0x180097f89: push rdi
    *(uint8_t*)0x7fff001fefcf = t1114;
    *(uint8_t*)0x7fff001fefce = t1115;
    *(uint8_t*)0x7fff001fefcd = t1116;
    *(uint8_t*)0x7fff001fefcc = t1117;
    *(uint8_t*)0x7fff001fefcb = t1118;
    *(uint8_t*)0x7fff001fefca = t1119;
    *(uint8_t*)0x7fff001fefc9 = t1120;
    *(uint64_t*)0x7fff001fefc8 = v11926;

    // 0x180097f8a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1121;
    *(uint8_t*)0x7fff001fefc6 = t1122;
    *(uint8_t*)0x7fff001fefc5 = t1123;
    *(uint8_t*)0x7fff001fefc4 = t1124;
    *(uint8_t*)0x7fff001fefc3 = t1125;
    *(uint8_t*)0x7fff001fefc2 = t1126;
    *(uint8_t*)0x7fff001fefc1 = t1127;
    *(uint64_t*)0x7fff001fefc0 = v11982;

    // 0x180097f8b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1128;
    *(uint8_t*)0x7fff001fefbe = t1129;
    *(uint8_t*)0x7fff001fefbd = t1130;
    *(uint8_t*)0x7fff001fefbc = t1131;
    *(uint8_t*)0x7fff001fefbb = t1132;
    *(uint8_t*)0x7fff001fefba = t1133;
    *(uint8_t*)0x7fff001fefb9 = t1134;
    *(uint64_t*)0x7fff001fefb8 = v11960;

    // 0x180097f90: mov ebp, r8d
    *(bytes<0>*)<sym> = t1135;

    // 0x180097fcc: mov dword ptr [rsp + 0x2c], ebp
    *(uint8_t*)0x7fff001fef8f = t1136;
    *(uint8_t*)0x7fff001fef8e = t1137;
    *(uint8_t*)0x7fff001fef8d = t1138;
    *(uint8_t*)0x7fff001fef8c = t1139;
    *(uint32_t*)0x7fff001fef8c = v12108;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1140;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1141;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1142;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1143;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1144;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1145;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1146;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1147;

    // 0x180098057: mov ecx, r12d
    *(bytes<0>*)<sym> = t1148;

    // 0x18009806a: cmp r15, r13
    *(bytes<0>*)<sym> = v12421;

    // 0x180098094: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef8b = t1149;
    *(uint8_t*)0x7fff001fef8a = t1150;
    *(uint8_t*)0x7fff001fef89 = t1151;
    *(uint8_t*)0x7fff001fef88 = t1152;
    *(uint32_t*)0x7fff001fef88 = t1153;

    // 0x180098099: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12417;

    // 0x1800980b6: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t1154;
    *(uint8_t*)0x7fff001fef96 = t1155;
    *(uint8_t*)0x7fff001fef95 = t1156;
    *(uint8_t*)0x7fff001fef94 = t1157;
    *(uint8_t*)0x7fff001fef93 = t1158;
    *(uint8_t*)0x7fff001fef92 = t1159;
    *(uint8_t*)0x7fff001fef91 = t1160;
    *(uint64_t*)0x7fff001fef90 = v11942;

    // 0x1800980f4: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x9;
    *(uint8_t*)0x7fff001fef59 = 0x80;
    *(uint64_t*)0x7fff001fef58 = 0x1800980f7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v12421;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef4f = t1161;
    *(uint8_t*)0x7fff001fef4e = t1162;
    *(uint8_t*)0x7fff001fef4d = t1163;
    *(uint8_t*)0x7fff001fef4c = t1164;
    *(uint8_t*)0x7fff001fef4b = t1165;
    *(uint8_t*)0x7fff001fef4a = t1166;
    *(uint8_t*)0x7fff001fef49 = t1167;
    *(uint64_t*)0x7fff001fef48 = v12361;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef47 = t1168;
    *(uint8_t*)0x7fff001fef46 = t1169;
    *(uint8_t*)0x7fff001fef45 = t1170;
    *(uint8_t*)0x7fff001fef44 = t1171;
    *(uint8_t*)0x7fff001fef43 = t1172;
    *(uint8_t*)0x7fff001fef42 = t1173;
    *(uint8_t*)0x7fff001fef41 = t1174;
    *(uint64_t*)0x7fff001fef40 = v12400;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef3f = t1175;
    *(uint8_t*)0x7fff001fef3e = t1176;
    *(uint8_t*)0x7fff001fef3d = t1177;
    *(uint8_t*)0x7fff001fef3c = t1178;
    *(uint8_t*)0x7fff001fef3b = t1179;
    *(uint8_t*)0x7fff001fef3a = t1180;
    *(uint8_t*)0x7fff001fef39 = t1181;
    *(uint64_t*)0x7fff001fef38 = v12159;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef37 = t1182;
    *(uint8_t*)0x7fff001fef36 = t1183;
    *(uint8_t*)0x7fff001fef35 = t1184;
    *(uint8_t*)0x7fff001fef34 = t1185;
    *(uint8_t*)0x7fff001fef33 = t1186;
    *(uint8_t*)0x7fff001fef32 = t1187;
    *(uint8_t*)0x7fff001fef31 = t1188;
    *(uint64_t*)0x7fff001fef30 = v12211;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef2f = t1189;
    *(uint8_t*)0x7fff001fef2e = t1190;
    *(uint8_t*)0x7fff001fef2d = t1191;
    *(uint8_t*)0x7fff001fef2c = t1192;
    *(uint8_t*)0x7fff001fef2b = t1193;
    *(uint8_t*)0x7fff001fef2a = t1194;
    *(uint8_t*)0x7fff001fef29 = t1195;
    *(uint64_t*)0x7fff001fef28 = v12111;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x18;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feef7 = t1196;
    *(uint8_t*)0x7fff001feef6 = t1197;
    *(uint8_t*)0x7fff001feef5 = t1198;
    *(uint8_t*)0x7fff001feef4 = t1199;
    *(uint8_t*)0x7fff001feef3 = t1200;
    *(uint8_t*)0x7fff001feef2 = t1201;
    *(uint8_t*)0x7fff001feef1 = t1202;
    *(uint64_t*)0x7fff001feef0 = v12606;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v12677;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feee7 = t1203;
    *(uint8_t*)0x7fff001feee6 = t1204;
    *(uint8_t*)0x7fff001feee5 = t1205;
    *(uint8_t*)0x7fff001feee4 = t1206;
    *(uint8_t*)0x7fff001feee3 = t1207;
    *(uint8_t*)0x7fff001feee2 = t1208;
    *(uint8_t*)0x7fff001feee1 = t1209;
    *(uint64_t*)0x7fff001feee0 = v12608;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1210;
```
