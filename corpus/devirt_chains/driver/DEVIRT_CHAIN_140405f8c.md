# Devirtualized pseudocode — chain driver_140405f8c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140405f8c` |
| seed | `0x6243343698d0d98f` |
| insns_emulated | `4000` |
| expected_insns | `880` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140b27407` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3395 |
| raw mem_writes | 4234 |
| stmts after lifting | 7629 |
| constant-only writes before fold | 5191 |
| constant-only writes after fold  | 5191 |
| byte-stores coalesced | 465 |
| stmts killed by DCE | 3894 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7d78b2d8b9e72e45
   rcx = 0x5336f0282db1eaa0
   rdx = 0xa47a3555df8823a0
   r12 = 0x7fff001fee40
   r13 = 0xbb185d7263a6c53d
   rsp = 0x7fff001feb40
   rip = 0x140b2740a
```

## CSE common sub-expressions

```
    t1 = (v3742 ^ v3740)
    t2 = (v3744 * v3740)
    t3 = (v3755 >> 0x3c)
    t4 = (v3764 >> 0x20)
    t5 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
    t6 = (v3773 ^ v3751)
    t7 = (v3789 ^ v3787)
    t8 = (v3791 * v3787)
    t9 = (v3802 >> 0x3c)
   t10 = (v3811 >> 0x20)
   t11 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t12 = (v3780 * v3740)
   t13 = (v3820 ^ v3798)
   t14 = (v3831 * v3787)
   t15 = (v3827 ^ v3838)
   t16 = (v3849 ^ v3842)
   t17 = concat(0x0, ((v3863 == 0) ? 0x1 : 0x0))
   t18 = (v3880 ^ v3878)
   t19 = (v3882 * v3878)
   t20 = (v3893 >> 0x3c)
   t21 = (v3902 >> 0x20)
   t22 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t23 = (v3911 ^ v3889)
   t24 = (v3918 * v3878)
   t25 = (v3925 ^ v3838)
   t26 = (v3947 ^ v3929)
   t27 = concat(0x0, ((v3961 == 0) ? 0x1 : 0x0))
   t28 = (v3989 ^ v3987)
   t29 = (v3991 * v3987)
   t30 = (v4002 >> 0x3c)
   t31 = (v4011 >> 0x20)
   t32 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t33 = (v4020 ^ v3998)
   t34 = (v4027 * v3987)
   t35 = (v4034 ^ v3838)
   t36 = (v4045 ^ v4038)
   t37 = concat(0x0, ((v4059 == 0) ? 0x1 : 0x0))
   t38 = (v4078 ^ v4076)
   t39 = (v4082 * v4076)
   t40 = (v4093 >> 0x3c)
   t41 = (v4102 >> 0x20)
   t42 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t43 = (v4120 ^ v4118)
   t44 = (v4122 * v4118)
   t45 = (v4133 >> 0x3c)
   t46 = (v4142 >> 0x20)
   t47 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t48 = (v4111 ^ v4089)
   t49 = (v4158 * v4076)
   t50 = (v4151 ^ v4129)
   t51 = (v4169 * v4118)
   t52 = (v4176 ^ v4165)
   t53 = (v4187 ^ v4180)
   t54 = (v4209 ^ v4196)
   t55 = (v4211 * v4196)
   t56 = (v4222 >> 0x3c)
   t57 = (v4231 >> 0x20)
   t58 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t59 = (v4240 ^ v4218)
   t60 = (v4247 * v4196)
   t61 = (v4254 ^ v4165)
   t62 = (v4265 ^ v4258)
   t63 = (v4267 | v4189)
   t64 = concat(extract<63:8>(v4189), ((v4292 == 1) ? 0x1 : 0x0))
   t65 = (v4298 ^ v4296)
   t66 = (v4300 * v4296)
   t67 = (v4311 >> 0x3c)
   t68 = (v4320 >> 0x20)
   t69 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t70 = concat(extract<63:8>(v4189), 0x0)
   t71 = (v4329 ^ v4307)
   t72 = (v4343 * v4296)
   t73 = (v4350 ^ v4165)
   t74 = concat(0x0, ((v4369 == 1) ? 0x1 : 0x0))
   t75 = (v4401 ^ v4399)
   t76 = (v4405 * v4399)
   t77 = (v4416 >> 0x3c)
   t78 = (v4425 >> 0x20)
   t79 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t80 = (v4443 ^ v4441)
   t81 = (v4447 * v4441)
   t82 = (v4458 >> 0x3c)
   t83 = (v4467 >> 0x20)
   t84 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t85 = (v4434 ^ v4412)
   t86 = (v4483 * v4399)
   t87 = (v4476 ^ v4454)
   t88 = (v4494 * v4441)
   t89 = (v4501 ^ v4490)
   t90 = (v4512 ^ v4505)
   t91 = (v4523 ^ v4521)
   t92 = (v4536 * v4521)
   t93 = (v4547 >> 0x3c)
   t94 = (v4556 >> 0x20)
   t95 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t96 = (v4565 ^ v4543)
   t97 = (v4572 * v4521)
   t98 = (v4579 ^ v4490)
   t99 = (v4590 ^ v4583)
  t100 = (v4592 | v4514)
  t101 = concat(extract<63:8>(v4514), ((v4615 == 1) ? 0x1 : 0x0))
  t102 = (v4621 ^ v4619)
  t103 = (v4623 * v4619)
  t104 = (v4634 >> 0x3c)
  t105 = (v4643 >> 0x20)
  t106 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
  t107 = concat(extract<63:8>(v4514), 0x0)
  t108 = (v4652 ^ v4630)
  t109 = (v4666 * v4619)
  t110 = (v4673 ^ v4490)
  t111 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
  t112 = (v4072 | v3974)
  t113 = (v3876 | v4718)
  t114 = (v4725 | v2820)
  t115 = (v4806 * v4799)
  t116 = (v4814 ^ v4812)
  t117 = (v4816 * v4812)
  t118 = (v4827 >> 0x3c)
  t119 = (v4836 >> 0x20)
  t120 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
  t121 = (v4852 + v4808)
  t122 = (v4845 ^ v4823)
  t123 = (v4864 * v4812)
  t124 = (v4877 ^ v4875)
  t125 = (v4879 * v4875)
  t126 = (v4890 >> 0x3c)
  t127 = (v4899 >> 0x20)
  t128 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
  t129 = (v4908 ^ v4886)
  t130 = (v4926 ^ v4924)
  t131 = (v4928 * v4924)
  t132 = (v4939 >> 0x3c)
  t133 = (v4948 >> 0x20)
  t134 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t135 = (v4922 * v4875)
  t136 = (v4957 ^ v4935)
  t137 = (v4968 * v4924)
  t138 = (v4975 ^ v4871)
  t139 = (v4988 ^ v4986)
  t140 = (v4990 * v4986)
  t141 = (v5001 >> 0x3c)
  t142 = (v5010 >> 0x20)
  t143 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
  t144 = (v5026 ^ v4979)
  t145 = (v5019 ^ v4997)
  t146 = (v5035 * v4986)
  t147 = (v4862 * v2053)
  t148 = (v5042 ^ v4871)
  t149 = (v5070 ^ v5063)
  t150 = (v5079 ^ v4871)
  t151 = (v5099 + v5081)
  t152 = (v5072 | v5028)
  t153 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
  t154 = (v5127 ^ v5125)
  t155 = (v5129 * v5125)
  t156 = (v5140 >> 0x3c)
  t157 = (v5149 >> 0x20)
  t158 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t159 = (v5158 ^ v5136)
  t160 = (v5277 * v5125)
  t161 = (v5284 ^ v4871)
  t162 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5309)
  t164 = (v5328 | v3858)
  t165 = (v5101 * v5310)
  t166 = (v5354 - v5337)
  t167 = (v5330 | v4054)
  t168 = concat(0x0, ((v5384 == 1) ? 0x1 : 0x0))
  t169 = (v3738 ^ v5395)
  t170 = (v5397 * v5395)
  t171 = (v5408 >> 0x3c)
  t172 = (v5417 >> 0x20)
  t173 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t174 = (v5426 ^ v5404)
  t175 = (v5433 * v5395)
  t176 = (v5440 ^ v3838)
  t177 = (v5459 - v5451)
  t178 = (v5469 + v5461)
  t179 = (v5481 ^ v5479)
  t180 = (v5483 * v5479)
  t181 = (v5494 >> 0x3c)
  t182 = (v5503 >> 0x20)
  t183 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t184 = (v5512 ^ v5490)
  t185 = (v5533 * v5479)
  t186 = (v5540 ^ v4165)
  t187 = (v5562 - v5525)
  t188 = (v5576 - v5525)
  t189 = (v5594 + v5586)
  t190 = (v5606 ^ v5604)
  t191 = (v5608 * v5604)
  t192 = (v5619 >> 0x3c)
  t193 = (v5628 >> 0x20)
  t194 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t195 = (v5637 ^ v5615)
  t196 = (v5644 * v5604)
  t197 = (v5651 ^ v4490)
  t198 = (v5687 - v5525)
  t199 = (v5713 - v5679)
  t200 = (v5737 + v5729)
  t201 = (v5679 + v5747)
  t202 = (v5765 + v5757)
  t203 = (v5180 - v5856)
  t204 = (v5896 - v5856)
  t205 = zext<?>(v5990)
  t206 = zext<?>(v5993)
  t207 = (v6001 >> 0x18)
  t208 = concat(0x0, ((v6021 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6029)
  t210 = (v6038 << 0x18)
  t211 = (v5994 | v6040)
  t212 = (v6003 >> 0x30)
  t213 = concat(0x0, ((v6073 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6077)
  t215 = zext<?>(v6085)
  t216 = (v6094 & v6047)
  t217 = (v6086 << 0x30)
  t218 = (v6096 | v6103)
  t219 = (v6230 + v5444)
  t220 = (v6268 - v6110)
  t221 = (v6345 * v5310)
  t222 = (v6351 + v6347)
  t223 = (v6386 + v6378)
  t224 = (v6430 + v6422)
  t225 = (v6554 * v6556)
  t226 = (v6556 - v6562)
  t227 = (v6558 - v6562)
  t228 = (v6762 - v2865)
  t229 = (v6764 - v6163)
  t230 = (v6782 + v6780)
  t231 = (v6524 + v6799)
  t232 = (v6830 - v6822)
  t233 = (v6832 + v6840)
  t234 = (v6856 - v6822)
  t235 = (v6866 + v6840)
  t236 = (v6955 + v6953)
  t237 = (v6983 + v6981)
  t238 = (v7034 * v5310)
  t239 = (v7036 + v7040)
  t240 = (v7040 - v7050)
  t241 = (v7060 + v7052)
  t242 = (v7074 + v5544)
  t243 = (v7076 + v7084)
  t244 = (v7104 + v6953)
  t245 = (v7124 + v7122)
  t246 = (v7163 + v7155)
  t247 = (v7185 + v7177)
  t248 = (v7239 + v7231)
  t249 = (v7241 + v5781)
  t250 = (v8308 & v8306)
  t251 = (0x108 + v8304)
  t252 = (v8317 & v8306)
  t253 = (v8326 >> 0x25)
  t254 = zext<?>(v8356)
  t255 = zext<?>(v8370)
  t256 = (v8371 << 0x25)
  t257 = (v8379 | v8319)
  t258 = (v8446 - v8386)
  t259 = (v8553 + v7552)
  t260 = (v8808 - v8734)
  t261 = (v8842 + v8810)
  t262 = (v8914 - v8734)
  t263 = (v8916 + v8736)
  t264 = (v8942 + v8734)
  t265 = (0x10c + v8304)
  t266 = (v8983 & v8306)
  t267 = zext<?>(v9000)
  t268 = zext<?>(v9003)
  t269 = (v9004 << 0x25)
  t270 = (v9012 | v8985)
  t271 = (v9026 - v9019)
  t272 = zext<?>(v9042)
  t273 = zext<?>(v9045)
  t274 = zext<?>(v9062)
  t275 = zext<?>(v9065)
  t276 = (v9073 >> 0x17)
  t277 = zext<?>(v9093)
  t278 = zext<?>(v9096)
  t279 = zext<?>(v9119)
  t280 = zext<?>(v9122)
  t281 = (v9123 << 0x17)
  t282 = (v9066 | v9133)
  t283 = zext<?>(v9147)
  t284 = (v9155 >> 0x2e)
  t285 = zext<?>(v9172)
  t286 = zext<?>(v9175)
  t287 = (v9176 << 0x2e)
  t288 = (v9140 & v9191)
  t289 = (v9193 - v9019)
  t290 = (v9200 + v9184)
  t291 = zext<?>(v9365)
  t292 = zext<?>(v9370)
  t293 = zext<?>(v9385)
  t294 = zext<?>(v9388)
  t295 = (v9396 >> 0x17)
  t296 = zext<?>(v9405)
  t297 = zext<?>(v9419)
  t298 = zext<?>(v9444)
  t299 = zext<?>(v9447)
  t300 = (v9448 << 0x17)
  t301 = (v9389 | v9460)
  t302 = zext<?>(v9474)
  t303 = (v9482 >> 0x2e)
  t304 = zext<?>(v9512)
  t305 = (v9513 << 0x2e)
  t306 = (v9467 & v9547)
  t307 = (v9549 - v9556)
  t308 = (v9558 + v9540)
  t309 = zext<?>(v9602)
  t310 = zext<?>(v9605)
  t311 = zext<?>(v9621)
  t312 = (v9622 << 0x17)
  t313 = (v9606 | v9632)
  t314 = zext<?>(v9646)
  t315 = zext<?>(v9662)
  t316 = (v9663 << 0x2e)
  t317 = (v9639 & v9547)
  t318 = (v9678 | v9671)
  t319 = (v9703 - v9556)
  t320 = (v10698 + v10690)
  t321 = zext<?>(v10729)
  t322 = zext<?>(v10734)
  t323 = zext<?>(v10752)
  t324 = (v10753 << 0x17)
  t325 = (v10735 | v10763)
  t326 = zext<?>(v10777)
  t327 = zext<?>(v10795)
  t328 = (v10796 << 0x2e)
  t329 = (v10770 & v10813)
  t330 = (v10815 | v10811)
  t331 = (v10861 - v10863)
  t332 = (v10865 + v10822)
  t333 = (v10863 + v10842)
  t334 = (v10915 + v10913)
  t335 = (v10917 & v10925)
  t336 = zext<?>(v10944)
  t337 = (v10945 << 0x25)
  t338 = (v10953 | v10927)
  t339 = (v10668 - v10960)
  t340 = (v11001 - v10960)
  t341 = (v12144 - v12146)
  t342 = (v12177 + v12175)
  t343 = (v12179 & v12187)
  t344 = zext<?>(v12206)
  t345 = (v12207 << 0x25)
  t346 = (v12215 | v12189)
  t347 = (v12146 - v12222)
  t348 = (v12342 - v12222)
  t349 = (v13631 - v13633)
  t350 = (v13643 + v13635)
  t351 = (v13659 + v13633)
  t352 = (0x264 + v13671)
  t353 = (v13673 & v13675)
  t354 = zext<?>(v13696)
  t355 = zext<?>(v13699)
  t356 = (v13700 << 0x25)
  t357 = (v13708 | v13677)
  t358 = (v13722 - v13715)
  t359 = (v13635 + v13755)
  t360 = (v13755 - v13633)
  t361 = (v13765 + v10822)
  t362 = (v13793 + v13633)
  t363 = (0x274 + v13671)
  t364 = (v13828 & v13675)
  t365 = zext<?>(v13847)
  t366 = (v13848 << 0x25)
  t367 = (v13856 | v13830)
  t368 = (v13629 - v13870)
  t369 = (v13989 - v13870)
  t370 = (v14966 & v14968)
  t371 = (0x58 + v14964)
  t372 = (v14977 & v14968)
  t373 = (v14964 >> 0x25)
  t374 = zext<?>(v15001)
  t375 = (v15002 << 0x25)
  t376 = (v15022 | v14979)
  t377 = (v15069 - v15029)
  t378 = (v16451 & v16086)
  t379 = (0x15c + v16449)
  t380 = (v16471 & v16086)
  t381 = (v16480 >> 0x24)
  t382 = zext<?>(v16508)
  t383 = zext<?>(v16511)
  t384 = (v16512 << 0x24)
  t385 = (v16520 | v16473)
  t386 = (v15216 - v16527)
  t387 = (v16527 - v16542)
  t388 = (v16552 + v16544)
  t389 = (v17693 ^ v17689)
  t390 = (v17695 * v17689)
  t391 = (v17706 >> 0x3c)
  t392 = (v17715 >> 0x20)
  t393 = (v17717 >> (zext<64>(extract<7:0>(v17708)) & 0x3f))
  t394 = (v17724 ^ v17702)
  t395 = (v17743 * v17689)
  t396 = (v17758 ^ v17756)
  t397 = (v17762 * v17756)
  t398 = (v17773 >> 0x3c)
  t399 = (v17782 >> 0x20)
  t400 = (v17784 >> (zext<64>(extract<7:0>(v17775)) & 0x3f))
  t401 = (v17791 ^ v17769)
  t402 = (v17691 ^ v17805)
  t403 = (v17807 * v17805)
  t404 = (v17818 >> 0x3c)
  t405 = (v17827 >> 0x20)
  t406 = (v17829 >> (zext<64>(extract<7:0>(v17820)) & 0x3f))
  t407 = (v17798 * v17756)
  t408 = (v17836 ^ v17814)
  t409 = (v17847 * v17805)
  t410 = (v17854 ^ v17843)
  t411 = (v17867 ^ v17865)
  t412 = (v17869 * v17865)
  t413 = (v17880 >> 0x3c)
  t414 = (v17889 >> 0x20)
  t415 = (v17891 >> (zext<64>(extract<7:0>(v17882)) & 0x3f))
  t416 = (v17905 ^ v17858)
  t417 = (v17898 ^ v17876)
  t418 = (v17914 * v17865)
  t419 = (v17921 ^ v17843)
  t420 = (v17932 ^ v17925)
  t421 = (v17754 ^ v17843)
  t422 = (v17986 + v17968)
  t423 = (v17934 | v17907)
  t424 = concat(0x0, ((v18008 == 1) ? 0x1 : 0x0))
  t425 = (v18014 ^ v18012)
  t426 = (v18016 * v18012)
  t427 = (v18027 >> 0x3c)
  t428 = (v18036 >> 0x20)
  t429 = (v18038 >> (zext<64>(extract<7:0>(v18029)) & 0x3f))
  t430 = (v18045 ^ v18023)
  t431 = (v18052 * v18012)
  t432 = (v18059 ^ v17843)
  t433 = concat(0x0, ((v18078 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v18084)
  t435 = (v17988 * v18092)
  t436 = (v18189 - v18174)
  t437 = (v18224 - v18216)
  t438 = (v18234 + v18226)
  t439 = (v18689 - v18681)
  t440 = (v18699 + v18691)
  t441 = (v18713 - v18681)
  t442 = (v19183 - v18681)
  t443 = (v19209 + v19201)
  t444 = (v19626 - v18681)
  t445 = (v19660 + v19652)
  t446 = (v18681 + v8580)
  t447 = (v19702 + v19694)
  t448 = (v19768 ^ v19800)
  t449 = (v20155 + 0x8)
  t450 = (v20157 & v20165)
  t451 = (v20147 ^ v19800)
  t452 = zext<?>(v20191)
  t453 = (v20192 << 0x24)
  t454 = (v20200 | v20167)
  t455 = (v20207 - v20174)
  t456 = (v20228 - v20174)
  t457 = (v19802 - v20174)
  t458 = (v20362 - v20174)
  t459 = -(v20488)
  t460 = (v23992 - v23985)
  t461 = (v24002 + v23994)
  t462 = (v24112 * v8561)
  t463 = (v24119 + v15048)
  t464 = (v24143 - v24135)
  t465 = (v24145 + v24153)
  t466 = (v24173 * v24110)
  t467 = (v24165 - v24175)
  t468 = (v24155 - v24175)
  t469 = (v24175 + v15718)
  t470 = (v24663 - v24661)
  t471 = (v24673 + v24665)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v3858)
  t557 = extract<55:48>(v3858)
  t558 = extract<47:40>(v3858)
  t559 = extract<39:32>(v3858)
  t560 = extract<31:24>(v3858)
  t561 = extract<23:16>(v3858)
  t562 = extract<15:8>(v3858)
  t563 = extract<63:56>(v3838)
  t564 = extract<55:48>(v3838)
  t565 = extract<47:40>(v3838)
  t566 = extract<39:32>(v3838)
  t567 = extract<31:24>(v3838)
  t568 = extract<23:16>(v3838)
  t569 = extract<15:8>(v3838)
  t570 = extract<63:56>(v3956)
  t571 = extract<55:48>(v3956)
  t572 = extract<47:40>(v3956)
  t573 = extract<39:32>(v3956)
  t574 = extract<31:24>(v3956)
  t575 = extract<23:16>(v3956)
  t576 = extract<15:8>(v3956)
  t577 = extract<63:56>(v4054)
  t578 = extract<55:48>(v4054)
  t579 = extract<47:40>(v4054)
  t580 = extract<39:32>(v4054)
  t581 = extract<31:24>(v4054)
  t582 = extract<23:16>(v4054)
  t583 = extract<15:8>(v4054)
  t584 = extract<63:56>(v4080)
  t585 = extract<55:48>(v4080)
  t586 = extract<47:40>(v4080)
  t587 = extract<39:32>(v4080)
  t588 = extract<31:24>(v4080)
  t589 = extract<23:16>(v4080)
  t590 = extract<15:8>(v4080)
  t591 = (v4354 - v4361)
  t592 = extract<63:56>(v4445)
  t593 = extract<55:48>(v4445)
  t594 = extract<47:40>(v4445)
  t595 = extract<39:32>(v4445)
  t596 = extract<31:24>(v4445)
  t597 = extract<23:16>(v4445)
  t598 = extract<15:8>(v4445)
  t599 = (v4677 - v4684)
  t600 = extract<63:56>(v5048)
  t601 = extract<55:48>(v5048)
  t602 = extract<47:40>(v5048)
  t603 = extract<39:32>(v5048)
  t604 = extract<31:24>(v5048)
  t605 = extract<23:16>(v5048)
  t606 = extract<15:8>(v5048)
  t607 = extract<63:56>(v5081)
  t608 = extract<55:48>(v5081)
  t609 = extract<47:40>(v5081)
  t610 = extract<39:32>(v5081)
  t611 = extract<31:24>(v5081)
  t612 = extract<23:16>(v5081)
  t613 = extract<15:8>(v5081)
  t614 = extract<63:56>(v5182)
  t615 = extract<55:48>(v5182)
  t616 = extract<47:40>(v5182)
  t617 = extract<39:32>(v5182)
  t618 = extract<31:24>(v5182)
  t619 = extract<23:16>(v5182)
  t620 = extract<15:8>(v5182)
  t621 = extract<63:56>(v5208)
  t622 = extract<55:48>(v5208)
  t623 = extract<47:40>(v5208)
  t624 = extract<39:32>(v5208)
  t625 = extract<31:24>(v5208)
  t626 = extract<23:16>(v5208)
  t627 = extract<15:8>(v5208)
  t628 = extract<63:56>(v5221)
  t629 = extract<55:48>(v5221)
  t630 = extract<47:40>(v5221)
  t631 = extract<39:32>(v5221)
  t632 = extract<31:24>(v5221)
  t633 = extract<23:16>(v5221)
  t634 = extract<15:8>(v5221)
  t635 = extract<63:56>(v5234)
  t636 = extract<55:48>(v5234)
  t637 = extract<47:40>(v5234)
  t638 = extract<39:32>(v5234)
  t639 = extract<31:24>(v5234)
  t640 = extract<23:16>(v5234)
  t641 = extract<15:8>(v5234)
  t642 = extract<63:56>(v5247)
  t643 = extract<55:48>(v5247)
  t644 = extract<47:40>(v5247)
  t645 = extract<39:32>(v5247)
  t646 = extract<31:24>(v5247)
  t647 = extract<23:16>(v5247)
  t648 = extract<15:8>(v5247)
  t649 = (v5288 - v5295)
  t650 = (extract<31:0>(v5307) & extract<31:0>(v5123))
  t651 = extract<63:56>(v5310)
  t652 = extract<55:48>(v5310)
  t653 = extract<47:40>(v5310)
  t654 = extract<39:32>(v5310)
  t655 = extract<31:24>(v5309)
  t656 = extract<23:16>(v5309)
  t657 = extract<15:8>(v5309)
  t658 = extract<63:56>(v5544)
  t659 = extract<55:48>(v5544)
  t660 = extract<47:40>(v5544)
  t661 = extract<39:32>(v5544)
  t662 = extract<31:24>(v5544)
  t663 = extract<23:16>(v5544)
  t664 = extract<15:8>(v5544)
  t665 = extract<63:56>(v5655)
  t666 = extract<55:48>(v5655)
  t667 = extract<47:40>(v5655)
  t668 = extract<39:32>(v5655)
  t669 = extract<31:24>(v5655)
  t670 = extract<23:16>(v5655)
  t671 = extract<15:8>(v5655)
  t672 = extract<63:56>(v5781)
  t673 = extract<55:48>(v5781)
  t674 = extract<47:40>(v5781)
  t675 = extract<39:32>(v5781)
  t676 = extract<31:24>(v5781)
  t677 = extract<23:16>(v5781)
  t678 = extract<15:8>(v5781)
  t679 = extract<63:56>(v5789)
  t680 = extract<55:48>(v5789)
  t681 = extract<47:40>(v5789)
  t682 = extract<39:32>(v5789)
  t683 = extract<31:24>(v5789)
  t684 = extract<23:16>(v5789)
  t685 = extract<15:8>(v5789)
  t686 = extract<31:0>((v5988 + v5986))
  t687 = (v5990 & 0xffffff)
  t688 = (v5993 - 0x160)
  t689 = (extract<31:0>(v6005) + extract<31:0>(v6027))
  t690 = (v6029 & 0xffffff)
  t691 = (extract<31:0>(v6075) & extract<31:0>(v6027))
  t692 = (v6077 + extract<31:0>(v6054))
  t693 = extract<63:56>(v6491)
  t694 = extract<55:48>(v6491)
  t695 = extract<47:40>(v6491)
  t696 = extract<39:32>(v6491)
  t697 = extract<31:24>(v6491)
  t698 = extract<23:16>(v6491)
  t699 = extract<15:8>(v6491)
  t700 = extract<63:56>(v6639)
  t701 = extract<55:48>(v6639)
  t702 = extract<47:40>(v6639)
  t703 = extract<39:32>(v6639)
  t704 = extract<31:24>(v6639)
  t705 = extract<23:16>(v6639)
  t706 = extract<15:8>(v6639)
  t707 = extract<63:56>(v6749)
  t708 = extract<55:48>(v6749)
  t709 = extract<47:40>(v6749)
  t710 = extract<39:32>(v6749)
  t711 = extract<31:24>(v6749)
  t712 = extract<23:16>(v6749)
  t713 = extract<15:8>(v6749)
  t714 = extract<63:56>(v6803)
  t715 = extract<55:48>(v6803)
  t716 = extract<47:40>(v6803)
  t717 = extract<39:32>(v6803)
  t718 = extract<31:24>(v6803)
  t719 = extract<23:16>(v6803)
  t720 = extract<15:8>(v6803)
  t721 = extract<63:56>(v7134)
  t722 = extract<55:48>(v7134)
  t723 = extract<47:40>(v7134)
  t724 = extract<39:32>(v7134)
  t725 = extract<31:24>(v7134)
  t726 = extract<23:16>(v7134)
  t727 = extract<15:8>(v7134)
  t728 = extract<63:56>(v7321)
  t729 = extract<55:48>(v7321)
  t730 = extract<47:40>(v7321)
  t731 = extract<39:32>(v7321)
  t732 = extract<31:24>(v7321)
  t733 = extract<23:16>(v7321)
  t734 = extract<15:8>(v7321)
  t735 = extract<63:56>(v7297)
  t736 = extract<55:48>(v7297)
  t737 = extract<47:40>(v7297)
  t738 = extract<39:32>(v7297)
  t739 = extract<31:24>(v7297)
  t740 = extract<23:16>(v7297)
  t741 = extract<15:8>(v7297)
  t742 = extract<63:56>(v7305)
  t743 = extract<55:48>(v7305)
  t744 = extract<47:40>(v7305)
  t745 = extract<39:32>(v7305)
  t746 = extract<31:24>(v7305)
  t747 = extract<23:16>(v7305)
  t748 = extract<15:8>(v7305)
  t749 = extract<63:56>(v7337)
  t750 = extract<55:48>(v7337)
  t751 = extract<47:40>(v7337)
  t752 = extract<39:32>(v7337)
  t753 = extract<31:24>(v7337)
  t754 = extract<23:16>(v7337)
  t755 = extract<15:8>(v7337)
  t756 = extract<63:56>(v7327)
  t757 = extract<55:48>(v7327)
  t758 = extract<47:40>(v7327)
  t759 = extract<39:32>(v7327)
  t760 = extract<31:24>(v7327)
  t761 = extract<23:16>(v7327)
  t762 = extract<15:8>(v7327)
  t763 = extract<63:56>(v7335)
  t764 = extract<55:48>(v7335)
  t765 = extract<47:40>(v7335)
  t766 = extract<39:32>(v7335)
  t767 = extract<31:24>(v7335)
  t768 = extract<23:16>(v7335)
  t769 = extract<15:8>(v7335)
  t770 = extract<63:56>(v7564)
  t771 = extract<55:48>(v7564)
  t772 = extract<47:40>(v7564)
  t773 = extract<39:32>(v7564)
  t774 = extract<31:24>(v7564)
  t775 = extract<23:16>(v7564)
  t776 = extract<15:8>(v7564)
  t777 = extract<63:56>(v7558)
  t778 = extract<55:48>(v7558)
  t779 = extract<47:40>(v7558)
  t780 = extract<39:32>(v7558)
  t781 = extract<31:24>(v7558)
  t782 = extract<23:16>(v7558)
  t783 = extract<15:8>(v7558)
  t784 = extract<63:56>(v7549)
  t785 = extract<55:48>(v7549)
  t786 = extract<47:40>(v7549)
  t787 = extract<39:32>(v7549)
  t788 = extract<31:24>(v7549)
  t789 = extract<23:16>(v7549)
  t790 = extract<15:8>(v7549)
  t791 = extract<63:56>(v7315)
  t792 = extract<55:48>(v7315)
  t793 = extract<47:40>(v7315)
  t794 = extract<39:32>(v7315)
  t795 = extract<31:24>(v7315)
  t796 = extract<23:16>(v7315)
  t797 = extract<15:8>(v7315)
  t798 = extract<63:56>(v7319)
  t799 = extract<55:48>(v7319)
  t800 = extract<47:40>(v7319)
  t801 = extract<39:32>(v7319)
  t802 = extract<31:24>(v7319)
  t803 = extract<23:16>(v7319)
  t804 = extract<15:8>(v7319)
  t805 = extract<63:56>(v7567)
  t806 = extract<55:48>(v7567)
  t807 = extract<47:40>(v7567)
  t808 = extract<39:32>(v7567)
  t809 = extract<31:24>(v7567)
  t810 = extract<23:16>(v7567)
  t811 = extract<15:8>(v7567)
  t812 = extract<63:56>(v7552)
  t813 = extract<55:48>(v7552)
  t814 = extract<47:40>(v7552)
  t815 = extract<39:32>(v7552)
  t816 = extract<31:24>(v7552)
  t817 = extract<23:16>(v7552)
  t818 = extract<15:8>(v7552)
  t819 = extract<63:56>(v7915)
  t820 = extract<55:48>(v7915)
  t821 = extract<47:40>(v7915)
  t822 = extract<39:32>(v7915)
  t823 = extract<31:24>(v7915)
  t824 = extract<23:16>(v7915)
  t825 = extract<15:8>(v7915)
  t826 = extract<63:56>(v7555)
  t827 = extract<55:48>(v7555)
  t828 = extract<47:40>(v7555)
  t829 = extract<39:32>(v7555)
  t830 = extract<31:24>(v7555)
  t831 = extract<23:16>(v7555)
  t832 = extract<15:8>(v7555)
  t833 = (v8319 - v8310)
  t834 = extract<63:56>(v8310)
  t835 = extract<55:48>(v8310)
  t836 = extract<47:40>(v8310)
  t837 = extract<39:32>(v8310)
  t838 = extract<31:24>(v8310)
  t839 = extract<23:16>(v8310)
  t840 = extract<15:8>(v8310)
  t841 = extract<31:0>(v8328)
  t842 = extract<63:56>(v8328)
  t843 = extract<55:48>(v8328)
  t844 = extract<47:40>(v8328)
  t845 = extract<39:32>(v8328)
  t846 = extract<31:24>(v8328)
  t847 = extract<23:16>(v8328)
  t848 = extract<15:8>(v8328)
  t849 = (v8356 + zext<?>(v8337))
  t850 = extract<63:56>(v8561)
  t851 = extract<55:48>(v8561)
  t852 = extract<47:40>(v8561)
  t853 = extract<39:32>(v8561)
  t854 = extract<31:24>(v8561)
  t855 = extract<23:16>(v8561)
  t856 = extract<15:8>(v8561)
  t857 = extract<63:56>(v8632)
  t858 = extract<55:48>(v8632)
  t859 = extract<47:40>(v8632)
  t860 = extract<39:32>(v8632)
  t861 = extract<31:24>(v8632)
  t862 = extract<23:16>(v8632)
  t863 = extract<15:8>(v8632)
  t864 = extract<63:56>(v8684)
  t865 = extract<55:48>(v8684)
  t866 = extract<47:40>(v8684)
  t867 = extract<39:32>(v8684)
  t868 = extract<31:24>(v8684)
  t869 = extract<23:16>(v8684)
  t870 = extract<15:8>(v8684)
  t871 = extract<63:56>(v8710)
  t872 = extract<55:48>(v8710)
  t873 = extract<47:40>(v8710)
  t874 = extract<39:32>(v8710)
  t875 = extract<31:24>(v8710)
  t876 = extract<23:16>(v8710)
  t877 = extract<15:8>(v8710)
  t878 = extract<63:56>(v8736)
  t879 = extract<55:48>(v8736)
  t880 = extract<47:40>(v8736)
  t881 = extract<39:32>(v8736)
  t882 = extract<31:24>(v8736)
  t883 = extract<23:16>(v8736)
  t884 = extract<15:8>(v8736)
  t885 = extract<63:56>(v8810)
  t886 = extract<55:48>(v8810)
  t887 = extract<47:40>(v8810)
  t888 = extract<39:32>(v8810)
  t889 = extract<31:24>(v8810)
  t890 = extract<23:16>(v8810)
  t891 = extract<15:8>(v8810)
  t892 = extract<63:56>(v8734)
  t893 = extract<55:48>(v8734)
  t894 = extract<47:40>(v8734)
  t895 = extract<39:32>(v8734)
  t896 = extract<31:24>(v8734)
  t897 = extract<23:16>(v8734)
  t898 = extract<15:8>(v8734)
  t899 = (v8985 - v8343)
  t900 = (v9000 + zext<?>(v8994))
  t901 = extract<31:0>(v8304)
  t902 = (v9042 & 0x7fffff)
  t903 = extract<31:24>(v9045)
  t904 = extract<23:16>(v9045)
  t905 = extract<15:8>(v9045)
  t906 = extract<31:0>((0x2b4 + v8304))
  t907 = (v9062 & 0x7fffff)
  t908 = extract<63:56>(v8304)
  t909 = extract<55:48>(v8304)
  t910 = extract<47:40>(v8304)
  t911 = extract<39:32>(v8304)
  t912 = extract<31:24>(v8304)
  t913 = extract<23:16>(v8304)
  t914 = extract<15:8>(v8304)
  t915 = extract<31:0>(v9086)
  t916 = (v9093 & 0x7fffff)
  t917 = extract<31:24>(v9096)
  t918 = extract<23:16>(v9096)
  t919 = extract<15:8>(v9096)
  t920 = (v9065 - v9045)
  t921 = (v9119 + zext<?>(v9113))
  t922 = (v9122 & 0x7fffff)
  t923 = (v9147 - v9096)
  t924 = extract<31:0>(v9157)
  t925 = (v9172 + zext<?>(v9166))
  t926 = extract<31:0>(v9363)
  t927 = (v9365 & 0x7fffff)
  t928 = extract<31:24>(v9370)
  t929 = extract<23:16>(v9370)
  t930 = extract<15:8>(v9370)
  t931 = extract<31:0>((0x68 + v9363))
  t932 = (v9385 & 0x7fffff)
  t933 = extract<31:0>(v9398)
  t934 = extract<63:56>(v9398)
  t935 = extract<55:48>(v9398)
  t936 = extract<47:40>(v9398)
  t937 = extract<39:32>(v9398)
  t938 = extract<31:24>(v9398)
  t939 = extract<23:16>(v9398)
  t940 = extract<15:8>(v9398)
  t941 = (v9405 & 0x7fffff)
  t942 = extract<31:24>(v9419)
  t943 = extract<23:16>(v9419)
  t944 = extract<15:8>(v9419)
  t945 = extract<7:0>(v9419)
  t946 = (v9388 - v9370)
  t947 = (v9444 + zext<?>(v9438))
  t948 = (v9447 & 0x7fffff)
  t949 = extract<63:56>(v9484)
  t950 = extract<55:48>(v9484)
  t951 = extract<47:40>(v9484)
  t952 = extract<39:32>(v9484)
  t953 = extract<31:24>(v9484)
  t954 = extract<23:16>(v9484)
  t955 = extract<15:8>(v9484)
  t956 = (v9474 - v9419)
  t957 = (extract<31:0>(v9484) + zext<?>(v9504))
  t958 = extract<31:0>((0x2c4 + v9600))
  t959 = (v9602 & 0x7fffff)
  t960 = (v9605 - v9045)
  t961 = (extract<31:0>(v9086) + zext<?>(v9615))
  t962 = (v9621 & 0x7fffff)
  t963 = (v9646 - v9096)
  t964 = (extract<31:0>(v9157) + zext<?>(v9656))
  t965 = extract<63:56>(v9685)
  t966 = extract<55:48>(v9685)
  t967 = extract<47:40>(v9685)
  t968 = extract<39:32>(v9685)
  t969 = extract<31:24>(v9685)
  t970 = extract<23:16>(v9685)
  t971 = extract<15:8>(v9685)
  t972 = extract<63:56>(v9705)
  t973 = extract<55:48>(v9705)
  t974 = extract<47:40>(v9705)
  t975 = extract<39:32>(v9705)
  t976 = extract<31:24>(v9705)
  t977 = extract<23:16>(v9705)
  t978 = extract<15:8>(v9705)
  t979 = extract<31:0>((0x64 + v10727))
  t980 = (v10729 & 0x7fffff)
  t981 = (v10734 - v9370)
  t982 = (extract<31:0>(v10750) + zext<?>(v10744))
  t983 = (v10752 & 0x7fffff)
  t984 = (v10777 - v9419)
  t985 = (extract<31:0>(v10793) + zext<?>(v10787))
  t986 = extract<63:56>(v10822)
  t987 = extract<55:48>(v10822)
  t988 = extract<47:40>(v10822)
  t989 = extract<39:32>(v10822)
  t990 = extract<31:24>(v10822)
  t991 = extract<23:16>(v10822)
  t992 = extract<15:8>(v10822)
  t993 = (v10927 - v10913)
  t994 = (extract<31:0>(v10942) + zext<?>(v10936))
  t995 = extract<63:56>(v10960)
  t996 = extract<55:48>(v10960)
  t997 = extract<47:40>(v10960)
  t998 = extract<39:32>(v10960)
  t999 = extract<31:24>(v10960)
  t1000 = extract<23:16>(v10960)
  t1001 = extract<15:8>(v10960)
  t1002 = extract<63:56>(v12148)
  t1003 = extract<55:48>(v12148)
  t1004 = extract<47:40>(v12148)
  t1005 = extract<39:32>(v12148)
  t1006 = extract<31:24>(v12148)
  t1007 = extract<23:16>(v12148)
  t1008 = extract<15:8>(v12148)
  t1009 = (v12189 - v12175)
  t1010 = (extract<31:0>(v12204) + zext<?>(v12198))
  t1011 = extract<63:56>(v12222)
  t1012 = extract<55:48>(v12222)
  t1013 = extract<47:40>(v12222)
  t1014 = extract<39:32>(v12222)
  t1015 = extract<31:24>(v12222)
  t1016 = extract<23:16>(v12222)
  t1017 = extract<15:8>(v12222)
  t1018 = (v13677 - v13684)
  t1019 = extract<31:0>(v13694)
  t1020 = (v13696 + zext<?>(v13688))
  t1021 = (v13830 - v13684)
  t1022 = (extract<31:0>(v13845) + zext<?>(v13839))
  t1023 = extract<63:56>(v13870)
  t1024 = extract<55:48>(v13870)
  t1025 = extract<47:40>(v13870)
  t1026 = extract<39:32>(v13870)
  t1027 = extract<31:24>(v13870)
  t1028 = extract<23:16>(v13870)
  t1029 = extract<15:8>(v13870)
  t1030 = (v14979 - v14970)
  t1031 = (extract<31:0>(v14986) + zext<?>(v14995))
  t1032 = extract<63:56>(v16453)
  t1033 = extract<55:48>(v16453)
  t1034 = extract<47:40>(v16453)
  t1035 = extract<39:32>(v16453)
  t1036 = extract<31:24>(v16453)
  t1037 = extract<23:16>(v16453)
  t1038 = extract<15:8>(v16453)
  t1039 = extract<63:56>(v16482)
  t1040 = extract<55:48>(v16482)
  t1041 = extract<47:40>(v16482)
  t1042 = extract<39:32>(v16482)
  t1043 = extract<31:24>(v16482)
  t1044 = extract<23:16>(v16482)
  t1045 = extract<15:8>(v16482)
  t1046 = (v16473 - v16453)
  t1047 = extract<31:0>(v16482)
  t1048 = (v16508 + zext<?>(v16502))
  t1049 = extract<63:56>(v17968)
  t1050 = extract<55:48>(v17968)
  t1051 = extract<47:40>(v17968)
  t1052 = extract<39:32>(v17968)
  t1053 = extract<31:24>(v17968)
  t1054 = extract<23:16>(v17968)
  t1055 = extract<15:8>(v17968)
  t1056 = (v18063 - v18070)
  t1057 = (extract<31:0>(v18082) & extract<31:0>(v18010))
  t1058 = extract<63:56>(v18085)
  t1059 = extract<55:48>(v18085)
  t1060 = extract<47:40>(v18085)
  t1061 = extract<39:32>(v18085)
  t1062 = extract<31:24>(v18084)
  t1063 = extract<23:16>(v18084)
  t1064 = extract<15:8>(v18084)
  t1065 = extract<63:56>(v19736)
  t1066 = extract<55:48>(v19736)
  t1067 = extract<47:40>(v19736)
  t1068 = extract<39:32>(v19736)
  t1069 = extract<31:24>(v19736)
  t1070 = extract<23:16>(v19736)
  t1071 = extract<15:8>(v19736)
  t1072 = (v20167 - v16453)
  t1073 = (extract<31:0>(v20189) + zext<?>(v20183))
  t1074 = extract<63:56>(v20331)
  t1075 = extract<55:48>(v20331)
  t1076 = extract<47:40>(v20331)
  t1077 = extract<39:32>(v20331)
  t1078 = extract<31:24>(v20331)
  t1079 = extract<23:16>(v20331)
  t1080 = extract<15:8>(v20331)
  t1081 = extract<63:56>(v20403)
  t1082 = extract<55:48>(v20403)
  t1083 = extract<47:40>(v20403)
  t1084 = extract<39:32>(v20403)
  t1085 = extract<31:24>(v20403)
  t1086 = extract<23:16>(v20403)
  t1087 = extract<15:8>(v20403)
  t1088 = extract<63:56>(v20524)
  t1089 = extract<55:48>(v20524)
  t1090 = extract<47:40>(v20524)
  t1091 = extract<39:32>(v20524)
  t1092 = extract<31:24>(v20524)
  t1093 = extract<23:16>(v20524)
  t1094 = extract<15:8>(v20524)
  t1095 = extract<63:56>(v23717)
  t1096 = extract<55:48>(v23717)
  t1097 = extract<47:40>(v23717)
  t1098 = extract<39:32>(v23717)
  t1099 = extract<31:24>(v23717)
  t1100 = extract<23:16>(v23717)
  t1101 = extract<15:8>(v23717)
  t1102 = extract<63:56>(v23743)
  t1103 = extract<55:48>(v23743)
  t1104 = extract<47:40>(v23743)
  t1105 = extract<39:32>(v23743)
  t1106 = extract<31:24>(v23743)
  t1107 = extract<23:16>(v23743)
  t1108 = extract<15:8>(v23743)
  t1109 = extract<63:56>(v23756)
  t1110 = extract<55:48>(v23756)
  t1111 = extract<47:40>(v23756)
  t1112 = extract<39:32>(v23756)
  t1113 = extract<31:24>(v23756)
  t1114 = extract<23:16>(v23756)
  t1115 = extract<15:8>(v23756)
  t1116 = extract<63:56>(v23769)
  t1117 = extract<55:48>(v23769)
  t1118 = extract<47:40>(v23769)
  t1119 = extract<39:32>(v23769)
  t1120 = extract<31:24>(v23769)
  t1121 = extract<23:16>(v23769)
  t1122 = extract<15:8>(v23769)
  t1123 = extract<63:56>(v24091)
  t1124 = extract<55:48>(v24091)
  t1125 = extract<47:40>(v24091)
  t1126 = extract<39:32>(v24091)
  t1127 = extract<31:24>(v24091)
  t1128 = extract<23:16>(v24091)
  t1129 = extract<15:8>(v24091)
  t1130 = extract<63:56>(v24456)
  t1131 = extract<55:48>(v24456)
  t1132 = extract<47:40>(v24456)
  t1133 = extract<39:32>(v24456)
  t1134 = extract<31:24>(v24456)
  t1135 = extract<23:16>(v24456)
  t1136 = extract<15:8>(v24456)
  t1137 = extract<63:56>(v24123)
  t1138 = extract<55:48>(v24123)
  t1139 = extract<47:40>(v24123)
  t1140 = extract<39:32>(v24123)
  t1141 = extract<31:24>(v24123)
  t1142 = extract<23:16>(v24123)
  t1143 = extract<15:8>(v24123)
  t1144 = extract<63:56>(v24235)
  t1145 = extract<55:48>(v24235)
  t1146 = extract<47:40>(v24235)
  t1147 = extract<39:32>(v24235)
  t1148 = extract<31:24>(v24235)
  t1149 = extract<23:16>(v24235)
  t1150 = extract<15:8>(v24235)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417c3e2b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416a2843: mov rbp, rsp
    rbp = v2770;

    // 0x1416a284d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1416a288a: mov rdi, rdx
    rdi = v2850;

    // 0x1416a2891: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1416a28d1: add r9, rax
    r9 = v2796;

    // 0x1416a28e1: mov rsi, rdx
    rsi = v2865;

    // 0x1416a290e: mov r10, rdx
    r10 = v2998;

    // 0x1416a2915: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1416a292a: mov rbx, r8
    rbx = v2792;

    // 0x1416a2934: sub rax, rcx
    rax = v3037;

    // 0x1416a294b: add r9, rcx
    r9 = v3067;

    // 0x1416a294e: add r9, rdx
    r9 = v3075;

    // 0x1416a295a: mov r14, rdi
    r14 = v3013;

    // 0x1416a2960: mov r13, rdi
    r13 = v3013;

    // 0x1416a2978: mov r9, rdx
    r9 = v3140;

    // 0x1416a2986: add r9, rax
    r9 = v3153;

    // 0x1416a2994: mov r15, r12
    r15 = v3176;

    // 0x1416a299b: mov r10, r9
    r10 = v3157;

    // 0x1416a299e: add r9, r15
    r9 = v3182;

    // 0x1416a29ac: mov rcx, r9
    rcx = v3191;

    // 0x1416a29af: mov r8, r9
    r8 = v3191;

    // 0x1416a29bc: add r9, r11
    r9 = v3220;

    // 0x1416a29bf: mov r11, r9
    r11 = v3222;

    // 0x1416a29c2: sub r9, rsi
    r9 = v3222;

    // 0x1416a29fc: mov rdi, rax
    rdi = v3153;

    // 0x1416a29ff: add r15, rax
    r15 = v3153;

    // 0x1416a2a12: mov rax, qword ptr [rbp - 0x10]
    rax = v2673;

    // 0x1416a2a16: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x1416a2a37: mov rbx, rcx
    rbx = v3304;

    // 0x1416a2a58: mov r13, rcx
    r13 = v3304;

    // 0x1416a2ae7: sub r15, r12
    r15 = v3679;

    // 0x1416a2aea: add r12, r14
    r12 = v3352;

    // 0x1416a2aff: add rax, r15
    rax = v3705;

    // 0x1416a2b06: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2b0a: mov r11, qword ptr [rdx + 0x88]
    r11 = v2058;

    // 0x1416a2b1b: mov r8, r11
    r8 = v3738;

    // 0x1416a2b1e: xor r8, rsi
    r8 = t1;

    // 0x1416a2b21: imul r8, rsi
    r8 = t2;

    // 0x1416a2b25: mov rcx, r8
    rcx = v3751;

    // 0x1416a2b28: shr rcx, 0x3c
    rcx = t3;

    // 0x1416a2b2c: mov rax, r8
    rax = v3751;

    // 0x1416a2b2f: shr rax, 0x20
    rax = t4;

    // 0x1416a2b33: shr rax, cl
    rax = t5;

    // 0x1416a2b36: xor rax, r8
    rax = t6;

    // 0x1416a2b43: mov r9, r11
    r9 = v3738;

    // 0x1416a2b46: xor r9, r8
    r9 = t7;

    // 0x1416a2b49: imul r9, r8
    r9 = t8;

    // 0x1416a2b4d: mov rcx, r9
    rcx = v3798;

    // 0x1416a2b50: shr rcx, 0x3c
    rcx = t9;

    // 0x1416a2b54: mov rdi, r9
    rdi = v3798;

    // 0x1416a2b57: shr rdi, 0x20
    rdi = t10;

    // 0x1416a2b5b: shr rdi, cl
    rdi = t11;

    // 0x1416a2b5e: imul rax, rsi
    rax = t12;

    // 0x1416a2b62: xor rdi, r9
    rdi = t13;

    // 0x1416a2b65: imul rdi, r8
    rdi = t14;

    // 0x1416a2b69: xor rax, rdi
    rax = t15;

    // 0x1416a2b79: xor rcx, rax
    rcx = t16;

    // 0x1416a2b80: setne r10b
    r10 = t17;

    // 0x1416a2b8e: mov rsi, r11
    rsi = v3738;

    // 0x1416a2b91: xor rsi, rax
    rsi = t18;

    // 0x1416a2b94: imul rsi, rax
    rsi = t19;

    // 0x1416a2b98: mov rcx, rsi
    rcx = v3889;

    // 0x1416a2b9b: shr rcx, 0x3c
    rcx = t20;

    // 0x1416a2b9f: mov r8, rsi
    r8 = v3889;

    // 0x1416a2ba2: shr r8, 0x20
    r8 = t21;

    // 0x1416a2ba6: shr r8, cl
    r8 = t22;

    // 0x1416a2ba9: xor r8, rsi
    r8 = t23;

    // 0x1416a2bac: imul r8, rax
    r8 = t24;

    // 0x1416a2bb0: xor r8, rdi
    r8 = t25;

    // 0x1416a2bc3: xor rax, r8
    rax = t26;

    // 0x1416a2bca: setne cl
    rcx = t27;

    // 0x1416a2bdb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2bde: xor rsi, rax
    rsi = t28;

    // 0x1416a2be1: imul rsi, rax
    rsi = t29;

    // 0x1416a2be5: mov rcx, rsi
    rcx = v3998;

    // 0x1416a2be8: shr rcx, 0x3c
    rcx = t30;

    // 0x1416a2bec: mov r8, rsi
    r8 = v3998;

    // 0x1416a2bef: shr r8, 0x20
    r8 = t31;

    // 0x1416a2bf3: shr r8, cl
    r8 = t32;

    // 0x1416a2bf6: xor r8, rsi
    r8 = t33;

    // 0x1416a2bf9: imul r8, rax
    r8 = t34;

    // 0x1416a2bfd: xor r8, rdi
    r8 = t35;

    // 0x1416a2c0c: xor rcx, r8
    rcx = t36;

    // 0x1416a2c13: setne al
    rax = t37;

    // 0x1416a2c16: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1416a2c27: mov rbx, rcx
    rbx = v4074;

    // 0x1416a2c2a: mov rdi, rcx
    rdi = v4074;

    // 0x1416a2c2d: xor rbx, rsi
    rbx = t38;

    // 0x1416a2c30: imul rbx, rsi
    rbx = t39;

    // 0x1416a2c34: mov rcx, rbx
    rcx = v4089;

    // 0x1416a2c37: shr rcx, 0x3c
    rcx = t40;

    // 0x1416a2c3b: mov r9, rbx
    r9 = v4089;

    // 0x1416a2c3e: shr r9, 0x20
    r9 = t41;

    // 0x1416a2c42: shr r9, cl
    r9 = t42;

    // 0x1416a2c4f: mov r14, rdi
    r14 = v4080;

    // 0x1416a2c52: xor r14, r8
    r14 = t43;

    // 0x1416a2c55: imul r14, r8
    r14 = t44;

    // 0x1416a2c59: mov rcx, r14
    rcx = v4129;

    // 0x1416a2c5c: shr rcx, 0x3c
    rcx = t45;

    // 0x1416a2c60: mov r15, r14
    r15 = v4129;

    // 0x1416a2c63: shr r15, 0x20
    r15 = t46;

    // 0x1416a2c67: shr r15, cl
    r15 = t47;

    // 0x1416a2c6a: xor r9, rbx
    r9 = t48;

    // 0x1416a2c6d: imul r9, rsi
    r9 = t49;

    // 0x1416a2c71: xor r15, r14
    r15 = t50;

    // 0x1416a2c74: imul r15, r8
    r15 = t51;

    // 0x1416a2c78: xor r15, r9
    r15 = t52;

    // 0x1416a2c85: xor rsi, r15
    rsi = t53;

    // 0x1416a2c99: mov rbx, rdi
    rbx = v4080;

    // 0x1416a2c9c: xor rbx, r8
    rbx = t54;

    // 0x1416a2c9f: imul rbx, r8
    rbx = t55;

    // 0x1416a2ca3: mov rcx, rbx
    rcx = v4218;

    // 0x1416a2ca6: shr rcx, 0x3c
    rcx = t56;

    // 0x1416a2caa: mov r14, rbx
    r14 = v4218;

    // 0x1416a2cad: shr r14, 0x20
    r14 = t57;

    // 0x1416a2cb1: shr r14, cl
    r14 = t58;

    // 0x1416a2cb4: xor r14, rbx
    r14 = t59;

    // 0x1416a2cb7: imul r14, r8
    r14 = t60;

    // 0x1416a2cbb: xor r14, r9
    r14 = t61;

    // 0x1416a2cc8: xor rcx, r14
    rcx = t62;

    // 0x1416a2ccb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1416a2cd1: mov r12, qword ptr [rbp - 0x28]
    r12 = v2915;

    // 0x1416a2cd8: or rcx, rsi
    rcx = t63;

    // 0x1416a2cdb: sete sil
    rsi = t64;

    // 0x1416a2ce9: mov r14, rdi
    r14 = v4080;

    // 0x1416a2cec: xor r14, r8
    r14 = t65;

    // 0x1416a2cef: imul r14, r8
    r14 = t66;

    // 0x1416a2cf3: mov rcx, r14
    rcx = v4307;

    // 0x1416a2cf6: shr rcx, 0x3c
    rcx = t67;

    // 0x1416a2cfa: mov r15, r14
    r15 = v4307;

    // 0x1416a2cfd: shr r15, 0x20
    r15 = t68;

    // 0x1416a2d01: shr r15, cl
    r15 = t69;

    // 0x1416a2d04: and sil, r12b
    rsi = t70;

    // 0x1416a2d07: xor r15, r14
    r15 = t71;

    // 0x1416a2d0a: imul r15, r8
    r15 = t72;

    // 0x1416a2d0e: xor r15, r9
    r15 = t73;

    // 0x1416a2d23: sete dil
    rdi = t74;

    // 0x1416a2d31: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a2d35: mov rcx, qword ptr [rcx + 0x150]
    rcx = v2403;

    // 0x1416a2d46: mov r14, rcx
    r14 = v4397;

    // 0x1416a2d49: mov r8, rcx
    r8 = v4397;

    // 0x1416a2d4c: xor r14, rsi
    r14 = t75;

    // 0x1416a2d4f: imul r14, rsi
    r14 = t76;

    // 0x1416a2d53: mov rcx, r14
    rcx = v4412;

    // 0x1416a2d56: shr rcx, 0x3c
    rcx = t77;

    // 0x1416a2d5a: mov r13, r14
    r13 = v4412;

    // 0x1416a2d5d: shr r13, 0x20
    r13 = t78;

    // 0x1416a2d61: shr r13, cl
    r13 = t79;

    // 0x1416a2d6e: mov rdi, r8
    rdi = v4403;

    // 0x1416a2d71: mov r15, r8
    r15 = v4403;

    // 0x1416a2d74: xor rdi, r12
    rdi = t80;

    // 0x1416a2d77: imul rdi, r12
    rdi = t81;

    // 0x1416a2d7b: mov rcx, rdi
    rcx = v4454;

    // 0x1416a2d7e: shr rcx, 0x3c
    rcx = t82;

    // 0x1416a2d82: mov r8, rdi
    r8 = v4454;

    // 0x1416a2d85: shr r8, 0x20
    r8 = t83;

    // 0x1416a2d89: shr r8, cl
    r8 = t84;

    // 0x1416a2d8c: xor r13, r14
    r13 = t85;

    // 0x1416a2d8f: imul r13, rsi
    r13 = t86;

    // 0x1416a2d93: xor r8, rdi
    r8 = t87;

    // 0x1416a2d96: imul r8, r12
    r8 = t88;

    // 0x1416a2d9a: xor r8, r13
    r8 = t89;

    // 0x1416a2da7: xor rsi, r8
    rsi = t90;

    // 0x1416a2db4: mov r8, r15
    r8 = v4445;

    // 0x1416a2dbe: xor r8, rdi
    r8 = t91;

    // 0x1416a2dc1: imul r8, rdi
    r8 = t92;

    // 0x1416a2dc5: mov rcx, r8
    rcx = v4543;

    // 0x1416a2dc8: shr rcx, 0x3c
    rcx = t93;

    // 0x1416a2dcc: mov r14, r8
    r14 = v4543;

    // 0x1416a2dcf: shr r14, 0x20
    r14 = t94;

    // 0x1416a2dd3: shr r14, cl
    r14 = t95;

    // 0x1416a2dd6: xor r14, r8
    r14 = t96;

    // 0x1416a2dd9: imul r14, rdi
    r14 = t97;

    // 0x1416a2ddd: xor r14, r13
    r14 = t98;

    // 0x1416a2dea: xor rcx, r14
    rcx = t99;

    // 0x1416a2df0: mov rdx, qword ptr [rbp - 8]
    rdx = v2998;

    // 0x1416a2df7: or rcx, rsi
    rcx = t100;

    // 0x1416a2dfa: sete sil
    rsi = t101;

    // 0x1416a2e08: mov r8, r15
    r8 = v4445;

    // 0x1416a2e0b: xor r8, rdi
    r8 = t102;

    // 0x1416a2e0e: imul r8, rdi
    r8 = t103;

    // 0x1416a2e12: mov rcx, r8
    rcx = v4630;

    // 0x1416a2e15: shr rcx, 0x3c
    rcx = t104;

    // 0x1416a2e19: mov r12, r8
    r12 = v4630;

    // 0x1416a2e1c: shr r12, 0x20
    r12 = t105;

    // 0x1416a2e20: shr r12, cl
    r12 = t106;

    // 0x1416a2e23: and sil, dl
    rsi = t107;

    // 0x1416a2e26: xor r12, r8
    r12 = t108;

    // 0x1416a2e29: imul r12, rdi
    r12 = t109;

    // 0x1416a2e2d: xor r12, r13
    r12 = t110;

    // 0x1416a2e42: sete dil
    rdi = t111;

    // 0x1416a2e53: or rax, qword ptr [rbp - 0x20]
    rax = t112;

    // 0x1416a2e57: or r10, rax
    r10 = t113;

    // 0x1416a2e64: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4377;

    // 0x1416a2e68: or rcx, rax
    rcx = v4732;

    // 0x1416a2e72: or r10, qword ptr [rbp - 0x40]
    r10 = t114;

    // 0x1416a2e7e: or r10, rax
    r10 = v4765;

    // 0x1416a2e81: or r10, rcx
    r10 = v4785;

    // 0x1416a2e84: or r10, rdi
    r10 = v4792;

    // 0x1416a2e91: imul rax, r10
    rax = t115;

    // 0x1416a2e9f: mov rdi, r11
    rdi = v3738;

    // 0x1416a2ea2: xor rdi, rsi
    rdi = t116;

    // 0x1416a2ea5: imul rdi, rsi
    rdi = t117;

    // 0x1416a2ea9: mov rcx, rdi
    rcx = v4823;

    // 0x1416a2eac: shr rcx, 0x3c
    rcx = t118;

    // 0x1416a2eb0: mov r10, rdi
    r10 = v4823;

    // 0x1416a2eb3: shr r10, 0x20
    r10 = t119;

    // 0x1416a2eb7: shr r10, cl
    r10 = t120;

    // 0x1416a2ec4: add rcx, rax
    rcx = t121;

    // 0x1416a2ec7: mov r14, rcx
    r14 = v4854;

    // 0x1416a2eca: xor r10, rdi
    r10 = t122;

    // 0x1416a2ecd: imul r10, rsi
    r10 = t123;

    // 0x1416a2edb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2ede: xor rsi, rax
    rsi = t124;

    // 0x1416a2ee1: imul rsi, rax
    rsi = t125;

    // 0x1416a2ee5: mov rcx, rsi
    rcx = v4886;

    // 0x1416a2ee8: shr rcx, 0x3c
    rcx = t126;

    // 0x1416a2eec: mov rdi, rsi
    rdi = v4886;

    // 0x1416a2eef: shr rdi, 0x20
    rdi = t127;

    // 0x1416a2ef3: shr rdi, cl
    rdi = t128;

    // 0x1416a2ef6: xor rdi, rsi
    rdi = t129;

    // 0x1416a2ef9: mov rbx, rdi
    rbx = v4915;

    // 0x1416a2f06: mov r8, r11
    r8 = v3738;

    // 0x1416a2f09: xor r8, rdi
    r8 = t130;

    // 0x1416a2f0c: imul r8, rdi
    r8 = t131;

    // 0x1416a2f10: mov rcx, r8
    rcx = v4935;

    // 0x1416a2f13: shr rcx, 0x3c
    rcx = t132;

    // 0x1416a2f17: mov rsi, r8
    rsi = v4935;

    // 0x1416a2f1a: shr rsi, 0x20
    rsi = t133;

    // 0x1416a2f1e: shr rsi, cl
    rsi = t134;

    // 0x1416a2f21: imul rbx, rax
    rbx = t135;

    // 0x1416a2f25: xor rsi, r8
    rsi = t136;

    // 0x1416a2f28: imul rsi, rdi
    rsi = t137;

    // 0x1416a2f2c: xor rsi, r10
    rsi = t138;

    // 0x1416a2f39: mov rdi, r11
    rdi = v3738;

    // 0x1416a2f3c: xor rdi, rax
    rdi = t139;

    // 0x1416a2f3f: imul rdi, rax
    rdi = t140;

    // 0x1416a2f43: mov rcx, rdi
    rcx = v4997;

    // 0x1416a2f46: shr rcx, 0x3c
    rcx = t141;

    // 0x1416a2f4a: mov r8, rdi
    r8 = v4997;

    // 0x1416a2f4d: shr r8, 0x20
    r8 = t142;

    // 0x1416a2f51: shr r8, cl
    r8 = t143;

    // 0x1416a2f5e: xor rcx, rsi
    rcx = t144;

    // 0x1416a2f61: xor r8, rdi
    r8 = t145;

    // 0x1416a2f64: imul r8, rax
    r8 = t146;

    // 0x1416a2f68: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2f6c: imul r14, qword ptr [rdx + 0xf8]
    r14 = t147;

    // 0x1416a2f7b: xor r8, r10
    r8 = t148;

    // 0x1416a2f88: xor rax, r8
    rax = t149;

    // 0x1416a2f8b: mov rsi, rbx
    rsi = v4964;

    // 0x1416a2f8e: xor rsi, r10
    rsi = t150;

    // 0x1416a2fa2: add rbx, rsi
    rbx = t151;

    // 0x1416a2fa8: or rax, rcx
    rax = t152;

    // 0x1416a2fab: sete r12b
    r12 = t153;

    // 0x1416a2fb9: mov rdi, r11
    rdi = v3738;

    // 0x1416a2fbc: xor rdi, rsi
    rdi = t154;

    // 0x1416a2fbf: imul rdi, rsi
    rdi = t155;

    // 0x1416a2fc3: mov rcx, rdi
    rcx = v5136;

    // 0x1416a2fc6: shr rcx, 0x3c
    rcx = t156;

    // 0x1416a2fca: mov r8, rdi
    r8 = v5136;

    // 0x1416a2fcd: shr r8, 0x20
    r8 = t157;

    // 0x1416a2fd1: shr r8, cl
    r8 = t158;

    // 0x1416a2fd4: mov rcx, rdx
    rcx = v5046;

    // 0x1416a2fd7: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1416a2fe1: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1416a2fe5: mov rdx, qword ptr [rdx + 0x30]
    rdx = v2050;

    // 0x1416a2ff8: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1416a3000: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1416a300e: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1416a301c: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1416a3031: mov r14, qword ptr [rbp - 0x38]
    r14 = v3083;

    // 0x1416a3035: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3717;

    // 0x1416a303d: xor r8, rdi
    r8 = t159;

    // 0x1416a3040: imul r8, rsi
    r8 = t160;

    // 0x1416a3044: xor r8, r10
    r8 = t161;

    // 0x1416a3059: sete cl
    rcx = t162;

    // 0x1416a305c: and ecx, r12d
    rcx = t163;

    // 0x1416a3063: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3956;

    // 0x1416a3067: or rdx, qword ptr [rbp - 0x68]
    rdx = t164;

    // 0x1416a306b: imul rbx, rcx
    rbx = t165;

    // 0x1416a306f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2850;

    // 0x1416a3075: mov r12, qword ptr [rbp - 0x30]
    r12 = v2792;

    // 0x1416a3086: sub r10, rbx
    r10 = t166;

    // 0x1416a3090: mov r14, rcx
    r14 = v5364;

    // 0x1416a3095: or rdx, qword ptr [rbp - 0x50]
    rdx = t167;

    // 0x1416a3099: sete sil
    rsi = t168;

    // 0x1416a30a9: xor r11, rdi
    r11 = t169;

    // 0x1416a30ac: imul r11, rdi
    r11 = t170;

    // 0x1416a30b0: mov rcx, r11
    rcx = v5404;

    // 0x1416a30b3: shr rcx, 0x3c
    rcx = t171;

    // 0x1416a30b7: mov r15, r11
    r15 = v5404;

    // 0x1416a30ba: shr r15, 0x20
    r15 = t172;

    // 0x1416a30be: shr r15, cl
    r15 = t173;

    // 0x1416a30c1: xor r15, r11
    r15 = t174;

    // 0x1416a30c4: imul r15, rdi
    r15 = t175;

    // 0x1416a30c8: xor r15, qword ptr [rbp - 0x60]
    r15 = t176;

    // 0x1416a30cc: add r10, rbx
    r10 = v5337;

    // 0x1416a30cf: mov rcx, r15
    rcx = v5444;

    // 0x1416a30d2: sub rcx, r10
    rcx = t177;

    // 0x1416a30df: add rdx, rcx
    rdx = t178;

    // 0x1416a30ec: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4080;

    // 0x1416a30f3: xor r8, rdi
    r8 = t179;

    // 0x1416a30f6: imul r8, rdi
    r8 = t180;

    // 0x1416a30fa: mov rcx, r8
    rcx = v5490;

    // 0x1416a30fd: shr rcx, 0x3c
    rcx = t181;

    // 0x1416a3101: mov r11, r8
    r11 = v5490;

    // 0x1416a3104: shr r11, 0x20
    r11 = t182;

    // 0x1416a3108: shr r11, cl
    r11 = t183;

    // 0x1416a310f: mov rbx, rsi
    rbx = v5388;

    // 0x1416a3112: add rdx, r10
    rdx = v5451;

    // 0x1416a3115: xor r11, r8
    r11 = t184;

    // 0x1416a3118: imul r11, rdi
    r11 = t185;

    // 0x1416a311c: xor r11, r9
    r11 = t186;

    // 0x1416a312d: sub r9, rdx
    r9 = t187;

    // 0x1416a3138: mov rcx, r11
    rcx = v5544;

    // 0x1416a313b: sub rcx, rdx
    rcx = t188;

    // 0x1416a313e: sub rcx, r9
    rcx = v5578;

    // 0x1416a314b: add r10, rcx
    r10 = t189;

    // 0x1416a3158: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4445;

    // 0x1416a315f: xor rsi, rdi
    rsi = t190;

    // 0x1416a3162: imul rsi, rdi
    rsi = t191;

    // 0x1416a3166: mov rcx, rsi
    rcx = v5615;

    // 0x1416a3169: shr rcx, 0x3c
    rcx = t192;

    // 0x1416a316d: mov r8, rsi
    r8 = v5615;

    // 0x1416a3170: shr r8, 0x20
    r8 = t193;

    // 0x1416a3174: shr r8, cl
    r8 = t194;

    // 0x1416a3177: xor r8, rsi
    r8 = t195;

    // 0x1416a317a: imul r8, rdi
    r8 = t196;

    // 0x1416a317e: xor r8, r13
    r8 = t197;

    // 0x1416a318e: add rcx, rdx
    rcx = v5525;

    // 0x1416a3191: mov rdi, r8
    rdi = v5655;

    // 0x1416a3194: sub rdi, rdx
    rdi = t198;

    // 0x1416a3197: sub rdi, r9
    rdi = v5689;

    // 0x1416a319a: sub rdi, r10
    rdi = v5697;

    // 0x1416a31a7: sub rdx, rcx
    rdx = t199;

    // 0x1416a31aa: mov r10, qword ptr [rbp - 0x20]
    r10 = v4772;

    // 0x1416a31b2: sub rdi, rdx
    rdi = v5705;

    // 0x1416a31bf: add r8, rdi
    r8 = t200;

    // 0x1416a31c2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5167;

    // 0x1416a31c9: add rcx, rsi
    rcx = t201;

    // 0x1416a31cc: add rcx, rdx
    rcx = v5749;

    // 0x1416a31d9: add rdx, rcx
    rdx = t202;

    // 0x1416a31dc: mov r9, qword ptr [rbp - 0x98]
    r9 = v4700;

    // 0x1416a31e7: add rdx, r8
    rdx = v5767;

    // 0x1416a31ea: mov r11, rdx
    r11 = v5781;

    // 0x1416a31fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2865;

    // 0x1416a3205: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5195;

    // 0x1416a322a: add rcx, rdi
    rcx = v5813;

    // 0x1416a322d: sub rax, rcx
    rax = t203;

    // 0x1416a3230: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4747;

    // 0x1416a3237: or rdx, rbx
    rdx = v5523;

    // 0x1416a3242: mov rdi, qword ptr [rbp - 8]
    rdi = v5247;

    // 0x1416a3246: sub rdi, rcx
    rdi = t204;

    // 0x1416a3249: add rcx, rdx
    rcx = v5856;

    // 0x1416a324c: sub rdi, rdx
    rdi = v5898;

    // 0x1416a324f: sub rax, rdx
    rax = v5864;

    // 0x1416a3256: add rcx, rdi
    rcx = v5906;

    // 0x1416a3259: sub rax, rdi
    rax = v5922;

    // 0x1416a3260: add rax, rcx
    rax = v5934;

    // 0x1416a3263: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a3273: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5208;

    // 0x1416a3277: lea eax, [rdi + rcx]
    rax = t205;

    // 0x1416a327a: and eax, 0xffffff
    rax = t206;

    // 0x1416a327f: mov rdx, rdi
    rdx = v5988;

    // 0x1416a3282: mov r9, rdi
    r9 = v5988;

    // 0x1416a3285: shr rdx, 0x18
    rdx = t207;

    // 0x1416a328d: setb dil
    rdi = t208;

    // 0x1416a3291: add edx, edi
    rdx = t209;

    // 0x1416a3293: mov rcx, rdx
    rcx = v6030;

    // 0x1416a3296: shl rcx, 0x18
    rcx = t210;

    // 0x1416a329a: or rax, rcx
    rax = t211;

    // 0x1416a329d: shr r9, 0x30
    r9 = t212;

    // 0x1416a32a9: sete cl
    rcx = t213;

    // 0x1416a32ac: and ecx, edi
    rcx = t214;

    // 0x1416a32ae: add ecx, r9d
    rcx = t215;

    // 0x1416a32bb: and r11, rax
    r11 = t216;

    // 0x1416a32be: shl rcx, 0x30
    rcx = t217;

    // 0x1416a32c2: or r11, rcx
    r11 = t218;

    // 0x1416a32c5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3013;

    // 0x1416a32cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3523;

    // 0x1416a32d0: sub rcx, rdi
    rcx = v6119;

    // 0x1416a32e5: sub r14, rcx
    r14 = v6135;

    // 0x1416a32ec: add r14, rcx
    r14 = v6129;

    // 0x1416a32f9: mov rcx, r12
    rcx = v5345;

    // 0x1416a332b: or r8, qword ptr [rbp - 0x40]
    r8 = v2820;

    // 0x1416a333c: add r12, r15
    r12 = t219;

    // 0x1416a3343: sub rax, r12
    rax = v6203;

    // 0x1416a3353: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5182;

    // 0x1416a3357: sub rcx, r11
    rcx = t220;

    // 0x1416a3365: mov rax, r14
    rax = v6291;

    // 0x1416a3368: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4747;

    // 0x1416a3377: mov rax, qword ptr [rbp - 0x20]
    rax = v4772;

    // 0x1416a337b: or r8, rax
    r8 = v6221;

    // 0x1416a337e: or r8, rbx
    r8 = v6320;

    // 0x1416a3381: or r8, rdi
    r8 = v6327;

    // 0x1416a3392: imul r9, qword ptr [rbp - 0x38]
    r9 = t221;

    // 0x1416a33a1: add rsi, r9
    rsi = t222;

    // 0x1416a33a4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5370;

    // 0x1416a33b3: sub r9, rsi
    r9 = v6347;

    // 0x1416a33c0: add rsi, r9
    rsi = t223;

    // 0x1416a33d2: sub r9, rsi
    r9 = v6378;

    // 0x1416a33df: add rsi, r9
    rsi = t224;

    // 0x1416a33ea: or rdi, rax
    rdi = v6318;

    // 0x1416a33ed: mov rax, rdx
    rax = v6361;

    // 0x1416a33f0: or rax, rbx
    rax = v5523;

    // 0x1416a33f3: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4700;

    // 0x1416a33fa: or rax, rbx
    rax = v6471;

    // 0x1416a33fd: or rax, rdi
    rax = v6455;

    // 0x1416a3404: add rax, r11
    rax = v6110;

    // 0x1416a3407: mov r11, qword ptr [rbp - 0x10]
    r11 = v2673;

    // 0x1416a340f: mov rax, qword ptr [rbp - 0x88]
    rax = v2865;

    // 0x1416a3445: mov rax, qword ptr [rbp - 0xe0]
    rax = v5221;

    // 0x1416a344c: imul rcx, rax
    rcx = t225;

    // 0x1416a3450: mov r15, qword ptr [rbp - 8]
    r15 = v5247;

    // 0x1416a3454: sub rax, r15
    rax = t226;

    // 0x1416a345b: sub rcx, r15
    rcx = t227;

    // 0x1416a345e: sub rcx, rdx
    rcx = v6576;

    // 0x1416a3469: sub rax, rdx
    rax = v6564;

    // 0x1416a346c: add rdx, r15
    rdx = v6562;

    // 0x1416a346f: add rdx, rcx
    rdx = v6604;

    // 0x1416a3472: sub rax, rcx
    rax = v6596;

    // 0x1416a3475: or rdi, rbx
    rdi = v6471;

    // 0x1416a347c: add rax, rdx
    rax = v6612;

    // 0x1416a3486: mov rax, r14
    rax = v6291;

    // 0x1416a3489: sub rax, qword ptr [rbp - 0xb8]
    rax = v6658;

    // 0x1416a3490: add rax, qword ptr [rbp - 0x100]
    rax = v3661;

    // 0x1416a3497: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6278;

    // 0x1416a349b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6303;

    // 0x1416a349f: add rdi, rdx
    rdi = v6678;

    // 0x1416a34a2: sub rax, rdx
    rax = v6668;

    // 0x1416a34a5: sub r14, rdx
    r14 = v6291;

    // 0x1416a34a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4772;

    // 0x1416a34b0: add rdi, rax
    rdi = v6706;

    // 0x1416a34b3: sub r14, rax
    r14 = v6696;

    // 0x1416a34ba: add r14, rdi
    r14 = v6710;

    // 0x1416a34c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5048;

    // 0x1416a34d2: mov rax, qword ptr [rbp - 8]
    rax = v5247;

    // 0x1416a34d6: sub rax, qword ptr [rbp - 0x88]
    rax = t228;

    // 0x1416a34dd: sub rax, qword ptr [rbp - 0x48]
    rax = t229;

    // 0x1416a34e1: mov rcx, rax
    rcx = v6772;

    // 0x1416a34ee: add rax, rcx
    rax = t230;

    // 0x1416a34f1: or r8, rbx
    r8 = v6334;

    // 0x1416a34f4: imul r8, rax
    r8 = v6784;

    // 0x1416a34f8: add r10, r8
    r10 = t231;

    // 0x1416a3502: add rsi, qword ptr [rbp - 0x18]
    rsi = v6183;

    // 0x1416a3506: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4080;

    // 0x1416a350d: sub rcx, rsi
    rcx = t232;

    // 0x1416a351a: add rcx, rax
    rcx = t233;

    // 0x1416a351d: mov r14, qword ptr [rbp - 0x58]
    r14 = v5874;

    // 0x1416a3525: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5234;

    // 0x1416a352c: sub r10, rsi
    r10 = t234;

    // 0x1416a352f: sub r10, r14
    r10 = v6858;

    // 0x1416a3532: add r10, rax
    r10 = t235;

    // 0x1416a3535: sub rcx, r14
    rcx = v6842;

    // 0x1416a3538: add r14, rsi
    r14 = v6822;

    // 0x1416a353f: mov r8, rdx
    r8 = v6704;

    // 0x1416a3542: sub rcx, r10
    rcx = v6882;

    // 0x1416a3545: add r14, r10
    r14 = v6890;

    // 0x1416a3559: add rax, rcx
    rax = v6922;

    // 0x1416a3563: mov r14, qword ptr [rbp - 0x90]
    r14 = v5167;

    // 0x1416a356a: mov rax, qword ptr [rbp - 0x60]
    rax = v5655;

    // 0x1416a356e: add rax, r14
    rax = t236;

    // 0x1416a3571: sub rax, r12
    rax = v6957;

    // 0x1416a3574: sub rax, r13
    rax = v6965;

    // 0x1416a3577: mov rcx, rax
    rcx = v6973;

    // 0x1416a3584: add rax, rcx
    rax = t237;

    // 0x1416a3587: add r13, r12
    r13 = v6246;

    // 0x1416a3594: add rcx, r13
    rcx = v7001;

    // 0x1416a359b: add rcx, rax
    rcx = v7003;

    // 0x1416a35af: imul rax, qword ptr [rbp - 0x38]
    rax = t238;

    // 0x1416a35b4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3339;

    // 0x1416a35bb: add rax, rcx
    rax = t239;

    // 0x1416a35be: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5081;

    // 0x1416a35c5: sub rcx, r10
    rcx = t240;

    // 0x1416a35d2: add rdx, rcx
    rdx = t241;

    // 0x1416a35e7: add rsi, qword ptr [rbp - 0x78]
    rsi = t242;

    // 0x1416a35eb: sub rcx, rdx
    rcx = v7052;

    // 0x1416a35ee: add rsi, rcx
    rsi = t243;

    // 0x1416a35f6: mov rcx, r10
    rcx = v7050;

    // 0x1416a35f9: add rcx, r14
    rcx = t244;

    // 0x1416a35fc: add rcx, rdx
    rcx = v7106;

    // 0x1416a35ff: mov rdx, rcx
    rdx = v7114;

    // 0x1416a360c: add rcx, rdx
    rcx = t245;

    // 0x1416a360f: add rcx, rsi
    rcx = v7126;

    // 0x1416a3619: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6440;

    // 0x1416a361d: sub r9, rsi
    r9 = v6422;

    // 0x1416a362a: add rcx, r9
    rcx = t246;

    // 0x1416a3631: sub r9, rcx
    r9 = v7155;

    // 0x1416a363e: add rdx, r9
    rdx = t247;

    // 0x1416a3645: add rax, qword ptr [rbp - 0x40]
    rax = v7042;

    // 0x1416a3649: add rax, qword ptr [rbp - 0x30]
    rax = v7199;

    // 0x1416a364d: add rax, rsi
    rax = v7207;

    // 0x1416a3650: add rax, rcx
    rax = v7215;

    // 0x1416a3653: add rax, rdx
    rax = v7223;

    // 0x1416a3660: add rcx, rax
    rcx = t248;

    // 0x1416a3663: add rcx, qword ptr [rbp - 0x68]
    rcx = t249;

    // 0x1416a3667: mov r12, r11
    r12 = v6499;

    // 0x1416a3671: pop rbp
    rbp = v2057;

    // 0x1403e646b: mov rsp, r12
    rsp = v7257;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5954;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6491;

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
    r9 = v6639;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6730;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6749;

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
    rdi = v6803;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6934;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401f48e6: mov rsi, r8
    rsi = v7291;

    // 0x1401f48e9: mov r8, rcx
    r8 = v7285;

    // 0x1401f48f6: mov r10, rcx
    r10 = v7285;

    // 0x1401f48fd: mov r15, r10
    r15 = v7463;

    // 0x1401f4904: mov rcx, r10
    rcx = v7463;

    // 0x1401f4aea: pop rbx
    rbx = v7335;

    // 0x1401f4aeb: pop rbp
    rbp = v7327;

    // 0x1401f4aec: pop rdi
    rdi = v7337;

    // 0x1401f4aed: pop rsi
    rsi = v7305;

    // 0x1401f4aee: pop r12
    r12 = v7295;

    // 0x1401f4af0: pop r14
    r14 = v7297;

    // 0x1401f4af2: pop r15
    r15 = v7321;

    // 0x14038d0ae: pop rax
    rax = v7534;

    // 0x14038d0c9: pop rax
    rax = v7793;

    // 0x14038d18b: pop rbx
    rbx = v7549;

    // 0x14038d18c: pop rax
    rax = v7840;

    // 0x141b4229b: mov rax, qword ptr [r12]
    rax = v8189;

    // 0x140b2445b: mov rbp, rsp
    rbp = v8282;

    // 0x140b2445e: sub rsp, 0x2f0
    rsp = 0x7fff001feb40;

    // 0x140b24465: mov r11, qword ptr [r12 + 0x50]
    r11 = v7564;

    // 0x140b24474: mov rdx, r11
    rdx = v8304;

    // 0x140b24477: and rdx, r15
    rdx = t250;

    // 0x140b2447a: lea rcx, [r11 + 0x108]
    rcx = t251;

    // 0x140b24481: and rcx, r15
    rcx = t252;

    // 0x140b24484: mov r10, r11
    r10 = v8304;

    // 0x140b24487: shr r10, 0x25
    r10 = t253;

    // 0x140b2448e: mov rbx, rdx
    rbx = v8310;

    // 0x140b24498: mov eax, r10d
    rax = t254;

    // 0x140b2449f: adc eax, 0
    rax = t255;

    // 0x140b244a2: shl rax, 0x25
    rax = t256;

    // 0x140b244a6: or rax, rcx
    rax = t257;

    // 0x140b244a9: mov rsi, qword ptr [r12 + 0x198]
    rsi = v8243;

    // 0x140b244e3: mov rcx, rdi
    rcx = v8444;

    // 0x140b244e6: sub rcx, rax
    rcx = t258;

    // 0x140b244ed: mov r13, rdx
    r13 = v8442;

    // 0x140b244f8: mov r14, rdx
    r14 = v8464;

    // 0x140b24516: mov r8, rsi
    r8 = v8393;

    // 0x140b24534: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7827;

    // 0x140b24543: mov rdx, rsi
    rdx = v8519;

    // 0x140b24549: add rdx, qword ptr [r12 + 0x120]
    rdx = t259;

    // 0x140b24558: mov rdx, qword ptr [r12]
    rdx = v8222;

    // 0x140b24563: mov rdx, qword ptr [r12 + 8]
    rdx = v7518;

    // 0x140b2456f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v7457;

    // 0x140b2457b: mov rdx, qword ptr [r12 + 0x48]
    rdx = v7561;

    // 0x140b24587: mov rdx, qword ptr [r12 + 0x88]
    rdx = v7558;

    // 0x140b24596: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v7902;

    // 0x140b245c3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v7315;

    // 0x140b245d2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7918;

    // 0x140b245e1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7319;

    // 0x140b245f7: mov rsi, qword ptr [r12 + 0x100]
    rsi = v7567;

    // 0x140b245ff: mov r9, qword ptr [r12 + 0x158]
    r9 = v7555;

    // 0x140b2462c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7341;

    // 0x140b24652: mov r12, rdi
    r12 = v8444;

    // 0x140b24655: mov rdx, rdi
    rdx = v8444;

    // 0x140b24658: sub rdx, rsi
    rdx = t260;

    // 0x140b24676: mov rdi, rax
    rdi = v8799;

    // 0x140b24680: lea rax, [rcx + rdx]
    rax = t261;

    // 0x140b24684: mov rdx, rcx
    rdx = v8842;

    // 0x140b2468e: mov r14, r13
    r14 = v8460;

    // 0x140b246ad: mov rcx, rdx
    rcx = v8865;

    // 0x140b246b0: sub rcx, rsi
    rcx = t262;

    // 0x140b246b3: add rcx, r9
    rcx = t263;

    // 0x140b246b6: sub rcx, rax
    rcx = v8924;

    // 0x140b246cd: add rdx, rsi
    rdx = t264;

    // 0x140b246d0: add rax, rdx
    rax = v8961;

    // 0x140b246dc: lea rcx, [r11 + 0x10c]
    rcx = t265;

    // 0x140b246e3: and rcx, r15
    rcx = t266;

    // 0x140b246e9: mov eax, r10d
    rax = t267;

    // 0x140b246ec: adc eax, 0
    rax = t268;

    // 0x140b246ef: shl rax, 0x25
    rax = t269;

    // 0x140b246f3: or rax, rcx
    rax = t270;

    // 0x140b246f6: mov r9, r12
    r9 = v8806;

    // 0x140b246f9: sub r9, rax
    r9 = t271;

    // 0x140b24706: mov edx, r11d
    rdx = t272;

    // 0x140b24709: and edx, r10d
    rdx = t273;

    // 0x140b2470c: mov edi, edx
    rdi = t273;

    // 0x140b24711: lea edx, [r11 + 0x2b4]
    rdx = t274;

    // 0x140b24718: and edx, r10d
    rdx = t275;

    // 0x140b2471b: mov r12, r11
    r12 = v8304;

    // 0x140b24725: shr r12, 0x17
    r12 = t276;

    // 0x140b24729: mov ecx, r12d
    rcx = t277;

    // 0x140b2472c: and ecx, r10d
    rcx = t278;

    // 0x140b24734: mov r8d, r12d
    r8 = t279;

    // 0x140b24737: adc r8d, 0
    r8 = t280;

    // 0x140b2473b: mov ebx, r8d
    rbx = t280;

    // 0x140b2473e: shl r8, 0x17
    r8 = t281;

    // 0x140b24742: or rdx, r8
    rdx = t282;

    // 0x140b24745: and ebx, r10d
    rbx = t283;

    // 0x140b24748: mov r8, r11
    r8 = v8304;

    // 0x140b2474b: shr r8, 0x2e
    r8 = t284;

    // 0x140b24751: mov r10d, r8d
    r10 = t285;

    // 0x140b24754: adc r10d, 0
    r10 = t286;

    // 0x140b24758: shl r10, 0x2e
    r10 = t287;

    // 0x140b24766: and rdx, rcx
    rdx = t288;

    // 0x140b24769: sub rdx, rax
    rdx = t289;

    // 0x140b2476c: add rdx, r10
    rdx = t290;

    // 0x140b2476f: lea r10, [r9 + rax]
    r10 = v9019;

    // 0x140b24773: sub rdx, r9
    rdx = v9208;

    // 0x140b24780: mov r9, rax
    r9 = v9228;

    // 0x140b2479c: or r9, r11
    r9 = v9241;

    // 0x140b2479f: mov r11, rbx
    r11 = v9248;

    // 0x140b247b3: or r14, r9
    r14 = v9252;

    // 0x140b247bd: mov r11, rax
    r11 = v9228;

    // 0x140b247d0: mov r9, r14
    r9 = v9277;

    // 0x140b247d3: sub r9, rbx
    r9 = v9319;

    // 0x140b247d6: sbb r11, rax
    r11 = v9297;

    // 0x140b247e1: add r9, rbx
    r9 = v9248;

    // 0x140b247ec: mov r15, qword ptr [rbp - 0xc8]
    r15 = v8632;

    // 0x140b247f3: mov ecx, r15d
    rcx = t291;

    // 0x140b247fb: and ecx, eax
    rcx = t292;

    // 0x140b24800: lea r14d, [r15 + 0x68]
    r14 = t293;

    // 0x140b24804: and r14d, eax
    r14 = t294;

    // 0x140b24807: mov rsi, r15
    rsi = v9363;

    // 0x140b2480a: shr rsi, 0x17
    rsi = t295;

    // 0x140b2480e: mov edi, esi
    rdi = t296;

    // 0x140b24817: and edi, eax
    rdi = t297;

    // 0x140b24825: mov eax, esi
    rax = t298;

    // 0x140b24827: adc eax, 0
    rax = t299;

    // 0x140b2482f: mov ebx, eax
    rbx = t299;

    // 0x140b24831: shl rax, 0x17
    rax = t300;

    // 0x140b24835: or r14, rax
    r14 = t301;

    // 0x140b24838: and ebx, r11d
    rbx = t302;

    // 0x140b2483b: mov rax, r15
    rax = v9363;

    // 0x140b2483e: shr rax, 0x2e
    rax = t303;

    // 0x140b2484c: adc eax, 0
    rax = t304;

    // 0x140b24855: shl rax, 0x2e
    rax = t305;

    // 0x140b24863: and r14, r15
    r14 = t306;

    // 0x140b2486d: sub r14, rsi
    r14 = t307;

    // 0x140b24870: add r14, rax
    r14 = t308;

    // 0x140b24885: mov rax, qword ptr [rbp - 0x100]
    rax = v8304;

    // 0x140b2488c: lea edx, [rax + 0x2c4]
    rdx = t309;

    // 0x140b24892: and edx, r11d
    rdx = t310;

    // 0x140b24898: adc r12d, 0
    r12 = t311;

    // 0x140b2489c: mov eax, r12d
    rax = t311;

    // 0x140b2489f: shl r12, 0x17
    r12 = t312;

    // 0x140b248a3: or rdx, r12
    rdx = t313;

    // 0x140b248a6: and eax, r11d
    rax = t314;

    // 0x140b248ac: adc r8d, 0
    r8 = t315;

    // 0x140b248b0: shl r8, 0x2e
    r8 = t316;

    // 0x140b248b4: and rdx, r15
    rdx = t317;

    // 0x140b248b7: or rdx, r8
    rdx = t318;

    // 0x140b248c1: mov rcx, rdx
    rcx = v9685;

    // 0x140b248c4: sub rcx, rsi
    rcx = t319;

    // 0x140b248ea: mov rsi, rcx
    rsi = v9741;

    // 0x140b248fa: mov rdi, rcx
    rdi = v9760;

    // 0x140b24921: mov r9, rsi
    r9 = v9747;

    // 0x140b24934: mov r8, rdx
    r8 = v9739;

    // 0x140b249ab: mov r9, rsi
    r9 = v10003;

    // 0x140b249b5: mov rsi, r8
    rsi = v10037;

    // 0x140b249f8: mov rbx, rdx
    rbx = v10152;

    // 0x140b24a6b: mov rdx, qword ptr [rbp - 0x190]
    rdx = v9747;

    // 0x140b24a9a: mov r9, r10
    r9 = v10401;

    // 0x140b24ae8: mov rdi, rcx
    rdi = v10520;

    // 0x140b24b13: mov r15, qword ptr [rbp - 0x118]
    r15 = v10259;

    // 0x140b24b4f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9724;

    // 0x140b24b78: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8810;

    // 0x140b24b7f: add rbx, rcx
    rbx = t320;

    // 0x140b24b82: mov r8, rcx
    r8 = v10690;

    // 0x140b24b8c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8460;

    // 0x140b24b94: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8632;

    // 0x140b24b9b: lea edi, [rcx + 0x64]
    rdi = t321;

    // 0x140b24ba3: and edi, edx
    rdi = t322;

    // 0x140b24ba8: mov r9, qword ptr [rbp - 0x138]
    r9 = v9398;

    // 0x140b24baf: adc r9d, 0
    r9 = t323;

    // 0x140b24bb3: mov ecx, r9d
    rcx = t323;

    // 0x140b24bb6: shl r9, 0x17
    r9 = t324;

    // 0x140b24bba: or rdi, r9
    rdi = t325;

    // 0x140b24bbd: and ecx, edx
    rcx = t326;

    // 0x140b24bc2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9484;

    // 0x140b24bc6: adc ecx, 0
    rcx = t327;

    // 0x140b24bc9: shl rcx, 0x2e
    rcx = t328;

    // 0x140b24bcd: mov rdx, rcx
    rdx = v10804;

    // 0x140b24bda: and rdi, rcx
    rdi = t329;

    // 0x140b24bdd: or rdi, rdx
    rdi = t330;

    // 0x140b24bfb: mov rax, r8
    rax = v10708;

    // 0x140b24bfe: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v8734;

    // 0x140b24c05: sub rax, rcx
    rax = t331;

    // 0x140b24c08: add rax, rdi
    rax = t332;

    // 0x140b24c0b: sub rax, rbx
    rax = v10873;

    // 0x140b24c0e: add rcx, rdx
    rcx = t333;

    // 0x140b24c11: add rbx, rcx
    rbx = v10889;

    // 0x140b24c14: mov r9, qword ptr [rbp - 0x90]
    r9 = v8912;

    // 0x140b24c27: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8304;

    // 0x140b24c2e: add rcx, rax
    rcx = t334;

    // 0x140b24c3b: and rcx, rdi
    rcx = t335;

    // 0x140b24c41: mov r8, qword ptr [rbp - 0x60]
    r8 = v8328;

    // 0x140b24c45: adc r8d, 0
    r8 = t336;

    // 0x140b24c49: shl r8, 0x25
    r8 = t337;

    // 0x140b24c4d: or r8, rcx
    r8 = t338;

    // 0x140b24c54: sub r10, r8
    r10 = t339;

    // 0x140b24c62: mov rax, qword ptr [rbp - 0xc0]
    rax = v9685;

    // 0x140b24c69: sub rax, r8
    rax = t340;

    // 0x140b24c6c: sub rax, r10
    rax = v11003;

    // 0x140b24c8e: mov rcx, rdx
    rcx = v10911;

    // 0x140b24cb3: mov rbx, rcx
    rbx = v11055;

    // 0x140b24ce4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9922;

    // 0x140b24d34: mov r11, qword ptr [rbp - 0x20]
    r11 = v10037;

    // 0x140b24da9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10274;

    // 0x140b24e01: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10401;

    // 0x140b24e39: mov rax, qword ptr [rbp - 0x30]
    rax = v10520;

    // 0x140b24e56: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10274;

    // 0x140b24eee: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10960;

    // 0x140b24ef2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10986;

    // 0x140b24ef9: lea rdx, [rdi + rdx]
    rdx = v12013;

    // 0x140b24f00: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11538;

    // 0x140b24f04: mov r8, qword ptr [rbp - 0x78]
    r8 = v11588;

    // 0x140b24f37: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v11055;

    // 0x140b24f42: mov r8, qword ptr [rbp - 0x90]
    r8 = v8912;

    // 0x140b24f4f: mov rax, qword ptr [rbp - 0x120]
    rax = v11019;

    // 0x140b24f59: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10822;

    // 0x140b24f67: sub rcx, r9
    rcx = t341;

    // 0x140b24f71: mov rax, r8
    rax = v12121;

    // 0x140b24f74: mov r11, r8
    r11 = v12121;

    // 0x140b24f80: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8304;

    // 0x140b24f87: add rdx, rcx
    rdx = t342;

    // 0x140b24f94: and rdx, r8
    rdx = t343;

    // 0x140b24f9a: mov r13, qword ptr [rbp - 0x60]
    r13 = v8328;

    // 0x140b24f9e: adc r13d, 0
    r13 = t344;

    // 0x140b24fa2: shl r13, 0x25
    r13 = t345;

    // 0x140b24fa6: or r13, rdx
    r13 = t346;

    // 0x140b24ff0: sub r9, r13
    r9 = t347;

    // 0x140b24fff: mov rax, qword ptr [rbp - 0xc0]
    rax = v9685;

    // 0x140b25006: sub rax, r13
    rax = t348;

    // 0x140b25009: sub rax, r9
    rax = v12344;

    // 0x140b25032: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9807;

    // 0x140b25085: mov r9, qword ptr [rbp - 0x88]
    r9 = v11225;

    // 0x140b250e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v11287;

    // 0x140b25126: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10123;

    // 0x140b25200: mov r12, qword ptr [rbp - 0x40]
    r12 = v11681;

    // 0x140b25223: mov r9, r10
    r9 = v12704;

    // 0x140b2528b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10520;

    // 0x140b25309: mov rdx, qword ptr [rbp - 0x198]
    rdx = v12222;

    // 0x140b25310: mov rsi, qword ptr [rbp - 0x208]
    rsi = v12327;

    // 0x140b25317: add rdx, rsi
    rdx = v13496;

    // 0x140b25328: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13011;

    // 0x140b2534f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8464;

    // 0x140b25361: mov r8, qword ptr [rbp - 0x90]
    r8 = v8912;

    // 0x140b25373: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v12360;

    // 0x140b25384: mov rax, r11
    rax = v13629;

    // 0x140b25387: mov rsi, qword ptr [rbp - 0x298]
    rsi = v8736;

    // 0x140b2538e: sub rax, rsi
    rax = t349;

    // 0x140b25391: mov rcx, qword ptr [rbp - 0x280]
    rcx = v8842;

    // 0x140b25398: add rcx, rax
    rcx = t350;

    // 0x140b2539b: mov r9, qword ptr [rbp - 0x38]
    r9 = v8460;

    // 0x140b253a3: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v8942;

    // 0x140b253aa: add rdx, rsi
    rdx = t351;

    // 0x140b253ad: movdqu xmm0, xmmword ptr [rcx + rdx]
    zmm0 = 0x0;

    // 0x140b253b2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8304;

    // 0x140b253b9: lea rcx, [rdi + 0x264]
    rcx = t352;

    // 0x140b253ca: and rcx, r10
    rcx = t353;

    // 0x140b253cd: mov r12, qword ptr [rbp - 0x220]
    r12 = v8310;

    // 0x140b253d7: mov r14, qword ptr [rbp - 0x60]
    r14 = v8328;

    // 0x140b253db: mov edx, r14d
    rdx = t354;

    // 0x140b253de: adc edx, 0
    rdx = t355;

    // 0x140b253e1: shl rdx, 0x25
    rdx = t356;

    // 0x140b253e5: or rdx, rcx
    rdx = t357;

    // 0x140b253e8: mov rcx, r11
    rcx = v13629;

    // 0x140b253eb: sub rcx, rdx
    rcx = t358;

    // 0x140b253f7: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10690;

    // 0x140b253fe: add rax, rcx
    rax = t359;

    // 0x140b25401: sub rcx, rsi
    rcx = t360;

    // 0x140b25404: add rcx, qword ptr [rbp - 0x168]
    rcx = t361;

    // 0x140b2540f: sub rcx, rax
    rcx = v13773;

    // 0x140b25412: mov rdx, qword ptr [rbp - 0x210]
    rdx = v10842;

    // 0x140b25419: add rdx, rsi
    rdx = t362;

    // 0x140b2541c: add rdx, rax
    rdx = v13795;

    // 0x140b2541f: mov rax, rdx
    rax = v13803;

    // 0x140b25422: mov rdx, r8
    rdx = v13598;

    // 0x140b25432: lea rax, [rdi + 0x274]
    rax = t363;

    // 0x140b25439: and rax, r10
    rax = t364;

    // 0x140b2543f: mov rcx, r14
    rcx = v13694;

    // 0x140b25442: adc ecx, 0
    rcx = t365;

    // 0x140b25445: shl rcx, 0x25
    rcx = t366;

    // 0x140b25449: or rcx, rax
    rcx = t367;

    // 0x140b2544c: mov r8, rcx
    r8 = v13863;

    // 0x140b25454: mov rax, qword ptr [rbp - 0x140]
    rax = v12420;

    // 0x140b2548d: sub r11, r8
    r11 = t368;

    // 0x140b2549b: mov rax, qword ptr [rbp - 0xc0]
    rax = v9685;

    // 0x140b254a2: sub rax, r8
    rax = t369;

    // 0x140b254a5: sub rax, r11
    rax = v13991;

    // 0x140b254e5: mov rax, qword ptr [rbp - 0xe0]
    rax = v12584;

    // 0x140b2553e: mov r15, qword ptr [rbp - 0x20]
    r15 = v12653;

    // 0x140b2557a: mov rcx, r15
    rcx = v14211;

    // 0x140b25616: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13120;

    // 0x140b25667: mov r10, rcx
    r10 = v14598;

    // 0x140b256cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14513;

    // 0x140b2570b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v8632;

    // 0x140b25712: mov rax, r15
    rax = v14964;

    // 0x140b2571f: and rax, rdx
    rax = t370;

    // 0x140b25722: lea rcx, [r15 + 0x58]
    rcx = t371;

    // 0x140b25726: and rcx, rdx
    rcx = t372;

    // 0x140b25729: shr r15, 0x25
    r15 = t373;

    // 0x140b25730: adc r15d, 0
    r15 = t374;

    // 0x140b25734: mov rax, qword ptr [rbp - 0x60]
    rax = v13870;

    // 0x140b25738: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13974;

    // 0x140b2573f: add rax, rdx
    rax = v15010;

    // 0x140b25742: shl r15, 0x25
    r15 = t375;

    // 0x140b25746: or r15, rcx
    r15 = t376;

    // 0x140b25753: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v8538;

    // 0x140b25772: mov r11, rsi
    r11 = v15067;

    // 0x140b25775: sub r11, r15
    r11 = t377;

    // 0x140b25778: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8460;

    // 0x140b25787: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8519;

    // 0x140b257a6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8393;

    // 0x140b257d5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14007;

    // 0x140b257f4: mov rcx, r13
    rcx = v15216;

    // 0x140b25820: mov rsi, r8
    rsi = v15257;

    // 0x140b25823: xor rsi, rdx
    rsi = v15259;

    // 0x140b2582a: mov rcx, rsi
    rcx = v15270;

    // 0x140b25831: mov rdi, rsi
    rdi = v15270;

    // 0x140b25838: shr rdi, cl
    rdi = v15285;

    // 0x140b2583e: mov r14, rdi
    r14 = v15299;

    // 0x140b2584b: mov rdi, r8
    rdi = v15257;

    // 0x140b2584e: xor rdi, rsi
    rdi = v15308;

    // 0x140b25855: mov rcx, rdi
    rcx = v15319;

    // 0x140b2585c: mov r9, rdi
    r9 = v15319;

    // 0x140b25899: mov rsi, r8
    rsi = v15257;

    // 0x140b258a3: xor rsi, rdx
    rsi = v15398;

    // 0x140b258aa: mov rcx, rsi
    rcx = v15420;

    // 0x140b258b1: mov rdi, rsi
    rdi = v15420;

    // 0x140b258c2: mov rax, r14
    rax = v15348;

    // 0x140b258e1: mov r14, rdx
    r14 = v15497;

    // 0x140b258f5: xor r8, rdx
    r8 = v15512;

    // 0x140b258fc: mov rcx, r8
    rcx = v15521;

    // 0x140b25903: mov rdi, r8
    rdi = v15521;

    // 0x140b25939: movq xmm2, rbx
    zmm2 = 0x0;

    // 0x140b25942: mov rcx, qword ptr [rbp - 0x188]
    rcx = v15048;

    // 0x140b25949: mov rax, qword ptr [rbp - 0x130]
    rax = v15114;

    // 0x140b25972: mov rbx, r14
    rbx = v15561;

    // 0x140b25977: imul r10, rbx
    r10 = v15249;

    // 0x140b2597e: mov r12, qword ptr [rbp - 0x38]
    r12 = v8460;

    // 0x140b25986: mov rax, qword ptr [rbp - 0x280]
    rax = v8842;

    // 0x140b2598d: mov r9, qword ptr [rbp - 0x50]
    r9 = v15085;

    // 0x140b25994: sub rax, rcx
    rax = v15692;

    // 0x140b25997: mov r15, qword ptr [rbp - 0x90]
    r15 = v8912;

    // 0x140b259a2: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v8942;

    // 0x140b259a9: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v8538;

    // 0x140b259ba: add rcx, rdx
    rcx = v15718;

    // 0x140b259bd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8632;

    // 0x140b259c4: sub rdx, rdi
    rdx = v15745;

    // 0x140b259cb: add rdx, rdi
    rdx = v15592;

    // 0x140b259dc: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8393;

    // 0x140b259f3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15220;

    // 0x140b259fa: imul rdx, rbx
    rdx = v15801;

    // 0x140b259fe: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8412;

    // 0x140b25a05: or rsi, r15
    rsi = v15813;

    // 0x140b25a0e: imul rcx, rsi
    rcx = v15830;

    // 0x140b25a40: mov rdx, rdi
    rdx = v15868;

    // 0x140b25a4d: mov rax, rdi
    rax = v15868;

    // 0x140b25a50: mov r11, rdi
    r11 = v15868;

    // 0x140b25a63: or rdi, rcx
    rdi = v15892;

    // 0x140b25a66: mov rcx, r13
    rcx = v15216;

    // 0x140b25a79: mov r9, r8
    r9 = v15954;

    // 0x140b25a7c: mov r10, qword ptr [rbp - 0x250]
    r10 = v8645;

    // 0x140b25a89: imul rcx, rbx
    rcx = v15944;

    // 0x140b25a9b: mov rcx, r14
    rcx = v15998;

    // 0x140b25aa4: sub r8, r9
    r8 = v16010;

    // 0x140b25aaa: add rsi, r9
    rsi = v16026;

    // 0x140b25aad: mov r9, r15
    r9 = v15708;

    // 0x140b25ab4: add rsi, r8
    rsi = v16034;

    // 0x140b25acc: mov r8, r11
    r8 = v15901;

    // 0x140b25af0: or rdx, rsi
    rdx = v16088;

    // 0x140b25af3: mov rsi, r13
    rsi = v15216;

    // 0x140b25af9: mov rdi, r14
    rdi = v15998;

    // 0x140b25aff: mov r14, rbx
    r14 = v15663;

    // 0x140b25b02: imul rsi, rbx
    rsi = v16129;

    // 0x140b25b0d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v12148;

    // 0x140b25b14: sub rdx, rsi
    rdx = v16165;

    // 0x140b25b17: add rsi, rdi
    rsi = v16137;

    // 0x140b25b32: lea rdx, [rsi + r11]
    rdx = v16086;

    // 0x140b25b36: mov rbx, rsi
    rbx = v16187;

    // 0x140b25b55: lea rdi, [rdx + r8]
    rdi = v16236;

    // 0x140b25b62: lea rdi, [r8 + rdx]
    rdi = v16236;

    // 0x140b25b82: or r8, rdi
    r8 = v16273;

    // 0x140b25b85: mov rax, r13
    rax = v15216;

    // 0x140b25b98: mov rsi, rdx
    rsi = v16339;

    // 0x140b25ba5: imul rax, r14
    rax = v16329;

    // 0x140b25bb3: sub rdx, rsi
    rdx = v16388;

    // 0x140b25bb9: add r15, rsi
    r15 = v16408;

    // 0x140b25bc0: mov r12, r9
    r12 = v16042;

    // 0x140b25bc3: add r15, rdx
    r15 = v16416;

    // 0x140b25bcd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8304;

    // 0x140b25bd4: mov rdx, rcx
    rdx = v16449;

    // 0x140b25bd7: and rdx, r11
    rdx = t378;

    // 0x140b25be1: lea rax, [rcx + 0x15c]
    rax = t379;

    // 0x140b25be8: and rax, r11
    rax = t380;

    // 0x140b25beb: mov rsi, rcx
    rsi = v16449;

    // 0x140b25bee: shr rsi, 0x24
    rsi = t381;

    // 0x140b25bfc: mov ecx, esi
    rcx = t382;

    // 0x140b25bfe: adc ecx, 0
    rcx = t383;

    // 0x140b25c01: shl rcx, 0x24
    rcx = t384;

    // 0x140b25c05: or rcx, rax
    rcx = t385;

    // 0x140b25c08: sub r13, rcx
    r13 = t386;

    // 0x140b25c12: sub rcx, r10
    rcx = t387;

    // 0x140b25c15: imul r13, r14
    r13 = v16534;

    // 0x140b25c19: add r13, rcx
    r13 = t388;

    // 0x140b25c2b: mov rdx, rax
    rdx = v16566;

    // 0x140b25c60: mov r14, qword ptr [rbp - 0x148]
    r14 = v14146;

    // 0x140b25c7e: mov r8, rdx
    r8 = v16585;

    // 0x140b25c9e: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9705;

    // 0x140b25ca5: sub rdx, r13
    rdx = v16745;

    // 0x140b25ca8: add r13, r10
    r13 = v16542;

    // 0x140b25d0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v14361;

    // 0x140b25d61: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v14534;

    // 0x140b25e20: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14841;

    // 0x140b25e45: mov r12, qword ptr [rbp - 0xc0]
    r12 = v16187;

    // 0x140b25e5c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8393;

    // 0x140b25e66: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15220;

    // 0x140b25e97: imul rcx, qword ptr [rbp - 0x60]
    rcx = v17466;

    // 0x140b25e9f: mov r8, qword ptr [rbp - 0x38]
    r8 = v8460;

    // 0x140b25ea7: mov rax, qword ptr [rbp - 0x50]
    rax = v15085;

    // 0x140b25eae: sub rax, rdx
    rax = v17521;

    // 0x140b25eb1: mov rcx, rax
    rcx = v17529;

    // 0x140b25ec1: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v8538;

    // 0x140b25ecb: add r15, rdx
    r15 = v17551;

    // 0x140b25ece: mov r11, qword ptr [rbp - 0x90]
    r11 = v8912;

    // 0x140b25ed9: add r15, rax
    r15 = v17559;

    // 0x140b25f1e: add rcx, rdx
    rcx = v17627;

    // 0x140b25f32: mov r14, rdi
    r14 = v17445;

    // 0x140b25f35: mov rdx, rsi
    rdx = v17549;

    // 0x140b25f4f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8632;

    // 0x140b25f56: mov rsi, r8
    rsi = v17691;

    // 0x140b25f59: xor rsi, rax
    rsi = t389;

    // 0x140b25f5c: imul rsi, rax
    rsi = t390;

    // 0x140b25f60: mov rcx, rsi
    rcx = v17702;

    // 0x140b25f63: shr rcx, 0x3c
    rcx = t391;

    // 0x140b25f67: mov rdi, rsi
    rdi = v17702;

    // 0x140b25f6a: shr rdi, 0x20
    rdi = t392;

    // 0x140b25f6e: shr rdi, cl
    rdi = t393;

    // 0x140b25f7e: mov r9, rcx
    r9 = v17733;

    // 0x140b25f81: xor rdi, rsi
    rdi = t394;

    // 0x140b25f84: imul rdi, rax
    rdi = t395;

    // 0x140b25f88: mov r10, rdi
    r10 = v17750;

    // 0x140b25f95: mov rsi, r8
    rsi = v17691;

    // 0x140b25f98: mov rbx, r8
    rbx = v17691;

    // 0x140b25f9b: xor rsi, rdx
    rsi = t396;

    // 0x140b25f9e: imul rsi, rdx
    rsi = t397;

    // 0x140b25fa2: mov rcx, rsi
    rcx = v17769;

    // 0x140b25fa5: shr rcx, 0x3c
    rcx = t398;

    // 0x140b25fa9: mov rax, rsi
    rax = v17769;

    // 0x140b25fac: shr rax, 0x20
    rax = t399;

    // 0x140b25fb0: shr rax, cl
    rax = t400;

    // 0x140b25fb3: xor rax, rsi
    rax = t401;

    // 0x140b25fc0: xor r8, rdi
    r8 = t402;

    // 0x140b25fc3: imul r8, rdi
    r8 = t403;

    // 0x140b25fc7: mov rcx, r8
    rcx = v17814;

    // 0x140b25fca: shr rcx, 0x3c
    rcx = t404;

    // 0x140b25fce: mov rsi, r8
    rsi = v17814;

    // 0x140b25fd1: shr rsi, 0x20
    rsi = t405;

    // 0x140b25fd5: shr rsi, cl
    rsi = t406;

    // 0x140b25fd8: imul rax, rdx
    rax = t407;

    // 0x140b25fdc: xor rsi, r8
    rsi = t408;

    // 0x140b25fdf: imul rsi, rdi
    rsi = t409;

    // 0x140b25fe3: xor rsi, rax
    rsi = t410;

    // 0x140b25ff0: mov rdi, rbx
    rdi = v17760;

    // 0x140b25ff3: xor rdi, rdx
    rdi = t411;

    // 0x140b25ff6: imul rdi, rdx
    rdi = t412;

    // 0x140b25ffa: mov rcx, rdi
    rcx = v17876;

    // 0x140b25ffd: shr rcx, 0x3c
    rcx = t413;

    // 0x140b26001: mov r8, rdi
    r8 = v17876;

    // 0x140b26004: shr r8, 0x20
    r8 = t414;

    // 0x140b26008: shr r8, cl
    r8 = t415;

    // 0x140b26015: xor rcx, rsi
    rcx = t416;

    // 0x140b26018: xor r8, rdi
    r8 = t417;

    // 0x140b2601b: imul r8, rdx
    r8 = t418;

    // 0x140b2601f: xor r8, rax
    r8 = t419;

    // 0x140b2602c: xor rdi, r8
    rdi = t420;

    // 0x140b2603e: xor r10, rax
    r10 = t421;

    // 0x140b26052: add rdx, r10
    rdx = t422;

    // 0x140b26057: or rdi, rcx
    rdi = t423;

    // 0x140b2605a: sete sil
    rsi = t424;

    // 0x140b26068: mov r8, rbx
    r8 = v17760;

    // 0x140b2606b: xor r8, rdi
    r8 = t425;

    // 0x140b2606e: imul r8, rdi
    r8 = t426;

    // 0x140b26072: mov rcx, r8
    rcx = v18023;

    // 0x140b26075: shr rcx, 0x3c
    rcx = t427;

    // 0x140b26079: mov r10, r8
    r10 = v18023;

    // 0x140b2607c: shr r10, 0x20
    r10 = t428;

    // 0x140b26080: shr r10, cl
    r10 = t429;

    // 0x140b26083: xor r10, r8
    r10 = t430;

    // 0x140b26086: imul r10, rdi
    r10 = t431;

    // 0x140b2608a: xor r10, rax
    r10 = t432;

    // 0x140b2609f: sete al
    rax = t433;

    // 0x140b260a2: and eax, esi
    rax = t434;

    // 0x140b260a4: mov rdi, rax
    rdi = v18085;

    // 0x140b260b5: mov r8, qword ptr [rbp - 0x110]
    r8 = v15257;

    // 0x140b260bc: xor r8, rax
    r8 = v18105;

    // 0x140b260c3: mov rcx, r8
    rcx = v18116;

    // 0x140b260ca: mov rsi, r8
    rsi = v18116;

    // 0x140b260e9: imul rdx, rdi
    rdx = t435;

    // 0x140b260ed: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8460;

    // 0x140b26100: sub rax, rdx
    rax = t436;

    // 0x140b2610e: add rax, rdx
    rax = v18174;

    // 0x140b26111: mov rcx, rsi
    rcx = v18156;

    // 0x140b26114: sub rcx, rax
    rcx = t437;

    // 0x140b26121: add rdi, rcx
    rdi = t438;

    // 0x140b2612e: mov r9, qword ptr [rbp - 0x48]
    r9 = v15901;

    // 0x140b26132: mov r8, r9
    r8 = v18246;

    // 0x140b26135: xor r8, rsi
    r8 = v18244;

    // 0x140b2613c: mov rcx, r8
    rcx = v18257;

    // 0x140b26143: mov rdx, r8
    rdx = v18257;

    // 0x140b2615a: mov r10, r9
    r10 = v18246;

    // 0x140b2615d: xor r10, r14
    r10 = v18293;

    // 0x140b26164: mov rcx, r10
    rcx = v18304;

    // 0x140b2616b: mov r11, r10
    r11 = v18304;

    // 0x140b26180: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16147;

    // 0x140b2618a: mov r14, rbx
    r14 = v18178;

    // 0x140b261ad: mov r10, qword ptr [rbp - 0x130]
    r10 = v16430;

    // 0x140b261cd: mov r10, r9
    r10 = v18246;

    // 0x140b261d0: xor r10, rbx
    r10 = v18417;

    // 0x140b261d7: mov rcx, r10
    rcx = v18428;

    // 0x140b261de: mov r11, r10
    r11 = v18428;

    // 0x140b261e5: shr r11, cl
    r11 = v18443;

    // 0x140b261e8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16755;

    // 0x140b261ef: mov r8, qword ptr [rbp - 0x170]
    r8 = v16774;

    // 0x140b26220: mov r10, r9
    r10 = v18246;

    // 0x140b26223: xor r10, r8
    r10 = v18505;

    // 0x140b2622a: mov rcx, r10
    rcx = v18516;

    // 0x140b26231: mov r11, r10
    r11 = v18516;

    // 0x140b26266: xor r9, r8
    r9 = v18589;

    // 0x140b2626d: mov rcx, r9
    rcx = v18598;

    // 0x140b26274: mov r11, r9
    r11 = v18598;

    // 0x140b26299: add rdi, rax
    rdi = v18216;

    // 0x140b2629c: mov rax, r11
    rax = v18663;

    // 0x140b2629f: sub rax, rdi
    rax = t439;

    // 0x140b262ac: add rsi, rax
    rsi = t440;

    // 0x140b262bd: sub r8, rdi
    r8 = t441;

    // 0x140b262c0: sub r8, rsi
    r8 = v18715;

    // 0x140b262cd: mov rax, r12
    rax = v17425;

    // 0x140b262d0: xor rax, rdx
    rax = v18731;

    // 0x140b262d7: mov rcx, rax
    rcx = v18742;

    // 0x140b262de: mov r10, rax
    r10 = v18742;

    // 0x140b262f5: mov rbx, r12
    rbx = v17425;

    // 0x140b262f8: mov r13, r12
    r13 = v17425;

    // 0x140b262fb: xor rbx, r11
    rbx = v18778;

    // 0x140b26302: mov rcx, rbx
    rcx = v18791;

    // 0x140b26309: mov rax, rbx
    rax = v18791;

    // 0x140b2631e: mov r12, qword ptr [rbp - 0x90]
    r12 = v8912;

    // 0x140b2635e: mov r11, r13
    r11 = v18782;

    // 0x140b26361: xor r11, r10
    r11 = v18898;

    // 0x140b26368: mov rcx, r11
    rcx = v18909;

    // 0x140b2636f: mov r14, r11
    r14 = v18909;

    // 0x140b26383: mov rdx, qword ptr [rbp - 0x28]
    rdx = v17639;

    // 0x140b263b7: mov r11, r13
    r11 = v18782;

    // 0x140b263ba: xor r11, r10
    r11 = v19004;

    // 0x140b263c1: mov rcx, r11
    rcx = v19015;

    // 0x140b263c8: mov r14, r11
    r14 = v19015;

    // 0x140b263fc: mov rdx, rcx
    rdx = v19085;

    // 0x140b26409: mov r14, r13
    r14 = v18782;

    // 0x140b2640c: xor r14, r11
    r14 = v19094;

    // 0x140b26413: mov rcx, r14
    rcx = v19105;

    // 0x140b2641a: mov r15, r14
    r15 = v19105;

    // 0x140b26427: mov rbx, rdx
    rbx = v19134;

    // 0x140b26442: mov rax, r15
    rax = v19165;

    // 0x140b26445: sub rax, rdi
    rax = t442;

    // 0x140b26448: sub rax, rsi
    rax = v19185;

    // 0x140b2644b: sub rax, r8
    rax = v19193;

    // 0x140b26458: add r9, rax
    r9 = t443;

    // 0x140b2645b: mov rax, qword ptr [rbp - 0x228]
    rax = v9585;

    // 0x140b26478: mov r14, rax
    r14 = v19223;

    // 0x140b2647b: xor r14, rdx
    r14 = v19225;

    // 0x140b26482: mov rcx, r14
    rcx = v19236;

    // 0x140b26489: mov r13, r14
    r13 = v19236;

    // 0x140b264a0: mov r11, rax
    r11 = v19223;

    // 0x140b264a3: xor r11, r14
    r11 = v19272;

    // 0x140b264aa: mov rcx, r11
    rcx = v19283;

    // 0x140b264b1: mov r15, r11
    r15 = v19283;

    // 0x140b264ed: mov r11, rax
    r11 = v19223;

    // 0x140b264f0: xor r11, rdx
    r11 = v19354;

    // 0x140b264f7: mov rcx, r11
    rcx = v19365;

    // 0x140b264fe: mov r14, r11
    r14 = v19365;

    // 0x140b26535: mov r11, rax
    r11 = v19223;

    // 0x140b26538: xor r11, r14
    r11 = v19442;

    // 0x140b2653f: mov rcx, r11
    rcx = v19453;

    // 0x140b26546: mov r15, r11
    r15 = v19453;

    // 0x140b26572: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17953;

    // 0x140b26593: xor rax, rdx
    rax = v19559;

    // 0x140b2659a: mov rcx, rax
    rcx = v19568;

    // 0x140b265a1: mov r15, rax
    r15 = v19568;

    // 0x140b265bc: mov rax, r15
    rax = v19608;

    // 0x140b265bf: sub rax, rdi
    rax = t444;

    // 0x140b265c2: sub rax, rsi
    rax = v19628;

    // 0x140b265c5: sub rax, r8
    rax = v19636;

    // 0x140b265c8: sub rax, r9
    rax = v19644;

    // 0x140b265d5: add rcx, rax
    rcx = t445;

    // 0x140b265d8: add rdi, qword ptr [rbp - 0x2b8]
    rdi = t446;

    // 0x140b265df: add rdi, rsi
    rdi = v19670;

    // 0x140b265e2: add rdi, r8
    rdi = v19678;

    // 0x140b265e5: add rdi, r9
    rdi = v19686;

    // 0x140b265f2: add rax, rdi
    rax = t447;

    // 0x140b26603: add rax, rcx
    rax = v19704;

    // 0x140b26617: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8393;

    // 0x140b26634: mov rax, qword ptr [rbp - 0xb0]
    rax = v16058;

    // 0x140b2663e: mov r12, qword ptr [rbp - 0x2a0]
    r12 = v8710;

    // 0x140b26645: xor r8, r12
    r8 = t448;

    // 0x140b26648: mov rcx, r8
    rcx = v19802;

    // 0x140b2664b: sub rcx, rax
    rcx = v19809;

    // 0x140b26653: add rcx, rax
    rcx = v19793;

    // 0x140b26656: mov rbx, qword ptr [rbp - 0x258]
    rbx = v8593;

    // 0x140b2665d: sub rbx, rcx
    rbx = v19831;

    // 0x140b26660: mov r13, qword ptr [rbp - 0x50]
    r13 = v18634;

    // 0x140b26664: mov r10, r13
    r10 = v19841;

    // 0x140b26667: or r10, qword ptr [rbp - 0x60]
    r10 = v18350;

    // 0x140b26676: add rcx, r10
    rcx = v19863;

    // 0x140b26679: mov r14, qword ptr [rbp - 0xe0]
    r14 = v19134;

    // 0x140b26680: mov r11, r14
    r11 = v19875;

    // 0x140b26683: or r11, qword ptr [rbp - 0x20]
    r11 = v18846;

    // 0x140b266bd: mov rax, rdx
    rax = v19951;

    // 0x140b266c0: mov rsi, rdx
    rsi = v19951;

    // 0x140b266da: or rdx, rax
    rdx = v19974;

    // 0x140b26704: or rdx, rax
    rdx = v20042;

    // 0x140b26715: mov rdx, rbx
    rdx = v19833;

    // 0x140b26718: sub rdx, r10
    rdx = v20071;

    // 0x140b2671b: sub rax, rcx
    rax = v20067;

    // 0x140b26722: add rcx, rax
    rcx = v20089;

    // 0x140b26725: sub rdx, rax
    rdx = v20073;

    // 0x140b26728: mov rbx, qword ptr [rbp - 0x30]
    rbx = v19714;

    // 0x140b26730: add rdx, rcx
    rdx = v20093;

    // 0x140b26744: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8393;

    // 0x140b2675b: mov rax, qword ptr [rbp - 0x100]
    rax = v8304;

    // 0x140b26762: add rax, 8
    rax = t449;

    // 0x140b26770: and rax, rdx
    rax = t450;

    // 0x140b26773: xor rcx, r12
    rcx = t451;

    // 0x140b2677d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v16482;

    // 0x140b26784: adc edx, 0
    rdx = t452;

    // 0x140b26787: shl rdx, 0x24
    rdx = t453;

    // 0x140b2678b: or rdx, rax
    rdx = t454;

    // 0x140b2678e: sub rdx, rcx
    rdx = t455;

    // 0x140b26791: mov r11, qword ptr [rbp - 0x40]
    r11 = v18199;

    // 0x140b26799: mov rax, qword ptr [rbp - 0x260]
    rax = v8606;

    // 0x140b267a0: sub rax, rcx
    rax = t456;

    // 0x140b267a3: sub rax, rdx
    rax = v20230;

    // 0x140b267a6: add rdx, rcx
    rdx = v20174;

    // 0x140b267a9: mov r9, rdx
    r9 = v20246;

    // 0x140b267ac: or r14, r13
    r14 = v19841;

    // 0x140b267af: mov rdx, r14
    rdx = v20256;

    // 0x140b267b2: mov r12, r14
    r12 = v20256;

    // 0x140b267bc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18846;

    // 0x140b267c0: or rdx, rdi
    rdx = v20278;

    // 0x140b267ca: mov r14, rbx
    r14 = v20109;

    // 0x140b267cd: mov rsi, qword ptr [rbp - 0x60]
    rsi = v18350;

    // 0x140b267d1: or r14, rsi
    r14 = v20300;

    // 0x140b267db: or r14, rdx
    r14 = v20280;

    // 0x140b267e2: add rax, r9
    rax = v20254;

    // 0x140b267ec: sub r8, rcx
    r8 = t457;

    // 0x140b267f3: mov rdx, qword ptr [rbp - 0x268]
    rdx = v8619;

    // 0x140b267fa: sub rdx, rcx
    rdx = t458;

    // 0x140b267fd: sub rdx, r8
    rdx = v20364;

    // 0x140b2680b: add rdx, r8
    rdx = v20358;

    // 0x140b2680e: add rdx, rcx
    rdx = v20174;

    // 0x140b2681b: mov r9, r10
    r9 = v20136;

    // 0x140b26826: or rax, qword ptr [rbp - 0x128]
    rax = v8412;

    // 0x140b2682d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8632;

    // 0x140b26834: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15901;

    // 0x140b26838: sub rcx, rdx
    rcx = v20444;

    // 0x140b2683b: or rax, rdi
    rax = v20437;

    // 0x140b2683e: or rax, r12
    rax = v20456;

    // 0x140b26848: or rax, rsi
    rax = v20463;

    // 0x140b2684b: imul rax, rcx
    rax = v20448;

    // 0x140b2684f: mov rcx, rdx
    rcx = v20446;

    // 0x140b26852: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19535;

    // 0x140b26856: sub rdx, rcx
    rdx = v20494;

    // 0x140b26859: add rcx, rax
    rcx = v20488;

    // 0x140b2685c: sub rdx, rax
    rdx = t459;

    // 0x140b26863: add rdx, rcx
    rdx = v20504;

    // 0x140b2686a: mov rcx, qword ptr [rbp - 0x238]
    rcx = v8671;

    // 0x140b26882: mov rdi, qword ptr [rbp - 0x240]
    rdi = v8658;

    // 0x140b2689c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8912;

    // 0x140b268b3: mov r10, rax
    r10 = v20605;

    // 0x140b268ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v19429;

    // 0x140b268e2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8460;

    // 0x140b268f0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15497;

    // 0x140b26917: or rcx, rax
    rcx = v20708;

    // 0x140b2691a: or rcx, r8
    rcx = v20645;

    // 0x140b2691d: or rcx, r10
    rcx = v20612;

    // 0x140b26920: mov rax, rcx
    rax = v20758;

    // 0x140b2692a: add rdx, rdi
    rdx = v20772;

    // 0x140b2692d: add rax, qword ptr [rbp - 0x78]
    rax = v15160;

    // 0x140b26946: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16058;

    // 0x140b2694d: mov rax, rdi
    rax = v20822;

    // 0x140b26961: mov r9, rdi
    r9 = v20822;

    // 0x140b2696e: and rsi, r8
    rsi = v20848;

    // 0x140b2698a: or rdi, r8
    rdi = v20882;

    // 0x140b2698d: mov rax, r9
    rax = v20846;

    // 0x140b26990: sub rax, rdi
    rax = v20927;

    // 0x140b26997: mov rdx, qword ptr [rbp - 0x270]
    rdx = v8684;

    // 0x140b2699e: sub rdx, rdi
    rdx = v20941;

    // 0x140b269a1: sub rdx, rax
    rdx = v20943;

    // 0x140b269a8: add rdx, rax
    rdx = v20937;

    // 0x140b269ab: add rdx, rdi
    rdx = v20920;

    // 0x140b269b5: mov rax, qword ptr [rbp - 0xc0]
    rax = v16187;

    // 0x140b269bc: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v15592;

    // 0x140b269c3: sub rax, rcx
    rax = v20990;

    // 0x140b269ca: add rax, rcx
    rax = v20992;

    // 0x140b269cd: mov r9, rax
    r9 = v21006;

    // 0x140b269d5: mov rdx, qword ptr [rbp - 0x190]
    rdx = v9747;

    // 0x140b269f3: mov rax, qword ptr [rbp - 0xf8]
    rax = v9807;

    // 0x140b26a19: mov r8, qword ptr [rbp - 0xf0]
    r8 = v12401;

    // 0x140b26a23: mov rsi, qword ptr [rbp - 0x140]
    rsi = v12420;

    // 0x140b26b18: mov rax, rsi
    rax = v21509;

    // 0x140b26b22: mov r8, rax
    r8 = v21556;

    // 0x140b26b25: mov rax, qword ptr [rbp - 0x200]
    rax = v8697;

    // 0x140b26b2c: sub rax, r9
    rax = v21566;

    // 0x140b26b36: mov rcx, qword ptr [rbp - 0x170]
    rcx = v19845;

    // 0x140b26b48: add r9, rcx
    r9 = v21589;

    // 0x140b26b57: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v11055;

    // 0x140b26be0: mov r13, qword ptr [rbp - 0x190]
    r13 = v9747;

    // 0x140b26c1e: mov r8, qword ptr [rbp - 0x2c0]
    r8 = v12468;

    // 0x140b26c57: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v21059;

    // 0x140b26ccf: mov r8, qword ptr [rbp - 0xf0]
    r8 = v21199;

    // 0x140b26cea: mov r11, r8
    r11 = v22229;

    // 0x140b26dbf: mov r14, qword ptr [rbp - 0x248]
    r14 = v21964;

    // 0x140b26e23: mov rdi, r14
    rdi = v22555;

    // 0x140b26e2b: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v22362;

    // 0x140b26eb8: mov rdi, qword ptr [rbp - 0x138]
    rdi = v22700;

    // 0x140b26efb: mov r15, qword ptr [rbp - 0x70]
    r15 = v22672;

    // 0x140b26f5b: mov rdi, r15
    rdi = v23043;

    // 0x140b26f62: mov r10, qword ptr [rbp - 0x138]
    r10 = v22700;

    // 0x140b26fda: mov r13, qword ptr [rbp - 0x140]
    r13 = v21860;

    // 0x140b27002: mov r12, qword ptr [rbp - 0xd8]
    r12 = v19951;

    // 0x140b27019: or r13, rdx
    r13 = v23502;

    // 0x140b27077: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v20023;

    // 0x140b27086: mov rcx, qword ptr [rbp - 0x278]
    rcx = v8185;

    // 0x140b2708d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v19736;

    // 0x140b27097: mov r8, qword ptr [rbp - 0x258]
    r8 = v20115;

    // 0x140b270a2: mov r8, qword ptr [rbp - 0x260]
    r8 = v20331;

    // 0x140b270ad: mov r8, qword ptr [rbp - 0x268]
    r8 = v20403;

    // 0x140b270b8: mov r8, qword ptr [rbp - 0x28]
    r8 = v20524;

    // 0x140b270c3: mov r8, qword ptr [rbp - 0x238]
    r8 = v20784;

    // 0x140b270d1: mov r8, qword ptr [rbp - 0x160]
    r8 = v20803;

    // 0x140b270df: mov r8, qword ptr [rbp - 0x270]
    r8 = v20971;

    // 0x140b270ed: mov r8, rcx
    r8 = v23715;

    // 0x140b2711d: mov rcx, r13
    rcx = v23509;

    // 0x140b27127: or rcx, r10
    rcx = v23898;

    // 0x140b27138: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v21604;

    // 0x140b2713f: sub rax, rdx
    rax = v23914;

    // 0x140b2714a: mov rcx, qword ptr [rbp - 0x200]
    rcx = v21568;

    // 0x140b27151: sub rcx, qword ptr [rbp - 0x170]
    rcx = v23932;

    // 0x140b27158: add rdx, rax
    rdx = v23928;

    // 0x140b2715b: sub rcx, rax
    rcx = v23934;

    // 0x140b2715e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v19714;

    // 0x140b27166: add rcx, rdx
    rcx = v23942;

    // 0x140b27181: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v8710;

    // 0x140b27188: sub rdx, rax
    rdx = t460;

    // 0x140b27195: add rcx, rdx
    rcx = t461;

    // 0x140b27198: mov r10, qword ptr [rbp - 0x40]
    r10 = v18199;

    // 0x140b2719c: mov rsi, r10
    rsi = v24012;

    // 0x140b2719f: or rsi, qword ptr [rbp - 0x20]
    rsi = v18846;

    // 0x140b271a3: or rsi, qword ptr [rbp - 0x60]
    rsi = v18350;

    // 0x140b271a7: or rsi, rdi
    rsi = v23958;

    // 0x140b271aa: or rsi, qword ptr [rbp - 0x1a0]
    rsi = v20256;

    // 0x140b271c2: add r9, rcx
    r9 = v24046;

    // 0x140b271c5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v20463;

    // 0x140b271cc: or rcx, qword ptr [rbp - 0x150]
    rcx = v24066;

    // 0x140b271d3: mov rax, qword ptr [rbp - 0x2a8]
    rax = v8734;

    // 0x140b271da: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v16058;

    // 0x140b271e1: sub rax, rdx
    rax = v24075;

    // 0x140b271e4: imul rcx, rax
    rcx = v24079;

    // 0x140b271e8: add rcx, rdx
    rcx = v24087;

    // 0x140b271f2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v18085;

    // 0x140b271f6: or rsi, rdi
    rsi = v24110;

    // 0x140b271f9: imul rsi, qword ptr [rbp - 0x2d8]
    rsi = t462;

    // 0x140b27201: add rsi, qword ptr [rbp - 0x188]
    rsi = t463;

    // 0x140b27208: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v8799;

    // 0x140b2720f: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v8538;

    // 0x140b27219: mov rax, qword ptr [rbp - 0x298]
    rax = v8736;

    // 0x140b27220: sub rax, rcx
    rax = t464;

    // 0x140b2722d: add rax, rcx
    rax = t465;

    // 0x140b27230: mov rcx, qword ptr [rbp - 0x280]
    rcx = v8842;

    // 0x140b2723a: mov r8, rax
    r8 = v24155;

    // 0x140b2723d: imul r8, rdi
    r8 = t466;

    // 0x140b27241: sub rcx, r8
    rcx = t467;

    // 0x140b27244: sub rax, r8
    rax = t468;

    // 0x140b27247: add r8, qword ptr [rbp - 0x1f8]
    r8 = t469;

    // 0x140b2724e: add rcx, qword ptr [rbp - 0x130]
    rcx = v24179;

    // 0x140b27259: sub rax, rcx
    rax = v24187;

    // 0x140b2725c: add r8, rcx
    r8 = v24195;

    // 0x140b27267: add r8, rax
    r8 = v24223;

    // 0x140b2726a: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x140b2726f: movq r15, xmm0
    r15 = 0x0;

    // 0x140b27274: mov rdx, qword ptr [rbp - 0x288]
    rdx = v8762;

    // 0x140b2727b: sub rdx, r15
    rdx = v24247;

    // 0x140b27285: movq r14, xmm1
    r14 = 0x0;

    // 0x140b2728a: mov rcx, qword ptr [rbp - 0x290]
    rcx = v8749;

    // 0x140b27291: sbb rcx, r14
    rcx = v24270;

    // 0x140b2729b: mov rax, qword ptr [rbp - 0xb8]
    rax = v20726;

    // 0x140b272a2: mov r10, rax
    r10 = v24291;

    // 0x140b272ac: mov r12, rax
    r12 = v24299;

    // 0x140b272af: mov r11, rdx
    r11 = v24300;

    // 0x140b272b2: or r11, r10
    r11 = v24295;

    // 0x140b272b5: mov r10, rax
    r10 = v24299;

    // 0x140b272b8: add r10, r15
    r10 = v24245;

    // 0x140b272bb: mov rbx, r11
    rbx = v24308;

    // 0x140b272c1: mov rax, qword ptr [rbp - 0x278]
    rax = v8185;

    // 0x140b272cf: mov rdi, qword ptr [rbp - 0x240]
    rdi = v20605;

    // 0x140b272d6: or rdi, qword ptr [rbp - 0xa0]
    rdi = v20708;

    // 0x140b272e7: mov rax, qword ptr [rbp - 0x2c8]
    rax = v9277;

    // 0x140b272ff: mov rcx, rax
    rcx = v24367;

    // 0x140b27302: mov rax, qword ptr [rbp - 0x2d0]
    rax = v9297;

    // 0x140b27309: movabs r13, 0xbb185d7263a6c53d
    r13 = 0xbb185d7263a6c53d;

    // 0x140b27317: add rax, rdx
    rax = v24368;

    // 0x140b2731a: add rax, r9
    rax = v24361;

    // 0x140b2731d: sub rcx, r15
    rcx = v24372;

    // 0x140b27320: sbb rax, r14
    rax = v24390;

    // 0x140b27323: sub rcx, r12
    rcx = v24398;

    // 0x140b27326: sbb rax, r11
    rax = v24406;

    // 0x140b27331: add r10, rcx
    r10 = v24434;

    // 0x140b27334: adc rbx, rax
    rbx = 0x0;

    // 0x140b27337: mov rdi, qword ptr [rbp - 0x278]
    rdi = v8185;

    // 0x140b2733e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v24091;

    // 0x140b2734c: mov r9, qword ptr [rbp - 0x288]
    r9 = v24249;

    // 0x140b27353: sub r9, r12
    r9 = v24469;

    // 0x140b27356: mov rdx, qword ptr [rbp - 0x290]
    rdx = v24272;

    // 0x140b2735d: sbb rdx, r11
    rdx = v24479;

    // 0x140b27367: sub r9, rcx
    r9 = v24471;

    // 0x140b2736a: sbb rdx, rax
    rdx = v24481;

    // 0x140b27374: mov rax, qword ptr [rbp - 0x88]
    rax = v20645;

    // 0x140b27383: add r9, r10
    r9 = v24438;

    // 0x140b27397: mov r12, rdi
    r12 = v24454;

    // 0x140b273ab: mov rsi, qword ptr [rbp - 0x130]
    rsi = v18402;

    // 0x140b273b2: sub rax, rsi
    rax = v24579;

    // 0x140b273c2: mov r11, qword ptr [rbp - 0x40]
    r11 = v18199;

    // 0x140b273ca: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v8775;

    // 0x140b273d1: sub rdx, rsi
    rdx = v24612;

    // 0x140b273d4: sub rdx, rcx
    rdx = v24614;

    // 0x140b273df: add rdx, rcx
    rdx = v24608;

    // 0x140b273e2: add rdx, rsi
    rdx = v24586;

    // 0x140b273ec: mov rax, qword ptr [rbp - 0x120]
    rax = v17968;

    // 0x140b273f3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v18156;

    // 0x140b273fa: sub rdx, rax
    rdx = t470;

    // 0x140b27407: add rcx, rdx
    rcx = t471;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140405fa3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417c3e3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417c3e4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416a2842: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416a286e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff7c044c2baa3a5f;

    // 0x1416a2874: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1416a2884: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xff7c044c2baa3a60;

    // 0x1416a288d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1416a28c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99ffcf9ecd14494c;

    // 0x1416a28cd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x1416a28e4: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2865;

    // 0x1416a2908: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5fa4bd1a480b7306;

    // 0x1416a2911: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1416a292d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1416a2951: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3083;

    // 0x1416a2963: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3013;

    // 0x1416a2989: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x1416a2a1d: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3339;

    // 0x1416a2a41: cmp rdi, r15
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2a48: cmp rcx, r15
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2a6e: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2a74: cmp r11, r8
    *(bytes<0>*)<sym> = v3369;

    // 0x1416a2a8b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3523;

    // 0x1416a2aa7: cmp rdi, r10
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2aad: cmp rcx, r10
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2ac9: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2add: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v3661;

    // 0x1416a2b02: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3717;

    // 0x1416a2b7c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v3858;

    // 0x1416a2bb3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t563;
    *(uint8_t*)0x7fff001fedd6 = t564;
    *(uint8_t*)0x7fff001fedd5 = t565;
    *(uint8_t*)0x7fff001fedd4 = t566;
    *(uint8_t*)0x7fff001fedd3 = t567;
    *(uint8_t*)0x7fff001fedd2 = t568;
    *(uint8_t*)0x7fff001fedd1 = t569;
    *(uint64_t*)0x7fff001fedd0 = v3838;

    // 0x1416a2bc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1416a2bcd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3974;

    // 0x1416a2c0f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v4054;

    // 0x1416a2c92: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t584;
    *(uint8_t*)0x7fff001fed86 = t585;
    *(uint8_t*)0x7fff001fed85 = t586;
    *(uint8_t*)0x7fff001fed84 = t587;
    *(uint8_t*)0x7fff001fed83 = t588;
    *(uint8_t*)0x7fff001fed82 = t589;
    *(uint8_t*)0x7fff001fed81 = t590;
    *(uint64_t*)0x7fff001fed80 = v4080;

    // 0x1416a2d1b: cmp r15, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x1416a2d2d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4377;

    // 0x1416a2db7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v4445;

    // 0x1416a2e3a: cmp r12, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x1416a2e4c: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4700;

    // 0x1416a2e5d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4732;

    // 0x1416a2e6b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4747;

    // 0x1416a2e7a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4772;

    // 0x1416a2f74: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t600;
    *(uint8_t*)0x7fff001fed46 = t601;
    *(uint8_t*)0x7fff001fed45 = t602;
    *(uint8_t*)0x7fff001fed44 = t603;
    *(uint8_t*)0x7fff001fed43 = t604;
    *(uint8_t*)0x7fff001fed42 = t605;
    *(uint8_t*)0x7fff001fed41 = t606;
    *(uint64_t*)0x7fff001fed40 = v5048;

    // 0x1416a2f91: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t607;
    *(uint8_t*)0x7fff001fed3e = t608;
    *(uint8_t*)0x7fff001fed3d = t609;
    *(uint8_t*)0x7fff001fed3c = t610;
    *(uint8_t*)0x7fff001fed3b = t611;
    *(uint8_t*)0x7fff001fed3a = t612;
    *(uint8_t*)0x7fff001fed39 = t613;
    *(uint64_t*)0x7fff001fed38 = v5081;

    // 0x1416a2fda: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5167;

    // 0x1416a2fe9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t614;
    *(uint8_t*)0x7fff001fedc6 = t615;
    *(uint8_t*)0x7fff001fedc5 = t616;
    *(uint8_t*)0x7fff001fedc4 = t617;
    *(uint8_t*)0x7fff001fedc3 = t618;
    *(uint8_t*)0x7fff001fedc2 = t619;
    *(uint8_t*)0x7fff001fedc1 = t620;
    *(uint64_t*)0x7fff001fedc0 = v5182;

    // 0x1416a2ff1: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5195;

    // 0x1416a2ffc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t621;
    *(uint8_t*)0x7fff001fedee = t622;
    *(uint8_t*)0x7fff001feded = t623;
    *(uint8_t*)0x7fff001fedec = t624;
    *(uint8_t*)0x7fff001fedeb = t625;
    *(uint8_t*)0x7fff001fedea = t626;
    *(uint8_t*)0x7fff001fede9 = t627;
    *(uint64_t*)0x7fff001fede8 = v5208;

    // 0x1416a3007: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t628;
    *(uint8_t*)0x7fff001fed56 = t629;
    *(uint8_t*)0x7fff001fed55 = t630;
    *(uint8_t*)0x7fff001fed54 = t631;
    *(uint8_t*)0x7fff001fed53 = t632;
    *(uint8_t*)0x7fff001fed52 = t633;
    *(uint8_t*)0x7fff001fed51 = t634;
    *(uint64_t*)0x7fff001fed50 = v5221;

    // 0x1416a3015: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t635;
    *(uint8_t*)0x7fff001fed4e = t636;
    *(uint8_t*)0x7fff001fed4d = t637;
    *(uint8_t*)0x7fff001fed4c = t638;
    *(uint8_t*)0x7fff001fed4b = t639;
    *(uint8_t*)0x7fff001fed4a = t640;
    *(uint8_t*)0x7fff001fed49 = t641;
    *(uint64_t*)0x7fff001fed48 = v5234;

    // 0x1416a3023: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v5247;

    // 0x1416a3039: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001ff008 = v5264;

    // 0x1416a3051: cmp r8, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x1416a305c: and ecx, r12d
    *(bytes<0>*)<sym> = t650;

    // 0x1416a305f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t651;
    *(uint8_t*)0x7fff001fedfe = t652;
    *(uint8_t*)0x7fff001fedfd = t653;
    *(uint8_t*)0x7fff001fedfc = t654;
    *(uint8_t*)0x7fff001fedfb = t655;
    *(uint8_t*)0x7fff001fedfa = t656;
    *(uint8_t*)0x7fff001fedf9 = t657;
    *(uint64_t*)0x7fff001fedf8 = v5310;

    // 0x1416a311f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t658;
    *(uint8_t*)0x7fff001fedbe = t659;
    *(uint8_t*)0x7fff001fedbd = t660;
    *(uint8_t*)0x7fff001fedbc = t661;
    *(uint8_t*)0x7fff001fedbb = t662;
    *(uint8_t*)0x7fff001fedba = t663;
    *(uint8_t*)0x7fff001fedb9 = t664;
    *(uint64_t*)0x7fff001fedb8 = v5544;

    // 0x1416a3181: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t665;
    *(uint8_t*)0x7fff001fedd6 = t666;
    *(uint8_t*)0x7fff001fedd5 = t667;
    *(uint8_t*)0x7fff001fedd4 = t668;
    *(uint8_t*)0x7fff001fedd3 = t669;
    *(uint8_t*)0x7fff001fedd2 = t670;
    *(uint8_t*)0x7fff001fedd1 = t671;
    *(uint64_t*)0x7fff001fedd0 = v5655;

    // 0x1416a31ed: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t672;
    *(uint8_t*)0x7fff001fedce = t673;
    *(uint8_t*)0x7fff001fedcd = t674;
    *(uint8_t*)0x7fff001fedcc = t675;
    *(uint8_t*)0x7fff001fedcb = t676;
    *(uint8_t*)0x7fff001fedca = t677;
    *(uint8_t*)0x7fff001fedc9 = t678;
    *(uint64_t*)0x7fff001fedc8 = v5781;

    // 0x1416a321f: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v5370;

    // 0x1416a323a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5874;

    // 0x1416a3267: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t679;
    *(uint8_t*)0x7fff001fee46 = t680;
    *(uint8_t*)0x7fff001fee45 = t681;
    *(uint8_t*)0x7fff001fee44 = t682;
    *(uint8_t*)0x7fff001fee43 = t683;
    *(uint8_t*)0x7fff001fee42 = t684;
    *(uint8_t*)0x7fff001fee41 = t685;
    *(uint64_t*)0x7fff001fee40 = v5789;

    // 0x1416a326a: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v5954;

    // 0x1416a3277: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t686;

    // 0x1416a327a: and eax, 0xffffff
    *(bytes<0>*)<sym> = t687;

    // 0x1416a328b: cmp eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x1416a3291: add edx, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1416a32a3: test edx, 0xffffff
    *(bytes<0>*)<sym> = t690;

    // 0x1416a32ac: and ecx, edi
    *(bytes<0>*)<sym> = t691;

    // 0x1416a32ae: add ecx, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x1416a32ff: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6163;

    // 0x1416a3310: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1b = 0x99;
    *(uint8_t*)0x7fff001fee1a = 0xd2;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v6183;

    // 0x1416a335e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6278;

    // 0x1416a3373: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6303;

    // 0x1416a33af: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6363;

    // 0x1416a33c3: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v5523;

    // 0x1416a33ce: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6407;

    // 0x1416a33e6: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6440;

    // 0x1416a340b: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t693;
    *(uint8_t*)0x7fff001fee76 = t694;
    *(uint8_t*)0x7fff001fee75 = t695;
    *(uint8_t*)0x7fff001fee74 = t696;
    *(uint8_t*)0x7fff001fee73 = t697;
    *(uint8_t*)0x7fff001fee72 = t698;
    *(uint8_t*)0x7fff001fee71 = t699;
    *(uint64_t*)0x7fff001fee70 = v6491;

    // 0x1416a347f: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t700;
    *(uint8_t*)0x7fff001fef2e = t701;
    *(uint8_t*)0x7fff001fef2d = t702;
    *(uint8_t*)0x7fff001fef2c = t703;
    *(uint8_t*)0x7fff001fef2b = t704;
    *(uint8_t*)0x7fff001fef2a = t705;
    *(uint8_t*)0x7fff001fef29 = t706;
    *(uint64_t*)0x7fff001fef28 = v6639;

    // 0x1416a34bd: mov qword ptr [r11 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v6730;

    // 0x1416a34cb: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t707;
    *(uint8_t*)0x7fff001fef3e = t708;
    *(uint8_t*)0x7fff001fef3d = t709;
    *(uint8_t*)0x7fff001fef3c = t710;
    *(uint8_t*)0x7fff001fef3b = t711;
    *(uint8_t*)0x7fff001fef3a = t712;
    *(uint8_t*)0x7fff001fef39 = t713;
    *(uint64_t*)0x7fff001fef38 = v6749;

    // 0x1416a34fb: mov qword ptr [r11 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t714;
    *(uint8_t*)0x7fff001fef9e = t715;
    *(uint8_t*)0x7fff001fef9d = t716;
    *(uint8_t*)0x7fff001fef9c = t717;
    *(uint8_t*)0x7fff001fef9b = t718;
    *(uint8_t*)0x7fff001fef9a = t719;
    *(uint8_t*)0x7fff001fef99 = t720;
    *(uint64_t*)0x7fff001fef98 = v6803;

    // 0x1416a355c: mov qword ptr [r11 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6934;

    // 0x1416a359e: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7015;

    // 0x1416a3612: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint8_t*)0x7fff001fefe1 = t727;
    *(uint64_t*)0x7fff001fefe0 = v7134;

    // 0x1403e647b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1403e647f;

    // 0x1401f48d8: push r15
    *(uint8_t*)0x7fff001feff7 = t728;
    *(uint8_t*)0x7fff001feff6 = t729;
    *(uint8_t*)0x7fff001feff5 = t730;
    *(uint8_t*)0x7fff001feff4 = t731;
    *(uint8_t*)0x7fff001feff3 = t732;
    *(uint8_t*)0x7fff001feff2 = t733;
    *(uint8_t*)0x7fff001feff1 = t734;
    *(uint64_t*)0x7fff001feff0 = v7321;

    // 0x1401f48da: push r14
    *(uint8_t*)0x7fff001fefef = t735;
    *(uint8_t*)0x7fff001fefee = t736;
    *(uint8_t*)0x7fff001fefed = t737;
    *(uint8_t*)0x7fff001fefec = t738;
    *(uint8_t*)0x7fff001fefeb = t739;
    *(uint8_t*)0x7fff001fefea = t740;
    *(uint8_t*)0x7fff001fefe9 = t741;
    *(uint64_t*)0x7fff001fefe8 = v7297;

    // 0x1401f48dc: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7295;

    // 0x1401f48de: push rsi
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v7305;

    // 0x1401f48df: push rdi
    *(uint8_t*)0x7fff001fefd7 = t749;
    *(uint8_t*)0x7fff001fefd6 = t750;
    *(uint8_t*)0x7fff001fefd5 = t751;
    *(uint8_t*)0x7fff001fefd4 = t752;
    *(uint8_t*)0x7fff001fefd3 = t753;
    *(uint8_t*)0x7fff001fefd2 = t754;
    *(uint8_t*)0x7fff001fefd1 = t755;
    *(uint64_t*)0x7fff001fefd0 = v7337;

    // 0x1401f48e0: push rbp
    *(uint8_t*)0x7fff001fefcf = t756;
    *(uint8_t*)0x7fff001fefce = t757;
    *(uint8_t*)0x7fff001fefcd = t758;
    *(uint8_t*)0x7fff001fefcc = t759;
    *(uint8_t*)0x7fff001fefcb = t760;
    *(uint8_t*)0x7fff001fefca = t761;
    *(uint8_t*)0x7fff001fefc9 = t762;
    *(uint64_t*)0x7fff001fefc8 = v7327;

    // 0x1401f48e1: push rbx
    *(uint8_t*)0x7fff001fefc7 = t763;
    *(uint8_t*)0x7fff001fefc6 = t764;
    *(uint8_t*)0x7fff001fefc5 = t765;
    *(uint8_t*)0x7fff001fefc4 = t766;
    *(uint8_t*)0x7fff001fefc3 = t767;
    *(uint8_t*)0x7fff001fefc2 = t768;
    *(uint8_t*)0x7fff001fefc1 = t769;
    *(uint64_t*)0x7fff001fefc0 = v7335;

    // 0x1401f4933: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaa7ec1f0aed56a04;

    // 0x1403e6487: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1403e648c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7518;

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
    *(uint64_t*)0x7fff001fee70 = v7457;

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
    *(uint64_t*)0x7fff001fee88 = v7561;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t770;
    *(uint8_t*)0x7fff001fee96 = t771;
    *(uint8_t*)0x7fff001fee95 = t772;
    *(uint8_t*)0x7fff001fee94 = t773;
    *(uint8_t*)0x7fff001fee93 = t774;
    *(uint8_t*)0x7fff001fee92 = t775;
    *(uint8_t*)0x7fff001fee91 = t776;
    *(uint64_t*)0x7fff001fee90 = v7564;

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
    *(uint8_t*)0x7fff001feecf = t777;
    *(uint8_t*)0x7fff001feece = t778;
    *(uint8_t*)0x7fff001feecd = t779;
    *(uint8_t*)0x7fff001feecc = t780;
    *(uint8_t*)0x7fff001feecb = t781;
    *(uint8_t*)0x7fff001feeca = t782;
    *(uint8_t*)0x7fff001feec9 = t783;
    *(uint64_t*)0x7fff001feec8 = v7558;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7534;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7779;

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
    *(uint64_t*)0x7fff001fee30 = v7793;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7827;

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
    *(uint64_t*)0x7fff001fee28 = v7840;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t784;
    *(uint8_t*)0x7fff001fee26 = t785;
    *(uint8_t*)0x7fff001fee25 = t786;
    *(uint8_t*)0x7fff001fee24 = t787;
    *(uint8_t*)0x7fff001fee23 = t788;
    *(uint8_t*)0x7fff001fee22 = t789;
    *(uint8_t*)0x7fff001fee21 = t790;
    *(uint64_t*)0x7fff001fee20 = v7549;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7902;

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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t791;
    *(uint8_t*)0x7fff001fef2e = t792;
    *(uint8_t*)0x7fff001fef2d = t793;
    *(uint8_t*)0x7fff001fef2c = t794;
    *(uint8_t*)0x7fff001fef2b = t795;
    *(uint8_t*)0x7fff001fef2a = t796;
    *(uint8_t*)0x7fff001fef29 = t797;
    *(uint64_t*)0x7fff001fef28 = v7315;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7918;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t798;
    *(uint8_t*)0x7fff001fef3e = t799;
    *(uint8_t*)0x7fff001fef3d = t800;
    *(uint8_t*)0x7fff001fef3c = t801;
    *(uint8_t*)0x7fff001fef3b = t802;
    *(uint8_t*)0x7fff001fef3a = t803;
    *(uint8_t*)0x7fff001fef39 = t804;
    *(uint64_t*)0x7fff001fef38 = v7319;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t805;
    *(uint8_t*)0x7fff001fef46 = t806;
    *(uint8_t*)0x7fff001fef45 = t807;
    *(uint8_t*)0x7fff001fef44 = t808;
    *(uint8_t*)0x7fff001fef43 = t809;
    *(uint8_t*)0x7fff001fef42 = t810;
    *(uint8_t*)0x7fff001fef41 = t811;
    *(uint64_t*)0x7fff001fef40 = v7567;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7323;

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
    *(uint8_t*)0x7fff001fef67 = t812;
    *(uint8_t*)0x7fff001fef66 = t813;
    *(uint8_t*)0x7fff001fef65 = t814;
    *(uint8_t*)0x7fff001fef64 = t815;
    *(uint8_t*)0x7fff001fef63 = t816;
    *(uint8_t*)0x7fff001fef62 = t817;
    *(uint8_t*)0x7fff001fef61 = t818;
    *(uint64_t*)0x7fff001fef60 = v7552;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x5b;
    *(uint8_t*)0x7fff001fef6e = 0x8c;
    *(uint8_t*)0x7fff001fef6d = 0x3f;
    *(uint8_t*)0x7fff001fef6c = 0xb5;
    *(uint8_t*)0x7fff001fef6b = 0x56;
    *(uint8_t*)0x7fff001fef6a = 0x33;
    *(uint8_t*)0x7fff001fef69 = 0x34;
    *(uint64_t*)0x7fff001fef68 = v7463;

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
    *(uint8_t*)0x7fff001fef97 = t819;
    *(uint8_t*)0x7fff001fef96 = t820;
    *(uint8_t*)0x7fff001fef95 = t821;
    *(uint8_t*)0x7fff001fef94 = t822;
    *(uint8_t*)0x7fff001fef93 = t823;
    *(uint8_t*)0x7fff001fef92 = t824;
    *(uint8_t*)0x7fff001fef91 = t825;
    *(uint64_t*)0x7fff001fef90 = v7915;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t826;
    *(uint8_t*)0x7fff001fef9e = t827;
    *(uint8_t*)0x7fff001fef9d = t828;
    *(uint8_t*)0x7fff001fef9c = t829;
    *(uint8_t*)0x7fff001fef9b = t830;
    *(uint8_t*)0x7fff001fef9a = t831;
    *(uint8_t*)0x7fff001fef99 = t832;
    *(uint64_t*)0x7fff001fef98 = v7555;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7341;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e6496: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8189;

    // 0x141b422ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8222;

    // 0x141b422bd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0x14;
    *(uint8_t*)0x7fff001fefdd = 0xf0;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x2a;
    *(uint8_t*)0x7fff001fefda = 0xa2;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v8243;

    // 0x140b2445a: push rbp
    *(uint8_t*)0x7fff001fee37 = t812;
    *(uint8_t*)0x7fff001fee36 = t813;
    *(uint8_t*)0x7fff001fee35 = t814;
    *(uint8_t*)0x7fff001fee34 = t815;
    *(uint8_t*)0x7fff001fee33 = t816;
    *(uint8_t*)0x7fff001fee32 = t817;
    *(uint8_t*)0x7fff001fee31 = t818;
    *(uint64_t*)0x7fff001fee30 = v7552;

    // 0x140b2448b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t833;

    // 0x140b24491: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = t834;
    *(uint8_t*)0x7fff001fec16 = t835;
    *(uint8_t*)0x7fff001fec15 = t836;
    *(uint8_t*)0x7fff001fec14 = t837;
    *(uint8_t*)0x7fff001fec13 = t838;
    *(uint8_t*)0x7fff001fec12 = t839;
    *(uint8_t*)0x7fff001fec11 = t840;
    *(uint64_t*)0x7fff001fec10 = v8310;

    // 0x140b24498: mov eax, r10d
    *(bytes<0>*)<sym> = t841;

    // 0x140b2449b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t842;
    *(uint8_t*)0x7fff001fedd6 = t843;
    *(uint8_t*)0x7fff001fedd5 = t844;
    *(uint8_t*)0x7fff001fedd4 = t845;
    *(uint8_t*)0x7fff001fedd3 = t846;
    *(uint8_t*)0x7fff001fedd2 = t847;
    *(uint8_t*)0x7fff001fedd1 = t848;
    *(uint64_t*)0x7fff001fedd0 = v8328;

    // 0x140b2449f: adc eax, 0
    *(bytes<0>*)<sym> = t849;

    // 0x140b244bd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfede59b3144e3867;

    // 0x140b244c3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8412;

    // 0x140b244d6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfede59b3144e3868;

    // 0x140b244fb: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v8464;

    // 0x140b2450f: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v8486;

    // 0x140b24519: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x9c;
    *(uint8_t*)0x7fff001fed66 = 0x14;
    *(uint8_t*)0x7fff001fed65 = 0xf0;
    *(uint8_t*)0x7fff001fed64 = 0xb4;
    *(uint8_t*)0x7fff001fed63 = 0x2a;
    *(uint8_t*)0x7fff001fed62 = 0xa2;
    *(uint8_t*)0x7fff001fed61 = 0x57;
    *(uint64_t*)0x7fff001fed60 = v8393;

    // 0x140b2452d: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v8519;

    // 0x140b2453c: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v8538;

    // 0x140b24551: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t850;
    *(uint8_t*)0x7fff001feb5e = t851;
    *(uint8_t*)0x7fff001feb5d = t852;
    *(uint8_t*)0x7fff001feb5c = t853;
    *(uint8_t*)0x7fff001feb5b = t854;
    *(uint8_t*)0x7fff001feb5a = t855;
    *(uint8_t*)0x7fff001feb59 = t856;
    *(uint64_t*)0x7fff001feb58 = v8561;

    // 0x140b2455c: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x31;
    *(uint8_t*)0x7fff001feb7e = 0xca;
    *(uint8_t*)0x7fff001feb7d = 0x32;
    *(uint8_t*)0x7fff001feb7c = 0xf4;
    *(uint8_t*)0x7fff001feb7b = 0x7e;
    *(uint8_t*)0x7fff001feb7a = 0xc6;
    *(uint8_t*)0x7fff001feb79 = 0x3b;
    *(uint64_t*)0x7fff001feb78 = v8580;

    // 0x140b24568: mov qword ptr [rbp - 0x258], rdx
    *(uint64_t*)0x7fff001febd8 = v8593;

    // 0x140b24574: mov qword ptr [rbp - 0x260], rdx
    *(uint64_t*)0x7fff001febd0 = v8606;

    // 0x140b24580: mov qword ptr [rbp - 0x268], rdx
    *(uint64_t*)0x7fff001febc8 = v8619;

    // 0x140b2458f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t857;
    *(uint8_t*)0x7fff001fed6e = t858;
    *(uint8_t*)0x7fff001fed6d = t859;
    *(uint8_t*)0x7fff001fed6c = t860;
    *(uint8_t*)0x7fff001fed6b = t861;
    *(uint8_t*)0x7fff001fed6a = t862;
    *(uint8_t*)0x7fff001fed69 = t863;
    *(uint64_t*)0x7fff001fed68 = v8632;

    // 0x140b2459e: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint8_t*)0x7fff001febe3 = 0x40;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v8645;

    // 0x140b245ad: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v8658;

    // 0x140b245bc: mov qword ptr [rbp - 0x238], rdx
    *(uint64_t*)0x7fff001febf8 = v8671;

    // 0x140b245cb: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = t864;
    *(uint8_t*)0x7fff001febc6 = t865;
    *(uint8_t*)0x7fff001febc5 = t866;
    *(uint8_t*)0x7fff001febc4 = t867;
    *(uint8_t*)0x7fff001febc3 = t868;
    *(uint8_t*)0x7fff001febc2 = t869;
    *(uint8_t*)0x7fff001febc1 = t870;
    *(uint64_t*)0x7fff001febc0 = v8684;

    // 0x140b245da: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v8697;

    // 0x140b245e9: mov qword ptr [rbp - 0x278], r12
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x7f;
    *(uint8_t*)0x7fff001febbc = 0xff;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xee;
    *(uint64_t*)0x7fff001febb8 = v8185;

    // 0x140b245f0: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = t871;
    *(uint8_t*)0x7fff001feb96 = t872;
    *(uint8_t*)0x7fff001feb95 = t873;
    *(uint8_t*)0x7fff001feb94 = t874;
    *(uint8_t*)0x7fff001feb93 = t875;
    *(uint8_t*)0x7fff001feb92 = t876;
    *(uint8_t*)0x7fff001feb91 = t877;
    *(uint64_t*)0x7fff001feb90 = v8710;

    // 0x140b24607: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t878;
    *(uint8_t*)0x7fff001feb9e = t879;
    *(uint8_t*)0x7fff001feb9d = t880;
    *(uint8_t*)0x7fff001feb9c = t881;
    *(uint8_t*)0x7fff001feb9b = t882;
    *(uint8_t*)0x7fff001feb9a = t883;
    *(uint8_t*)0x7fff001feb99 = t884;
    *(uint64_t*)0x7fff001feb98 = v8736;

    // 0x140b24616: mov qword ptr [rbp - 0x290], rdx
    *(uint64_t*)0x7fff001feba0 = v8749;

    // 0x140b24625: mov qword ptr [rbp - 0x288], rdx
    *(uint64_t*)0x7fff001feba8 = v8762;

    // 0x140b24634: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x1;
    *(uint64_t*)0x7fff001feb50 = v8775;

    // 0x140b24642: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x14;
    *(uint32_t*)0x108 = 0x14;

    // 0x140b2465b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t885;
    *(uint8_t*)0x7fff001fedae = t886;
    *(uint8_t*)0x7fff001fedad = t887;
    *(uint8_t*)0x7fff001fedac = t888;
    *(uint8_t*)0x7fff001fedab = t889;
    *(uint8_t*)0x7fff001fedaa = t890;
    *(uint8_t*)0x7fff001feda9 = t891;
    *(uint64_t*)0x7fff001feda8 = v8810;

    // 0x140b24662: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = t892;
    *(uint8_t*)0x7fff001feb8e = t893;
    *(uint8_t*)0x7fff001feb8d = t894;
    *(uint8_t*)0x7fff001feb8c = t895;
    *(uint8_t*)0x7fff001feb8b = t896;
    *(uint8_t*)0x7fff001feb8a = t897;
    *(uint8_t*)0x7fff001feb89 = t898;
    *(uint64_t*)0x7fff001feb88 = v8734;

    // 0x140b24679: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x67;
    *(uint8_t*)0x7fff001feb86 = 0x44;
    *(uint8_t*)0x7fff001feb85 = 0xf6;
    *(uint8_t*)0x7fff001feb84 = 0x33;
    *(uint8_t*)0x7fff001feb83 = 0xd3;
    *(uint8_t*)0x7fff001feb82 = 0xe1;
    *(uint8_t*)0x7fff001feb81 = 0x60;
    *(uint64_t*)0x7fff001feb80 = v8799;

    // 0x140b24687: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xff;
    *(uint8_t*)0x7fff001febb6 = 0xff;
    *(uint8_t*)0x7fff001febb5 = 0xff;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0xff;
    *(uint8_t*)0x7fff001febb2 = 0xff;
    *(uint8_t*)0x7fff001febb1 = 0xff;
    *(uint64_t*)0x7fff001febb0 = v8842;

    // 0x140b24691: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8460;

    // 0x140b246a6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb6f7e504af0a39d6;

    // 0x140b246c6: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v8942;

    // 0x140b246e6: cmp rcx, rbx
    *(bytes<0>*)<sym> = t899;

    // 0x140b246e9: mov eax, r10d
    *(bytes<0>*)<sym> = t841;

    // 0x140b246ec: adc eax, 0
    *(bytes<0>*)<sym> = t900;

    // 0x140b24706: mov edx, r11d
    *(bytes<0>*)<sym> = t901;

    // 0x140b24709: and edx, r10d
    *(bytes<0>*)<sym> = t902;

    // 0x140b2470e: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t903;
    *(uint8_t*)0x7fff001fee12 = t904;
    *(uint8_t*)0x7fff001fee11 = t905;
    *(uint32_t*)0x7fff001fee10 = v9045;

    // 0x140b24711: lea edx, [r11 + 0x2b4]
    *(bytes<0>*)<sym> = t906;

    // 0x140b24718: and edx, r10d
    *(bytes<0>*)<sym> = t907;

    // 0x140b2471e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t908;
    *(uint8_t*)0x7fff001fed36 = t909;
    *(uint8_t*)0x7fff001fed35 = t910;
    *(uint8_t*)0x7fff001fed34 = t911;
    *(uint8_t*)0x7fff001fed33 = t912;
    *(uint8_t*)0x7fff001fed32 = t913;
    *(uint8_t*)0x7fff001fed31 = t914;
    *(uint64_t*)0x7fff001fed30 = v8304;

    // 0x140b24729: mov ecx, r12d
    *(bytes<0>*)<sym> = t915;

    // 0x140b2472c: and ecx, r10d
    *(bytes<0>*)<sym> = t916;

    // 0x140b2472f: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t917;
    *(uint8_t*)0x7fff001fedf2 = t918;
    *(uint8_t*)0x7fff001fedf1 = t919;
    *(uint32_t*)0x7fff001fedf0 = v9096;

    // 0x140b24732: cmp edx, edi
    *(bytes<0>*)<sym> = t920;

    // 0x140b24734: mov r8d, r12d
    *(bytes<0>*)<sym> = t915;

    // 0x140b24737: adc r8d, 0
    *(bytes<0>*)<sym> = t921;

    // 0x140b24745: and ebx, r10d
    *(bytes<0>*)<sym> = t922;

    // 0x140b2474f: cmp ebx, ecx
    *(bytes<0>*)<sym> = t923;

    // 0x140b24751: mov r10d, r8d
    *(bytes<0>*)<sym> = t924;

    // 0x140b24754: adc r10d, 0
    *(bytes<0>*)<sym> = t925;

    // 0x140b247b6: mov qword ptr [rbp - 0x2c8], r14
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v9277;

    // 0x140b247c5: mov qword ptr [rbp - 0x2d0], r11
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v9297;

    // 0x140b247f3: mov ecx, r15d
    *(bytes<0>*)<sym> = t926;

    // 0x140b247fb: and ecx, eax
    *(bytes<0>*)<sym> = t927;

    // 0x140b247fd: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t928;
    *(uint8_t*)0x7fff001fedda = t929;
    *(uint8_t*)0x7fff001fedd9 = t930;
    *(uint32_t*)0x7fff001fedd8 = v9370;

    // 0x140b24800: lea r14d, [r15 + 0x68]
    *(bytes<0>*)<sym> = t931;

    // 0x140b24804: and r14d, eax
    *(bytes<0>*)<sym> = t932;

    // 0x140b2480e: mov edi, esi
    *(bytes<0>*)<sym> = t933;

    // 0x140b24810: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t934;
    *(uint8_t*)0x7fff001fecfe = t935;
    *(uint8_t*)0x7fff001fecfd = t936;
    *(uint8_t*)0x7fff001fecfc = t937;
    *(uint8_t*)0x7fff001fecfb = t938;
    *(uint8_t*)0x7fff001fecfa = t939;
    *(uint8_t*)0x7fff001fecf9 = t940;
    *(uint64_t*)0x7fff001fecf8 = v9398;

    // 0x140b24817: and edi, eax
    *(bytes<0>*)<sym> = t941;

    // 0x140b24819: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = t942;
    *(uint8_t*)0x7fff001fee26 = t943;
    *(uint8_t*)0x7fff001fee25 = t944;
    *(uint8_t*)0x7fff001fee24 = t945;
    *(uint32_t*)0x7fff001fee24 = v9419;

    // 0x140b24822: cmp r14d, ecx
    *(bytes<0>*)<sym> = t946;

    // 0x140b24825: mov eax, esi
    *(bytes<0>*)<sym> = t933;

    // 0x140b24827: adc eax, 0
    *(bytes<0>*)<sym> = t947;

    // 0x140b24838: and ebx, r11d
    *(bytes<0>*)<sym> = t948;

    // 0x140b24842: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t949;
    *(uint8_t*)0x7fff001fede6 = t950;
    *(uint8_t*)0x7fff001fede5 = t951;
    *(uint8_t*)0x7fff001fede4 = t952;
    *(uint8_t*)0x7fff001fede3 = t953;
    *(uint8_t*)0x7fff001fede2 = t954;
    *(uint8_t*)0x7fff001fede1 = t955;
    *(uint64_t*)0x7fff001fede0 = v9484;

    // 0x140b24846: cmp ebx, edi
    *(bytes<0>*)<sym> = t956;

    // 0x140b2484c: adc eax, 0
    *(bytes<0>*)<sym> = t957;

    // 0x140b2484f: movdqu xmmword ptr [rdx + r10], xmm1
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint8_t*)0x110 = 0x0;
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint128_t*)0x10c = 0x0;

    // 0x140b24873: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8912;

    // 0x140b2487e: mov qword ptr [rbp - 0x228], r14
    *(uint64_t*)0x7fff001fec08 = v9585;

    // 0x140b2488c: lea edx, [rax + 0x2c4]
    *(bytes<0>*)<sym> = t958;

    // 0x140b24892: and edx, r11d
    *(bytes<0>*)<sym> = t959;

    // 0x140b24895: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t960;

    // 0x140b24898: adc r12d, 0
    *(bytes<0>*)<sym> = t961;

    // 0x140b248a6: and eax, r11d
    *(bytes<0>*)<sym> = t962;

    // 0x140b248a9: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t963;

    // 0x140b248ac: adc r8d, 0
    *(bytes<0>*)<sym> = t964;

    // 0x140b248ba: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t965;
    *(uint8_t*)0x7fff001fed76 = t966;
    *(uint8_t*)0x7fff001fed75 = t967;
    *(uint8_t*)0x7fff001fed74 = t968;
    *(uint8_t*)0x7fff001fed73 = t969;
    *(uint8_t*)0x7fff001fed72 = t970;
    *(uint8_t*)0x7fff001fed71 = t971;
    *(uint64_t*)0x7fff001fed70 = v9685;

    // 0x140b248c7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t972;
    *(uint8_t*)0x7fff001fecc6 = t973;
    *(uint8_t*)0x7fff001fecc5 = t974;
    *(uint8_t*)0x7fff001fecc4 = t975;
    *(uint8_t*)0x7fff001fecc3 = t976;
    *(uint8_t*)0x7fff001fecc2 = t977;
    *(uint8_t*)0x7fff001fecc1 = t978;
    *(uint64_t*)0x7fff001fecc0 = v9705;

    // 0x140b248d2: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9724;

    // 0x140b248fd: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v9760;

    // 0x140b2491a: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v9807;

    // 0x140b24924: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9747;

    // 0x140b24937: mov qword ptr [rbp - 0x248], rdx
    *(uint64_t*)0x7fff001febe8 = v9739;

    // 0x140b24961: mov dword ptr [rbp - 0x1c8], esi
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140b2496d: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v9922;

    // 0x140b24995: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140b249a0: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b249ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10003;

    // 0x140b249b8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10037;

    // 0x140b249bf: cmp dx, cx
    *(bytes<0>*)<sym> = 0x8002;

    // 0x140b249c8: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140b249dc: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a2d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10224;

    // 0x140b24a36: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a3d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10259;

    // 0x140b24a4b: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v10274;

    // 0x140b24a81: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a86: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24a9d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10401;

    // 0x140b24aa1: cmp r8w, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24ab5: cmp r11w, di
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24ac6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v10123;

    // 0x140b24acd: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24adb: cmp word ptr [rbp - 0xb8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24aeb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10520;

    // 0x140b24afe: cmp word ptr [rbp - 0xe8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24b09: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24b85: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint64_t*)0x7fff001fec78 = v10690;

    // 0x140b24b9b: lea edi, [rcx + 0x64]
    *(bytes<0>*)<sym> = t979;

    // 0x140b24ba3: and edi, edx
    *(bytes<0>*)<sym> = t980;

    // 0x140b24ba5: cmp edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t981;

    // 0x140b24baf: adc r9d, 0
    *(bytes<0>*)<sym> = t982;

    // 0x140b24bbd: and ecx, edx
    *(bytes<0>*)<sym> = t983;

    // 0x140b24bbf: cmp ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t984;

    // 0x140b24bc6: adc ecx, 0
    *(bytes<0>*)<sym> = t985;

    // 0x140b24be0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t986;
    *(uint8_t*)0x7fff001fecce = t987;
    *(uint8_t*)0x7fff001feccd = t988;
    *(uint8_t*)0x7fff001feccc = t989;
    *(uint8_t*)0x7fff001feccb = t990;
    *(uint8_t*)0x7fff001fecca = t991;
    *(uint8_t*)0x7fff001fecc9 = t992;
    *(uint64_t*)0x7fff001fecc8 = v10822;

    // 0x140b24bf4: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10842;

    // 0x140b24c3e: cmp rcx, rax
    *(bytes<0>*)<sym> = t993;

    // 0x140b24c45: adc r8d, 0
    *(bytes<0>*)<sym> = t994;

    // 0x140b24c50: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t995;
    *(uint8_t*)0x7fff001fede6 = t996;
    *(uint8_t*)0x7fff001fede5 = t997;
    *(uint8_t*)0x7fff001fede4 = t998;
    *(uint8_t*)0x7fff001fede3 = t999;
    *(uint8_t*)0x7fff001fede2 = t1000;
    *(uint8_t*)0x7fff001fede1 = t1001;
    *(uint64_t*)0x7fff001fede0 = v10960;

    // 0x140b24c5b: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v10986;

    // 0x140b24c73: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v11019;

    // 0x140b24ca9: mov dword ptr [rbp - 0x140], r12d
    *(uint32_t*)0x7fff001fecf0 = 0x7ffd;

    // 0x140b24cb6: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11055;

    // 0x140b24d06: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v11205;

    // 0x140b24d13: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11225;

    // 0x140b24d2c: cmp si, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24d3b: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v11287;

    // 0x140b24d42: cmp di, si
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140b24d4c: cmp word ptr [rbp - 0x78], cx
    *(bytes<0>*)<sym> = 0x8003;

    // 0x140b24d5c: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24d6e: cmp dx, cx
    *(bytes<0>*)<sym> = 0x8003;

    // 0x140b24dc3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11538;

    // 0x140b24dd3: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24dda: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11588;

    // 0x140b24e0d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v11681;

    // 0x140b24e11: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24e21: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24e4f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v11338;

    // 0x140b24e6b: cmp word ptr [rbp - 0xe8], dx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24e86: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b24ea8: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24eb9: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24edf: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140b24eea: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24f0d: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b24f56: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint32_t*)0x11c = 0x0;

    // 0x140b24f6a: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t1002;
    *(uint8_t*)0x7fff001fec1e = t1003;
    *(uint8_t*)0x7fff001fec1d = t1004;
    *(uint8_t*)0x7fff001fec1c = t1005;
    *(uint8_t*)0x7fff001fec1b = t1006;
    *(uint8_t*)0x7fff001fec1a = t1007;
    *(uint8_t*)0x7fff001fec19 = t1008;
    *(uint64_t*)0x7fff001fec18 = v12148;

    // 0x140b24f97: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1009;

    // 0x140b24f9e: adc r13d, 0
    *(bytes<0>*)<sym> = t1010;

    // 0x140b24fe3: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x10002;

    // 0x140b24fe9: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t1011;
    *(uint8_t*)0x7fff001fec9e = t1012;
    *(uint8_t*)0x7fff001fec9d = t1013;
    *(uint8_t*)0x7fff001fec9c = t1014;
    *(uint8_t*)0x7fff001fec9b = t1015;
    *(uint8_t*)0x7fff001fec9a = t1016;
    *(uint8_t*)0x7fff001fec99 = t1017;
    *(uint64_t*)0x7fff001fec98 = v12222;

    // 0x140b24ff8: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12327;

    // 0x140b25010: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v12360;

    // 0x140b2503b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v12401;

    // 0x140b25045: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v12420;

    // 0x140b25065: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12468;

    // 0x140b250aa: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v12564;

    // 0x140b250b7: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v12584;

    // 0x140b250d1: mov dword ptr [rbp - 0x110], r8d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140b250db: cmp ax, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140b250e9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v12653;

    // 0x140b250f0: cmp cx, bx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x140b250fa: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25109: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25110: mov dword ptr [rbp - 0x108], ebx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140b25118: cmp di, dx
    *(bytes<0>*)<sym> = 0x8005;

    // 0x140b2514d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12832;

    // 0x140b25165: mov dword ptr [rbp - 0x120], edi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140b25185: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140b251a6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v12976;

    // 0x140b251b3: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b251bb: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v13011;

    // 0x140b251f8: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25207: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v13120;

    // 0x140b2520b: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25226: mov qword ptr [rbp - 0x1a0], r10
    *(uint64_t*)0x7fff001fec90 = v12704;

    // 0x140b2523a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25240: test dword ptr [rbp - 0xd8], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2525a: cmp bx, cx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b2526f: cmp word ptr [rbp - 0xa0], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25282: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b252d5: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140b252e6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13417;

    // 0x140b25301: cmp word ptr [rbp - 0x48], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2531a: test dword ptr [rbp - 0x118], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2533e: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140b2537a: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint8_t*)0x260 = 0x14;
    *(uint32_t*)0x260 = 0x14;

    // 0x140b253d4: cmp rcx, r12
    *(bytes<0>*)<sym> = t1018;

    // 0x140b253db: mov edx, r14d
    *(bytes<0>*)<sym> = t1019;

    // 0x140b253de: adc edx, 0
    *(bytes<0>*)<sym> = t1020;

    // 0x140b253f2: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x273 = 0x0;
    *(uint8_t*)0x272 = 0x0;
    *(uint8_t*)0x271 = 0x0;
    *(uint8_t*)0x270 = 0x0;
    *(uint8_t*)0x26f = 0x0;
    *(uint8_t*)0x26e = 0x0;
    *(uint8_t*)0x26d = 0x0;
    *(uint8_t*)0x26c = 0x0;
    *(uint8_t*)0x26b = 0x0;
    *(uint8_t*)0x26a = 0x0;
    *(uint8_t*)0x269 = 0x0;
    *(uint8_t*)0x268 = 0x0;
    *(uint8_t*)0x267 = 0x0;
    *(uint8_t*)0x266 = 0x0;
    *(uint8_t*)0x265 = 0x0;
    *(uint128_t*)0x264 = 0x0;

    // 0x140b2542c: mov dword ptr [rbp - 0x160], esi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x140b2543c: cmp rax, r12
    *(bytes<0>*)<sym> = t1021;

    // 0x140b25442: adc ecx, 0
    *(bytes<0>*)<sym> = t1022;

    // 0x140b25466: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13874;

    // 0x140b25489: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1023;
    *(uint8_t*)0x7fff001fedd6 = t1024;
    *(uint8_t*)0x7fff001fedd5 = t1025;
    *(uint8_t*)0x7fff001fedd4 = t1026;
    *(uint8_t*)0x7fff001fedd3 = t1027;
    *(uint8_t*)0x7fff001fedd2 = t1028;
    *(uint8_t*)0x7fff001fedd1 = t1029;
    *(uint64_t*)0x7fff001fedd0 = v13870;

    // 0x140b25494: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v13974;

    // 0x140b254ac: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v14007;

    // 0x140b254ca: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0xfffffff7;

    // 0x140b25506: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v14126;

    // 0x140b25512: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14146;

    // 0x140b25523: mov dword ptr [rbp - 0x1a8], r8d
    *(uint32_t*)0x7fff001fec88 = 0xffff8000;

    // 0x140b25537: cmp dx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25547: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x140b25551: cmp word ptr [rbp - 0x110], r9w
    *(bytes<0>*)<sym> = 0x8009;

    // 0x140b25565: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25571: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x8009;

    // 0x140b2559a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14361;

    // 0x140b255dc: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v14480;

    // 0x140b255e5: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b255ed: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14513;

    // 0x140b255f5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v14534;

    // 0x140b2560e: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25620: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14251;

    // 0x140b25631: cmp word ptr [rbp - 0x48], r10w
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b2563e: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2564c: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25660: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b256b9: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v14841;

    // 0x140b256bd: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b256c4: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b256e3: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140b2572d: cmp rcx, rax
    *(bytes<0>*)<sym> = t1030;

    // 0x140b25730: adc r15d, 0
    *(bytes<0>*)<sym> = t1031;

    // 0x140b25764: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v15048;

    // 0x140b25783: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v15085;

    // 0x140b25795: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v15114;

    // 0x140b257b0: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v15133;

    // 0x140b257c6: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15160;

    // 0x140b257ce: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v15179;

    // 0x140b257dc: mov dword ptr [rdx + rax], r14d
    *(uint8_t*)0x277 = 0x0;
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint8_t*)0x274 = 0x0;
    *(uint32_t*)0x274 = 0x0;

    // 0x140b257fa: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15220;

    // 0x140b25880: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25889: mov dword ptr [rbp - 0x220], edx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x140b2589c: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v15257;

    // 0x140b258c5: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v15348;

    // 0x140b258db: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b258e4: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v15497;

    // 0x140b25926: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2592d: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15592;

    // 0x140b25950: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x140b25958: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x1;

    // 0x140b259b3: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xf0;
    *(uint64_t*)0x7fff001fec38 = v15718;

    // 0x140b259ce: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v15759;

    // 0x140b25a57: cmp rcx, rdx
    *(bytes<0>*)<sym> = v15892;

    // 0x140b25ac5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16058;

    // 0x140b25acf: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15901;

    // 0x140b25ae4: cmp rsi, rdx
    *(bytes<0>*)<sym> = v16088;

    // 0x140b25b39: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v16187;

    // 0x140b25b5c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25b70: cmp rdi, 0x10
    *(bytes<0>*)<sym> = 0x7fffffff8;

    // 0x140b25b78: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x7ffe00000;

    // 0x140b25ba1: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v16147;

    // 0x140b25bc6: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v16430;

    // 0x140b25bda: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t1032;
    *(uint8_t*)0x7fff001fece6 = t1033;
    *(uint8_t*)0x7fff001fece5 = t1034;
    *(uint8_t*)0x7fff001fece4 = t1035;
    *(uint8_t*)0x7fff001fece3 = t1036;
    *(uint8_t*)0x7fff001fece2 = t1037;
    *(uint8_t*)0x7fff001fece1 = t1038;
    *(uint64_t*)0x7fff001fece0 = v16453;

    // 0x140b25bf2: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t1039;
    *(uint8_t*)0x7fff001fecde = t1040;
    *(uint8_t*)0x7fff001fecdd = t1041;
    *(uint8_t*)0x7fff001fecdc = t1042;
    *(uint8_t*)0x7fff001fecdb = t1043;
    *(uint8_t*)0x7fff001fecda = t1044;
    *(uint8_t*)0x7fff001fecd9 = t1045;
    *(uint64_t*)0x7fff001fecd8 = v16482;

    // 0x140b25bf9: cmp rax, rdx
    *(bytes<0>*)<sym> = t1046;

    // 0x140b25bfc: mov ecx, esi
    *(bytes<0>*)<sym> = t1047;

    // 0x140b25bfe: adc ecx, 0
    *(bytes<0>*)<sym> = t1048;

    // 0x140b25c35: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x10;

    // 0x140b25c81: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16585;

    // 0x140b25cab: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v16755;

    // 0x140b25cb6: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v16774;

    // 0x140b25cdc: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x140b25ce6: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x140b25cef: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25cf8: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25d06: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x8011;

    // 0x140b25d53: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140b25d6b: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140b25d7f: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25d9e: cmp r14w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25db9: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dbf: test dword ptr [rbp - 0x80], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dd4: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25ddf: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25dee: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x8001;

    // 0x140b25e08: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25e0f: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b25f21: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v17639;

    // 0x140b2603a: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v17953;

    // 0x140b26041: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t1049;
    *(uint8_t*)0x7fff001fed16 = t1050;
    *(uint8_t*)0x7fff001fed15 = t1051;
    *(uint8_t*)0x7fff001fed14 = t1052;
    *(uint8_t*)0x7fff001fed13 = t1053;
    *(uint8_t*)0x7fff001fed12 = t1054;
    *(uint8_t*)0x7fff001fed11 = t1055;
    *(uint64_t*)0x7fff001fed10 = v17968;

    // 0x140b26097: cmp r10, rax
    *(bytes<0>*)<sym> = t1056;

    // 0x140b260a2: and eax, esi
    *(bytes<0>*)<sym> = t1057;

    // 0x140b260a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1058;
    *(uint8_t*)0x7fff001fedb6 = t1059;
    *(uint8_t*)0x7fff001fedb5 = t1060;
    *(uint8_t*)0x7fff001fedb4 = t1061;
    *(uint8_t*)0x7fff001fedb3 = t1062;
    *(uint8_t*)0x7fff001fedb2 = t1063;
    *(uint8_t*)0x7fff001fedb1 = t1064;
    *(uint64_t*)0x7fff001fedb0 = v18085;

    // 0x140b260e2: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0xf2;
    *(uint8_t*)0x7fff001fed25 = 0xe8;
    *(uint8_t*)0x7fff001fed24 = 0x2e;
    *(uint8_t*)0x7fff001fed23 = 0x99;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x51;
    *(uint64_t*)0x7fff001fed20 = v18156;

    // 0x140b26106: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18199;

    // 0x140b26186: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18350;

    // 0x140b261a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4f870c09194e8d6d;

    // 0x140b261b8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18402;

    // 0x140b261f6: mov dword ptr [r8 + rcx], r13d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140b26210: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3b73d99e1d2bc05f;

    // 0x140b26255: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7e30c5deb6d5275;

    // 0x140b26284: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18634;

    // 0x140b26292: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xe9;
    *(uint8_t*)0x7fff001fed2e = 0xe3;
    *(uint8_t*)0x7fff001fed2d = 0x1c;
    *(uint8_t*)0x7fff001fed2c = 0x87;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0xab;
    *(uint8_t*)0x7fff001fed29 = 0x40;
    *(uint64_t*)0x7fff001fed28 = v18663;

    // 0x140b26331: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18846;

    // 0x140b26348: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb12c717c96c6fcd;

    // 0x140b26387: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v18940;

    // 0x140b263a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2c5c007b9cca26ad;

    // 0x140b263e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x835807c556d4a4cd;

    // 0x140b2642a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19134;

    // 0x140b2643b: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0xfe;
    *(uint8_t*)0x7fff001fec1e = 0xa8;
    *(uint8_t*)0x7fff001fec1d = 0x45;
    *(uint8_t*)0x7fff001fec1c = 0x59;
    *(uint8_t*)0x7fff001fec1b = 0x7f;
    *(uint8_t*)0x7fff001fec1a = 0xc9;
    *(uint8_t*)0x7fff001fec19 = 0x1a;
    *(uint64_t*)0x7fff001fec18 = v19165;

    // 0x140b264d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2651e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26524: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v19429;

    // 0x140b2656f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2657a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19535;

    // 0x140b26583: mov dword ptr [rbp - 0x174], edx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x140b265b5: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = 0xbd;
    *(uint8_t*)0x7fff001fec0e = 0x4f;
    *(uint8_t*)0x7fff001fec0d = 0x17;
    *(uint8_t*)0x7fff001fec0c = 0x6;
    *(uint8_t*)0x7fff001fec0b = 0x29;
    *(uint8_t*)0x7fff001fec0a = 0x28;
    *(uint8_t*)0x7fff001fec09 = 0x20;
    *(uint64_t*)0x7fff001fec08 = v19608;

    // 0x140b265fb: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19714;

    // 0x140b26606: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1065;
    *(uint8_t*)0x7fff001fed4e = t1066;
    *(uint8_t*)0x7fff001fed4d = t1067;
    *(uint8_t*)0x7fff001fed4c = t1068;
    *(uint8_t*)0x7fff001fed4b = t1069;
    *(uint8_t*)0x7fff001fed4a = t1070;
    *(uint8_t*)0x7fff001fed49 = t1071;
    *(uint64_t*)0x7fff001fed48 = v19736;

    // 0x140b2666b: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v19845;

    // 0x140b26687: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19879;

    // 0x140b26696: cmp dword ptr [rbp - 0x58], eax
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x140b266a4: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x140b266ab: mov dword ptr [rbp - 0x198], r9d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140b266b4: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140b266c3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19951;

    // 0x140b266df: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b266e4: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140b266ec: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v20023;

    // 0x140b26733: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v20115;

    // 0x140b26776: cmp rax, qword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t1072;

    // 0x140b26784: adc edx, 0
    *(bytes<0>*)<sym> = t1073;

    // 0x140b267b5: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20256;

    // 0x140b267c3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20280;

    // 0x140b267d4: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v20302;

    // 0x140b267e5: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t1074;
    *(uint8_t*)0x7fff001febd6 = t1075;
    *(uint8_t*)0x7fff001febd5 = t1076;
    *(uint8_t*)0x7fff001febd4 = t1077;
    *(uint8_t*)0x7fff001febd3 = t1078;
    *(uint8_t*)0x7fff001febd2 = t1079;
    *(uint8_t*)0x7fff001febd1 = t1080;
    *(uint64_t*)0x7fff001febd0 = v20331;

    // 0x140b26804: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20320;

    // 0x140b26811: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t1081;
    *(uint8_t*)0x7fff001febce = t1082;
    *(uint8_t*)0x7fff001febcd = t1083;
    *(uint8_t*)0x7fff001febcc = t1084;
    *(uint8_t*)0x7fff001febcb = t1085;
    *(uint8_t*)0x7fff001febca = t1086;
    *(uint8_t*)0x7fff001febc9 = t1087;
    *(uint64_t*)0x7fff001febc8 = v20403;

    // 0x140b26841: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v20463;

    // 0x140b26866: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1088;
    *(uint8_t*)0x7fff001fee0e = t1089;
    *(uint8_t*)0x7fff001fee0d = t1090;
    *(uint8_t*)0x7fff001fee0c = t1091;
    *(uint8_t*)0x7fff001fee0b = t1092;
    *(uint8_t*)0x7fff001fee0a = t1093;
    *(uint8_t*)0x7fff001fee09 = t1094;
    *(uint64_t*)0x7fff001fee08 = v20524;

    // 0x140b268b6: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20605;

    // 0x140b268d8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20645;

    // 0x140b26906: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20708;

    // 0x140b26910: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20726;

    // 0x140b26931: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v20784;

    // 0x140b2693f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20803;

    // 0x140b26973: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2697f: cmp rsi, r8
    *(bytes<0>*)<sym> = v20850;

    // 0x140b269ae: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20971;

    // 0x140b269fc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21059;

    // 0x140b26a5d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21199;

    // 0x140b26aad: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x3;
    *(uint32_t*)0x7fff001fecb8 = 0xff000003;

    // 0x140b26b2f: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v21568;

    // 0x140b26b41: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21589;

    // 0x140b26b4b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21604;

    // 0x140b26b69: and dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140b26b7d: mov dword ptr [rbp - 0x138], r13d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140b26b93: mov dword ptr [rbp - 0x1c0], r12d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140b26ba0: mov dword ptr [rbp - 0x17c], r9d
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x140b26ba7: and dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x7f;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint32_t*)0x7fff001fedb8 = 0x7ffff7;

    // 0x140b26bad: mov dword ptr [rbp - 0x230], r14d
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140b26bb6: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140b26bbb: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x7f;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xef;
    *(uint32_t*)0x7fff001fee1c = 0x7fffef;

    // 0x140b26bc1: mov dword ptr [rbp - 0x1e8], r10d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140b26bca: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140b26bd3: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21860;

    // 0x140b26bf1: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c01: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140b26c12: cmp dword ptr [rbp - 0x248], eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140b26c25: cmp r8d, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c2c: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v21964;

    // 0x140b26c3b: cmp dword ptr [rbp - 0x168], esi
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140b26c44: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140b26c4d: cmp dword ptr [rbp - 0x1c8], eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140b26c6b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26c73: cmp dword ptr [rbp - 0x138], ebx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140b26c7f: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xff800002;

    // 0x140b26c88: cmp dword ptr [rbp - 0xc], esi
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x140b26c8e: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140b26c96: cmp dword ptr [rbp - 0x64], r8d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x140b26c9d: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140b26ca8: cmp esi, eax
    *(bytes<0>*)<sym> = 0xff800003;

    // 0x140b26cb0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26cb6: mov dword ptr [rbp - 0xc], r14d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140b26ce7: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26cf1: mov dword ptr [rbp - 0x190], r15d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140b26cfb: cmp edx, eax
    *(bytes<0>*)<sym> = 0xff800003;

    // 0x140b26d01: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140b26d35: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26d3c: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v22362;

    // 0x140b26d46: cmp dword ptr [rbp - 0xa8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26d51: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140b26d6d: mov dword ptr [rbp - 4], r14d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x80;
    *(uint8_t*)0x7fff001fee2d = 0x1;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint32_t*)0x7fff001fee2c = 0x8001ff;

    // 0x140b26d9d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26dae: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xff800005;

    // 0x140b26dca: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x7f;
    *(uint8_t*)0x7fff001fee29 = 0xfe;
    *(uint32_t*)0x7fff001fee28 = 0x7ffe01;

    // 0x140b26e0a: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xff800009;

    // 0x140b26e10: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22672;

    // 0x140b26e16: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26e1c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22700;

    // 0x140b26e35: mov dword ptr [rbp - 0x180], r8d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140b26e42: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1ff;

    // 0x140b26e69: cmp dword ptr [rbp - 0x17c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26e73: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140b26e78: cmp dword ptr [rbp - 0x230], r9d
    *(bytes<0>*)<sym> = 0xff800009;

    // 0x140b26e83: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140b26ed7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff800011;

    // 0x140b26ee0: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26f20: cmp edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b26f2a: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140b26f31: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff800011;

    // 0x140b26f8c: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140b26fe1: cmp r13d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27041: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b2704d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x140b2705d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe01;

    // 0x140b2706e: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x140b27083: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27094: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t1095;
    *(uint8_t*)0x7fff001fee46 = t1096;
    *(uint8_t*)0x7fff001fee45 = t1097;
    *(uint8_t*)0x7fff001fee44 = t1098;
    *(uint8_t*)0x7fff001fee43 = t1099;
    *(uint8_t*)0x7fff001fee42 = t1100;
    *(uint8_t*)0x7fff001fee41 = t1101;
    *(uint64_t*)0x7fff001fee40 = v23717;

    // 0x140b2709e: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v23730;

    // 0x140b270a9: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1102;
    *(uint8_t*)0x7fff001fee76 = t1103;
    *(uint8_t*)0x7fff001fee75 = t1104;
    *(uint8_t*)0x7fff001fee74 = t1105;
    *(uint8_t*)0x7fff001fee73 = t1106;
    *(uint8_t*)0x7fff001fee72 = t1107;
    *(uint8_t*)0x7fff001fee71 = t1108;
    *(uint64_t*)0x7fff001fee70 = v23743;

    // 0x140b270b4: mov qword ptr [rcx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t1109;
    *(uint8_t*)0x7fff001fee8e = t1110;
    *(uint8_t*)0x7fff001fee8d = t1111;
    *(uint8_t*)0x7fff001fee8c = t1112;
    *(uint8_t*)0x7fff001fee8b = t1113;
    *(uint8_t*)0x7fff001fee8a = t1114;
    *(uint8_t*)0x7fff001fee89 = t1115;
    *(uint64_t*)0x7fff001fee88 = v23756;

    // 0x140b270bc: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t1116;
    *(uint8_t*)0x7fff001feece = t1117;
    *(uint8_t*)0x7fff001feecd = t1118;
    *(uint8_t*)0x7fff001feecc = t1119;
    *(uint8_t*)0x7fff001feecb = t1120;
    *(uint8_t*)0x7fff001feeca = t1121;
    *(uint8_t*)0x7fff001feec9 = t1122;
    *(uint64_t*)0x7fff001feec8 = v23769;

    // 0x140b270ca: mov qword ptr [rcx + 0xd8], r8
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v23782;

    // 0x140b270d8: mov qword ptr [rcx + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v23795;

    // 0x140b270e6: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v23808;

    // 0x140b270f6: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b27169: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v23964;

    // 0x140b271eb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1123;
    *(uint8_t*)0x7fff001fed6e = t1124;
    *(uint8_t*)0x7fff001fed6d = t1125;
    *(uint8_t*)0x7fff001fed6c = t1126;
    *(uint8_t*)0x7fff001fed6b = t1127;
    *(uint8_t*)0x7fff001fed6a = t1128;
    *(uint8_t*)0x7fff001fed69 = t1129;
    *(uint64_t*)0x7fff001fed68 = v24091;

    // 0x140b2727e: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v24249;

    // 0x140b27294: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v24272;

    // 0x140b272c8: mov qword ptr [rax + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0xff;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0xff;
    *(uint8_t*)0x7fff001fef3a = 0xff;
    *(uint8_t*)0x7fff001fef39 = 0xff;
    *(uint64_t*)0x7fff001fef38 = v24058;

    // 0x140b27345: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1130;
    *(uint8_t*)0x7fff001fef46 = t1131;
    *(uint8_t*)0x7fff001fef45 = t1132;
    *(uint8_t*)0x7fff001fef44 = t1133;
    *(uint8_t*)0x7fff001fef43 = t1134;
    *(uint8_t*)0x7fff001fef42 = t1135;
    *(uint8_t*)0x7fff001fef41 = t1136;
    *(uint64_t*)0x7fff001fef40 = v24456;

    // 0x140b27360: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1137;
    *(uint8_t*)0x7fff001fef66 = t1138;
    *(uint8_t*)0x7fff001fef65 = t1139;
    *(uint8_t*)0x7fff001fef64 = t1140;
    *(uint8_t*)0x7fff001fef63 = t1141;
    *(uint8_t*)0x7fff001fef62 = t1142;
    *(uint8_t*)0x7fff001fef61 = t1143;
    *(uint64_t*)0x7fff001fef60 = v24123;

    // 0x140b2736d: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t1144;
    *(uint8_t*)0x7fff001fef9e = t1145;
    *(uint8_t*)0x7fff001fef9d = t1146;
    *(uint8_t*)0x7fff001fef9c = t1147;
    *(uint8_t*)0x7fff001fef9b = t1148;
    *(uint8_t*)0x7fff001fef9a = t1149;
    *(uint8_t*)0x7fff001fef99 = t1150;
    *(uint64_t*)0x7fff001fef98 = v24235;

    // 0x140b27389: mov qword ptr [rdi + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v24537;

    // 0x140b27390: mov qword ptr [rdi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v24545;

    // 0x140b273e5: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v24642;
```
