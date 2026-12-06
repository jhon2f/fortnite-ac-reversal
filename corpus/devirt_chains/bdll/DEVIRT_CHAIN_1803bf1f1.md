# Devirtualized pseudocode — chain bdll_1803bf1f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf1f1` |
| seed | `0xc05973e218f9aea5` |
| insns_emulated | `4000` |
| expected_insns | `1072` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1807ef93d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3555 |
| raw mem_writes | 4634 |
| stmts after lifting | 8189 |
| constant-only writes before fold | 4909 |
| constant-only writes after fold  | 4909 |
| byte-stores coalesced | 450 |
| stmts killed by DCE | 4179 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffabfffdffbd7f9f
   rdx = 0x783bfc0c142751d2
   r12 = 0x51ed6ed2d3c3f9c7
   r13 = 0x0
   rsp = 0x7fff001fecc0
   rip = 0x1807ef941
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4226)
    t2 = zext<?>(v4229)
    t3 = zext<?>(v4237)
    t4 = zext<?>(v4242)
    t5 = (v4250 >> 0x1c)
    t6 = zext<?>(v4259)
    t7 = zext<?>(v4262)
    t8 = zext<?>(v4278)
    t9 = (v4279 << 0x1c)
   t10 = (v4243 | v4289)
   t11 = zext<?>(v4303)
   t12 = (v4311 >> 0x38)
   t13 = concat(extract<63:8>(v4313), (extract<7:0>(v4313) + zext<?>(v4322)))
   t14 = zext<?>(v4337)
   t15 = (v4338 << 0x38)
   t16 = (v4296 & v4347)
   t17 = (v4349 - v3532)
   t18 = (v4356 + v4340)
   t19 = zext<?>(v4380)
   t20 = zext<?>(v4383)
   t21 = zext<?>(v4391)
   t22 = (v4399 >> 0x19)
   t23 = zext<?>(v4408)
   t24 = zext<?>(v4411)
   t25 = zext<?>(v4427)
   t26 = zext<?>(v4436)
   t27 = (v4428 << 0x19)
   t28 = (v4392 | v4444)
   t29 = (v4458 >> 0x32)
   t30 = concat(extract<63:16>(v4460), (extract<15:0>(v4460) + zext<?>(v4469)))
   t31 = (v4483 & v4451)
   t32 = zext<?>(v4493)
   t33 = (v4494 << 0x32)
   t34 = (v4485 - v3532)
   t35 = (v4503 + v4496)
   t36 = (v4374 + v3532)
   t37 = (v4511 - v4374)
   t38 = (v4540 - v4374)
   t39 = (v4519 + v4558)
   t40 = (v4548 - v4558)
   t41 = (v4589 + v4581)
   t42 = (v5028 ^ v5026)
   t43 = (v5030 * v5026)
   t44 = (v5041 >> 0x3c)
   t45 = (v5050 >> 0x20)
   t46 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t47 = (v5068 ^ v5066)
   t48 = (v5070 * v5066)
   t49 = (v5081 >> 0x3c)
   t50 = (v5090 >> 0x20)
   t51 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
   t52 = (v5059 ^ v5037)
   t53 = (v5106 * v5026)
   t54 = (v5099 ^ v5077)
   t55 = (v5117 * v5066)
   t56 = (v5130 ^ v5128)
   t57 = (v5132 * v5128)
   t58 = (v5143 >> 0x3c)
   t59 = (v5152 >> 0x20)
   t60 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t61 = (v5161 ^ v5139)
   t62 = (v5168 * v5128)
   t63 = (v5175 ^ v5124)
   t64 = (v5188 ^ v5186)
   t65 = (v5190 * v5186)
   t66 = (v5201 >> 0x3c)
   t67 = (v5210 >> 0x20)
   t68 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t69 = (v5226 ^ v5179)
   t70 = (v5219 ^ v5197)
   t71 = (v5235 * v5186)
   t72 = (v5242 ^ v5124)
   t73 = (v5253 ^ v5246)
   t74 = (v5262 - v5019)
   t75 = (v5285 + v5019)
   t76 = (v5113 ^ v5124)
   t77 = (v5326 + v5308)
   t78 = (v5255 | v5228)
   t79 = concat(0x0, ((v5348 == 1) ? 0x1 : 0x0))
   t80 = (v4224 ^ v5352)
   t81 = (v5354 * v5352)
   t82 = (v5365 >> 0x3c)
   t83 = (v5374 >> 0x20)
   t84 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t85 = (v5383 ^ v5361)
   t86 = (v5390 * v5352)
   t87 = (v5397 ^ v5124)
   t88 = concat(0x0, ((v5416 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5439)
   t90 = (v5328 * v5447)
   t91 = (v5684 - v5645)
   t92 = (v5686 + 0x20dde)
   t93 = (v5702 + v5645)
   t94 = (v5909 - v5901)
   t95 = (v5919 + v5911)
   t96 = (v6152 - v5941)
   t97 = (v6349 - v5941)
   t98 = (v6356 - v6179)
   t99 = (v6438 + v6388)
  t100 = (v6608 + v5941)
  t101 = (v6618 - v6610)
  t102 = (v6836 - v5941)
  t103 = (v6838 - v6179)
  t104 = (v6870 + v6862)
  t105 = (v6610 + v2794)
  t106 = (v6896 + v6888)
  t107 = (v6940 - v6942)
  t108 = concat(extract<63:8>(v6980), 0x0)
  t109 = concat(extract<63:8>(v6980), 0x48)
  t110 = (v7019 - v6942)
  t111 = (v7137 - v7139)
  t112 = (v7171 - v7181)
  t113 = (v7226 - v7224)
  t114 = (v7261 - v7259)
  t115 = (v7294 - v7259)
  t116 = (v7375 - v7373)
  t117 = (v7401 - v7399)
  t118 = (v7666 + v5308)
  t119 = (v7668 * v7547)
  t120 = (v7676 + v7705)
  t121 = (v7715 - v7707)
  t122 = (v7882 - v7880)
  t123 = -(v7707)
  t124 = (v7935 + v7933)
  t125 = (v7953 + v7945)
  t126 = (v8220 + v6910)
  t127 = (v8454 * v8452)
  t128 = (v8460 >> 0x20)
  t129 = (v8469 >> 0x3c)
  t130 = (v8462 >> (zext<64>(extract<7:0>(v8471)) & 0x3f))
  t131 = (v9815 & v9813)
  t132 = (0x8 + v9811)
  t133 = (v9813 & v9824)
  t134 = (v9833 >> 0x28)
  t135 = zext<?>(v9850)
  t136 = (v9851 << 0x28)
  t137 = (v9826 + v9868)
  t138 = (v9876 + v9859)
  t139 = (v9884 - v9260)
  t140 = zext<?>(v10108)
  t141 = zext<?>(v10111)
  t142 = zext<?>(v10119)
  t143 = zext<?>(v10124)
  t144 = (v10132 >> 0x15)
  t145 = zext<?>(v10141)
  t146 = zext<?>(v10144)
  t147 = zext<?>(v10160)
  t148 = (v10161 << 0x15)
  t149 = (v10125 | v10171)
  t150 = zext<?>(v10185)
  t151 = (v10193 >> 0x2a)
  t152 = zext<?>(v10202)
  t153 = zext<?>(v10205)
  t154 = zext<?>(v10221)
  t155 = (v10222 << 0x2a)
  t156 = (v10178 & v10239)
  t157 = (v10241 | v10232)
  t158 = zext<?>(v10255)
  t159 = (v10263 >> 0x3f)
  t160 = concat(0x3ffffffff, (((~(v10274) & ~(v10278)) == 1) ? 0x1 : 0x0))
  t161 = concat(0x3ffffffff, ((((~(v10274) & ~(v10278)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10265)))
  t162 = zext<?>(v10290)
  t163 = (v10291 << 0x3f)
  t164 = ((extract<0:0>((v10248 >> 0x3f)) == 0) ? v10248 : (v10248 & (v10248 - 0x8000000000000000)))
  t165 = (v10301 | v10293)
  t166 = (v10314 & v10310)
  t167 = (v9824 & v10310)
  t168 = (v9811 >> 0x25)
  t169 = zext<?>(v10345)
  t170 = (v10346 << 0x25)
  t171 = (v10354 | v10323)
  t172 = (v10361 - v10303)
  t173 = (v10409 - v10382)
  t174 = (v10401 + v10411)
  t175 = zext<?>(v10435)
  t176 = zext<?>(v10438)
  t177 = zext<?>(v10446)
  t178 = (v10454 >> 0x1e)
  t179 = zext<?>(v10474)
  t180 = zext<?>(v10477)
  t181 = zext<?>(v10493)
  t182 = zext<?>(v10502)
  t183 = (v10494 << 0x1e)
  t184 = (v10447 | v10510)
  t185 = (v10524 >> 0x3c)
  t186 = concat(extract<63:8>(v10526), (extract<7:0>(v10526) + zext<?>(v10535)))
  t187 = (v10685 & v10517)
  t188 = zext<?>(v10695)
  t189 = (v10696 << 0x3c)
  t190 = (v10687 - v10382)
  t191 = (v10705 + v10698)
  t192 = concat(extract<63:8>(v11325), 0x1)
  t193 = concat(extract<63:8>(v11325), 0x0)
  t194 = (v13020 - v13018)
  t195 = (v13040 - v13018)
  t196 = (v13063 + v13055)
  t197 = (v13726 - v13728)
  t198 = (v13744 - v13728)
  t199 = (v14255 * v14253)
  t200 = (v14261 >> 0x20)
  t201 = (v14270 >> 0x3c)
  t202 = (v14263 >> (zext<64>(extract<7:0>(v14272)) & 0x3f))
  t203 = (v15427 ^ v15425)
  t204 = (v15429 * v15425)
  t205 = (v15440 >> 0x3c)
  t206 = (v15449 >> 0x20)
  t207 = (v15451 >> (zext<64>(extract<7:0>(v15442)) & 0x3f))
  t208 = (v15458 ^ v15436)
  t209 = (v15474 ^ v15472)
  t210 = (v15476 * v15472)
  t211 = (v15487 >> 0x3c)
  t212 = (v15496 >> 0x20)
  t213 = (v15498 >> (zext<64>(extract<7:0>(v15489)) & 0x3f))
  t214 = (v15465 * v15425)
  t215 = (v15505 ^ v15483)
  t216 = (v15516 * v15472)
  t217 = (v15512 ^ v15523)
  t218 = (v15536 ^ v15534)
  t219 = (v15538 * v15534)
  t220 = (v15549 >> 0x3c)
  t221 = (v15558 >> 0x20)
  t222 = (v15560 >> (zext<64>(extract<7:0>(v15551)) & 0x3f))
  t223 = (v15574 ^ v15527)
  t224 = (v15567 ^ v15545)
  t225 = (v15583 * v15534)
  t226 = (v15590 ^ v15523)
  t227 = (v15601 ^ v15594)
  t228 = (v15603 | v15576)
  t229 = (v15619 ^ v15617)
  t230 = (v15621 * v15617)
  t231 = (v15632 >> 0x3c)
  t232 = (v15641 >> 0x20)
  t233 = (v15643 >> (zext<64>(extract<7:0>(v15634)) & 0x3f))
  t234 = (v15650 ^ v15628)
  t235 = (v15657 * v15617)
  t236 = (v15664 ^ v15523)
  t237 = (v15675 ^ v15668)
  t238 = (v15677 | v15610)
  t239 = concat(extract<63:8>(v14516), ((v15726 == 0) ? 0x1 : 0x0))
  t240 = (v15730 >> 0x32)
  t241 = (v15739 >> 0x19)
  t242 = zext<?>(v15748)
  t243 = zext<?>(v15751)
  t244 = zext<?>(v15769)
  t245 = concat(0x0, ((v15775 == 0) ? 0x1 : 0x0))
  t246 = zext<?>(v15779)
  t247 = zext<?>(v15790)
  t248 = zext<?>(v15799)
  t249 = zext<?>(v15809)
  t250 = zext<?>(v15818)
  t251 = zext<?>(v15834)
  t252 = zext<?>(v15843)
  t253 = zext<?>(v15852)
  t254 = concat(0x0, ((v15879 == 0) ? 0x1 : 0x0))
  t255 = concat(0x0, ((v15879 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v15885)
  t257 = zext<?>(v15893)
  t258 = zext<?>(v15901)
  t259 = concat(extract<63:16>(v15902), (extract<15:0>(v15901) - zext<?>(v15912)))
  t260 = zext<?>(v15926)
  t261 = zext<?>(v15935)
  t262 = zext<?>(v15943)
  t263 = (v15423 >> 0x3f)
  t264 = zext<?>(v15958)
  t265 = concat(extract<63:8>(v15959), (extract<7:0>(v15951) & extract<7:0>(v15943)))
  t266 = concat(extract<63:8>(v15959), ((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)))
  t267 = concat(extract<63:8>(v15959), (((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1))
  t268 = concat(extract<63:8>(v15959), ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0)))
  t269 = concat(0xc78a74, (0x54 ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0))))
  t270 = concat(0xc78a74, ((0x54 ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0))) & extract<7:0>(v15951)))
  t271 = concat(0xc78a74, (((0x54 ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0))) & extract<7:0>(v15951)) ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0))))
  t272 = zext<?>(v16045)
  t273 = (v15713 * v16046)
  t274 = (v16065 - v16059)
  t275 = (v16059 + v16018)
  t276 = (v16081 + v15115)
  t277 = zext<?>(v16497)
  t278 = zext<?>(v16500)
  t279 = (v16508 >> 0x19)
  t280 = concat(0x0, ((v16528 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v16536)
  t282 = (v16545 << 0x19)
  t283 = (v16501 | v16547)
  t284 = (v16561 >> 0x32)
  t285 = concat(0x0, ((v16582 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v16586)
  t287 = zext<?>(v16594)
  t288 = (v16603 & v16554)
  t289 = (v16595 << 0x32)
  t290 = (v16605 | v16612)
  t291 = zext<?>(v16628)
  t292 = zext<?>(v16631)
  t293 = zext<?>(v16639)
  t294 = (v16647 >> 0x1f)
  t295 = zext<?>(v16656)
  t296 = zext<?>(v16659)
  t297 = zext<?>(v16675)
  t298 = zext<?>(v16684)
  t299 = (v16676 << 0x1f)
  t300 = (v16640 | v16692)
  t301 = (v16706 >> 0x3e)
  t302 = concat(extract<63:8>(v16708), (extract<7:0>(v16708) + zext<?>(v16717)))
  t303 = (v16731 & v16699)
  t304 = zext<?>(v16741)
  t305 = (v16742 << 0x3e)
  t306 = (v16733 | v16744)
  t307 = (v16760 + v16778)
  t308 = -(v16780)
  t309 = (v16788 + v15051)
  t310 = (v16796 + 0xfffffffffffffed8)
  t311 = (v16812 + v16804)
  t312 = (v16855 * v16893)
  t313 = (0xfff + v16895)
  t314 = (v16899 >> 0x3f)
  t315 = (v16874 + v16893)
  t316 = (v16908 >> 0x3f)
  t317 = zext<?>(v16917)
  t318 = concat(extract<63:8>(v16918), (extract<7:0>(v16910) & extract<7:0>(v16901)))
  t319 = concat(extract<63:8>(v16918), ((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901)))
  t320 = (v16936 ^ v16934)
  t321 = (v16938 * v16934)
  t322 = (v16949 >> 0x3c)
  t323 = (v16958 >> 0x20)
  t324 = (v16960 >> (zext<64>(extract<7:0>(v16951)) & 0x3f))
  t325 = (v16976 ^ v16974)
  t326 = (v16978 * v16974)
  t327 = (v16989 >> 0x3c)
  t328 = (v16998 >> 0x20)
  t329 = (v17000 >> (zext<64>(extract<7:0>(v16991)) & 0x3f))
  t330 = (v16967 ^ v16945)
  t331 = (v17014 * v16934)
  t332 = (v17007 ^ v16985)
  t333 = (v17025 * v16974)
  t334 = (v17032 ^ v17021)
  t335 = (v17043 ^ v17036)
  t336 = (v17054 ^ v17052)
  t337 = (v17056 * v17052)
  t338 = (v17067 >> 0x3c)
  t339 = (v17076 >> 0x20)
  t340 = (v17078 >> (zext<64>(extract<7:0>(v17069)) & 0x3f))
  t341 = (v17085 ^ v17063)
  t342 = (v17092 * v17052)
  t343 = (v17099 ^ v17021)
  t344 = (v17110 ^ v17103)
  t345 = (v17121 ^ v17119)
  t346 = (v17123 * v17119)
  t347 = (v17134 >> 0x3c)
  t348 = (v17143 >> 0x20)
  t349 = (v17145 >> (zext<64>(extract<7:0>(v17136)) & 0x3f))
  t350 = (v17112 | v17045)
  t351 = (v17152 ^ v17130)
  t352 = (v17166 * v17119)
  t353 = (v17173 ^ v17021)
  t354 = (v17184 ^ v17177)
  t355 = (v16751 - v16619)
  t356 = (v17186 | v17159)
  t357 = concat(extract<63:8>(v16918), ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))
  t358 = concat(extract<63:8>(v17045), ((v17210 == 0) ? 0x1 : 0x0))
  t359 = concat(extract<63:8>(v17045), (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901)))))
  t360 = concat(0x1ff0, (0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))))
  t361 = concat(0x1ff0, ((0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))) & extract<7:0>(v16910)))
  t362 = zext<?>(v17241)
  t363 = (v17255 + v16895)
  t364 = (v17263 >> 0x3f)
  t365 = (v17278 >> 0x3f)
  t366 = (v16893 ^ v17287)
  t367 = (v17291 * v17287)
  t368 = (v17302 >> 0x3c)
  t369 = (v17311 >> 0x20)
  t370 = (v17313 >> (zext<64>(extract<7:0>(v17304)) & 0x3f))
  t371 = zext<?>(v17327)
  t372 = concat(extract<63:8>(v17328), (extract<7:0>(v17280) & extract<7:0>(v17271)))
  t373 = concat(extract<63:8>(v17328), ((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271)))
  t374 = (v17320 ^ v17298)
  t375 = (v17344 * v17287)
  t376 = (v17357 ^ v17355)
  t377 = (v17359 * v17355)
  t378 = (v17370 >> 0x3c)
  t379 = (v17379 >> 0x20)
  t380 = (v17381 >> (zext<64>(extract<7:0>(v17372)) & 0x3f))
  t381 = (v17388 ^ v17366)
  t382 = (v17395 * v17355)
  t383 = (v17402 ^ v17351)
  t384 = (v17415 ^ v17413)
  t385 = (v17417 * v17413)
  t386 = (v17428 >> 0x3c)
  t387 = (v17437 >> 0x20)
  t388 = (v17439 >> (zext<64>(extract<7:0>(v17430)) & 0x3f))
  t389 = (v17453 ^ v17406)
  t390 = (v17446 ^ v17424)
  t391 = (v17462 * v17413)
  t392 = (v17469 ^ v17351)
  t393 = (v17480 ^ v17473)
  t394 = (v17482 | v17455)
  t395 = (v17498 ^ v17496)
  t396 = (v17500 * v17496)
  t397 = (v17511 >> 0x3c)
  t398 = (v17520 >> 0x20)
  t399 = (v17522 >> (zext<64>(extract<7:0>(v17513)) & 0x3f))
  t400 = (v17529 ^ v17507)
  t401 = (v17536 * v17496)
  t402 = (v17543 ^ v17351)
  t403 = (v17554 ^ v17547)
  t404 = concat(extract<63:8>(v17242), (((0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))) & extract<7:0>(v16910)) ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))))
  t405 = (v17556 | v17489)
  t406 = concat(extract<63:8>(v17328), ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))
  t407 = concat(extract<63:8>(v17574), ((v17579 == 0) ? 0x1 : 0x0))
  t408 = concat(extract<63:8>(v17574), (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271)))))
  t409 = concat(0x7fff001ff0, (0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))))
  t410 = concat(0x7fff001ff0, ((0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) & extract<7:0>(v17280)))
  t411 = concat(0x7fff001ff0, (((0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) & extract<7:0>(v17280)) ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))))
  t412 = concat(0x7fff001ff0, ((((0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) & extract<7:0>(v17280)) ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) | (((0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))) & extract<7:0>(v16910)) ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901)))))))
  t413 = zext<?>(v17625)
  t414 = (v17626 * v16814)
  t415 = (v17632 - v16619)
  t416 = (v17634 + v16760)
  t417 = (v17201 + v16619)
  t418 = (v17642 - v17201)
  t419 = (v17660 + v17652)
  t420 = (v17662 + v17628)
  t421 = concat(extract<63:8>(v18183), (v16044 | 0x1))
  t422 = zext<?>(v18235)
  t423 = (v18236 * v18045)
  t424 = (v18238 + v18036)
  t425 = (v18397 - v18242)
  t426 = (v18595 - v18242)
  t427 = (v18597 - v18407)
  t428 = (v18653 + v18605)
  t429 = concat(0x0, (((0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))) & extract<7:0>(v16910)) ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))))
  t430 = concat(0x35125c557488a3, (((0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) & extract<7:0>(v17280)) ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))))
  t431 = (v18242 + v18407)
  t432 = (v19007 - v18999)
  t433 = (v19029 - v19021)
  t434 = (v18242 + v15063)
  t435 = (v19039 + v18407)
  t436 = (v19071 + v19063)
  t437 = (v19119 - v19121)
  t438 = (v19131 + v19121)
  t439 = (v19143 - v19135)
  t440 = -(v19135)
  t441 = zext<?>(v19303)
  t442 = (v19304 - v19135)
  t443 = (v19436 ^ v19463)
  t444 = -(v19472)
  t445 = -(v19465)
  t446 = (v19498 - v19494)
  t447 = (v19508 + v19500)
  t448 = (v19463 ^ v19455)
  t449 = (v19518 + v19500)
  t450 = (v19494 + v19465)
  t451 = (v19618 - v19620)
  t452 = (v19630 + v19622)
  t453 = (v19666 * v19632)
  t454 = (v19677 + v16337)
  t455 = (v19679 - v19673)
  t456 = (v19695 + v19673)
  t457 = (v19707 - v19699)
  t458 = (v19709 - v19620)
  t459 = (v19727 - v19620)
  t460 = (v19699 + v19620)
  t461 = (v19748 - v19717)
  t462 = (v19758 - v19717)
  t463 = (v19750 + v19729)
  t464 = (v19760 + v19729)
  t465 = (v19803 + v19811)
  t466 = (v19918 - v19465)
  t467 = (v19474 - v19937)
  t468 = (v19916 >> 0x3b)
  t469 = (v19969 + v19991)
  t470 = (v19465 + v19983)
  t471 = (v19920 - v19983)
  t472 = (v20079 - v20081)
  t473 = (v20093 + v20081)
  t474 = (v20105 - v20097)
  t475 = -(v20097)
  t476 = (v19991 - v20097)
  t477 = (v19741 + v15408)
  t478 = (v20409 + v20417)
  t479 = (v20419 + v20405)
  t480 = (v20602 + v19098)
  t481 = (v20836 * v20834)
  t482 = (v20842 >> 0x20)
  t483 = (v20851 >> 0x3c)
  t484 = (v20844 >> (zext<64>(extract<7:0>(v20853)) & 0x3f))
  t485 = zext<?>(v23076)
  t486 = zext<?>(v23079)
  t487 = zext<?>(v23087)
  t488 = zext<?>(v23092)
  t489 = (v23100 >> 0x1c)
  t490 = zext<?>(v23109)
  t491 = zext<?>(v23112)
  t492 = zext<?>(v23128)
  t493 = (v23129 << 0x1c)
  t494 = (v23093 | v23139)
  t495 = zext<?>(v23153)
  t496 = (v23161 >> 0x38)
  t497 = concat(extract<63:8>(v23163), (extract<7:0>(v23163) + zext<?>(v23172)))
  t498 = zext<?>(v23187)
  t499 = (v23188 << 0x38)
  t500 = (v23146 & v23197)
  t501 = (v23199 - v22382)
  t502 = (v23206 + v23190)
  t503 = zext<?>(v23230)
  t504 = zext<?>(v23233)
  t505 = zext<?>(v23241)
  t506 = (v23249 >> 0x19)
  t507 = zext<?>(v23258)
  t508 = zext<?>(v23261)
  t509 = zext<?>(v23277)
  t510 = zext<?>(v23286)
  t511 = (v23278 << 0x19)
  t512 = (v23242 | v23294)
  t513 = (v23308 >> 0x32)
  t514 = concat(extract<63:16>(v23310), (extract<15:0>(v23310) + zext<?>(v23319)))
  t515 = (v23333 & v23301)
  t516 = zext<?>(v23343)
  t517 = (v23344 << 0x32)
  t518 = (v23335 - v22382)
  t519 = (v23353 + v23346)
  t520 = (v23224 + v22382)
  t521 = (v23361 - v23224)
  t522 = (v23390 - v23224)
  t523 = (v23439 + v23431)
  t524 = (v23878 ^ v23876)
  t525 = (v23880 * v23876)
  t526 = (v23891 >> 0x3c)
  t527 = (v23900 >> 0x20)
  t528 = (v23902 >> (zext<64>(extract<7:0>(v23893)) & 0x3f))
  t529 = (v23918 ^ v23916)
  t530 = (v23920 * v23916)
  t531 = (v23931 >> 0x3c)
  t532 = (v23940 >> 0x20)
  t533 = (v23942 >> (zext<64>(extract<7:0>(v23933)) & 0x3f))
  t534 = (v23909 ^ v23887)
  t535 = (v23956 * v23876)
  t536 = (v23949 ^ v23927)
  t537 = (v23967 * v23916)
  t538 = (v23980 ^ v23978)
  t539 = (v23982 * v23978)
  t540 = (v23993 >> 0x3c)
  t541 = (v24002 >> 0x20)
  t542 = (v24004 >> (zext<64>(extract<7:0>(v23995)) & 0x3f))
  t543 = (v24011 ^ v23989)
  t544 = (v24018 * v23978)
  t545 = (v24025 ^ v23974)
  t546 = (v24038 ^ v24036)
  t547 = (v24040 * v24036)
  t548 = (v24051 >> 0x3c)
  t549 = (v24060 >> 0x20)
  t550 = (v24062 >> (zext<64>(extract<7:0>(v24053)) & 0x3f))
  t551 = (v24076 ^ v24029)
  t552 = (v24069 ^ v24047)
  t553 = (v24085 * v24036)
  t554 = (v24092 ^ v23974)
  t555 = (v24103 ^ v24096)
  t556 = (v23963 ^ v23974)
  t557 = (v24176 + v24158)
  t558 = (v24105 | v24078)
  t559 = concat(0x0, ((v24198 == 1) ? 0x1 : 0x0))
  t560 = (v23074 ^ v24202)
  t561 = (v24204 * v24202)
  t562 = (v24215 >> 0x3c)
  t563 = (v24224 >> 0x20)
  t564 = (v24226 >> (zext<64>(extract<7:0>(v24217)) & 0x3f))
  t565 = (v24233 ^ v24211)
  t566 = (v24240 * v24202)
  t567 = (v24247 ^ v23974)
  t568 = concat(0x0, ((v24266 == 1) ? 0x1 : 0x0))
  t569 = zext<?>(v24289)
  t570 = (v24178 * v24297)
  t571 = (v24534 - v24495)
  t572 = (v24536 + 0x20dde)
  t573 = extract<63:56>(v2059)
  t574 = extract<55:48>(v2059)
  t575 = extract<47:40>(v2059)
  t576 = extract<39:32>(v2059)
  t577 = extract<31:24>(v2059)
  t578 = extract<23:16>(v2059)
  t579 = extract<15:8>(v2059)
  t580 = extract<63:56>(v2050)
  t581 = extract<55:48>(v2050)
  t582 = extract<47:40>(v2050)
  t583 = extract<39:32>(v2050)
  t584 = extract<31:24>(v2050)
  t585 = extract<23:16>(v2050)
  t586 = extract<15:8>(v2050)
  t587 = extract<63:56>(v2056)
  t588 = extract<55:48>(v2056)
  t589 = extract<47:40>(v2056)
  t590 = extract<39:32>(v2056)
  t591 = extract<31:24>(v2056)
  t592 = extract<23:16>(v2056)
  t593 = extract<15:8>(v2056)
  t594 = extract<63:56>(v2048)
  t595 = extract<55:48>(v2048)
  t596 = extract<47:40>(v2048)
  t597 = extract<39:32>(v2048)
  t598 = extract<31:24>(v2048)
  t599 = extract<23:16>(v2048)
  t600 = extract<15:8>(v2048)
  t601 = extract<63:56>(v2049)
  t602 = extract<55:48>(v2049)
  t603 = extract<47:40>(v2049)
  t604 = extract<39:32>(v2049)
  t605 = extract<31:24>(v2049)
  t606 = extract<23:16>(v2049)
  t607 = extract<15:8>(v2049)
  t608 = extract<63:56>(v2055)
  t609 = extract<55:48>(v2055)
  t610 = extract<47:40>(v2055)
  t611 = extract<39:32>(v2055)
  t612 = extract<31:24>(v2055)
  t613 = extract<23:16>(v2055)
  t614 = extract<15:8>(v2055)
  t615 = extract<63:56>(v2054)
  t616 = extract<55:48>(v2054)
  t617 = extract<47:40>(v2054)
  t618 = extract<39:32>(v2054)
  t619 = extract<31:24>(v2054)
  t620 = extract<23:16>(v2054)
  t621 = extract<15:8>(v2054)
  t622 = extract<63:56>(v2051)
  t623 = extract<55:48>(v2051)
  t624 = extract<47:40>(v2051)
  t625 = extract<39:32>(v2051)
  t626 = extract<31:24>(v2051)
  t627 = extract<23:16>(v2051)
  t628 = extract<15:8>(v2051)
  t629 = extract<63:56>(v2247)
  t630 = extract<55:48>(v2247)
  t631 = extract<47:40>(v2247)
  t632 = extract<39:32>(v2247)
  t633 = extract<31:24>(v2247)
  t634 = extract<23:16>(v2247)
  t635 = extract<15:8>(v2247)
  t636 = extract<63:56>(v2058)
  t637 = extract<55:48>(v2058)
  t638 = extract<47:40>(v2058)
  t639 = extract<39:32>(v2058)
  t640 = extract<31:24>(v2058)
  t641 = extract<23:16>(v2058)
  t642 = extract<15:8>(v2058)
  t643 = extract<63:56>(v2053)
  t644 = extract<55:48>(v2053)
  t645 = extract<47:40>(v2053)
  t646 = extract<39:32>(v2053)
  t647 = extract<31:24>(v2053)
  t648 = extract<23:16>(v2053)
  t649 = extract<15:8>(v2053)
  t650 = extract<63:56>(v2057)
  t651 = extract<55:48>(v2057)
  t652 = extract<47:40>(v2057)
  t653 = extract<39:32>(v2057)
  t654 = extract<31:24>(v2057)
  t655 = extract<23:16>(v2057)
  t656 = extract<15:8>(v2057)
  t657 = extract<63:56>(v2807)
  t658 = extract<55:48>(v2807)
  t659 = extract<47:40>(v2807)
  t660 = extract<39:32>(v2807)
  t661 = extract<31:24>(v2807)
  t662 = extract<23:16>(v2807)
  t663 = extract<15:8>(v2807)
  t664 = extract<63:56>(v2820)
  t665 = extract<55:48>(v2820)
  t666 = extract<47:40>(v2820)
  t667 = extract<39:32>(v2820)
  t668 = extract<31:24>(v2820)
  t669 = extract<23:16>(v2820)
  t670 = extract<15:8>(v2820)
  t671 = extract<63:56>(v2953)
  t672 = extract<55:48>(v2953)
  t673 = extract<47:40>(v2953)
  t674 = extract<39:32>(v2953)
  t675 = extract<31:24>(v2953)
  t676 = extract<23:16>(v2953)
  t677 = extract<15:8>(v2953)
  t678 = extract<63:56>(v2970)
  t679 = extract<55:48>(v2970)
  t680 = extract<47:40>(v2970)
  t681 = extract<39:32>(v2970)
  t682 = extract<31:24>(v2970)
  t683 = extract<23:16>(v2970)
  t684 = extract<15:8>(v2970)
  t685 = extract<63:56>(v2983)
  t686 = extract<55:48>(v2983)
  t687 = extract<47:40>(v2983)
  t688 = extract<39:32>(v2983)
  t689 = extract<31:24>(v2983)
  t690 = extract<23:16>(v2983)
  t691 = extract<15:8>(v2983)
  t692 = extract<63:56>(v2996)
  t693 = extract<55:48>(v2996)
  t694 = extract<47:40>(v2996)
  t695 = extract<39:32>(v2996)
  t696 = extract<31:24>(v2996)
  t697 = extract<23:16>(v2996)
  t698 = extract<15:8>(v2996)
  t699 = extract<63:56>(v3009)
  t700 = extract<55:48>(v3009)
  t701 = extract<47:40>(v3009)
  t702 = extract<39:32>(v3009)
  t703 = extract<31:24>(v3009)
  t704 = extract<23:16>(v3009)
  t705 = extract<15:8>(v3009)
  t706 = extract<63:56>(v3035)
  t707 = extract<55:48>(v3035)
  t708 = extract<47:40>(v3035)
  t709 = extract<39:32>(v3035)
  t710 = extract<31:24>(v3035)
  t711 = extract<23:16>(v3035)
  t712 = extract<15:8>(v3035)
  t713 = extract<63:56>(v3048)
  t714 = extract<55:48>(v3048)
  t715 = extract<47:40>(v3048)
  t716 = extract<39:32>(v3048)
  t717 = extract<31:24>(v3048)
  t718 = extract<23:16>(v3048)
  t719 = extract<15:8>(v3048)
  t720 = extract<63:56>(v3100)
  t721 = extract<55:48>(v3100)
  t722 = extract<47:40>(v3100)
  t723 = extract<39:32>(v3100)
  t724 = extract<31:24>(v3100)
  t725 = extract<23:16>(v3100)
  t726 = extract<15:8>(v3100)
  t727 = extract<31:0>(v4224)
  t728 = (v4226 & 0xfffffff)
  t729 = extract<31:0>((0x8 + v4224))
  t730 = (v4237 & 0xfffffff)
  t731 = extract<31:0>(v4252)
  t732 = (v4259 & 0xfffffff)
  t733 = (v4242 - v4229)
  t734 = (extract<31:0>(v4252) + zext<?>(v4272))
  t735 = (v4278 & 0xfffffff)
  t736 = (v4303 - v4262)
  t737 = (extract<7:0>(v4313) + zext<?>(v4322))
  t738 = zext<?>(v4336)
  t739 = (v4380 & 0x1ffffff)
  t740 = (v4237 & 0x1ffffff)
  t741 = extract<31:0>(v4401)
  t742 = (v4408 & 0x1ffffff)
  t743 = (v4391 - v4383)
  t744 = (extract<31:0>(v4401) + zext<?>(v4421))
  t745 = (0x1ffffff & v4427)
  t746 = (v4436 - v4411)
  t747 = (extract<15:0>(v4460) + zext<?>(v4469))
  t748 = zext<?>(v4492)
  t749 = extract<63:56>(v4562)
  t750 = extract<55:48>(v4562)
  t751 = extract<47:40>(v4562)
  t752 = extract<39:32>(v4562)
  t753 = extract<31:24>(v4562)
  t754 = extract<23:16>(v4562)
  t755 = extract<15:8>(v4562)
  t756 = extract<63:56>(v5289)
  t757 = extract<55:48>(v5289)
  t758 = extract<47:40>(v5289)
  t759 = extract<39:32>(v5289)
  t760 = extract<31:24>(v5289)
  t761 = extract<23:16>(v5289)
  t762 = extract<15:8>(v5289)
  t763 = extract<63:56>(v5308)
  t764 = extract<55:48>(v5308)
  t765 = extract<47:40>(v5308)
  t766 = extract<39:32>(v5308)
  t767 = extract<31:24>(v5308)
  t768 = extract<23:16>(v5308)
  t769 = extract<15:8>(v5308)
  t770 = (v5401 - v5408)
  t771 = (extract<31:0>(v5437) & extract<31:0>(v5350))
  t772 = extract<63:56>(v5440)
  t773 = extract<55:48>(v5440)
  t774 = extract<47:40>(v5440)
  t775 = extract<39:32>(v5440)
  t776 = extract<31:24>(v5439)
  t777 = extract<23:16>(v5439)
  t778 = extract<15:8>(v5439)
  t779 = extract<63:56>(v5941)
  t780 = extract<55:48>(v5941)
  t781 = extract<47:40>(v5941)
  t782 = extract<39:32>(v5941)
  t783 = extract<31:24>(v5941)
  t784 = extract<23:16>(v5941)
  t785 = extract<15:8>(v5941)
  t786 = extract<63:56>(v6179)
  t787 = extract<55:48>(v6179)
  t788 = extract<47:40>(v6179)
  t789 = extract<39:32>(v6179)
  t790 = extract<31:24>(v6179)
  t791 = extract<23:16>(v6179)
  t792 = extract<15:8>(v6179)
  t793 = extract<63:56>(v6702)
  t794 = extract<55:48>(v6702)
  t795 = extract<47:40>(v6702)
  t796 = extract<39:32>(v6702)
  t797 = extract<31:24>(v6702)
  t798 = extract<23:16>(v6702)
  t799 = extract<15:8>(v6702)
  t800 = extract<63:56>(v6910)
  t801 = extract<55:48>(v6910)
  t802 = extract<47:40>(v6910)
  t803 = extract<39:32>(v6910)
  t804 = extract<31:24>(v6910)
  t805 = extract<23:16>(v6910)
  t806 = extract<15:8>(v6910)
  t807 = extract<63:56>(v6980)
  t808 = extract<55:48>(v6980)
  t809 = extract<47:40>(v6980)
  t810 = extract<39:32>(v6980)
  t811 = extract<31:24>(v6980)
  t812 = extract<23:16>(v6980)
  t813 = extract<15:8>(v6980)
  t814 = extract<63:56>(v7083)
  t815 = extract<55:48>(v7083)
  t816 = extract<47:40>(v7083)
  t817 = extract<39:32>(v7083)
  t818 = extract<31:24>(v7083)
  t819 = extract<23:16>(v7083)
  t820 = extract<15:8>(v7083)
  t821 = extract<63:56>(v7240)
  t822 = extract<55:48>(v7240)
  t823 = extract<47:40>(v7240)
  t824 = extract<39:32>(v7240)
  t825 = extract<31:24>(v7240)
  t826 = extract<23:16>(v7240)
  t827 = extract<15:8>(v7240)
  t828 = extract<63:56>(v7275)
  t829 = extract<55:48>(v7275)
  t830 = extract<47:40>(v7275)
  t831 = extract<39:32>(v7275)
  t832 = extract<31:24>(v7275)
  t833 = extract<23:16>(v7275)
  t834 = extract<15:8>(v7275)
  t835 = extract<63:56>(v7319)
  t836 = extract<55:48>(v7319)
  t837 = extract<47:40>(v7319)
  t838 = extract<39:32>(v7319)
  t839 = extract<31:24>(v7319)
  t840 = extract<23:16>(v7319)
  t841 = extract<15:8>(v7319)
  t842 = extract<63:56>(v7397)
  t843 = extract<55:48>(v7397)
  t844 = extract<47:40>(v7397)
  t845 = extract<39:32>(v7397)
  t846 = extract<31:24>(v7397)
  t847 = extract<23:16>(v7397)
  t848 = extract<15:8>(v7397)
  t849 = extract<63:56>(v7423)
  t850 = extract<55:48>(v7423)
  t851 = extract<47:40>(v7423)
  t852 = extract<39:32>(v7423)
  t853 = extract<31:24>(v7423)
  t854 = extract<23:16>(v7423)
  t855 = extract<15:8>(v7423)
  t856 = extract<63:56>(v7896)
  t857 = extract<55:48>(v7896)
  t858 = extract<47:40>(v7896)
  t859 = extract<39:32>(v7896)
  t860 = extract<31:24>(v7896)
  t861 = extract<23:16>(v7896)
  t862 = extract<15:8>(v7896)
  t863 = extract<63:56>(v7967)
  t864 = extract<55:48>(v7967)
  t865 = extract<47:40>(v7967)
  t866 = extract<39:32>(v7967)
  t867 = extract<31:24>(v7967)
  t868 = extract<23:16>(v7967)
  t869 = extract<15:8>(v7967)
  t870 = extract<63:56>(v8284)
  t871 = extract<55:48>(v8284)
  t872 = extract<47:40>(v8284)
  t873 = extract<39:32>(v8284)
  t874 = extract<31:24>(v8284)
  t875 = extract<23:16>(v8284)
  t876 = extract<15:8>(v8284)
  t877 = extract<63:56>(v8288)
  t878 = extract<55:48>(v8288)
  t879 = extract<47:40>(v8288)
  t880 = extract<39:32>(v8288)
  t881 = extract<31:24>(v8288)
  t882 = extract<23:16>(v8288)
  t883 = extract<15:8>(v8288)
  t884 = extract<63:56>(v8308)
  t885 = extract<55:48>(v8308)
  t886 = extract<47:40>(v8308)
  t887 = extract<39:32>(v8308)
  t888 = extract<31:24>(v8308)
  t889 = extract<23:16>(v8308)
  t890 = extract<15:8>(v8308)
  t891 = extract<63:56>(v8304)
  t892 = extract<55:48>(v8304)
  t893 = extract<47:40>(v8304)
  t894 = extract<39:32>(v8304)
  t895 = extract<31:24>(v8304)
  t896 = extract<23:16>(v8304)
  t897 = extract<15:8>(v8304)
  t898 = extract<63:56>(v8262)
  t899 = extract<55:48>(v8262)
  t900 = extract<47:40>(v8262)
  t901 = extract<39:32>(v8262)
  t902 = extract<31:24>(v8262)
  t903 = extract<23:16>(v8262)
  t904 = extract<15:8>(v8262)
  t905 = extract<63:56>(v8318)
  t906 = extract<55:48>(v8318)
  t907 = extract<47:40>(v8318)
  t908 = extract<39:32>(v8318)
  t909 = extract<31:24>(v8318)
  t910 = extract<23:16>(v8318)
  t911 = extract<15:8>(v8318)
  t912 = extract<63:56>(v8296)
  t913 = extract<55:48>(v8296)
  t914 = extract<47:40>(v8296)
  t915 = extract<39:32>(v8296)
  t916 = extract<31:24>(v8296)
  t917 = extract<23:16>(v8296)
  t918 = extract<15:8>(v8296)
  t919 = extract<63:56>(v8508)
  t920 = extract<55:48>(v8508)
  t921 = extract<47:40>(v8508)
  t922 = extract<39:32>(v8508)
  t923 = extract<31:24>(v8508)
  t924 = extract<23:16>(v8508)
  t925 = extract<15:8>(v8508)
  t926 = extract<63:56>(v8478)
  t927 = extract<55:48>(v8478)
  t928 = extract<47:40>(v8478)
  t929 = extract<39:32>(v8478)
  t930 = extract<31:24>(v8478)
  t931 = extract<23:16>(v8478)
  t932 = extract<15:8>(v8478)
  t933 = extract<63:56>(v8502)
  t934 = extract<55:48>(v8502)
  t935 = extract<47:40>(v8502)
  t936 = extract<39:32>(v8502)
  t937 = extract<31:24>(v8502)
  t938 = extract<23:16>(v8502)
  t939 = extract<15:8>(v8502)
  t940 = extract<63:56>(v8471)
  t941 = extract<55:48>(v8471)
  t942 = extract<47:40>(v8471)
  t943 = extract<39:32>(v8471)
  t944 = extract<31:24>(v8471)
  t945 = extract<23:16>(v8471)
  t946 = extract<15:8>(v8471)
  t947 = extract<63:56>(v8523)
  t948 = extract<55:48>(v8523)
  t949 = extract<47:40>(v8523)
  t950 = extract<39:32>(v8523)
  t951 = extract<31:24>(v8523)
  t952 = extract<23:16>(v8523)
  t953 = extract<15:8>(v8523)
  t954 = extract<63:56>(v8520)
  t955 = extract<55:48>(v8520)
  t956 = extract<47:40>(v8520)
  t957 = extract<39:32>(v8520)
  t958 = extract<31:24>(v8520)
  t959 = extract<23:16>(v8520)
  t960 = extract<15:8>(v8520)
  t961 = extract<63:56>(v8290)
  t962 = extract<55:48>(v8290)
  t963 = extract<47:40>(v8290)
  t964 = extract<39:32>(v8290)
  t965 = extract<31:24>(v8290)
  t966 = extract<23:16>(v8290)
  t967 = extract<15:8>(v8290)
  t968 = extract<63:56>(v8715)
  t969 = extract<55:48>(v8715)
  t970 = extract<47:40>(v8715)
  t971 = extract<39:32>(v8715)
  t972 = extract<31:24>(v8715)
  t973 = extract<23:16>(v8715)
  t974 = extract<15:8>(v8715)
  t975 = extract<63:56>(v8511)
  t976 = extract<55:48>(v8511)
  t977 = extract<47:40>(v8511)
  t978 = extract<39:32>(v8511)
  t979 = extract<31:24>(v8511)
  t980 = extract<23:16>(v8511)
  t981 = extract<15:8>(v8511)
  t982 = extract<63:56>(v8517)
  t983 = extract<55:48>(v8517)
  t984 = extract<47:40>(v8517)
  t985 = extract<39:32>(v8517)
  t986 = extract<31:24>(v8517)
  t987 = extract<23:16>(v8517)
  t988 = extract<15:8>(v8517)
  t989 = extract<63:56>(v8505)
  t990 = extract<55:48>(v8505)
  t991 = extract<47:40>(v8505)
  t992 = extract<39:32>(v8505)
  t993 = extract<31:24>(v8505)
  t994 = extract<23:16>(v8505)
  t995 = extract<15:8>(v8505)
  t996 = (v9826 - v9817)
  t997 = (extract<31:0>(v9835) + zext<?>(v9844))
  t998 = extract<31:0>(v9811)
  t999 = (v10108 & 0x1fffff)
  t1000 = extract<31:0>((0x8 + v9811))
  t1001 = (v10119 & 0x1fffff)
  t1002 = extract<31:0>(v10134)
  t1003 = (v10141 & 0x1fffff)
  t1004 = (v10124 - v10111)
  t1005 = (extract<31:0>(v10134) + zext<?>(v10154))
  t1006 = (v10160 & 0x1fffff)
  t1007 = extract<31:0>(v10195)
  t1008 = (v10202 & 0x1fffff)
  t1009 = (v10185 - v10144)
  t1010 = (extract<31:0>(v10195) + zext<?>(v10215))
  t1011 = (v10221 & 0x1fffff)
  t1012 = (v10205 - v10255)
  t1013 = ((((~(v10274) & ~(v10278)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10265))
  t1014 = zext<?>(v10289)
  t1015 = (v10323 - v10316)
  t1016 = (extract<31:0>(v10330) + zext<?>(v10339))
  t1017 = extract<31:0>(v10312)
  t1018 = (v10435 & 0x3fffffff)
  t1019 = (v10119 & 0x3fffffff)
  t1020 = extract<63:56>(v10312)
  t1021 = extract<55:48>(v10312)
  t1022 = extract<47:40>(v10312)
  t1023 = extract<39:32>(v10312)
  t1024 = extract<31:24>(v10312)
  t1025 = extract<23:16>(v10312)
  t1026 = extract<15:8>(v10312)
  t1027 = extract<31:0>(v10467)
  t1028 = (v10474 & 0x3fffffff)
  t1029 = (v10446 - v10438)
  t1030 = (extract<31:0>(v10467) + zext<?>(v10487))
  t1031 = (0x3fffffff & v10493)
  t1032 = (v10502 - v10477)
  t1033 = extract<63:56>(v10554)
  t1034 = extract<55:48>(v10554)
  t1035 = extract<47:40>(v10554)
  t1036 = extract<39:32>(v10554)
  t1037 = extract<31:24>(v10554)
  t1038 = extract<23:16>(v10554)
  t1039 = extract<15:8>(v10554)
  t1040 = extract<63:56>(v10567)
  t1041 = extract<55:48>(v10567)
  t1042 = extract<47:40>(v10567)
  t1043 = extract<39:32>(v10567)
  t1044 = extract<31:24>(v10567)
  t1045 = extract<23:16>(v10567)
  t1046 = extract<15:8>(v10567)
  t1047 = extract<63:56>(v10593)
  t1048 = extract<55:48>(v10593)
  t1049 = extract<47:40>(v10593)
  t1050 = extract<39:32>(v10593)
  t1051 = extract<31:24>(v10593)
  t1052 = extract<23:16>(v10593)
  t1053 = extract<15:8>(v10593)
  t1054 = extract<63:56>(v10606)
  t1055 = extract<55:48>(v10606)
  t1056 = extract<47:40>(v10606)
  t1057 = extract<39:32>(v10606)
  t1058 = extract<31:24>(v10606)
  t1059 = extract<23:16>(v10606)
  t1060 = extract<15:8>(v10606)
  t1061 = extract<63:56>(v10619)
  t1062 = extract<55:48>(v10619)
  t1063 = extract<47:40>(v10619)
  t1064 = extract<39:32>(v10619)
  t1065 = extract<31:24>(v10619)
  t1066 = extract<23:16>(v10619)
  t1067 = extract<15:8>(v10619)
  t1068 = extract<63:56>(v10645)
  t1069 = extract<55:48>(v10645)
  t1070 = extract<47:40>(v10645)
  t1071 = extract<39:32>(v10645)
  t1072 = extract<31:24>(v10645)
  t1073 = extract<23:16>(v10645)
  t1074 = extract<15:8>(v10645)
  t1075 = (extract<7:0>(v10526) + zext<?>(v10535))
  t1076 = zext<?>(v10694)
  t1077 = extract<63:56>(v10721)
  t1078 = extract<55:48>(v10721)
  t1079 = extract<47:40>(v10721)
  t1080 = extract<39:32>(v10721)
  t1081 = extract<31:24>(v10721)
  t1082 = extract<23:16>(v10721)
  t1083 = extract<15:8>(v10721)
  t1084 = extract<63:56>(v13318)
  t1085 = extract<55:48>(v13318)
  t1086 = extract<47:40>(v13318)
  t1087 = extract<39:32>(v13318)
  t1088 = extract<31:24>(v13318)
  t1089 = extract<23:16>(v13318)
  t1090 = extract<15:8>(v13318)
  t1091 = extract<63:56>(v13443)
  t1092 = extract<55:48>(v13443)
  t1093 = extract<47:40>(v13443)
  t1094 = extract<39:32>(v13443)
  t1095 = extract<31:24>(v13443)
  t1096 = extract<23:16>(v13443)
  t1097 = extract<15:8>(v13443)
  t1098 = extract<63:56>(v13822)
  t1099 = extract<55:48>(v13822)
  t1100 = extract<47:40>(v13822)
  t1101 = extract<39:32>(v13822)
  t1102 = extract<31:24>(v13822)
  t1103 = extract<23:16>(v13822)
  t1104 = extract<15:8>(v13822)
  t1105 = extract<63:56>(v14085)
  t1106 = extract<55:48>(v14085)
  t1107 = extract<47:40>(v14085)
  t1108 = extract<39:32>(v14085)
  t1109 = extract<31:24>(v14085)
  t1110 = extract<23:16>(v14085)
  t1111 = extract<15:8>(v14085)
  t1112 = extract<63:56>(v14089)
  t1113 = extract<55:48>(v14089)
  t1114 = extract<47:40>(v14089)
  t1115 = extract<39:32>(v14089)
  t1116 = extract<31:24>(v14089)
  t1117 = extract<23:16>(v14089)
  t1118 = extract<15:8>(v14089)
  t1119 = extract<63:56>(v14109)
  t1120 = extract<55:48>(v14109)
  t1121 = extract<47:40>(v14109)
  t1122 = extract<39:32>(v14109)
  t1123 = extract<31:24>(v14109)
  t1124 = extract<23:16>(v14109)
  t1125 = extract<15:8>(v14109)
  t1126 = extract<63:56>(v14105)
  t1127 = extract<55:48>(v14105)
  t1128 = extract<47:40>(v14105)
  t1129 = extract<39:32>(v14105)
  t1130 = extract<31:24>(v14105)
  t1131 = extract<23:16>(v14105)
  t1132 = extract<15:8>(v14105)
  t1133 = extract<63:56>(v14063)
  t1134 = extract<55:48>(v14063)
  t1135 = extract<47:40>(v14063)
  t1136 = extract<39:32>(v14063)
  t1137 = extract<31:24>(v14063)
  t1138 = extract<23:16>(v14063)
  t1139 = extract<15:8>(v14063)
  t1140 = extract<63:56>(v14119)
  t1141 = extract<55:48>(v14119)
  t1142 = extract<47:40>(v14119)
  t1143 = extract<39:32>(v14119)
  t1144 = extract<31:24>(v14119)
  t1145 = extract<23:16>(v14119)
  t1146 = extract<15:8>(v14119)
  t1147 = extract<63:56>(v14097)
  t1148 = extract<55:48>(v14097)
  t1149 = extract<47:40>(v14097)
  t1150 = extract<39:32>(v14097)
  t1151 = extract<31:24>(v14097)
  t1152 = extract<23:16>(v14097)
  t1153 = extract<15:8>(v14097)
  t1154 = extract<63:56>(v14309)
  t1155 = extract<55:48>(v14309)
  t1156 = extract<47:40>(v14309)
  t1157 = extract<39:32>(v14309)
  t1158 = extract<31:24>(v14309)
  t1159 = extract<23:16>(v14309)
  t1160 = extract<15:8>(v14309)
  t1161 = extract<63:56>(v14279)
  t1162 = extract<55:48>(v14279)
  t1163 = extract<47:40>(v14279)
  t1164 = extract<39:32>(v14279)
  t1165 = extract<31:24>(v14279)
  t1166 = extract<23:16>(v14279)
  t1167 = extract<15:8>(v14279)
  t1168 = extract<63:56>(v14303)
  t1169 = extract<55:48>(v14303)
  t1170 = extract<47:40>(v14303)
  t1171 = extract<39:32>(v14303)
  t1172 = extract<31:24>(v14303)
  t1173 = extract<23:16>(v14303)
  t1174 = extract<15:8>(v14303)
  t1175 = extract<63:56>(v14272)
  t1176 = extract<55:48>(v14272)
  t1177 = extract<47:40>(v14272)
  t1178 = extract<39:32>(v14272)
  t1179 = extract<31:24>(v14272)
  t1180 = extract<23:16>(v14272)
  t1181 = extract<15:8>(v14272)
  t1182 = extract<63:56>(v14324)
  t1183 = extract<55:48>(v14324)
  t1184 = extract<47:40>(v14324)
  t1185 = extract<39:32>(v14324)
  t1186 = extract<31:24>(v14324)
  t1187 = extract<23:16>(v14324)
  t1188 = extract<15:8>(v14324)
  t1189 = extract<63:56>(v14321)
  t1190 = extract<55:48>(v14321)
  t1191 = extract<47:40>(v14321)
  t1192 = extract<39:32>(v14321)
  t1193 = extract<31:24>(v14321)
  t1194 = extract<23:16>(v14321)
  t1195 = extract<15:8>(v14321)
  t1196 = extract<63:56>(v14091)
  t1197 = extract<55:48>(v14091)
  t1198 = extract<47:40>(v14091)
  t1199 = extract<39:32>(v14091)
  t1200 = extract<31:24>(v14091)
  t1201 = extract<23:16>(v14091)
  t1202 = extract<15:8>(v14091)
  t1203 = extract<63:56>(v14516)
  t1204 = extract<55:48>(v14516)
  t1205 = extract<47:40>(v14516)
  t1206 = extract<39:32>(v14516)
  t1207 = extract<31:24>(v14516)
  t1208 = extract<23:16>(v14516)
  t1209 = extract<15:8>(v14516)
  t1210 = extract<63:56>(v14312)
  t1211 = extract<55:48>(v14312)
  t1212 = extract<47:40>(v14312)
  t1213 = extract<39:32>(v14312)
  t1214 = extract<31:24>(v14312)
  t1215 = extract<23:16>(v14312)
  t1216 = extract<15:8>(v14312)
  t1217 = extract<63:56>(v14318)
  t1218 = extract<55:48>(v14318)
  t1219 = extract<47:40>(v14318)
  t1220 = extract<39:32>(v14318)
  t1221 = extract<31:24>(v14318)
  t1222 = extract<23:16>(v14318)
  t1223 = extract<15:8>(v14318)
  t1224 = extract<63:56>(v14306)
  t1225 = extract<55:48>(v14306)
  t1226 = extract<47:40>(v14306)
  t1227 = extract<39:32>(v14306)
  t1228 = extract<31:24>(v14306)
  t1229 = extract<23:16>(v14306)
  t1230 = extract<15:8>(v14306)
  t1231 = extract<63:56>(v15076)
  t1232 = extract<55:48>(v15076)
  t1233 = extract<47:40>(v15076)
  t1234 = extract<39:32>(v15076)
  t1235 = extract<31:24>(v15076)
  t1236 = extract<23:16>(v15076)
  t1237 = extract<15:8>(v15076)
  t1238 = extract<63:56>(v15089)
  t1239 = extract<55:48>(v15089)
  t1240 = extract<47:40>(v15089)
  t1241 = extract<39:32>(v15089)
  t1242 = extract<31:24>(v15089)
  t1243 = extract<23:16>(v15089)
  t1244 = extract<15:8>(v15089)
  t1245 = extract<63:56>(v15102)
  t1246 = extract<55:48>(v15102)
  t1247 = extract<47:40>(v15102)
  t1248 = extract<39:32>(v15102)
  t1249 = extract<31:24>(v15102)
  t1250 = extract<23:16>(v15102)
  t1251 = extract<15:8>(v15102)
  t1252 = extract<63:56>(v15304)
  t1253 = extract<55:48>(v15304)
  t1254 = extract<47:40>(v15304)
  t1255 = extract<39:32>(v15304)
  t1256 = extract<31:24>(v15304)
  t1257 = extract<23:16>(v15304)
  t1258 = extract<15:8>(v15304)
  t1259 = extract<63:56>(v15317)
  t1260 = extract<55:48>(v15317)
  t1261 = extract<47:40>(v15317)
  t1262 = extract<39:32>(v15317)
  t1263 = extract<31:24>(v15317)
  t1264 = extract<23:16>(v15317)
  t1265 = extract<15:8>(v15317)
  t1266 = extract<63:56>(v15330)
  t1267 = extract<55:48>(v15330)
  t1268 = extract<47:40>(v15330)
  t1269 = extract<39:32>(v15330)
  t1270 = extract<31:24>(v15330)
  t1271 = extract<23:16>(v15330)
  t1272 = extract<15:8>(v15330)
  t1273 = extract<63:56>(v15343)
  t1274 = extract<55:48>(v15343)
  t1275 = extract<47:40>(v15343)
  t1276 = extract<39:32>(v15343)
  t1277 = extract<31:24>(v15343)
  t1278 = extract<23:16>(v15343)
  t1279 = extract<15:8>(v15343)
  t1280 = extract<63:56>(v15369)
  t1281 = extract<55:48>(v15369)
  t1282 = extract<47:40>(v15369)
  t1283 = extract<39:32>(v15369)
  t1284 = extract<31:24>(v15369)
  t1285 = extract<23:16>(v15369)
  t1286 = extract<15:8>(v15369)
  t1287 = extract<63:56>(v15382)
  t1288 = extract<55:48>(v15382)
  t1289 = extract<47:40>(v15382)
  t1290 = extract<39:32>(v15382)
  t1291 = extract<31:24>(v15382)
  t1292 = extract<23:16>(v15382)
  t1293 = extract<15:8>(v15382)
  t1294 = extract<63:56>(v15408)
  t1295 = extract<55:48>(v15408)
  t1296 = extract<47:40>(v15408)
  t1297 = extract<39:32>(v15408)
  t1298 = extract<31:24>(v15408)
  t1299 = extract<23:16>(v15408)
  t1300 = extract<15:8>(v15408)
  t1301 = extract<31:0>(v15423)
  t1302 = -(v15748)
  t1303 = (v15751 & 0x1ffffff)
  t1304 = (extract<31:0>(v15741) + extract<31:0>(v15777))
  t1305 = -(v15779)
  t1306 = (v15790 & 0x1ffffff)
  t1307 = (0x10 - extract<31:0>(v15423))
  t1308 = (v15809 & 0x1ffffff)
  t1309 = (v15818 - v15769)
  t1310 = (v15779 - zext<?>(v15828))
  t1311 = -(v15834)
  t1312 = (v15843 & 0x1ffffff)
  t1313 = (extract<31:0>(v15883) & extract<31:0>(v15777))
  t1314 = (v15885 | extract<31:0>(v15881))
  t1315 = (v15893 + extract<31:0>(v15732))
  t1316 = (v15852 - v15799)
  t1317 = -(extract<31:0>(v15918))
  t1318 = (v15926 >> 0xd)
  t1319 = (v15935 & 0x1)
  t1320 = extract<31:0>(v15951)
  t1321 = (((0x54 ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0))) & extract<7:0>(v15951)) ^ ((((extract<7:0>(v15951) & extract<7:0>(v15943)) ^ extract<7:0>(v15943)) ^ 0x1) & ((v15726 == 0) ? 0x1 : 0x0)))
  t1322 = zext<?>(v16044)
  t1323 = extract<63:56>(v16046)
  t1324 = extract<55:48>(v16046)
  t1325 = extract<47:40>(v16046)
  t1326 = extract<39:32>(v16046)
  t1327 = extract<31:24>(v16045)
  t1328 = extract<23:16>(v16045)
  t1329 = extract<15:8>(v16045)
  t1330 = extract<63:56>(v16101)
  t1331 = extract<55:48>(v16101)
  t1332 = extract<47:40>(v16101)
  t1333 = extract<39:32>(v16101)
  t1334 = extract<31:24>(v16101)
  t1335 = extract<23:16>(v16101)
  t1336 = extract<15:8>(v16101)
  t1337 = extract<31:0>((0x8 + v16495))
  t1338 = (0x1ffffff & v16497)
  t1339 = (v16500 - 0x8)
  t1340 = (extract<31:0>(v16512) + extract<31:0>(v16534))
  t1341 = (v16536 & 0x1ffffff)
  t1342 = (extract<31:0>(v16584) & extract<31:0>(v16534))
  t1343 = (v16586 + extract<31:0>(v16563))
  t1344 = extract<31:0>(v16510)
  t1345 = (v16628 & 0x7fffffff)
  t1346 = (v16497 & 0x7fffffff)
  t1347 = extract<31:0>(v16649)
  t1348 = (v16656 & 0x7fffffff)
  t1349 = (v16639 - v16631)
  t1350 = (extract<31:0>(v16649) + zext<?>(v16669))
  t1351 = (0x7fffffff & v16675)
  t1352 = (v16684 - v16659)
  t1353 = (extract<7:0>(v16708) + zext<?>(v16717))
  t1354 = zext<?>(v16740)
  t1355 = extract<63:56>(v16814)
  t1356 = extract<55:48>(v16814)
  t1357 = extract<47:40>(v16814)
  t1358 = extract<39:32>(v16814)
  t1359 = extract<31:24>(v16814)
  t1360 = extract<23:16>(v16814)
  t1361 = extract<15:8>(v16814)
  t1362 = extract<31:0>(v16910)
  t1363 = extract<31:0>(v17234)
  t1364 = extract<31:0>(v17280)
  t1365 = ((((0x54 ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) & extract<7:0>(v17280)) ^ (((v17579 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v17280) & extract<7:0>(v17271)) ^ extract<7:0>(v17271))))) | (((0x54 ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))) & extract<7:0>(v16910)) ^ (((v17210 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16910) & extract<7:0>(v16901)) ^ extract<7:0>(v16901))))))
  t1366 = zext<?>(v17624)
  t1367 = (v16044 | 0x1)
  t1368 = zext<?>(v18234)
  t1369 = extract<63:56>(v18028)
  t1370 = extract<55:48>(v18028)
  t1371 = extract<47:40>(v18028)
  t1372 = extract<39:32>(v18028)
  t1373 = extract<31:24>(v18028)
  t1374 = extract<23:16>(v18028)
  t1375 = extract<15:8>(v18028)
  t1376 = extract<63:56>(v19098)
  t1377 = extract<55:48>(v19098)
  t1378 = extract<47:40>(v19098)
  t1379 = extract<39:32>(v19098)
  t1380 = extract<31:24>(v19098)
  t1381 = extract<23:16>(v19098)
  t1382 = extract<15:8>(v19098)
  t1383 = (extract<31:0>(v19301) & 0x8dbaac4d)
  t1384 = extract<63:56>(v19106)
  t1385 = extract<55:48>(v19106)
  t1386 = extract<47:40>(v19106)
  t1387 = extract<39:32>(v19106)
  t1388 = extract<31:24>(v19106)
  t1389 = extract<23:16>(v19106)
  t1390 = extract<15:8>(v19106)
  t1391 = extract<63:56>(v19393)
  t1392 = extract<55:48>(v19393)
  t1393 = extract<47:40>(v19393)
  t1394 = extract<39:32>(v19393)
  t1395 = extract<31:24>(v19393)
  t1396 = extract<23:16>(v19393)
  t1397 = extract<15:8>(v19393)
  t1398 = extract<63:56>(v19599)
  t1399 = extract<55:48>(v19599)
  t1400 = extract<47:40>(v19599)
  t1401 = extract<39:32>(v19599)
  t1402 = extract<31:24>(v19599)
  t1403 = extract<23:16>(v19599)
  t1404 = extract<15:8>(v19599)
  t1405 = extract<63:56>(v19895)
  t1406 = extract<55:48>(v19895)
  t1407 = extract<47:40>(v19895)
  t1408 = extract<39:32>(v19895)
  t1409 = extract<31:24>(v19895)
  t1410 = extract<23:16>(v19895)
  t1411 = extract<15:8>(v19895)
  t1412 = extract<63:56>(v20058)
  t1413 = extract<55:48>(v20058)
  t1414 = extract<47:40>(v20058)
  t1415 = extract<39:32>(v20058)
  t1416 = extract<31:24>(v20058)
  t1417 = extract<23:16>(v20058)
  t1418 = extract<15:8>(v20058)
  t1419 = extract<63:56>(v20215)
  t1420 = extract<55:48>(v20215)
  t1421 = extract<47:40>(v20215)
  t1422 = extract<39:32>(v20215)
  t1423 = extract<31:24>(v20215)
  t1424 = extract<23:16>(v20215)
  t1425 = extract<15:8>(v20215)
  t1426 = extract<63:56>(v20427)
  t1427 = extract<55:48>(v20427)
  t1428 = extract<47:40>(v20427)
  t1429 = extract<39:32>(v20427)
  t1430 = extract<31:24>(v20427)
  t1431 = extract<23:16>(v20427)
  t1432 = extract<15:8>(v20427)
  t1433 = extract<63:56>(v20666)
  t1434 = extract<55:48>(v20666)
  t1435 = extract<47:40>(v20666)
  t1436 = extract<39:32>(v20666)
  t1437 = extract<31:24>(v20666)
  t1438 = extract<23:16>(v20666)
  t1439 = extract<15:8>(v20666)
  t1440 = extract<63:56>(v20670)
  t1441 = extract<55:48>(v20670)
  t1442 = extract<47:40>(v20670)
  t1443 = extract<39:32>(v20670)
  t1444 = extract<31:24>(v20670)
  t1445 = extract<23:16>(v20670)
  t1446 = extract<15:8>(v20670)
  t1447 = extract<63:56>(v20690)
  t1448 = extract<55:48>(v20690)
  t1449 = extract<47:40>(v20690)
  t1450 = extract<39:32>(v20690)
  t1451 = extract<31:24>(v20690)
  t1452 = extract<23:16>(v20690)
  t1453 = extract<15:8>(v20690)
  t1454 = extract<63:56>(v20686)
  t1455 = extract<55:48>(v20686)
  t1456 = extract<47:40>(v20686)
  t1457 = extract<39:32>(v20686)
  t1458 = extract<31:24>(v20686)
  t1459 = extract<23:16>(v20686)
  t1460 = extract<15:8>(v20686)
  t1461 = extract<63:56>(v20644)
  t1462 = extract<55:48>(v20644)
  t1463 = extract<47:40>(v20644)
  t1464 = extract<39:32>(v20644)
  t1465 = extract<31:24>(v20644)
  t1466 = extract<23:16>(v20644)
  t1467 = extract<15:8>(v20644)
  t1468 = extract<63:56>(v20700)
  t1469 = extract<55:48>(v20700)
  t1470 = extract<47:40>(v20700)
  t1471 = extract<39:32>(v20700)
  t1472 = extract<31:24>(v20700)
  t1473 = extract<23:16>(v20700)
  t1474 = extract<15:8>(v20700)
  t1475 = extract<63:56>(v20678)
  t1476 = extract<55:48>(v20678)
  t1477 = extract<47:40>(v20678)
  t1478 = extract<39:32>(v20678)
  t1479 = extract<31:24>(v20678)
  t1480 = extract<23:16>(v20678)
  t1481 = extract<15:8>(v20678)
  t1482 = extract<63:56>(v20890)
  t1483 = extract<55:48>(v20890)
  t1484 = extract<47:40>(v20890)
  t1485 = extract<39:32>(v20890)
  t1486 = extract<31:24>(v20890)
  t1487 = extract<23:16>(v20890)
  t1488 = extract<15:8>(v20890)
  t1489 = extract<63:56>(v20860)
  t1490 = extract<55:48>(v20860)
  t1491 = extract<47:40>(v20860)
  t1492 = extract<39:32>(v20860)
  t1493 = extract<31:24>(v20860)
  t1494 = extract<23:16>(v20860)
  t1495 = extract<15:8>(v20860)
  t1496 = extract<63:56>(v20884)
  t1497 = extract<55:48>(v20884)
  t1498 = extract<47:40>(v20884)
  t1499 = extract<39:32>(v20884)
  t1500 = extract<31:24>(v20884)
  t1501 = extract<23:16>(v20884)
  t1502 = extract<15:8>(v20884)
  t1503 = extract<63:56>(v20853)
  t1504 = extract<55:48>(v20853)
  t1505 = extract<47:40>(v20853)
  t1506 = extract<39:32>(v20853)
  t1507 = extract<31:24>(v20853)
  t1508 = extract<23:16>(v20853)
  t1509 = extract<15:8>(v20853)
  t1510 = extract<63:56>(v20905)
  t1511 = extract<55:48>(v20905)
  t1512 = extract<47:40>(v20905)
  t1513 = extract<39:32>(v20905)
  t1514 = extract<31:24>(v20905)
  t1515 = extract<23:16>(v20905)
  t1516 = extract<15:8>(v20905)
  t1517 = extract<63:56>(v20902)
  t1518 = extract<55:48>(v20902)
  t1519 = extract<47:40>(v20902)
  t1520 = extract<39:32>(v20902)
  t1521 = extract<31:24>(v20902)
  t1522 = extract<23:16>(v20902)
  t1523 = extract<15:8>(v20902)
  t1524 = extract<63:56>(v20672)
  t1525 = extract<55:48>(v20672)
  t1526 = extract<47:40>(v20672)
  t1527 = extract<39:32>(v20672)
  t1528 = extract<31:24>(v20672)
  t1529 = extract<23:16>(v20672)
  t1530 = extract<15:8>(v20672)
  t1531 = extract<63:56>(v21097)
  t1532 = extract<55:48>(v21097)
  t1533 = extract<47:40>(v21097)
  t1534 = extract<39:32>(v21097)
  t1535 = extract<31:24>(v21097)
  t1536 = extract<23:16>(v21097)
  t1537 = extract<15:8>(v21097)
  t1538 = extract<63:56>(v20893)
  t1539 = extract<55:48>(v20893)
  t1540 = extract<47:40>(v20893)
  t1541 = extract<39:32>(v20893)
  t1542 = extract<31:24>(v20893)
  t1543 = extract<23:16>(v20893)
  t1544 = extract<15:8>(v20893)
  t1545 = extract<63:56>(v20899)
  t1546 = extract<55:48>(v20899)
  t1547 = extract<47:40>(v20899)
  t1548 = extract<39:32>(v20899)
  t1549 = extract<31:24>(v20899)
  t1550 = extract<23:16>(v20899)
  t1551 = extract<15:8>(v20899)
  t1552 = extract<63:56>(v20887)
  t1553 = extract<55:48>(v20887)
  t1554 = extract<47:40>(v20887)
  t1555 = extract<39:32>(v20887)
  t1556 = extract<31:24>(v20887)
  t1557 = extract<23:16>(v20887)
  t1558 = extract<15:8>(v20887)
  t1559 = extract<63:56>(v21657)
  t1560 = extract<55:48>(v21657)
  t1561 = extract<47:40>(v21657)
  t1562 = extract<39:32>(v21657)
  t1563 = extract<31:24>(v21657)
  t1564 = extract<23:16>(v21657)
  t1565 = extract<15:8>(v21657)
  t1566 = extract<63:56>(v21670)
  t1567 = extract<55:48>(v21670)
  t1568 = extract<47:40>(v21670)
  t1569 = extract<39:32>(v21670)
  t1570 = extract<31:24>(v21670)
  t1571 = extract<23:16>(v21670)
  t1572 = extract<15:8>(v21670)
  t1573 = extract<63:56>(v21803)
  t1574 = extract<55:48>(v21803)
  t1575 = extract<47:40>(v21803)
  t1576 = extract<39:32>(v21803)
  t1577 = extract<31:24>(v21803)
  t1578 = extract<23:16>(v21803)
  t1579 = extract<15:8>(v21803)
  t1580 = extract<63:56>(v21833)
  t1581 = extract<55:48>(v21833)
  t1582 = extract<47:40>(v21833)
  t1583 = extract<39:32>(v21833)
  t1584 = extract<31:24>(v21833)
  t1585 = extract<23:16>(v21833)
  t1586 = extract<15:8>(v21833)
  t1587 = extract<63:56>(v21846)
  t1588 = extract<55:48>(v21846)
  t1589 = extract<47:40>(v21846)
  t1590 = extract<39:32>(v21846)
  t1591 = extract<31:24>(v21846)
  t1592 = extract<23:16>(v21846)
  t1593 = extract<15:8>(v21846)
  t1594 = extract<63:56>(v21859)
  t1595 = extract<55:48>(v21859)
  t1596 = extract<47:40>(v21859)
  t1597 = extract<39:32>(v21859)
  t1598 = extract<31:24>(v21859)
  t1599 = extract<23:16>(v21859)
  t1600 = extract<15:8>(v21859)
  t1601 = extract<63:56>(v21885)
  t1602 = extract<55:48>(v21885)
  t1603 = extract<47:40>(v21885)
  t1604 = extract<39:32>(v21885)
  t1605 = extract<31:24>(v21885)
  t1606 = extract<23:16>(v21885)
  t1607 = extract<15:8>(v21885)
  t1608 = extract<63:56>(v21898)
  t1609 = extract<55:48>(v21898)
  t1610 = extract<47:40>(v21898)
  t1611 = extract<39:32>(v21898)
  t1612 = extract<31:24>(v21898)
  t1613 = extract<23:16>(v21898)
  t1614 = extract<15:8>(v21898)
  t1615 = extract<63:56>(v21950)
  t1616 = extract<55:48>(v21950)
  t1617 = extract<47:40>(v21950)
  t1618 = extract<39:32>(v21950)
  t1619 = extract<31:24>(v21950)
  t1620 = extract<23:16>(v21950)
  t1621 = extract<15:8>(v21950)
  t1622 = extract<31:0>(v23074)
  t1623 = (v23076 & 0xfffffff)
  t1624 = extract<31:0>((0x8 + v23074))
  t1625 = (v23087 & 0xfffffff)
  t1626 = extract<31:0>(v23102)
  t1627 = (v23109 & 0xfffffff)
  t1628 = (v23092 - v23079)
  t1629 = (extract<31:0>(v23102) + zext<?>(v23122))
  t1630 = (v23128 & 0xfffffff)
  t1631 = (v23153 - v23112)
  t1632 = (extract<7:0>(v23163) + zext<?>(v23172))
  t1633 = zext<?>(v23186)
  t1634 = (v23230 & 0x1ffffff)
  t1635 = (v23087 & 0x1ffffff)
  t1636 = extract<31:0>(v23251)
  t1637 = (v23258 & 0x1ffffff)
  t1638 = (v23241 - v23233)
  t1639 = (extract<31:0>(v23251) + zext<?>(v23271))
  t1640 = (0x1ffffff & v23277)
  t1641 = (v23286 - v23261)
  t1642 = (extract<15:0>(v23310) + zext<?>(v23319))
  t1643 = zext<?>(v23342)
  t1644 = extract<63:56>(v23412)
  t1645 = extract<55:48>(v23412)
  t1646 = extract<47:40>(v23412)
  t1647 = extract<39:32>(v23412)
  t1648 = extract<31:24>(v23412)
  t1649 = extract<23:16>(v23412)
  t1650 = extract<15:8>(v23412)
  t1651 = extract<63:56>(v24158)
  t1652 = extract<55:48>(v24158)
  t1653 = extract<47:40>(v24158)
  t1654 = extract<39:32>(v24158)
  t1655 = extract<31:24>(v24158)
  t1656 = extract<23:16>(v24158)
  t1657 = extract<15:8>(v24158)
  t1658 = (v24251 - v24258)
  t1659 = (extract<31:0>(v24287) & extract<31:0>(v24200))
  t1660 = extract<63:56>(v24290)
  t1661 = extract<55:48>(v24290)
  t1662 = extract<47:40>(v24290)
  t1663 = extract<39:32>(v24290)
  t1664 = extract<31:24>(v24289)
  t1665 = extract<23:16>(v24289)
  t1666 = extract<15:8>(v24289)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180221741: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807eefd2: mov rbp, rsp
    rbp = v2770;

    // 0x1807eefdc: mov rcx, r12
    rcx = v2673;

    // 0x1807eefdf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807eefea: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807eeff3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807eefff: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807ef00b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1807ef013: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1807ef034: mov rax, rdi
    rax = v2846;

    // 0x1807ef037: mov r13, rdi
    r13 = v2846;

    // 0x1807ef051: mov r9, rax
    r9 = v2886;

    // 0x1807ef082: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1807ef091: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1807ef09f: mov rax, qword ptr [rcx + 0xb8]
    rax = v2054;

    // 0x1807ef0ad: mov rax, qword ptr [rcx + 0xc8]
    rax = v2051;

    // 0x1807ef0bb: mov rax, qword ptr [rcx + 0xf0]
    rax = v2247;

    // 0x1807ef0d7: mov rax, qword ptr [rcx + 0x120]
    rax = v2058;

    // 0x1807ef0e5: mov rax, qword ptr [rcx + 0x138]
    rax = v2053;

    // 0x1807ef10f: mov rax, qword ptr [rcx + 0x170]
    rax = v2411;

    // 0x1807ef11d: mov rax, qword ptr [rcx + 0x178]
    rax = v2057;

    // 0x1807ef179: mov rax, r9
    rax = v2911;

    // 0x1807ef1f1: mov rcx, r11
    rcx = v2869;

    // 0x1807ef1f7: mov rdi, rcx
    rdi = v3310;

    // 0x1807ef283: imul r13, r10
    r13 = v3330;

    // 0x1807ef2a7: mov r11, qword ptr [rbp - 0x38]
    r11 = v2846;

    // 0x1807ef2b5: add r15, rax
    r15 = v3512;

    // 0x1807ef2bf: mov rax, qword ptr [rsi + r13]
    rax = v2934;

    // 0x1807ef2ca: mov rax, qword ptr [r8 + r13]
    rax = v2934;

    // 0x1807ef2d5: mov rax, qword ptr [r9 + r13]
    rax = v2934;

    // 0x1807ef2e0: mov rax, qword ptr [rbx + r13]
    rax = v2934;

    // 0x1807ef2eb: mov rax, qword ptr [r14 + r13]
    rax = v2934;

    // 0x1807ef300: mov rax, qword ptr [rax + r15]
    rax = v2934;

    // 0x1807ef315: mov rax, rcx
    rax = v3310;

    // 0x1807ef328: imul rdi, r10
    rdi = v3635;

    // 0x1807ef35a: add rsi, r8
    rsi = v3690;

    // 0x1807ef367: mov rax, qword ptr [rax + rsi]
    rax = v2934;

    // 0x1807ef37c: mov rsi, rcx
    rsi = v3310;

    // 0x1807ef39f: add rax, rdi
    rax = v3780;

    // 0x1807ef3bc: mov rdi, rcx
    rdi = v3310;

    // 0x1807ef3d6: add rax, r8
    rax = v3833;

    // 0x1807ef445: mov r11, rdi
    r11 = v3851;

    // 0x1807ef4d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2807;

    // 0x1807ef4d7: mov eax, r8d
    rax = t1;

    // 0x1807ef4da: and eax, r14d
    rax = t2;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    rdx = t3;

    // 0x1807ef4e1: mov r10d, edx
    r10 = t3;

    // 0x1807ef4e4: and r10d, r14d
    r10 = t4;

    // 0x1807ef4e7: mov rcx, r8
    rcx = v4224;

    // 0x1807ef4ea: shr rcx, 0x1c
    rcx = t5;

    // 0x1807ef4ee: mov esi, ecx
    rsi = t6;

    // 0x1807ef4f0: and esi, r14d
    rsi = t7;

    // 0x1807ef4f6: adc ecx, 0
    rcx = t8;

    // 0x1807ef4f9: mov eax, ecx
    rax = t8;

    // 0x1807ef4fb: shl rcx, 0x1c
    rcx = t9;

    // 0x1807ef4ff: or r10, rcx
    r10 = t10;

    // 0x1807ef502: and eax, r14d
    rax = t11;

    // 0x1807ef505: mov rcx, r8
    rcx = v4224;

    // 0x1807ef508: shr rcx, 0x38
    rcx = t12;

    // 0x1807ef50e: adc cl, 0
    rcx = t13;

    // 0x1807ef511: movzx eax, cl
    rax = t14;

    // 0x1807ef514: shl rax, 0x38
    rax = t15;

    // 0x1807ef522: and r10, rcx
    r10 = t16;

    // 0x1807ef525: sub r10, r13
    r10 = t17;

    // 0x1807ef528: add r10, rax
    r10 = t18;

    // 0x1807ef52b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3425;

    // 0x1807ef52f: imul r10, rsi
    r10 = v4364;

    // 0x1807ef538: mov ecx, r8d
    rcx = t19;

    // 0x1807ef53b: and ecx, eax
    rcx = t20;

    // 0x1807ef53d: and edx, eax
    rdx = t21;

    // 0x1807ef53f: mov r9, r8
    r9 = v4224;

    // 0x1807ef542: shr r9, 0x19
    r9 = t22;

    // 0x1807ef546: mov ebx, r9d
    rbx = t23;

    // 0x1807ef549: and ebx, eax
    rbx = t24;

    // 0x1807ef54d: adc r9d, 0
    r9 = t25;

    // 0x1807ef551: and eax, r9d
    rax = t26;

    // 0x1807ef554: shl r9, 0x19
    r9 = t27;

    // 0x1807ef558: or rdx, r9
    rdx = t28;

    // 0x1807ef55b: mov rcx, r8
    rcx = v4224;

    // 0x1807ef55e: shr rcx, 0x32
    rcx = t29;

    // 0x1807ef564: adc cx, 0
    rcx = t30;

    // 0x1807ef572: and rax, rdx
    rax = t31;

    // 0x1807ef575: movzx ecx, cx
    rcx = t32;

    // 0x1807ef578: shl rcx, 0x32
    rcx = t33;

    // 0x1807ef57c: sub rax, r13
    rax = t34;

    // 0x1807ef57f: add rax, rcx
    rax = t35;

    // 0x1807ef582: lea r9, [r10 + r13]
    r9 = t36;

    // 0x1807ef586: sub rax, r10
    rax = t37;

    // 0x1807ef596: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2911;

    // 0x1807ef59d: sub rcx, r10
    rcx = t38;

    // 0x1807ef5a0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3393;

    // 0x1807ef5a4: imul rax, rdx
    rax = v4521;

    // 0x1807ef5a8: add r9, rax
    r9 = t39;

    // 0x1807ef5af: sub rcx, rax
    rcx = t40;

    // 0x1807ef5bc: add r13, rcx
    r13 = t41;

    // 0x1807ef5ec: imul rcx, rsi
    rcx = v4618;

    // 0x1807ef600: imul rsi, rdx
    rsi = v4657;

    // 0x1807ef607: mov rax, qword ptr [rbp - 0x68]
    rax = v2867;

    // 0x1807ef629: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3723;

    // 0x1807ef635: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3601;

    // 0x1807ef643: mov r15, rsi
    r15 = v4727;

    // 0x1807ef650: mov r9, rdi
    r9 = v4740;

    // 0x1807ef67f: or r10, r15
    r10 = v4860;

    // 0x1807ef685: mov r15, rsi
    r15 = v4727;

    // 0x1807ef6de: or r10, rax
    r10 = v5012;

    // 0x1807ef6eb: mov rdi, r8
    rdi = v4224;

    // 0x1807ef6ee: xor rdi, rax
    rdi = t42;

    // 0x1807ef6f1: imul rdi, rax
    rdi = t43;

    // 0x1807ef6f5: mov rcx, rdi
    rcx = v5037;

    // 0x1807ef6f8: shr rcx, 0x3c
    rcx = t44;

    // 0x1807ef6fc: mov r11, rdi
    r11 = v5037;

    // 0x1807ef6ff: shr r11, 0x20
    r11 = t45;

    // 0x1807ef703: shr r11, cl
    r11 = t46;

    // 0x1807ef710: mov r9, r8
    r9 = v4224;

    // 0x1807ef713: xor r9, rdx
    r9 = t47;

    // 0x1807ef716: imul r9, rdx
    r9 = t48;

    // 0x1807ef71a: mov rcx, r9
    rcx = v5077;

    // 0x1807ef71d: shr rcx, 0x3c
    rcx = t49;

    // 0x1807ef721: mov rsi, r9
    rsi = v5077;

    // 0x1807ef724: shr rsi, 0x20
    rsi = t50;

    // 0x1807ef728: shr rsi, cl
    rsi = t51;

    // 0x1807ef72b: xor r11, rdi
    r11 = t52;

    // 0x1807ef72e: imul r11, rax
    r11 = t53;

    // 0x1807ef732: xor rsi, r9
    rsi = t54;

    // 0x1807ef735: imul rsi, rdx
    rsi = t55;

    // 0x1807ef743: mov rdi, r8
    rdi = v4224;

    // 0x1807ef746: xor rdi, rdx
    rdi = t56;

    // 0x1807ef749: imul rdi, rdx
    rdi = t57;

    // 0x1807ef74d: mov rcx, rdi
    rcx = v5139;

    // 0x1807ef750: shr rcx, 0x3c
    rcx = t58;

    // 0x1807ef754: mov rax, rdi
    rax = v5139;

    // 0x1807ef757: shr rax, 0x20
    rax = t59;

    // 0x1807ef75b: shr rax, cl
    rax = t60;

    // 0x1807ef75e: xor rax, rdi
    rax = t61;

    // 0x1807ef761: imul rax, rdx
    rax = t62;

    // 0x1807ef765: xor rax, rsi
    rax = t63;

    // 0x1807ef772: mov rdi, r8
    rdi = v4224;

    // 0x1807ef775: xor rdi, rdx
    rdi = t64;

    // 0x1807ef778: imul rdi, rdx
    rdi = t65;

    // 0x1807ef77c: mov rcx, rdi
    rcx = v5197;

    // 0x1807ef77f: shr rcx, 0x3c
    rcx = t66;

    // 0x1807ef783: mov r9, rdi
    r9 = v5197;

    // 0x1807ef786: shr r9, 0x20
    r9 = t67;

    // 0x1807ef78a: shr r9, cl
    r9 = t68;

    // 0x1807ef797: xor rcx, rax
    rcx = t69;

    // 0x1807ef79a: xor r9, rdi
    r9 = t70;

    // 0x1807ef79d: imul r9, rdx
    r9 = t71;

    // 0x1807ef7a1: xor r9, rsi
    r9 = t72;

    // 0x1807ef7ae: xor rdx, r9
    rdx = t73;

    // 0x1807ef7b1: mov rax, qword ptr [rbp - 0x90]
    rax = v3048;

    // 0x1807ef7bf: sub rax, r10
    rax = t74;

    // 0x1807ef7c2: mov r15, qword ptr [rbp - 0x10]
    r15 = v3393;

    // 0x1807ef7c6: imul rax, r15
    rax = v5275;

    // 0x1807ef7ca: add rax, r10
    rax = t75;

    // 0x1807ef7d1: xor r11, rsi
    r11 = t76;

    // 0x1807ef7e5: add rax, r11
    rax = t77;

    // 0x1807ef7ea: or rdx, rcx
    rdx = t78;

    // 0x1807ef7ed: sete dil
    rdi = t79;

    // 0x1807ef7fb: xor r8, rdx
    r8 = t80;

    // 0x1807ef7fe: imul r8, rdx
    r8 = t81;

    // 0x1807ef802: mov rcx, r8
    rcx = v5361;

    // 0x1807ef805: shr rcx, 0x3c
    rcx = t82;

    // 0x1807ef809: mov r11, r8
    r11 = v5361;

    // 0x1807ef80c: shr r11, 0x20
    r11 = t83;

    // 0x1807ef810: shr r11, cl
    r11 = t84;

    // 0x1807ef813: xor r11, r8
    r11 = t85;

    // 0x1807ef816: imul r11, rdx
    r11 = t86;

    // 0x1807ef81a: xor r11, rsi
    r11 = t87;

    // 0x1807ef82a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4204;

    // 0x1807ef82e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3905;

    // 0x1807ef832: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3880;

    // 0x1807ef839: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4562;

    // 0x1807ef847: sete cl
    rcx = t88;

    // 0x1807ef84a: and ecx, edi
    rcx = t89;

    // 0x1807ef84c: mov r10, rcx
    r10 = v5440;

    // 0x1807ef860: mov r8, r14
    r8 = v5433;

    // 0x1807ef863: xor r8, rdi
    r8 = v5460;

    // 0x1807ef86a: mov rcx, r8
    rcx = v5471;

    // 0x1807ef871: mov rsi, r8
    rsi = v5471;

    // 0x1807ef885: mov r11, r14
    r11 = v5433;

    // 0x1807ef888: xor r11, r9
    r11 = v5500;

    // 0x1807ef88f: mov rcx, r11
    rcx = v5511;

    // 0x1807ef896: mov rdx, r11
    rdx = v5511;

    // 0x1807ef8c8: mov r8, r14
    r8 = v5433;

    // 0x1807ef8cb: xor r8, rsi
    r8 = v5578;

    // 0x1807ef8d2: mov rcx, r8
    rcx = v5589;

    // 0x1807ef8d9: mov r9, r8
    r9 = v5589;

    // 0x1807ef8fa: imul rax, r10
    rax = t90;

    // 0x1807ef90a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3425;

    // 0x1807ef91f: sub rsi, rax
    rsi = t91;

    // 0x1807ef922: add rsi, 0x20dde
    rsi = t92;

    // 0x1807ef929: imul rsi, r8
    rsi = v5694;

    // 0x1807ef941: mov r8, r14
    r8 = v5433;

    // 0x1807ef944: xor r8, rdi
    r8 = v5715;

    // 0x1807ef94b: mov rcx, r8
    rcx = v5737;

    // 0x1807ef952: mov r9, r8
    r9 = v5737;

    // 0x1807ef97c: mov r11, rdi
    r11 = v5808;

    // 0x1807ef989: mov r8, r14
    r8 = v5433;

    // 0x1807ef98c: xor r8, rdi
    r8 = v5812;

    // 0x1807ef993: mov rcx, r8
    rcx = v5823;

    // 0x1807ef99a: mov r9, r8
    r9 = v5823;

    // 0x1807ef9c0: add rsi, rax
    rsi = t93;

    // 0x1807ef9c3: mov rax, r9
    rax = v5883;

    // 0x1807ef9c6: sub rax, rsi
    rax = t94;

    // 0x1807ef9d3: add rcx, rax
    rcx = t95;

    // 0x1807ef9da: add rcx, rsi
    rcx = v5901;

    // 0x1807ef9dd: mov r10, rcx
    r10 = v5933;

    // 0x1807ef9ea: mov r8, qword ptr [rbp - 0x30]
    r8 = v3851;

    // 0x1807ef9ee: mov rsi, r8
    rsi = v5945;

    // 0x1807ef9f1: xor rsi, rdx
    rsi = v5943;

    // 0x1807ef9f8: mov rcx, rsi
    rcx = v5956;

    // 0x1807ef9ff: mov rax, rsi
    rax = v5956;

    // 0x1807efa13: mov r9, r8
    r9 = v5945;

    // 0x1807efa16: xor r9, rdi
    r9 = v5985;

    // 0x1807efa1d: mov rcx, r9
    rcx = v5996;

    // 0x1807efa24: mov r11, r9
    r11 = v5996;

    // 0x1807efa56: mov rdi, r8
    rdi = v5945;

    // 0x1807efa59: xor rdi, rsi
    rdi = v6063;

    // 0x1807efa60: mov rcx, rdi
    rcx = v6074;

    // 0x1807efa67: mov r9, rdi
    r9 = v6074;

    // 0x1807efa92: mov r11, r15
    r11 = v5283;

    // 0x1807efaa2: sub rdi, r10
    rdi = t96;

    // 0x1807efaac: imul rdi, rsi
    rdi = v6154;

    // 0x1807efab0: mov r14, rdi
    r14 = v6175;

    // 0x1807efac3: mov rsi, r8
    rsi = v5945;

    // 0x1807efac6: xor rsi, rdx
    rsi = v6190;

    // 0x1807efacd: mov rcx, rsi
    rcx = v6201;

    // 0x1807efad4: mov rdi, rsi
    rdi = v6201;

    // 0x1807efadb: shr rdi, cl
    rdi = v6216;

    // 0x1807efafd: mov r11, rdx
    r11 = v6272;

    // 0x1807efb0a: mov rdi, r8
    rdi = v5945;

    // 0x1807efb0d: xor rdi, rsi
    rdi = v6276;

    // 0x1807efb14: mov rcx, rdi
    rcx = v6287;

    // 0x1807efb1b: mov rdx, rdi
    rdx = v6287;

    // 0x1807efb2b: mov r9, r11
    r9 = v6318;

    // 0x1807efb3c: sub rdx, r10
    rdx = t97;

    // 0x1807efb46: mov rdi, r14
    rdi = v6179;

    // 0x1807efb50: sub rdx, r14
    rdx = t98;

    // 0x1807efb5d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3534;

    // 0x1807efb64: mov r11, r14
    r11 = v6398;

    // 0x1807efb6e: mov rcx, r11
    rcx = v6409;

    // 0x1807efb75: mov rsi, r11
    rsi = v6409;

    // 0x1807efb89: add r8, rdx
    r8 = t99;

    // 0x1807efb9d: mov r11, r14
    r11 = v6398;

    // 0x1807efba7: mov rcx, r11
    rcx = v6470;

    // 0x1807efbae: mov rdx, r11
    rdx = v6470;

    // 0x1807efbd9: mov rsi, r14
    rsi = v6398;

    // 0x1807efbe3: mov rcx, rsi
    rcx = v6537;

    // 0x1807efbea: mov r11, rsi
    r11 = v6537;

    // 0x1807efc0f: mov r13, qword ptr [rbp - 0x68]
    r13 = v2867;

    // 0x1807efc19: lea rsi, [rdi + r8]
    rsi = v6375;

    // 0x1807efc1d: add rsi, r10
    rsi = t100;

    // 0x1807efc2a: sub rdi, rsi
    rdi = t101;

    // 0x1807efc2d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2792;

    // 0x1807efc50: mov rax, r14
    rax = v6398;

    // 0x1807efc53: mov r10, r14
    r10 = v6398;

    // 0x1807efc5d: mov rcx, rax
    rcx = v6669;

    // 0x1807efc64: mov r15, rax
    r15 = v6669;

    // 0x1807efc6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4685;

    // 0x1807efc72: mov r14, qword ptr [rbp - 0x48]
    r14 = v4712;

    // 0x1807efc76: mov r9, qword ptr [rbp - 0x40]
    r9 = v5289;

    // 0x1807efca6: mov r9, rcx
    r9 = v6756;

    // 0x1807efcb3: mov r15, r10
    r15 = v6660;

    // 0x1807efcb6: mov r11, r10
    r11 = v6660;

    // 0x1807efcc0: mov rcx, r11
    rcx = v6778;

    // 0x1807efcc7: mov r14, r11
    r14 = v6778;

    // 0x1807efcdf: mov rax, r14
    rax = v6818;

    // 0x1807efce2: sub rax, qword ptr [rbp - 0x98]
    rax = t102;

    // 0x1807efce9: sub rax, qword ptr [rbp - 0xa0]
    rax = t103;

    // 0x1807efcf0: sub rax, r8
    rax = v6846;

    // 0x1807efcf3: sub rax, rdi
    rax = v6854;

    // 0x1807efd00: add rcx, rax
    rcx = t104;

    // 0x1807efd03: add rsi, qword ptr [rbp - 0x88]
    rsi = t105;

    // 0x1807efd0a: add rsi, rdi
    rsi = v6880;

    // 0x1807efd17: add rax, rsi
    rax = t106;

    // 0x1807efd1e: add rax, rcx
    rax = v6898;

    // 0x1807efd29: mov rax, qword ptr [rbp - 0xd8]
    rax = v3560;

    // 0x1807efd30: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2807;

    // 0x1807efd34: sub rax, rdi
    rax = t107;

    // 0x1807efd37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6630;

    // 0x1807efd3b: or rcx, r9
    rcx = v6763;

    // 0x1807efd3e: mov r11, r9
    r11 = v6763;

    // 0x1807efd49: mov r14, rcx
    r14 = v6954;

    // 0x1807efd4c: add rax, rdi
    rax = v6942;

    // 0x1807efd54: mov al, byte ptr [rbp - 1]
    rax = t108;

    // 0x1807efd5a: or al, cl
    rax = t109;

    // 0x1807efd61: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2820;

    // 0x1807efd68: sub rcx, rdi
    rcx = t110;

    // 0x1807efd6b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6318;

    // 0x1807efd6f: or rdx, r14
    rdx = v6978;

    // 0x1807efd79: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5854;

    // 0x1807efd80: or rsi, r10
    rsi = v7047;

    // 0x1807efd8b: or rax, rdx
    rax = v7031;

    // 0x1807efd92: add rcx, rdi
    rcx = v6942;

    // 0x1807efd9a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2953;

    // 0x1807efda1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5433;

    // 0x1807efda5: sub rcx, rdi
    rcx = v7102;

    // 0x1807efdac: add rcx, rdi
    rcx = v7104;

    // 0x1807efdb4: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2970;

    // 0x1807efdbb: mov r9, qword ptr [rbp - 0x70]
    r9 = v3601;

    // 0x1807efdbf: sub rdi, r9
    rdi = t111;

    // 0x1807efdc6: mov r8, qword ptr [rbp - 0x80]
    r8 = v3905;

    // 0x1807efdcd: sub r8, rsi
    r8 = v7155;

    // 0x1807efdd0: sub rdi, rsi
    rdi = v7141;

    // 0x1807efdd3: lea rcx, [rsi + r9]
    rcx = v7139;

    // 0x1807efdd7: imul r8, qword ptr [rbp - 0x18]
    r8 = v7163;

    // 0x1807efddf: sub rdi, r8
    rdi = t112;

    // 0x1807efde6: add rdi, rcx
    rdi = v7185;

    // 0x1807efdf1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2983;

    // 0x1807efdf8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3723;

    // 0x1807efdfc: sub rdx, rcx
    rdx = t113;

    // 0x1807efe03: add rdx, rcx
    rdx = v7224;

    // 0x1807efe0e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3009;

    // 0x1807efe15: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2996;

    // 0x1807efe1c: sub rdx, rcx
    rdx = t114;

    // 0x1807efe23: add rdx, rcx
    rdx = v7259;

    // 0x1807efe2e: mov rax, r15
    rax = v6767;

    // 0x1807efe31: sub rax, rcx
    rax = t115;

    // 0x1807efe3c: add rax, rcx
    rax = v7259;

    // 0x1807efe47: mov rax, qword ptr [rbp - 0x128]
    rax = v3022;

    // 0x1807efe4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3586;

    // 0x1807efe5c: add rcx, rax
    rcx = v7338;

    // 0x1807efe67: mov rax, qword ptr [rbp - 0x130]
    rax = v3035;

    // 0x1807efe6e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3573;

    // 0x1807efe75: sub rcx, rax
    rcx = t116;

    // 0x1807efe7c: add rcx, rax
    rcx = v7373;

    // 0x1807efe7f: mov rdi, rcx
    rdi = v7389;

    // 0x1807efe82: mov rax, qword ptr [rbp - 0x90]
    rax = v3048;

    // 0x1807efe89: mov rcx, r9
    rcx = v7139;

    // 0x1807efe8c: sub rcx, rax
    rcx = t117;

    // 0x1807efe93: add rcx, rax
    rcx = v7399;

    // 0x1807efe96: mov r8, rcx
    r8 = v7415;

    // 0x1807efea3: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3074;

    // 0x1807efeaa: sub rax, rsi
    rax = v7427;

    // 0x1807efeb2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3061;

    // 0x1807efeb9: sbb rcx, rdx
    rcx = v7439;

    // 0x1807efec4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2848;

    // 0x1807efed9: add rax, rsi
    rax = v7429;

    // 0x1807eff05: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3087;

    // 0x1807eff10: mov rdx, rcx
    rdx = v7539;

    // 0x1807eff13: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5440;

    // 0x1807eff28: mov r15, rdx
    r15 = v7549;

    // 0x1807eff2f: add r15, rsi
    r15 = v7541;

    // 0x1807eff3e: add r14, rdx
    r14 = v7569;

    // 0x1807eff41: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5019;

    // 0x1807eff48: add r13, r14
    r13 = v7587;

    // 0x1807eff4b: mov r11, qword ptr [rbp - 0x20]
    r11 = v5666;

    // 0x1807eff4f: imul r13, r11
    r13 = v7589;

    // 0x1807eff5a: add rdx, rdi
    rdx = v7607;

    // 0x1807eff67: mov rax, r9
    rax = v7462;

    // 0x1807eff7c: add r9, rcx
    r9 = v7656;

    // 0x1807eff89: add r8, qword ptr [rbp - 0xc8]
    r8 = t118;

    // 0x1807eff90: imul r8, rbx
    r8 = t119;

    // 0x1807eff9e: mov rcx, r11
    rcx = v7597;

    // 0x1807effa1: imul rsi, r11
    rsi = v7680;

    // 0x1807effaf: imul rcx, rax
    rcx = v7688;

    // 0x1807effb7: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2794;

    // 0x1807effbe: add r8, rbx
    r8 = t120;

    // 0x1807effcb: sub rax, r8
    rax = t121;

    // 0x1807effe7: lea rcx, [r10 + r13]
    rcx = v7599;

    // 0x1807effeb: add r15, rcx
    r15 = v7747;

    // 0x1807effee: add r9, r14
    r9 = v7658;

    // 0x1807efff4: add r14, qword ptr [rbp - 0x38]
    r14 = v7765;

    // 0x1807efff8: imul r14, qword ptr [rbp - 0x18]
    r14 = v7773;

    // 0x1807efffd: sub rdx, r10
    rdx = v7615;

    // 0x1807f0006: sub r9, r10
    r9 = v7801;

    // 0x1807f0009: mov r10, qword ptr [rbp - 0x30]
    r10 = v6318;

    // 0x1807f0011: sub r9, rdx
    r9 = v7809;

    // 0x1807f001a: add r14, rdx
    r14 = v7819;

    // 0x1807f001d: mov r15, qword ptr [rbp - 0x10]
    r15 = v6978;

    // 0x1807f0025: add r14, r9
    r14 = v7857;

    // 0x1807f0030: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3100;

    // 0x1807f0037: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3547;

    // 0x1807f003e: sub rdx, rcx
    rdx = t122;

    // 0x1807f0045: add rdx, rcx
    rdx = v7880;

    // 0x1807f0050: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5433;

    // 0x1807f0054: sub rcx, r8
    rcx = t123;

    // 0x1807f0057: sub rcx, rax
    rcx = v7917;

    // 0x1807f005a: mov rdx, rcx
    rdx = v7925;

    // 0x1807f0067: add rcx, rdx
    rcx = t124;

    // 0x1807f006a: add rax, r8
    rax = v7707;

    // 0x1807f0077: add rdx, rax
    rdx = t125;

    // 0x1807f007e: add rdx, rcx
    rdx = v7955;

    // 0x1807f008c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5883;

    // 0x1807f00b4: add rcx, rax
    rcx = v8024;

    // 0x1807f00d2: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2833;

    // 0x1807f00e9: add rcx, rax
    rcx = v8081;

    // 0x1807f00f4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7690;

    // 0x1807f00f8: sub rdx, r11
    rdx = v8108;

    // 0x1807f0108: imul rax, qword ptr [rbp - 0x18]
    rax = v8120;

    // 0x1807f0121: sub rdx, rcx
    rdx = v8132;

    // 0x1807f0124: mov r8, rdx
    r8 = v8154;

    // 0x1807f013b: add rsi, r11
    rsi = v8178;

    // 0x1807f0141: add rsi, rcx
    rsi = v8194;

    // 0x1807f0144: add rsi, rdx
    rsi = v8202;

    // 0x1807f0154: add rax, qword ptr [rbp - 0x50]
    rax = t126;

    // 0x1807f015f: pop rbp
    rbp = v2057;

    // 0x1803ed6ff: mov rsp, r12
    rsp = v6628;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6980;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7083;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7118;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7205;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7240;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7275;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7319;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7354;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7397;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7423;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7861;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7896;

    // 0x180019c50: mov r15, r8
    r15 = v8268;

    // 0x180019c53: mov rbp, rdx
    rbp = v8278;

    // 0x180019c56: mov rsi, rcx
    rsi = v8276;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6702;

    // 0x180019c6b: mov rdi, r9
    rdi = v8290;

    // 0x180019c6e: imul rdi, rdx
    rdi = t127;

    // 0x180019c72: mov r8, rdi
    r8 = v8456;

    // 0x180019c75: shr r8, 0x20
    r8 = t128;

    // 0x180019c79: mov rcx, rdi
    rcx = v8456;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t129;

    // 0x180019c80: shr r8, cl
    r8 = t130;

    // 0x180019e8d: pop rbx
    rbx = v8296;

    // 0x180019e8e: pop rbp
    rbp = v8318;

    // 0x180019e8f: pop rdi
    rdi = v8262;

    // 0x180019e90: pop rsi
    rsi = v8304;

    // 0x180019e91: pop r12
    r12 = v8298;

    // 0x180019e93: pop r13
    r13 = v8308;

    // 0x180019e95: pop r14
    r14 = v8288;

    // 0x180019e97: pop r15
    r15 = v8284;

    // 0x180390143: pop rax
    rax = v8316;

    // 0x18039025e: pop rbx
    rbx = v8502;

    // 0x18039025f: pop rax
    rax = v8591;

    // 0x1803901b4: pop rax
    rax = v8718;

    // 0x1816e4356: mov rax, qword ptr [r12]
    rax = v9145;

    // 0x181672887: mov rbp, rsp
    rbp = v9238;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v8866;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v8879;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v9199;

    // 0x1816728b6: mov rdx, rax
    rdx = v9268;

    // 0x1816728cc: mov rbx, rdi
    rbx = v9294;

    // 0x1816728e9: mov r8, rdi
    r8 = v9326;

    // 0x1816728f6: mov rax, rsi
    rax = v9332;

    // 0x18167290d: mov r15, r8
    r15 = v9328;

    // 0x181672921: mov r8, r9
    r8 = v9262;

    // 0x181672924: xor r8, rax
    r8 = v9385;

    // 0x18167292b: mov rcx, r8
    rcx = v9396;

    // 0x181672932: mov r11, r8
    r11 = v9396;

    // 0x18167293c: add rdx, rdi
    rdx = v9377;

    // 0x181672954: mov rdi, r9
    rdi = v9262;

    // 0x181672957: xor rdi, rax
    rdi = v9455;

    // 0x18167295e: mov rcx, rdi
    rcx = v9466;

    // 0x181672965: mov r8, rdi
    r8 = v9466;

    // 0x181672990: mov r8, r9
    r8 = v9262;

    // 0x181672993: mov r13, r9
    r13 = v9262;

    // 0x18167299a: xor r8, rax
    r8 = v9522;

    // 0x1816729a1: mov rcx, r8
    rcx = v9546;

    // 0x1816729a8: mov r9, r8
    r9 = v9546;

    // 0x1816729df: mov r8, r13
    r8 = v9526;

    // 0x1816729e2: xor r8, rdi
    r8 = v9629;

    // 0x1816729e9: mov rcx, r8
    rcx = v9640;

    // 0x1816729f0: mov r9, r8
    r9 = v9640;

    // 0x181672a1b: mov rdi, rcx
    rdi = v9701;

    // 0x181672a2c: mov rdx, r14
    rdx = v9264;

    // 0x181672a59: mov rcx, rdi
    rcx = v9708;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v8702;

    // 0x181672a83: mov r13, rdi
    r13 = v9807;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v8508;

    // 0x181672a95: mov r8, r15
    r8 = v9811;

    // 0x181672a98: and r8, rcx
    r8 = t131;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t132;

    // 0x181672a9f: and rcx, rdi
    rcx = t133;

    // 0x181672aa2: mov r9, r15
    r9 = v9811;

    // 0x181672aa5: shr r9, 0x28
    r9 = t134;

    // 0x181672aac: adc r9d, 0
    r9 = t135;

    // 0x181672ab0: shl r9, 0x28
    r9 = t136;

    // 0x181672ac1: add rcx, r8
    rcx = t137;

    // 0x181672ac4: add rcx, r9
    rcx = t138;

    // 0x181672ac7: sub rcx, r10
    rcx = t139;

    // 0x181672aca: sub rcx, rax
    rcx = v9892;

    // 0x181672af0: sub r8, rax
    r8 = v9953;

    // 0x181672af6: add r11, rax
    r11 = v9969;

    // 0x181672af9: sub r8, rcx
    r8 = v9961;

    // 0x181672afc: add r11, rcx
    r11 = v9977;

    // 0x181672b03: add r11, r8
    r11 = v9993;

    // 0x181672b27: mov rcx, rbx
    rcx = v9296;

    // 0x181672b2a: or rcx, r13
    rcx = v10051;

    // 0x181672b2d: imul r14, rcx
    r14 = v10043;

    // 0x181672b3e: mov r13, r10
    r13 = v9260;

    // 0x181672b55: mov esi, r15d
    rsi = t140;

    // 0x181672b58: and esi, r8d
    rsi = t141;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t142;

    // 0x181672b5f: mov ecx, eax
    rcx = t142;

    // 0x181672b61: and ecx, r8d
    rcx = t143;

    // 0x181672b64: mov r9, r15
    r9 = v9811;

    // 0x181672b67: shr r9, 0x15
    r9 = t144;

    // 0x181672b6b: mov ebx, r9d
    rbx = t145;

    // 0x181672b6e: and ebx, r8d
    rbx = t146;

    // 0x181672b73: adc r9d, 0
    r9 = t147;

    // 0x181672b77: mov esi, r9d
    rsi = t147;

    // 0x181672b7a: shl r9, 0x15
    r9 = t148;

    // 0x181672b7e: or rcx, r9
    rcx = t149;

    // 0x181672b81: and esi, r8d
    rsi = t150;

    // 0x181672b84: mov r9, r15
    r9 = v9811;

    // 0x181672b87: shr r9, 0x2a
    r9 = t151;

    // 0x181672b8b: mov r10d, r9d
    r10 = t152;

    // 0x181672b8e: and r10d, r8d
    r10 = t153;

    // 0x181672b93: adc r9d, 0
    r9 = t154;

    // 0x181672b97: mov esi, r9d
    rsi = t154;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t155;

    // 0x181672ba8: and rcx, rbx
    rcx = t156;

    // 0x181672bab: or rcx, r9
    rcx = t157;

    // 0x181672bae: and esi, r8d
    rsi = t158;

    // 0x181672bb1: mov r9, r15
    r9 = v9811;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t159;

    // 0x181672bbb: seta bl
    rbx = t160;

    // 0x181672bbe: xor bl, r9b
    rbx = t161;

    // 0x181672bc1: movzx esi, bl
    rsi = t162;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t163;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t164;

    // 0x181672bcd: or rcx, rsi
    rcx = t165;

    // 0x181672bda: mov r10, r15
    r10 = v9811;

    // 0x181672bdd: mov r9, r15
    r9 = v9811;

    // 0x181672be0: and r9, rsi
    r9 = t166;

    // 0x181672be3: and rdi, rsi
    rdi = t167;

    // 0x181672be6: shr r15, 0x25
    r15 = t168;

    // 0x181672bed: adc r15d, 0
    r15 = t169;

    // 0x181672bf1: shl r15, 0x25
    r15 = t170;

    // 0x181672bf5: or r15, rdi
    r15 = t171;

    // 0x181672bf8: sub r15, rcx
    r15 = t172;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v9328;

    // 0x181672c03: add r15, rcx
    r15 = v10303;

    // 0x181672c20: mov rsi, r13
    rsi = v10074;

    // 0x181672c23: sub rsi, r15
    rsi = t173;

    // 0x181672c26: add rcx, rsi
    rcx = t174;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v9809;

    // 0x181672c36: mov edi, r10d
    rdi = t175;

    // 0x181672c39: and edi, esi
    rdi = t176;

    // 0x181672c3b: and eax, esi
    rax = t177;

    // 0x181672c3d: mov r9, r10
    r9 = v10312;

    // 0x181672c44: shr r9, 0x1e
    r9 = t178;

    // 0x181672c48: mov ebx, r9d
    rbx = t179;

    // 0x181672c4b: and ebx, esi
    rbx = t180;

    // 0x181672c4f: adc r9d, 0
    r9 = t181;

    // 0x181672c53: and esi, r9d
    rsi = t182;

    // 0x181672c56: shl r9, 0x1e
    r9 = t183;

    // 0x181672c5a: or rax, r9
    rax = t184;

    // 0x181672c5d: mov rdi, r10
    rdi = v10312;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t185;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v9178;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v8478;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v8471;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8452;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v8523;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v8290;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8715;

    // 0x181672cc2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v8514;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v8517;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9425;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10087;

    // 0x181672d08: adc dil, 0
    rdi = t186;

    // 0x181672d16: and r11, rax
    r11 = t187;

    // 0x181672d19: movzx eax, dil
    rax = t188;

    // 0x181672d1d: shl rax, 0x3c
    rax = t189;

    // 0x181672d21: sub r11, r15
    r11 = t190;

    // 0x181672d24: add r11, rax
    r11 = t191;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = v10382;

    // 0x181672d2f: sub r11, rcx
    r11 = v10713;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v9723;

    // 0x181672d64: add rdi, rax
    rdi = v10746;

    // 0x181672d98: sub rax, rcx
    rax = v10832;

    // 0x181672dac: add rdi, rcx
    rdi = v10858;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v9940;

    // 0x181672db7: add rdi, rdx
    rdi = v10866;

    // 0x181672dc2: mov rax, r9
    rax = v10666;

    // 0x181672dc8: mov r14, rsi
    r14 = v10662;

    // 0x181672de2: mov rdx, r9
    rdx = v10666;

    // 0x181672ded: mov rax, rsi
    rax = v10662;

    // 0x181672e1b: or r8, rcx
    r8 = v11046;

    // 0x181672e20: mov rcx, r9
    rcx = v10666;

    // 0x181672e88: or r8, rcx
    r8 = v11244;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10666;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10662;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10721;

    // 0x181672ec5: sete dl
    rdx = t192;

    // 0x181672ec8: and dl, r9b
    rdx = t193;

    // 0x181672ed1: or dl, cl
    rdx = t193;

    // 0x181672eec: btr r8, 0x3f
    r8 = v11251;

    // 0x181672ef1: or r8, rax
    r8 = v11421;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10645;

    // 0x181672ef8: sub rcx, r8
    rcx = v11438;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v9328;

    // 0x181672f03: mov rax, r11
    rax = v11327;

    // 0x181672f06: sub rax, r8
    rax = v11454;

    // 0x181672f11: sub rax, rcx
    rax = v11456;

    // 0x181672f14: mov rdx, rcx
    rdx = v11450;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v9723;

    // 0x181672f28: sub rcx, r8
    rcx = v11500;

    // 0x181672f2b: sub rcx, rdx
    rcx = v11507;

    // 0x181672f2e: add rdx, r8
    rdx = v11431;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v9809;

    // 0x181672f39: add rdx, rax
    rdx = v11533;

    // 0x181672f3c: sub rcx, rax
    rcx = v11515;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v9262;

    // 0x181672f5a: mov rsi, r14
    rsi = v11565;

    // 0x181672f5d: xor rsi, rax
    rsi = v11563;

    // 0x181672f64: mov rcx, rsi
    rcx = v11576;

    // 0x181672f6b: mov rdi, rsi
    rdi = v11576;

    // 0x181672f7a: add r8, rdx
    r8 = v11537;

    // 0x181672f9f: mov rdx, r14
    rdx = v11565;

    // 0x181672fa2: xor rdx, rdi
    rdx = v11645;

    // 0x181672fa9: mov rcx, rdx
    rcx = v11656;

    // 0x181672fb0: mov rsi, rdx
    rsi = v11656;

    // 0x181672fc7: mov r10, r14
    r10 = v11565;

    // 0x181672fca: xor r10, r9
    r10 = v11692;

    // 0x181672fd1: mov rcx, r10
    rcx = v11703;

    // 0x181672fd8: mov rdx, r10
    rdx = v11703;

    // 0x181672ffa: mov r9, r14
    r9 = v11565;

    // 0x181672ffd: xor r9, rdi
    r9 = v11754;

    // 0x181673004: mov rcx, r9
    rcx = v11765;

    // 0x18167300b: mov r10, r9
    r10 = v11765;

    // 0x18167304e: sub rsi, rax
    rsi = v11843;

    // 0x18167306d: mov r9, r14
    r9 = v11565;

    // 0x181673070: xor r9, rdi
    r9 = v11879;

    // 0x181673077: mov rcx, r9
    rcx = v11890;

    // 0x18167307e: mov r10, r9
    r10 = v11890;

    // 0x1816730a8: mov r15, rdi
    r15 = v11961;

    // 0x1816730b5: mov r9, r14
    r9 = v11565;

    // 0x1816730b8: xor r9, rdi
    r9 = v11965;

    // 0x1816730bf: mov rcx, r9
    rcx = v11976;

    // 0x1816730c6: mov r10, r9
    r10 = v11976;

    // 0x1816730e4: add rsi, rax
    rsi = v11830;

    // 0x1816730e7: sub r10, rsi
    r10 = v12036;

    // 0x1816730fb: add rdi, rsi
    rdi = v12043;

    // 0x181673108: mov rsi, r11
    rsi = v11327;

    // 0x18167310b: xor rsi, rdx
    rsi = v12081;

    // 0x181673112: mov rcx, rsi
    rcx = v12092;

    // 0x181673119: mov rax, rsi
    rax = v12092;

    // 0x181673130: mov r10, r11
    r10 = v11327;

    // 0x181673133: xor r10, r9
    r10 = v12128;

    // 0x18167313a: mov rcx, r10
    rcx = v12139;

    // 0x181673141: mov rsi, r10
    rsi = v12139;

    // 0x181673163: mov r9, r11
    r9 = v11327;

    // 0x181673166: xor r9, rdx
    r9 = v12190;

    // 0x18167316d: mov rcx, r9
    rcx = v12201;

    // 0x181673174: mov r10, r9
    r10 = v12201;

    // 0x1816731a2: mov r10, r12
    r10 = v11531;

    // 0x1816731b5: sub r15, rdi
    r15 = v12277;

    // 0x1816731d6: mov rbx, r11
    rbx = v11327;

    // 0x1816731e0: mov r9, r11
    r9 = v11327;

    // 0x1816731e3: xor r9, rsi
    r9 = v12313;

    // 0x1816731ea: mov rcx, r9
    rcx = v12337;

    // 0x1816731f1: mov r11, r9
    r11 = v12337;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v10880;

    // 0x181673241: mov rsi, rbx
    rsi = v12315;

    // 0x181673244: xor rsi, rdx
    rsi = v12429;

    // 0x18167324b: mov rcx, rsi
    rcx = v12440;

    // 0x181673252: mov r8, rsi
    r8 = v12440;

    // 0x18167326a: mov rax, r8
    rax = v12480;

    // 0x18167326d: sub rax, rdi
    rax = v12498;

    // 0x181673270: sub rax, r15
    rax = v12500;

    // 0x18167328a: mov rsi, r14
    rsi = v11565;

    // 0x18167328d: xor rsi, rax
    rsi = v12526;

    // 0x181673294: mov rcx, rsi
    rcx = v12537;

    // 0x18167329b: mov r9, rsi
    r9 = v12537;

    // 0x1816732b2: mov rbx, r14
    rbx = v11565;

    // 0x1816732b5: xor rbx, r11
    rbx = v12573;

    // 0x1816732bc: mov rcx, rbx
    rcx = v12584;

    // 0x1816732c3: mov rsi, rbx
    rsi = v12584;

    // 0x1816732e5: mov r11, r14
    r11 = v11565;

    // 0x1816732e8: xor r11, rax
    r11 = v12635;

    // 0x1816732ef: mov rcx, r11
    rcx = v12646;

    // 0x1816732f6: mov rbx, r11
    rbx = v12646;

    // 0x181673328: mov r8, r13
    r8 = v11498;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v9940;

    // 0x181673339: add rsi, rdi
    rsi = v12073;

    // 0x181673346: sub rax, rsi
    rax = v12738;

    // 0x181673367: mov r10, r14
    r10 = v11565;

    // 0x18167336a: mov r13, r14
    r13 = v11565;

    // 0x18167336d: xor r13, r11
    r13 = v12781;

    // 0x181673374: mov rcx, r13
    rcx = v12794;

    // 0x18167337b: mov r14, r13
    r14 = v12794;

    // 0x1816733b3: mov rbx, r10
    rbx = v12783;

    // 0x1816733b6: xor rbx, r11
    rbx = v12869;

    // 0x1816733bd: mov rcx, rbx
    rcx = v12880;

    // 0x1816733c4: mov r14, rbx
    r14 = v12880;

    // 0x1816733d8: sub r14, rdi
    r14 = v12920;

    // 0x1816733db: sub r14, r15
    r14 = v12927;

    // 0x1816733de: sub r14, rdx
    r14 = v12935;

    // 0x1816733e1: sub r14, rax
    r14 = v12943;

    // 0x1816733f1: add rsi, qword ptr [rbp - 0x88]
    rsi = v10541;

    // 0x1816733f8: add rsi, rax
    rsi = v12969;

    // 0x18167340c: add rbx, rcx
    rbx = v12987;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v10312;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10554;

    // 0x18167341e: sub rdi, r11
    rdi = t194;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v12007;

    // 0x181673425: mov rax, r14
    rax = v13030;

    // 0x181673439: sub rcx, r11
    rcx = t195;

    // 0x18167343c: sub rcx, rax
    rcx = v13047;

    // 0x181673449: add rdx, rcx
    rdx = t196;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v12287;

    // 0x181673457: add rdx, rax
    rdx = v13034;

    // 0x18167345a: mov rcx, rdi
    rcx = v13022;

    // 0x18167345d: sub rcx, rdx
    rcx = v13087;

    // 0x181673464: add rcx, rdx
    rcx = v13079;

    // 0x181673480: add r8, rdi
    r8 = v13115;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11853;

    // 0x18167348b: sub rdi, r8
    rdi = v13111;

    // 0x181673498: add rax, rdi
    rax = v13139;

    // 0x1816734a3: sub rdi, rax
    rdi = v13131;

    // 0x1816734b0: add rax, rdi
    rax = v13172;

    // 0x1816734bb: sub rdi, rax
    rdi = v13164;

    // 0x1816734c8: add rax, rdi
    rax = v13205;

    // 0x1816734cb: mov r10, r12
    r10 = v12422;

    // 0x1816734d6: sub rdi, rax
    rdi = v13197;

    // 0x1816734e3: add r15, rdi
    r15 = v13240;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v12748;

    // 0x1816734ee: sub rdi, r15
    rdi = v13232;

    // 0x1816734fb: add r12, rdi
    r12 = v13264;

    // 0x181673509: or r13, rax
    r13 = v13250;

    // 0x18167350c: mov rax, rcx
    rax = v13101;

    // 0x181673516: add rax, rcx
    rax = v13101;

    // 0x181673519: add rax, r11
    rax = v13018;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9141;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v9723;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v9294;

    // 0x181673547: or rdi, r9
    rdi = v13372;

    // 0x18167354a: mov r12, r14
    r12 = v13030;

    // 0x18167354d: or rdi, r14
    rdi = v13379;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v10593;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v10666;

    // 0x18167355b: sub rax, r14
    rax = v13395;

    // 0x18167355e: or rdi, r13
    rdi = v13388;

    // 0x181673561: or rdi, r10
    rdi = v13407;

    // 0x181673564: imul rdi, rax
    rdi = v13399;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v10567;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11327;

    // 0x181673576: sub rax, rcx
    rax = v13425;

    // 0x181673579: mov rbx, r12
    rbx = v13386;

    // 0x181673580: add rdi, r14
    rdi = v13421;

    // 0x181673583: sub r14, rcx
    r14 = v13397;

    // 0x181673586: sub r14, rbx
    r14 = v13451;

    // 0x18167358d: add r14, rbx
    r14 = v13439;

    // 0x181673590: add rcx, r14
    rcx = v13471;

    // 0x181673593: sub rax, r14
    rax = v13429;

    // 0x18167359a: add rcx, rax
    rcx = v13495;

    // 0x18167359d: add rax, r14
    rax = v13471;

    // 0x1816735a7: add rax, rcx
    rax = v13499;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10087;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v10662;

    // 0x1816735b9: sub rcx, rax
    rcx = v13546;

    // 0x1816735c0: add rcx, rax
    rcx = v13548;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10580;

    // 0x1816735ca: sub rdx, rcx
    rdx = v13570;

    // 0x1816735cd: mov rbx, r12
    rbx = v13386;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10312;

    // 0x1816735d8: sub rsi, rcx
    rsi = v13586;

    // 0x1816735db: sub rsi, rbx
    rsi = v13588;

    // 0x1816735e6: sub rdx, r14
    rdx = v13572;

    // 0x1816735e9: add r14, rcx
    r14 = v13562;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v9260;

    // 0x1816735f0: sub rax, rcx
    rax = v13626;

    // 0x1816735f6: sub rax, rbx
    rax = v13636;

    // 0x1816735f9: sub rax, rsi
    rax = v13644;

    // 0x181673600: add r14, rdx
    r14 = v13660;

    // 0x181673603: sub rax, rdx
    rax = v13652;

    // 0x181673617: add r11, r14
    r11 = v13664;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9141;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v10606;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10619;

    // 0x18167363a: sub rax, rcx
    rax = t197;

    // 0x18167363d: mov rdi, r12
    rdi = v13386;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10632;

    // 0x18167364b: sub rsi, rcx
    rsi = t198;

    // 0x18167364e: sub rsi, rdi
    rsi = v13746;

    // 0x181673655: add rsi, rdi
    rsi = v13740;

    // 0x181673658: add rcx, rsi
    rcx = v13728;

    // 0x18167365b: sub rax, rsi
    rax = v13730;

    // 0x181673662: add rcx, rax
    rcx = v13774;

    // 0x181673665: add rax, rsi
    rax = v13766;

    // 0x18167366f: add rax, rcx
    rax = v13794;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v11853;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9262;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v11431;

    // 0x181673685: sub rdi, rax
    rdi = v13848;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11456;

    // 0x181673690: sub rcx, r12
    rcx = v13864;

    // 0x181673697: or r13, r10
    r13 = v13215;

    // 0x18167369a: add rax, r12
    rax = v13860;

    // 0x18167369d: sub rdi, r12
    rdi = v13852;

    // 0x1816736a0: add rax, rcx
    rax = v13874;

    // 0x1816736a3: sub rdi, rcx
    rdi = v13893;

    // 0x1816736aa: add rdi, rax
    rdi = v13901;

    // 0x1816736d0: add r8, qword ptr [rbp - 0xf0]
    r8 = v9767;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v13969;

    // 0x1816736db: add r8, qword ptr [rbp - 0x30]
    r8 = v13977;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v13985;

    // 0x1816736e3: add r8, r15
    r8 = v13993;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v14001;

    // 0x181673701: mov r12, rdx
    r12 = v13702;

    // 0x18167370b: pop rbp
    rbp = v8505;

    // 0x1803c1532: mov rsp, r12
    rsp = v14035;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8508;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13318;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13527;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13694;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8280;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13443;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8520;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13822;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8715;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8514;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8511;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8517;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13921;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8505;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8322;

    // 0x180019c50: mov r15, r8
    r15 = v14069;

    // 0x180019c53: mov rbp, rdx
    rbp = v14079;

    // 0x180019c56: mov rsi, rcx
    rsi = v14077;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11609;

    // 0x180019c6b: mov rdi, r9
    rdi = v14091;

    // 0x180019c6e: imul rdi, rdx
    rdi = t199;

    // 0x180019c72: mov r8, rdi
    r8 = v14257;

    // 0x180019c75: shr r8, 0x20
    r8 = t200;

    // 0x180019c79: mov rcx, rdi
    rcx = v14257;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t201;

    // 0x180019c80: shr r8, cl
    r8 = t202;

    // 0x180019e8d: pop rbx
    rbx = v14097;

    // 0x180019e8e: pop rbp
    rbp = v14119;

    // 0x180019e8f: pop rdi
    rdi = v14063;

    // 0x180019e90: pop rsi
    rsi = v14105;

    // 0x180019e91: pop r12
    r12 = v14099;

    // 0x180019e93: pop r13
    r13 = v14109;

    // 0x180019e95: pop r14
    r14 = v14089;

    // 0x180019e97: pop r15
    r15 = v14085;

    // 0x180390143: pop rax
    rax = v14117;

    // 0x18039025e: pop rbx
    rbx = v14303;

    // 0x18039025f: pop rax
    rax = v14392;

    // 0x1803901b4: pop rax
    rax = v14519;

    // 0x180d19773: mov rax, qword ptr [r12]
    rax = v14946;

    // 0x180aa56c1: mov rbp, rsp
    rbp = v15039;

    // 0x180aa56cb: mov rsi, r12
    rsi = v14942;

    // 0x180aa56ce: mov rax, qword ptr [r12]
    rax = v14979;

    // 0x180aa56d9: mov rax, qword ptr [r12 + 8]
    rax = v14309;

    // 0x180aa56e2: mov rax, qword ptr [r12 + 0x38]
    rax = v14279;

    // 0x180aa56ee: mov rax, qword ptr [r12 + 0x78]
    rax = v14272;

    // 0x180aa56fa: mov r12, qword ptr [r12 + 0xc0]
    r12 = v14667;

    // 0x180aa5702: mov r10, qword ptr [rsi + 0x198]
    r10 = v15000;

    // 0x180aa5739: mov rdi, rdx
    rdi = v15159;

    // 0x180aa575e: imul rdx, rdi
    rdx = v15205;

    // 0x180aa577e: imul rax, rdx
    rax = v15255;

    // 0x180aa5791: mov rax, qword ptr [rsi + 0x80]
    rax = v14253;

    // 0x180aa579f: mov rax, qword ptr [rsi + 0xa0]
    rax = v14324;

    // 0x180aa57ad: mov rax, qword ptr [rsi + 0xb8]
    rax = v14321;

    // 0x180aa57b8: mov rax, qword ptr [rsi + 0xc8]
    rax = v14091;

    // 0x180aa57c6: mov rax, qword ptr [rsi + 0xf0]
    rax = v14516;

    // 0x180aa57d4: mov rax, qword ptr [rsi + 0xf8]
    rax = v14315;

    // 0x180aa57e2: mov rax, qword ptr [rsi + 0x120]
    rax = v14312;

    // 0x180aa57f0: mov rax, qword ptr [rsi + 0x138]
    rax = v14318;

    // 0x180aa57fb: mov rax, qword ptr [rsi + 0x170]
    rax = v14680;

    // 0x180aa5806: mov rax, qword ptr [rsi + 0x178]
    rax = v14306;

    // 0x180aa581b: mov rsi, qword ptr [rax + rcx]
    rsi = v3035;

    // 0x180aa5829: mov rdx, rsi
    rdx = v15423;

    // 0x180aa582c: xor rdx, rax
    rdx = t203;

    // 0x180aa582f: imul rdx, rax
    rdx = t204;

    // 0x180aa5833: mov rcx, rdx
    rcx = v15436;

    // 0x180aa5836: shr rcx, 0x3c
    rcx = t205;

    // 0x180aa583a: mov rdi, rdx
    rdi = v15436;

    // 0x180aa583d: shr rdi, 0x20
    rdi = t206;

    // 0x180aa5841: shr rdi, cl
    rdi = t207;

    // 0x180aa5844: xor rdi, rdx
    rdi = t208;

    // 0x180aa5851: mov r9, rsi
    r9 = v15423;

    // 0x180aa5854: xor r9, r8
    r9 = t209;

    // 0x180aa5857: imul r9, r8
    r9 = t210;

    // 0x180aa585b: mov rcx, r9
    rcx = v15483;

    // 0x180aa585e: shr rcx, 0x3c
    rcx = t211;

    // 0x180aa5862: mov rdx, r9
    rdx = v15483;

    // 0x180aa5865: shr rdx, 0x20
    rdx = t212;

    // 0x180aa5869: shr rdx, cl
    rdx = t213;

    // 0x180aa586c: imul rdi, rax
    rdi = t214;

    // 0x180aa5870: xor rdx, r9
    rdx = t215;

    // 0x180aa5873: imul rdx, r8
    rdx = t216;

    // 0x180aa5877: xor rdi, rdx
    rdi = t217;

    // 0x180aa5884: mov r8, rsi
    r8 = v15423;

    // 0x180aa5887: xor r8, rax
    r8 = t218;

    // 0x180aa588a: imul r8, rax
    r8 = t219;

    // 0x180aa588e: mov rcx, r8
    rcx = v15545;

    // 0x180aa5891: shr rcx, 0x3c
    rcx = t220;

    // 0x180aa5895: mov r9, r8
    r9 = v15545;

    // 0x180aa5898: shr r9, 0x20
    r9 = t221;

    // 0x180aa589c: shr r9, cl
    r9 = t222;

    // 0x180aa58a9: xor rcx, rdi
    rcx = t223;

    // 0x180aa58ac: xor r9, r8
    r9 = t224;

    // 0x180aa58af: imul r9, rax
    r9 = t225;

    // 0x180aa58b3: xor r9, rdx
    r9 = t226;

    // 0x180aa58c0: xor r8, r9
    r8 = t227;

    // 0x180aa58c3: or r8, rcx
    r8 = t228;

    // 0x180aa58d0: mov rdi, rsi
    rdi = v15423;

    // 0x180aa58d3: xor rdi, rax
    rdi = t229;

    // 0x180aa58d6: imul rdi, rax
    rdi = t230;

    // 0x180aa58da: mov rcx, rdi
    rcx = v15628;

    // 0x180aa58dd: shr rcx, 0x3c
    rcx = t231;

    // 0x180aa58e1: mov r9, rdi
    r9 = v15628;

    // 0x180aa58e4: shr r9, 0x20
    r9 = t232;

    // 0x180aa58e8: shr r9, cl
    r9 = t233;

    // 0x180aa58eb: xor r9, rdi
    r9 = t234;

    // 0x180aa58ee: imul r9, rax
    r9 = t235;

    // 0x180aa58f2: xor r9, rdx
    r9 = t236;

    // 0x180aa58ff: xor rax, r9
    rax = t237;

    // 0x180aa5929: or rax, r8
    rax = t238;

    // 0x180aa592c: setne bl
    rbx = t239;

    // 0x180aa592f: mov r8, rsi
    r8 = v15423;

    // 0x180aa5932: shr r8, 0x32
    r8 = t240;

    // 0x180aa5936: mov r11, rsi
    r11 = v15423;

    // 0x180aa5939: shr r11, 0x19
    r11 = t241;

    // 0x180aa593d: mov r15d, esi
    r15 = t242;

    // 0x180aa5940: neg r15d
    r15 = t243;

    // 0x180aa594b: and r15d, ecx
    r15 = t244;

    // 0x180aa594e: setne r14b
    r14 = t245;

    // 0x180aa5952: add r11d, r14d
    r11 = t246;

    // 0x180aa5955: mov eax, r11d
    rax = t246;

    // 0x180aa5958: neg eax
    rax = t247;

    // 0x180aa595a: and eax, ecx
    rax = t248;

    // 0x180aa5962: sub r13d, esi
    r13 = t249;

    // 0x180aa5965: and r13d, ecx
    r13 = t250;

    // 0x180aa596b: sbb r11d, 0
    r11 = t251;

    // 0x180aa596f: neg r11d
    r11 = t252;

    // 0x180aa5972: and r11d, ecx
    r11 = t253;

    // 0x180aa597d: setne r13b
    r13 = t254;

    // 0x180aa5981: sete r15b
    r15 = t255;

    // 0x180aa5985: and r15d, r14d
    r15 = t256;

    // 0x180aa5988: or r15d, r13d
    r15 = t257;

    // 0x180aa598b: add r15d, r8d
    r15 = t258;

    // 0x180aa5991: sbb r15w, 0
    r15 = t259;

    // 0x180aa5996: neg r15d
    r15 = t260;

    // 0x180aa5999: shr r15d, 0xd
    r15 = t261;

    // 0x180aa599d: and r15d, 1
    r15 = t262;

    // 0x180aa59a1: shr rsi, 0x3f
    rsi = t263;

    // 0x180aa59a5: mov eax, esi
    rax = t264;

    // 0x180aa59a7: and al, r15b
    rax = t265;

    // 0x180aa59aa: xor al, r15b
    rax = t266;

    // 0x180aa59ad: xor al, 1
    rax = t267;

    // 0x180aa59af: and al, bl
    rax = t268;

    // 0x180aa59ba: xor bl, al
    rbx = t269;

    // 0x180aa59bc: and bl, sil
    rbx = t270;

    // 0x180aa59d3: xor bl, al
    rbx = t271;

    // 0x180aa59d5: movzx eax, bl
    rax = t272;

    // 0x180aa59df: imul rdx, rax
    rdx = t273;

    // 0x180aa59e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v15176;

    // 0x180aa59ea: sub rdi, rdx
    rdi = t274;

    // 0x180aa59ed: add rdx, rsi
    rdx = t275;

    // 0x180aa59f0: add rdx, r12
    rdx = t276;

    // 0x180aa59f3: imul rdi, qword ptr [rbp - 0x18]
    rdi = v16073;

    // 0x180aa59f8: mov rax, qword ptr [rdi + rdx]
    rax = v3035;

    // 0x180aa5a39: mov r14, r10
    r14 = v15117;

    // 0x180aa5a44: mov rax, r8
    rax = v16063;

    // 0x180aa5a67: add rdx, rdi
    rdx = v16220;

    // 0x180aa5a85: mov rdx, r8
    rdx = v16063;

    // 0x180aa5aa6: add rax, rdi
    rax = v16273;

    // 0x180aa5ae4: mov r9, rsi
    r9 = v16337;

    // 0x180aa5af9: mov r8, r10
    r8 = v16238;

    // 0x180aa5b35: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15076;

    // 0x180aa5b39: lea eax, [rsi + 8]
    rax = t277;

    // 0x180aa5b3c: and ecx, eax
    rcx = t278;

    // 0x180aa5b3e: mov rdx, rsi
    rdx = v16495;

    // 0x180aa5b41: mov r8, rsi
    r8 = v16495;

    // 0x180aa5b44: shr rdx, 0x19
    rdx = t279;

    // 0x180aa5b4d: setb sil
    rsi = t280;

    // 0x180aa5b51: add edx, esi
    rdx = t281;

    // 0x180aa5b53: mov rdi, rdx
    rdi = v16537;

    // 0x180aa5b56: shl rdi, 0x19
    rdi = t282;

    // 0x180aa5b5a: or rcx, rdi
    rcx = t283;

    // 0x180aa5b5d: mov rdi, r8
    rdi = v16510;

    // 0x180aa5b60: shr rdi, 0x32
    rdi = t284;

    // 0x180aa5b6d: sete r9b
    r9 = t285;

    // 0x180aa5b71: and r9d, esi
    r9 = t286;

    // 0x180aa5b74: add r9d, edi
    r9 = t287;

    // 0x180aa5b81: and r15, rcx
    r15 = t288;

    // 0x180aa5b84: shl r9, 0x32
    r9 = t289;

    // 0x180aa5b88: or r15, r9
    r15 = t290;

    // 0x180aa5b90: mov edx, r8d
    rdx = t291;

    // 0x180aa5b93: and edx, ecx
    rdx = t292;

    // 0x180aa5b95: and eax, ecx
    rax = t293;

    // 0x180aa5b97: mov rsi, r8
    rsi = v16510;

    // 0x180aa5b9a: shr rsi, 0x1f
    rsi = t294;

    // 0x180aa5b9e: mov edi, esi
    rdi = t295;

    // 0x180aa5ba0: and edi, ecx
    rdi = t296;

    // 0x180aa5ba4: adc esi, 0
    rsi = t297;

    // 0x180aa5ba7: and ecx, esi
    rcx = t298;

    // 0x180aa5ba9: shl rsi, 0x1f
    rsi = t299;

    // 0x180aa5bad: or rax, rsi
    rax = t300;

    // 0x180aa5bb0: mov rdx, r8
    rdx = v16510;

    // 0x180aa5bb3: shr rdx, 0x3e
    rdx = t301;

    // 0x180aa5bb9: adc dl, 0
    rdx = t302;

    // 0x180aa5bc6: and r11, rax
    r11 = t303;

    // 0x180aa5bc9: movzx eax, dl
    rax = t304;

    // 0x180aa5bcc: shl rax, 0x3e
    rax = t305;

    // 0x180aa5bd0: or r11, rax
    r11 = t306;

    // 0x180aa5be4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15317;

    // 0x180aa5be8: add rax, rcx
    rax = t307;

    // 0x180aa5beb: neg rax
    rax = t308;

    // 0x180aa5bee: add rax, rbp
    rax = t309;

    // 0x180aa5bf1: add rax, -0x128
    rax = t310;

    // 0x180aa5c01: add rcx, rax
    rcx = t311;

    // 0x180aa5c47: mov r8, qword ptr [rbp - 0x68]
    r8 = v15408;

    // 0x180aa5c4b: imul rdi, r8
    rdi = t312;

    // 0x180aa5c4f: lea rcx, [rdi + 0xfff]
    rcx = t313;

    // 0x180aa5c56: shr rcx, 0x3f
    rcx = t314;

    // 0x180aa5c5a: lea r10, [rdx + r8]
    r10 = t315;

    // 0x180aa5c5e: shr r10, 0x3f
    r10 = t316;

    // 0x180aa5c62: mov ebx, r10d
    rbx = t317;

    // 0x180aa5c65: and bl, cl
    rbx = t318;

    // 0x180aa5c67: xor bl, cl
    rbx = t319;

    // 0x180aa5c73: mov r14, r8
    r14 = v16893;

    // 0x180aa5c76: xor r14, r9
    r14 = t320;

    // 0x180aa5c79: imul r14, r9
    r14 = t321;

    // 0x180aa5c7d: mov rcx, r14
    rcx = v16945;

    // 0x180aa5c80: shr rcx, 0x3c
    rcx = t322;

    // 0x180aa5c84: mov rsi, r14
    rsi = v16945;

    // 0x180aa5c87: shr rsi, 0x20
    rsi = t323;

    // 0x180aa5c8b: shr rsi, cl
    rsi = t324;

    // 0x180aa5c98: mov rdx, r8
    rdx = v16893;

    // 0x180aa5c9b: xor rdx, r13
    rdx = t325;

    // 0x180aa5c9e: imul rdx, r13
    rdx = t326;

    // 0x180aa5ca2: mov rcx, rdx
    rcx = v16985;

    // 0x180aa5ca5: shr rcx, 0x3c
    rcx = t327;

    // 0x180aa5ca9: mov rax, rdx
    rax = v16985;

    // 0x180aa5cac: shr rax, 0x20
    rax = t328;

    // 0x180aa5cb0: shr rax, cl
    rax = t329;

    // 0x180aa5cb3: xor rsi, r14
    rsi = t330;

    // 0x180aa5cb6: imul rsi, r9
    rsi = t331;

    // 0x180aa5cba: xor rax, rdx
    rax = t332;

    // 0x180aa5cbd: imul rax, r13
    rax = t333;

    // 0x180aa5cc1: xor rax, rsi
    rax = t334;

    // 0x180aa5cce: xor r9, rax
    r9 = t335;

    // 0x180aa5cdb: mov rdx, r8
    rdx = v16893;

    // 0x180aa5cde: xor rdx, rax
    rdx = t336;

    // 0x180aa5ce1: imul rdx, rax
    rdx = t337;

    // 0x180aa5ce5: mov rcx, rdx
    rcx = v17063;

    // 0x180aa5ce8: shr rcx, 0x3c
    rcx = t338;

    // 0x180aa5cec: mov r13, rdx
    r13 = v17063;

    // 0x180aa5cef: shr r13, 0x20
    r13 = t339;

    // 0x180aa5cf3: shr r13, cl
    r13 = t340;

    // 0x180aa5cf6: xor r13, rdx
    r13 = t341;

    // 0x180aa5cf9: imul r13, rax
    r13 = t342;

    // 0x180aa5cfd: xor r13, rsi
    r13 = t343;

    // 0x180aa5d0a: xor r14, r13
    r14 = t344;

    // 0x180aa5d17: mov rdx, r8
    rdx = v16893;

    // 0x180aa5d1a: xor rdx, rax
    rdx = t345;

    // 0x180aa5d1d: imul rdx, rax
    rdx = t346;

    // 0x180aa5d21: mov rcx, rdx
    rcx = v17130;

    // 0x180aa5d24: shr rcx, 0x3c
    rcx = t347;

    // 0x180aa5d28: mov r13, rdx
    r13 = v17130;

    // 0x180aa5d2b: shr r13, 0x20
    r13 = t348;

    // 0x180aa5d2f: shr r13, cl
    r13 = t349;

    // 0x180aa5d32: or r14, r9
    r14 = t350;

    // 0x180aa5d35: xor r13, rdx
    r13 = t351;

    // 0x180aa5d38: imul r13, rax
    r13 = t352;

    // 0x180aa5d3c: xor r13, rsi
    r13 = t353;

    // 0x180aa5d49: xor rax, r13
    rax = t354;

    // 0x180aa5d4c: sub r11, r15
    r11 = t355;

    // 0x180aa5d4f: imul r11, qword ptr [rbp - 0x18]
    r11 = v17193;

    // 0x180aa5d54: or rax, r14
    rax = t356;

    // 0x180aa5d57: not bl
    rbx = t357;

    // 0x180aa5d59: setne r9b
    r9 = t358;

    // 0x180aa5d5d: and r9b, bl
    r9 = t359;

    // 0x180aa5d67: xor al, r9b
    rax = t360;

    // 0x180aa5d6a: and al, r10b
    rax = t361;

    // 0x180aa5d6d: mov ebx, eax
    rbx = t362;

    // 0x180aa5d8a: add r14, rdi
    r14 = t363;

    // 0x180aa5d8d: shr r14, 0x3f
    r14 = t364;

    // 0x180aa5d91: mov rdx, r8
    rdx = v16893;

    // 0x180aa5d94: shr rdx, 0x3f
    rdx = t365;

    // 0x180aa5da2: mov r10, r8
    r10 = v16893;

    // 0x180aa5da5: xor r8, rsi
    r8 = t366;

    // 0x180aa5da8: imul r8, rsi
    r8 = t367;

    // 0x180aa5dac: mov rcx, r8
    rcx = v17298;

    // 0x180aa5daf: shr rcx, 0x3c
    rcx = t368;

    // 0x180aa5db3: mov rax, r8
    rax = v17298;

    // 0x180aa5db6: shr rax, 0x20
    rax = t369;

    // 0x180aa5dba: shr rax, cl
    rax = t370;

    // 0x180aa5dbd: mov edi, edx
    rdi = t371;

    // 0x180aa5dbf: and dil, r14b
    rdi = t372;

    // 0x180aa5dc2: xor dil, r14b
    rdi = t373;

    // 0x180aa5dc5: xor rax, r8
    rax = t374;

    // 0x180aa5dc8: imul rax, rsi
    rax = t375;

    // 0x180aa5dd6: mov r8, r10
    r8 = v17289;

    // 0x180aa5dd9: xor r8, rsi
    r8 = t376;

    // 0x180aa5ddc: imul r8, rsi
    r8 = t377;

    // 0x180aa5de0: mov rcx, r8
    rcx = v17366;

    // 0x180aa5de3: shr rcx, 0x3c
    rcx = t378;

    // 0x180aa5de7: mov r14, r8
    r14 = v17366;

    // 0x180aa5dea: shr r14, 0x20
    r14 = t379;

    // 0x180aa5dee: shr r14, cl
    r14 = t380;

    // 0x180aa5df1: xor r14, r8
    r14 = t381;

    // 0x180aa5df4: imul r14, rsi
    r14 = t382;

    // 0x180aa5df8: xor r14, rax
    r14 = t383;

    // 0x180aa5e05: mov r8, r10
    r8 = v17289;

    // 0x180aa5e08: xor r8, rsi
    r8 = t384;

    // 0x180aa5e0b: imul r8, rsi
    r8 = t385;

    // 0x180aa5e0f: mov rcx, r8
    rcx = v17424;

    // 0x180aa5e12: shr rcx, 0x3c
    rcx = t386;

    // 0x180aa5e16: mov r13, r8
    r13 = v17424;

    // 0x180aa5e19: shr r13, 0x20
    r13 = t387;

    // 0x180aa5e1d: shr r13, cl
    r13 = t388;

    // 0x180aa5e2a: xor rcx, r14
    rcx = t389;

    // 0x180aa5e2d: xor r13, r8
    r13 = t390;

    // 0x180aa5e30: imul r13, rsi
    r13 = t391;

    // 0x180aa5e34: xor r13, rax
    r13 = t392;

    // 0x180aa5e41: xor r14, r13
    r14 = t393;

    // 0x180aa5e44: or r14, rcx
    r14 = t394;

    // 0x180aa5e51: mov r8, r10
    r8 = v17289;

    // 0x180aa5e54: xor r8, rsi
    r8 = t395;

    // 0x180aa5e57: imul r8, rsi
    r8 = t396;

    // 0x180aa5e5b: mov rcx, r8
    rcx = v17507;

    // 0x180aa5e5e: shr rcx, 0x3c
    rcx = t397;

    // 0x180aa5e62: mov r13, r8
    r13 = v17507;

    // 0x180aa5e65: shr r13, 0x20
    r13 = t398;

    // 0x180aa5e69: shr r13, cl
    r13 = t399;

    // 0x180aa5e6c: xor r13, r8
    r13 = t400;

    // 0x180aa5e6f: imul r13, rsi
    r13 = t401;

    // 0x180aa5e73: xor r13, rax
    r13 = t402;

    // 0x180aa5e80: xor rax, r13
    rax = t403;

    // 0x180aa5e83: xor bl, r9b
    rbx = t404;

    // 0x180aa5e89: or rax, r14
    rax = t405;

    // 0x180aa5e8c: not dil
    rdi = t406;

    // 0x180aa5e8f: setne al
    rax = t407;

    // 0x180aa5e92: and al, dil
    rax = t408;

    // 0x180aa5e95: xor r12b, al
    r12 = t409;

    // 0x180aa5e98: and r12b, dl
    r12 = t410;

    // 0x180aa5e9b: xor r12b, al
    r12 = t411;

    // 0x180aa5ea2: or r12b, bl
    r12 = t412;

    // 0x180aa5ea5: movzx eax, r12b
    rax = t413;

    // 0x180aa5ea9: imul rax, qword ptr [rbp - 0x48]
    rax = t414;

    // 0x180aa5eae: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15317;

    // 0x180aa5eb2: sub rcx, r15
    rcx = t415;

    // 0x180aa5eb5: add rcx, qword ptr [rbp - 8]
    rcx = t416;

    // 0x180aa5eb9: lea rdx, [r11 + r15]
    rdx = t417;

    // 0x180aa5ebd: sub rcx, r11
    rcx = t418;

    // 0x180aa5eca: add rsi, rcx
    rsi = t419;

    // 0x180aa5ecd: add rsi, rax
    rsi = t420;

    // 0x180aa5ed0: mov r10, qword ptr [rbp - 0x38]
    r10 = v16172;

    // 0x180aa5ee6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16170;

    // 0x180aa5f0a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v15159;

    // 0x180aa5f0e: imul rdx, rbx
    rdx = v17716;

    // 0x180aa5f12: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15176;

    // 0x180aa5f3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v15395;

    // 0x180aa5f41: mov r8, r9
    r8 = v17776;

    // 0x180aa5f44: xor r8, rdi
    r8 = v17774;

    // 0x180aa5f4b: mov rcx, r8
    rcx = v17787;

    // 0x180aa5f52: mov rdx, r8
    rdx = v17787;

    // 0x180aa5f60: add rax, rsi
    rax = v17766;

    // 0x180aa5f74: mov r8, r9
    r8 = v17776;

    // 0x180aa5f77: mov r11, r9
    r11 = v17776;

    // 0x180aa5f7a: xor r8, rdi
    r8 = v17839;

    // 0x180aa5f81: mov rcx, r8
    rcx = v17852;

    // 0x180aa5f88: mov rsi, r8
    rsi = v17852;

    // 0x180aa5f9c: mov r10, r11
    r10 = v17843;

    // 0x180aa5f9f: mov r15, r11
    r15 = v17843;

    // 0x180aa5fa2: xor r10, r9
    r10 = v17881;

    // 0x180aa5fa9: mov rcx, r10
    rcx = v17894;

    // 0x180aa5fb0: mov r11, r10
    r11 = v17894;

    // 0x180aa5fe2: mov r9, r15
    r9 = v17885;

    // 0x180aa5fe5: mov r13, r15
    r13 = v17885;

    // 0x180aa5fe8: xor r9, rdi
    r9 = v17961;

    // 0x180aa5fef: mov rcx, r9
    rcx = v17974;

    // 0x180aa5ff6: mov r11, r9
    r11 = v17974;

    // 0x180aa6007: mov r15, qword ptr [rbp - 0x60]
    r15 = v15382;

    // 0x180aa600b: sub r15, r12
    r15 = v18014;

    // 0x180aa600e: imul r15, rbx
    r15 = v18016;

    // 0x180aa6012: add r15, r12
    r15 = v18024;

    // 0x180aa604b: mov r14, r13
    r14 = v17965;

    // 0x180aa604e: xor r14, r11
    r14 = v18089;

    // 0x180aa6055: mov rcx, r14
    rcx = v18100;

    // 0x180aa605c: mov r13, r14
    r13 = v18100;

    // 0x180aa608a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16046;

    // 0x180aa6091: or sil, cl
    rsi = t421;

    // 0x180aa609e: mov r13, qword ptr [rbp - 0x58]
    r13 = v16238;

    // 0x180aa60a2: mov r14, r13
    r14 = v18194;

    // 0x180aa60a5: xor r14, r11
    r14 = v18192;

    // 0x180aa60ac: mov rcx, r14
    rcx = v18205;

    // 0x180aa60b3: mov r8, r14
    r8 = v18205;

    // 0x180aa60bd: movzx r10d, sil
    r10 = t422;

    // 0x180aa60c1: imul r10, rdi
    r10 = t423;

    // 0x180aa60c5: add r10, rdx
    r10 = t424;

    // 0x180aa60d9: mov rdi, r13
    rdi = v18194;

    // 0x180aa60dc: mov r14, r13
    r14 = v18194;

    // 0x180aa60df: xor rdi, rdx
    rdi = v18261;

    // 0x180aa60e6: mov rcx, rdi
    rcx = v18274;

    // 0x180aa60ed: mov rsi, rdi
    rsi = v18274;

    // 0x180aa610b: mov rdi, r13
    rdi = v18194;

    // 0x180aa610e: xor rdi, rdx
    rdi = v18321;

    // 0x180aa6115: mov rcx, rdi
    rcx = v18332;

    // 0x180aa611c: mov r11, rdi
    r11 = v18332;

    // 0x180aa6154: sub rdx, r10
    rdx = t425;

    // 0x180aa6157: imul rdx, qword ptr [rbp - 0x28]
    rdx = v18399;

    // 0x180aa616d: mov r8, r13
    r8 = v18194;

    // 0x180aa6170: xor r8, rdi
    r8 = v18420;

    // 0x180aa6177: mov rcx, r8
    rcx = v18431;

    // 0x180aa617e: mov r13, r8
    r13 = v18431;

    // 0x180aa61c1: mov rdi, r14
    rdi = v18265;

    // 0x180aa61c4: xor rdi, rax
    rdi = v18517;

    // 0x180aa61cb: mov rcx, rdi
    rcx = v18528;

    // 0x180aa61d2: mov r8, rdi
    r8 = v18528;

    // 0x180aa61f1: mov rsi, r8
    rsi = v18577;

    // 0x180aa61f4: sub rsi, r10
    rsi = t426;

    // 0x180aa61f7: sub rsi, rdx
    rsi = t427;

    // 0x180aa6204: mov r15, r12
    r15 = v17684;

    // 0x180aa6207: xor r15, r11
    r15 = v18613;

    // 0x180aa620e: mov rcx, r15
    rcx = v18624;

    // 0x180aa6215: mov rax, r15
    rax = v18624;

    // 0x180aa6229: add r8, rsi
    r8 = t428;

    // 0x180aa623d: mov r15, r12
    r15 = v17684;

    // 0x180aa6240: xor r15, r11
    r15 = v18674;

    // 0x180aa6247: mov rcx, r15
    rcx = v18685;

    // 0x180aa624e: mov rsi, r15
    rsi = v18685;

    // 0x180aa626c: mov r15, r12
    r15 = v17684;

    // 0x180aa626f: xor r15, r11
    r15 = v18732;

    // 0x180aa6276: mov rcx, r15
    rcx = v18743;

    // 0x180aa627d: mov r13, r15
    r13 = v18743;

    // 0x180aa62ae: mov rdi, rsi
    rdi = v18808;

    // 0x180aa62bf: mov r11, r12
    r11 = v17684;

    // 0x180aa62c2: xor r11, rsi
    r11 = v18828;

    // 0x180aa62c9: mov rcx, r11
    rcx = v18839;

    // 0x180aa62d0: mov r15, r11
    r15 = v18839;

    // 0x180aa6306: mov rax, qword ptr [rbp - 0x38]
    rax = v16172;

    // 0x180aa630c: mov cl, byte ptr [rbp - 0x50]
    rcx = t429;

    // 0x180aa6311: mov sil, byte ptr [rbp - 0x10]
    rsi = t430;

    // 0x180aa631b: mov rdi, rbx
    rdi = v18937;

    // 0x180aa631e: or rdi, rax
    rdi = v18962;

    // 0x180aa6321: mov r14, rax
    r14 = v18962;

    // 0x180aa632c: lea rax, [r10 + rdx]
    rax = t431;

    // 0x180aa6330: add rax, r8
    rax = v18997;

    // 0x180aa633d: sub rcx, rax
    rcx = t432;

    // 0x180aa6344: add rax, rcx
    rax = v18999;

    // 0x180aa6351: sub r11, rax
    r11 = t433;

    // 0x180aa6354: add r10, qword ptr [rbp - 0x98]
    r10 = t434;

    // 0x180aa635b: add r10, rdx
    r10 = t435;

    // 0x180aa635e: add r10, r8
    r10 = v19047;

    // 0x180aa6361: add r10, rcx
    r10 = v19055;

    // 0x180aa636e: add rax, r10
    rax = t436;

    // 0x180aa637d: add rax, r11
    rax = v19073;

    // 0x180aa6380: mov r13, rax
    r13 = v19098;

    // 0x180aa6387: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15076;

    // 0x180aa638b: mov rax, qword ptr [rbp - 0xd0]
    rax = v15304;

    // 0x180aa6392: sub rcx, rax
    rcx = t437;

    // 0x180aa6395: imul rcx, qword ptr [rbp - 0x28]
    rcx = v19123;

    // 0x180aa639a: add rcx, rax
    rcx = t438;

    // 0x180aa639d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15089;

    // 0x180aa63a4: sub rsi, rcx
    rsi = t439;

    // 0x180aa63a7: mov rdx, r9
    rdx = v18559;

    // 0x180aa63b1: mov r8, r12
    r8 = v17684;

    // 0x180aa63be: mov r11, rax
    r11 = v19159;

    // 0x180aa63c1: or r11, r10
    r11 = v19174;

    // 0x180aa63c4: add r10, rax
    r10 = v19174;

    // 0x180aa63ca: add r11, rax
    r11 = v19193;

    // 0x180aa63f6: sub rax, rcx
    rax = t440;

    // 0x180aa63f9: add rax, r15
    rax = v19266;

    // 0x180aa63fc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v16170;

    // 0x180aa6411: mov r11, qword ptr [rbp - 0x40]
    r11 = v15317;

    // 0x180aa6415: and r11d, r10d
    r11 = t441;

    // 0x180aa6418: sub rax, rdx
    rax = v19274;

    // 0x180aa641f: sub r11, rcx
    r11 = t442;

    // 0x180aa6422: sub r11, rdx
    r11 = v19323;

    // 0x180aa6425: add rdx, rax
    rdx = v19319;

    // 0x180aa6428: sub r11, rax
    r11 = v19331;

    // 0x180aa642b: lea rax, [rdx + rcx]
    rax = v19135;

    // 0x180aa642f: mov rcx, rsi
    rcx = v19145;

    // 0x180aa6432: sub rcx, rdx
    rcx = v19357;

    // 0x180aa6439: add rax, r11
    rax = v19355;

    // 0x180aa643c: sub rcx, r11
    rcx = v19359;

    // 0x180aa643f: mov r14, qword ptr [rbp - 0x10]
    r14 = v19081;

    // 0x180aa6447: add rcx, rax
    rcx = v19371;

    // 0x180aa644a: mov r12, qword ptr [rbp - 0x70]
    r12 = v15061;

    // 0x180aa648b: mov r13, qword ptr [rbp - 0xe8]
    r13 = v15369;

    // 0x180aa6492: xor r11, r13
    r11 = t443;

    // 0x180aa6495: mov r15, r11
    r15 = v19465;

    // 0x180aa6498: neg r15
    r15 = t444;

    // 0x180aa649b: mov rax, r8
    rax = v19161;

    // 0x180aa649e: sub rax, r11
    rax = t445;

    // 0x180aa64a1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15242;

    // 0x180aa64a5: imul rax, rdx
    rax = v19484;

    // 0x180aa64a9: mov rcx, r15
    rcx = v19474;

    // 0x180aa64ac: sub rcx, rax
    rcx = t446;

    // 0x180aa64af: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v15102;

    // 0x180aa64b6: add rsi, rcx
    rsi = t447;

    // 0x180aa64b9: xor r13, r10
    r13 = t448;

    // 0x180aa64bc: add r13, rcx
    r13 = t449;

    // 0x180aa64bf: add rax, r11
    rax = t450;

    // 0x180aa64c2: mov r8, r9
    r8 = v18559;

    // 0x180aa64c5: mov rcx, r9
    rcx = v18559;

    // 0x180aa64cc: add rax, rcx
    rax = v19533;

    // 0x180aa64cf: sub r13, rcx
    r13 = v19525;

    // 0x180aa64d2: sub rsi, rcx
    rsi = v19510;

    // 0x180aa64d5: mov rcx, rsi
    rcx = v19565;

    // 0x180aa64dd: add rax, r13
    rax = v19549;

    // 0x180aa64e0: sub rcx, r13
    rcx = v19573;

    // 0x180aa64e7: add rcx, rax
    rcx = v19579;

    // 0x180aa64ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15115;

    // 0x180aa64f6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v16101;

    // 0x180aa64fd: sub rcx, rsi
    rcx = t451;

    // 0x180aa6500: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v16018;

    // 0x180aa6507: add rdi, rcx
    rdi = t452;

    // 0x180aa6514: mov r9, qword ptr [rbp - 0xa8]
    r9 = v18076;

    // 0x180aa651e: or r9, qword ptr [rbp - 0x90]
    r9 = v16046;

    // 0x180aa6525: imul r9, rdi
    r9 = t453;

    // 0x180aa6529: mov rax, rcx
    rax = v19622;

    // 0x180aa652c: add rax, qword ptr [rbp - 0xb8]
    rax = t454;

    // 0x180aa6533: sub rax, r9
    rax = t455;

    // 0x180aa6536: imul rax, rdx
    rax = v19687;

    // 0x180aa653a: add rax, r9
    rax = t456;

    // 0x180aa653d: mov r13, qword ptr [rbp - 0x100]
    r13 = v15291;

    // 0x180aa6544: sub r13, rax
    r13 = t457;

    // 0x180aa6547: mov rdx, rax
    rdx = v19699;

    // 0x180aa654a: sub r13, rsi
    r13 = t458;

    // 0x180aa654d: mov r9, qword ptr [rbp - 0x68]
    r9 = v15408;

    // 0x180aa6551: sub r9, rsi
    r9 = t459;

    // 0x180aa6554: lea rcx, [rax + rsi]
    rcx = t460;

    // 0x180aa6566: mov rax, rdi
    rax = v19741;

    // 0x180aa6569: sub rax, rdx
    rax = t461;

    // 0x180aa656c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v16874;

    // 0x180aa6573: sub rsi, rdx
    rsi = t462;

    // 0x180aa6576: add rax, r9
    rax = t463;

    // 0x180aa6579: add rsi, r9
    rsi = t464;

    // 0x180aa657c: mov r9, r13
    r9 = v19719;

    // 0x180aa657f: mov rdx, r8
    rdx = v19541;

    // 0x180aa658d: sub rax, r9
    rax = v19768;

    // 0x180aa659a: add rax, r8
    rax = t465;

    // 0x180aa65a1: sub rsi, r9
    rsi = v19776;

    // 0x180aa65a4: add r9, rax
    r9 = v19821;

    // 0x180aa65a7: sub rsi, rax
    rsi = v19825;

    // 0x180aa65aa: add rcx, r9
    rcx = v19737;

    // 0x180aa65ad: mov rax, r13
    rax = v19719;

    // 0x180aa65b0: sub rax, r9
    rax = v19857;

    // 0x180aa65b3: mov r14, qword ptr [rbp - 0x50]
    r14 = v18962;

    // 0x180aa65bb: add rcx, rsi
    rcx = v19849;

    // 0x180aa65be: sub rax, rsi
    rax = v19859;

    // 0x180aa65c1: mov r12, qword ptr [rbp - 0x10]
    r12 = v19081;

    // 0x180aa65c9: add rax, rcx
    rax = v19873;

    // 0x180aa65cc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15061;

    // 0x180aa65d7: mov r8, qword ptr [rbp - 0x40]
    r8 = v15317;

    // 0x180aa65db: mov rax, r8
    rax = v19916;

    // 0x180aa65de: sub rax, r11
    rax = t466;

    // 0x180aa65e1: mov r9, rdx
    r9 = v19786;

    // 0x180aa65e4: or r9, qword ptr [rbp - 0x28]
    r9 = v15242;

    // 0x180aa65e8: imul r9, rax
    r9 = v19920;

    // 0x180aa65ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v16170;

    // 0x180aa65f8: mov r13, qword ptr [rbp - 8]
    r13 = v17684;

    // 0x180aa6601: sub r15, r9
    r15 = t467;

    // 0x180aa6604: lea rdx, [r15 + r13]
    rdx = v19969;

    // 0x180aa660c: add r9, rdx
    r9 = v19937;

    // 0x180aa660f: shr r8, cl
    r8 = t468;

    // 0x180aa6612: add r15, r8
    r15 = t469;

    // 0x180aa6615: sub r15, rdx
    r15 = v19998;

    // 0x180aa6618: add r11, r9
    r11 = t470;

    // 0x180aa661b: sub rax, r9
    rax = t471;

    // 0x180aa661e: mov rsi, r14
    rsi = v19867;

    // 0x180aa6625: add r11, r15
    r11 = v20014;

    // 0x180aa6628: sub rax, r15
    rax = v20022;

    // 0x180aa662b: mov r15, r12
    r15 = v19889;

    // 0x180aa6632: add rax, r11
    rax = v20036;

    // 0x180aa6635: mov r12, qword ptr [rbp - 0x70]
    r12 = v15061;

    // 0x180aa6641: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15343;

    // 0x180aa6648: mov rax, qword ptr [rbp - 0x78]
    rax = v15076;

    // 0x180aa664c: sub rcx, rax
    rcx = t472;

    // 0x180aa664f: mov r11, qword ptr [rbp - 0x28]
    r11 = v15242;

    // 0x180aa6653: imul rcx, r11
    rcx = v20083;

    // 0x180aa6657: add rcx, rax
    rcx = t473;

    // 0x180aa665a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15330;

    // 0x180aa6661: sub rdx, rcx
    rdx = t474;

    // 0x180aa6664: mov r14, qword ptr [rbp - 0xa0]
    r14 = v19541;

    // 0x180aa666b: mov rax, r14
    rax = v20115;

    // 0x180aa6672: sub r13, rcx
    r13 = t475;

    // 0x180aa6675: sub r13, rax
    r13 = v20123;

    // 0x180aa667c: sub r8, rcx
    r8 = t476;

    // 0x180aa667f: sub r8, rax
    r8 = v20143;

    // 0x180aa6682: add rax, r13
    rax = v20139;

    // 0x180aa6685: sub r8, r13
    r8 = v20151;

    // 0x180aa6688: add rcx, rax
    rcx = v20097;

    // 0x180aa668b: sub rdx, rax
    rdx = v20107;

    // 0x180aa6692: add rcx, r8
    rcx = v20175;

    // 0x180aa6695: sub rdx, r8
    rdx = v20183;

    // 0x180aa669c: add rdx, rcx
    rdx = v20195;

    // 0x180aa66a7: mov rax, qword ptr [rbp - 0x118]
    rax = v15356;

    // 0x180aa66b1: or rsi, r15
    rsi = v20052;

    // 0x180aa66b4: or rbx, rsi
    rbx = v20244;

    // 0x180aa66bb: add r10, rax
    r10 = v20234;

    // 0x180aa66c6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v16468;

    // 0x180aa66cd: mov rax, qword ptr [rbp - 8]
    rax = v17684;

    // 0x180aa66d1: sub rdx, rax
    rdx = v20281;

    // 0x180aa66d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15395;

    // 0x180aa66d8: sub rcx, rax
    rcx = v20293;

    // 0x180aa66df: add rax, rdx
    rax = v20303;

    // 0x180aa66e2: sub rcx, rdx
    rcx = v20295;

    // 0x180aa66e5: or rbx, r14
    rbx = v20115;

    // 0x180aa66ec: add rbx, rax
    rbx = v20307;

    // 0x180aa670e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v18906;

    // 0x180aa6714: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v16140;

    // 0x180aa671b: or rcx, rsi
    rcx = v20389;

    // 0x180aa671e: or rcx, rdx
    rcx = v20391;

    // 0x180aa6721: imul rcx, rax
    rcx = v20355;

    // 0x180aa6725: add rdi, qword ptr [rbp - 0x68]
    rdi = t477;

    // 0x180aa6733: add rdi, rax
    rdi = t478;

    // 0x180aa6736: add rdi, rcx
    rdi = t479;

    // 0x180aa674b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15063;

    // 0x180aa6763: add rcx, rax
    rcx = v20462;

    // 0x180aa6791: imul rax, r11
    rax = v20512;

    // 0x180aa67a6: sub rax, rcx
    rax = v20514;

    // 0x180aa67bb: sub rax, rdx
    rax = v20532;

    // 0x180aa67cf: add rcx, qword ptr [rbp - 0x120]
    rcx = v15272;

    // 0x180aa67d6: add rcx, rdx
    rcx = v20576;

    // 0x180aa67d9: add rcx, rsi
    rcx = v20584;

    // 0x180aa67e9: add rax, qword ptr [rbp - 0x38]
    rax = t480;

    // 0x180aa67f4: pop rbp
    rbp = v14306;

    // 0x1803dd894: mov rsp, r12
    rsp = v20066;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14309;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19393;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19599;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19895;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14081;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14324;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v20058;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20215;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14516;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v20262;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14312;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14318;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20334;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v20427;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14123;

    // 0x180019c50: mov r15, r8
    r15 = v20650;

    // 0x180019c53: mov rbp, rdx
    rbp = v20660;

    // 0x180019c56: mov rsi, rcx
    rsi = v20658;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v18028;

    // 0x180019c6b: mov rdi, r9
    rdi = v20672;

    // 0x180019c6e: imul rdi, rdx
    rdi = t481;

    // 0x180019c72: mov r8, rdi
    r8 = v20838;

    // 0x180019c75: shr r8, 0x20
    r8 = t482;

    // 0x180019c79: mov rcx, rdi
    rcx = v20838;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t483;

    // 0x180019c80: shr r8, cl
    r8 = t484;

    // 0x180019e8d: pop rbx
    rbx = v20678;

    // 0x180019e8e: pop rbp
    rbp = v20700;

    // 0x180019e8f: pop rdi
    rdi = v20644;

    // 0x180019e90: pop rsi
    rsi = v20686;

    // 0x180019e91: pop r12
    r12 = v20680;

    // 0x180019e93: pop r13
    r13 = v20690;

    // 0x180019e95: pop r14
    r14 = v20670;

    // 0x180019e97: pop r15
    r15 = v20666;

    // 0x180390143: pop rax
    rax = v20698;

    // 0x18039025e: pop rbx
    rbx = v20884;

    // 0x18039025f: pop rax
    rax = v20973;

    // 0x1803901b4: pop rax
    rax = v21100;

    // 0x180b613ee: mov rax, qword ptr [r12]
    rax = v21527;

    // 0x1807eefd2: mov rbp, rsp
    rbp = v21620;

    // 0x1807eefd5: sub rsp, 0x170
    rsp = 0x7fff001fecc0;

    // 0x1807eefdc: mov rcx, r12
    rcx = v21523;

    // 0x1807eefdf: mov rax, qword ptr [r12]
    rax = v21560;

    // 0x1807eefea: mov rax, qword ptr [r12 + 8]
    rax = v20890;

    // 0x1807eeff3: mov rax, qword ptr [r12 + 0x38]
    rax = v20860;

    // 0x1807eefff: mov rax, qword ptr [r12 + 0x50]
    rax = v21084;

    // 0x1807ef00b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v21248;

    // 0x1807ef013: mov r12, qword ptr [r12 + 0x198]
    r12 = v21581;

    // 0x1807ef034: mov rax, rdi
    rax = v21696;

    // 0x1807ef037: mov r13, rdi
    r13 = v21696;

    // 0x1807ef051: mov r9, rax
    r9 = v21736;

    // 0x1807ef082: mov rax, qword ptr [rcx + 0x78]
    rax = v20853;

    // 0x1807ef091: mov rax, qword ptr [rcx + 0x80]
    rax = v20834;

    // 0x1807ef09f: mov rax, qword ptr [rcx + 0xb8]
    rax = v20902;

    // 0x1807ef0ad: mov rax, qword ptr [rcx + 0xc8]
    rax = v20672;

    // 0x1807ef0bb: mov rax, qword ptr [rcx + 0xf0]
    rax = v21097;

    // 0x1807ef0c9: mov rax, qword ptr [rcx + 0xf8]
    rax = v20896;

    // 0x1807ef0d7: mov rax, qword ptr [rcx + 0x120]
    rax = v20893;

    // 0x1807ef0e5: mov rax, qword ptr [rcx + 0x138]
    rax = v20899;

    // 0x1807ef10f: mov rax, qword ptr [rcx + 0x170]
    rax = v21261;

    // 0x1807ef11d: mov rax, qword ptr [rcx + 0x178]
    rax = v20887;

    // 0x1807ef179: mov rax, r9
    rax = v21761;

    // 0x1807ef1f1: mov rcx, r11
    rcx = v21719;

    // 0x1807ef1f7: mov rdi, rcx
    rdi = v22160;

    // 0x1807ef249: movdqu xmm0, xmmword ptr [r10 + r11]
    zmm0 = 0x9d10e19773221086;

    // 0x1807ef297: sub rdi, r13
    rdi = v22326;

    // 0x1807ef2a7: mov r11, qword ptr [rbp - 0x38]
    r11 = v21696;

    // 0x1807ef2ae: add r15, r13
    r15 = v22354;

    // 0x1807ef2b5: add r15, rax
    r15 = v22362;

    // 0x1807ef2bf: mov rax, qword ptr [rsi + r13]
    rax = v21784;

    // 0x1807ef2ca: mov rax, qword ptr [r8 + r13]
    rax = v21784;

    // 0x1807ef2d5: mov rax, qword ptr [r9 + r13]
    rax = v21784;

    // 0x1807ef2e0: mov rax, qword ptr [rbx + r13]
    rax = v21784;

    // 0x1807ef2eb: mov rax, qword ptr [r14 + r13]
    rax = v21784;

    // 0x1807ef315: mov rax, rcx
    rax = v22160;

    // 0x1807ef33c: sub rax, rdi
    rax = v22506;

    // 0x1807ef34f: add rsi, rdi
    rsi = v22532;

    // 0x1807ef35a: add rsi, r8
    rsi = v22540;

    // 0x1807ef37c: mov rsi, rcx
    rsi = v22160;

    // 0x1807ef398: imul rdi, r9
    rdi = v22607;

    // 0x1807ef3bc: mov rdi, rcx
    rdi = v22160;

    // 0x1807ef3cf: imul r8, r9
    r8 = v22671;

    // 0x1807ef403: imul rdx, r9
    rdx = v22722;

    // 0x1807ef445: mov r11, rdi
    r11 = v22701;

    // 0x1807ef4d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v21657;

    // 0x1807ef4d7: mov eax, r8d
    rax = t485;

    // 0x1807ef4da: and eax, r14d
    rax = t486;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    rdx = t487;

    // 0x1807ef4e1: mov r10d, edx
    r10 = t487;

    // 0x1807ef4e4: and r10d, r14d
    r10 = t488;

    // 0x1807ef4e7: mov rcx, r8
    rcx = v23074;

    // 0x1807ef4ea: shr rcx, 0x1c
    rcx = t489;

    // 0x1807ef4ee: mov esi, ecx
    rsi = t490;

    // 0x1807ef4f0: and esi, r14d
    rsi = t491;

    // 0x1807ef4f6: adc ecx, 0
    rcx = t492;

    // 0x1807ef4f9: mov eax, ecx
    rax = t492;

    // 0x1807ef4fb: shl rcx, 0x1c
    rcx = t493;

    // 0x1807ef4ff: or r10, rcx
    r10 = t494;

    // 0x1807ef502: and eax, r14d
    rax = t495;

    // 0x1807ef505: mov rcx, r8
    rcx = v23074;

    // 0x1807ef508: shr rcx, 0x38
    rcx = t496;

    // 0x1807ef50e: adc cl, 0
    rcx = t497;

    // 0x1807ef511: movzx eax, cl
    rax = t498;

    // 0x1807ef514: shl rax, 0x38
    rax = t499;

    // 0x1807ef522: and r10, rcx
    r10 = t500;

    // 0x1807ef525: sub r10, r13
    r10 = t501;

    // 0x1807ef528: add r10, rax
    r10 = t502;

    // 0x1807ef52b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v22275;

    // 0x1807ef52f: imul r10, rsi
    r10 = v23214;

    // 0x1807ef538: mov ecx, r8d
    rcx = t503;

    // 0x1807ef53b: and ecx, eax
    rcx = t504;

    // 0x1807ef53d: and edx, eax
    rdx = t505;

    // 0x1807ef53f: mov r9, r8
    r9 = v23074;

    // 0x1807ef542: shr r9, 0x19
    r9 = t506;

    // 0x1807ef546: mov ebx, r9d
    rbx = t507;

    // 0x1807ef549: and ebx, eax
    rbx = t508;

    // 0x1807ef54d: adc r9d, 0
    r9 = t509;

    // 0x1807ef551: and eax, r9d
    rax = t510;

    // 0x1807ef554: shl r9, 0x19
    r9 = t511;

    // 0x1807ef558: or rdx, r9
    rdx = t512;

    // 0x1807ef55b: mov rcx, r8
    rcx = v23074;

    // 0x1807ef55e: shr rcx, 0x32
    rcx = t513;

    // 0x1807ef564: adc cx, 0
    rcx = t514;

    // 0x1807ef572: and rax, rdx
    rax = t515;

    // 0x1807ef575: movzx ecx, cx
    rcx = t516;

    // 0x1807ef578: shl rcx, 0x32
    rcx = t517;

    // 0x1807ef57c: sub rax, r13
    rax = t518;

    // 0x1807ef57f: add rax, rcx
    rax = t519;

    // 0x1807ef582: lea r9, [r10 + r13]
    r9 = t520;

    // 0x1807ef586: sub rax, r10
    rax = t521;

    // 0x1807ef596: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21761;

    // 0x1807ef59d: sub rcx, r10
    rcx = t522;

    // 0x1807ef5a0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v22243;

    // 0x1807ef5a8: add r9, rax
    r9 = v23369;

    // 0x1807ef5af: sub rcx, rax
    rcx = v23398;

    // 0x1807ef5bc: add r13, rcx
    r13 = t523;

    // 0x1807ef5ec: imul rcx, rsi
    rcx = v23468;

    // 0x1807ef604: add rsi, rcx
    rsi = v23493;

    // 0x1807ef607: mov rax, qword ptr [rbp - 0x68]
    rax = v21717;

    // 0x1807ef60b: imul r13, rax
    r13 = 0x0;

    // 0x1807ef629: mov rsi, qword ptr [rbp - 0x78]
    rsi = v22573;

    // 0x1807ef635: mov rdi, qword ptr [rbp - 0x70]
    rdi = v22451;

    // 0x1807ef643: mov r15, rsi
    r15 = v23577;

    // 0x1807ef650: mov r9, rdi
    r9 = v23590;

    // 0x1807ef67f: or r10, r15
    r10 = v23710;

    // 0x1807ef685: mov r15, rsi
    r15 = v23577;

    // 0x1807ef6de: or r10, rax
    r10 = v23862;

    // 0x1807ef6eb: mov rdi, r8
    rdi = v23074;

    // 0x1807ef6ee: xor rdi, rax
    rdi = t524;

    // 0x1807ef6f1: imul rdi, rax
    rdi = t525;

    // 0x1807ef6f5: mov rcx, rdi
    rcx = v23887;

    // 0x1807ef6f8: shr rcx, 0x3c
    rcx = t526;

    // 0x1807ef6fc: mov r11, rdi
    r11 = v23887;

    // 0x1807ef6ff: shr r11, 0x20
    r11 = t527;

    // 0x1807ef703: shr r11, cl
    r11 = t528;

    // 0x1807ef710: mov r9, r8
    r9 = v23074;

    // 0x1807ef713: xor r9, rdx
    r9 = t529;

    // 0x1807ef716: imul r9, rdx
    r9 = t530;

    // 0x1807ef71a: mov rcx, r9
    rcx = v23927;

    // 0x1807ef71d: shr rcx, 0x3c
    rcx = t531;

    // 0x1807ef721: mov rsi, r9
    rsi = v23927;

    // 0x1807ef724: shr rsi, 0x20
    rsi = t532;

    // 0x1807ef728: shr rsi, cl
    rsi = t533;

    // 0x1807ef72b: xor r11, rdi
    r11 = t534;

    // 0x1807ef72e: imul r11, rax
    r11 = t535;

    // 0x1807ef732: xor rsi, r9
    rsi = t536;

    // 0x1807ef735: imul rsi, rdx
    rsi = t537;

    // 0x1807ef743: mov rdi, r8
    rdi = v23074;

    // 0x1807ef746: xor rdi, rdx
    rdi = t538;

    // 0x1807ef749: imul rdi, rdx
    rdi = t539;

    // 0x1807ef74d: mov rcx, rdi
    rcx = v23989;

    // 0x1807ef750: shr rcx, 0x3c
    rcx = t540;

    // 0x1807ef754: mov rax, rdi
    rax = v23989;

    // 0x1807ef757: shr rax, 0x20
    rax = t541;

    // 0x1807ef75b: shr rax, cl
    rax = t542;

    // 0x1807ef75e: xor rax, rdi
    rax = t543;

    // 0x1807ef761: imul rax, rdx
    rax = t544;

    // 0x1807ef765: xor rax, rsi
    rax = t545;

    // 0x1807ef772: mov rdi, r8
    rdi = v23074;

    // 0x1807ef775: xor rdi, rdx
    rdi = t546;

    // 0x1807ef778: imul rdi, rdx
    rdi = t547;

    // 0x1807ef77c: mov rcx, rdi
    rcx = v24047;

    // 0x1807ef77f: shr rcx, 0x3c
    rcx = t548;

    // 0x1807ef783: mov r9, rdi
    r9 = v24047;

    // 0x1807ef786: shr r9, 0x20
    r9 = t549;

    // 0x1807ef78a: shr r9, cl
    r9 = t550;

    // 0x1807ef797: xor rcx, rax
    rcx = t551;

    // 0x1807ef79a: xor r9, rdi
    r9 = t552;

    // 0x1807ef79d: imul r9, rdx
    r9 = t553;

    // 0x1807ef7a1: xor r9, rsi
    r9 = t554;

    // 0x1807ef7ae: xor rdx, r9
    rdx = t555;

    // 0x1807ef7b1: mov rax, qword ptr [rbp - 0x90]
    rax = v21898;

    // 0x1807ef7bf: sub rax, r10
    rax = v24112;

    // 0x1807ef7c2: mov r15, qword ptr [rbp - 0x10]
    r15 = v22243;

    // 0x1807ef7ca: add rax, r10
    rax = v23869;

    // 0x1807ef7d1: xor r11, rsi
    r11 = t556;

    // 0x1807ef7e5: add rax, r11
    rax = t557;

    // 0x1807ef7ea: or rdx, rcx
    rdx = t558;

    // 0x1807ef7ed: sete dil
    rdi = t559;

    // 0x1807ef7fb: xor r8, rdx
    r8 = t560;

    // 0x1807ef7fe: imul r8, rdx
    r8 = t561;

    // 0x1807ef802: mov rcx, r8
    rcx = v24211;

    // 0x1807ef805: shr rcx, 0x3c
    rcx = t562;

    // 0x1807ef809: mov r11, r8
    r11 = v24211;

    // 0x1807ef80c: shr r11, 0x20
    r11 = t563;

    // 0x1807ef810: shr r11, cl
    r11 = t564;

    // 0x1807ef813: xor r11, r8
    r11 = t565;

    // 0x1807ef816: imul r11, rdx
    r11 = t566;

    // 0x1807ef81a: xor r11, rsi
    r11 = t567;

    // 0x1807ef82a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v23054;

    // 0x1807ef82e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v22755;

    // 0x1807ef832: mov rsi, qword ptr [rbp - 0x20]
    rsi = v22730;

    // 0x1807ef839: mov rcx, qword ptr [rbp - 0x58]
    rcx = v23412;

    // 0x1807ef83d: mov r14, qword ptr [r13 + rcx]
    r14 = 0x0;

    // 0x1807ef847: sete cl
    rcx = t568;

    // 0x1807ef84a: and ecx, edi
    rcx = t569;

    // 0x1807ef84c: mov r10, rcx
    r10 = v24290;

    // 0x1807ef860: mov r8, r14
    r8 = v24283;

    // 0x1807ef863: xor r8, rdi
    r8 = v24310;

    // 0x1807ef86a: mov rcx, r8
    rcx = v24321;

    // 0x1807ef871: mov rsi, r8
    rsi = v24321;

    // 0x1807ef885: mov r11, r14
    r11 = v24283;

    // 0x1807ef888: xor r11, r9
    r11 = v24350;

    // 0x1807ef88b: imul r11, r9
    r11 = 0x39be199a3d76d849;

    // 0x1807ef88f: mov rcx, r11
    rcx = v24361;

    // 0x1807ef896: mov rdx, r11
    rdx = v24361;

    // 0x1807ef8aa: imul rdx, r9
    rdx = 0x783bfc0c142751d2;

    // 0x1807ef8c8: mov r8, r14
    r8 = v24283;

    // 0x1807ef8cb: xor r8, rsi
    r8 = v24428;

    // 0x1807ef8d2: mov rcx, r8
    rcx = v24439;

    // 0x1807ef8d9: mov r9, r8
    r9 = v24439;

    // 0x1807ef8ea: xor r9, rdx
    r9 = 0xafb6ab3adeeab4bc;

    // 0x1807ef8fa: imul rax, r10
    rax = t570;

    // 0x1807ef90a: mov r10, qword ptr [rbp - 0x18]
    r10 = v22275;

    // 0x1807ef90e: and r8d, r10d
    r8 = 0x1;

    // 0x1807ef91f: sub rsi, rax
    rsi = t571;

    // 0x1807ef922: add rsi, 0x20dde
    rsi = t572;

    // 0x1807ef929: imul rsi, r8
    rsi = v24544;

    // 0x1807ef92d: or rcx, rdi
    rcx = 0xffabfffdffbd7f9f;

    // 0x1807ef930: sete bl
    rbx = 0xd3c3f900;

    // 0x1807ef933: movabs rdi, 0xe36d62cacddcd88d
    rdi = 0xe36d62cacddcd88d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t573;
    *(uint8_t*)0x7fff001fee4e = t574;
    *(uint8_t*)0x7fff001fee4d = t575;
    *(uint8_t*)0x7fff001fee4c = t576;
    *(uint8_t*)0x7fff001fee4b = t577;
    *(uint8_t*)0x7fff001fee4a = t578;
    *(uint8_t*)0x7fff001fee49 = t579;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t580;
    *(uint8_t*)0x7fff001fee7e = t581;
    *(uint8_t*)0x7fff001fee7d = t582;
    *(uint8_t*)0x7fff001fee7c = t583;
    *(uint8_t*)0x7fff001fee7b = t584;
    *(uint8_t*)0x7fff001fee7a = t585;
    *(uint8_t*)0x7fff001fee79 = t586;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t587;
    *(uint8_t*)0x7fff001fee26 = t588;
    *(uint8_t*)0x7fff001fee25 = t589;
    *(uint8_t*)0x7fff001fee24 = t590;
    *(uint8_t*)0x7fff001fee23 = t591;
    *(uint8_t*)0x7fff001fee22 = t592;
    *(uint8_t*)0x7fff001fee21 = t593;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t608;
    *(uint8_t*)0x7fff001feee6 = t609;
    *(uint8_t*)0x7fff001feee5 = t610;
    *(uint8_t*)0x7fff001feee4 = t611;
    *(uint8_t*)0x7fff001feee3 = t612;
    *(uint8_t*)0x7fff001feee2 = t613;
    *(uint8_t*)0x7fff001feee1 = t614;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t615;
    *(uint8_t*)0x7fff001feefe = t616;
    *(uint8_t*)0x7fff001feefd = t617;
    *(uint8_t*)0x7fff001feefc = t618;
    *(uint8_t*)0x7fff001feefb = t619;
    *(uint8_t*)0x7fff001feefa = t620;
    *(uint8_t*)0x7fff001feef9 = t621;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t622;
    *(uint8_t*)0x7fff001fef0e = t623;
    *(uint8_t*)0x7fff001fef0d = t624;
    *(uint8_t*)0x7fff001fef0c = t625;
    *(uint8_t*)0x7fff001fef0b = t626;
    *(uint8_t*)0x7fff001fef0a = t627;
    *(uint8_t*)0x7fff001fef09 = t628;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t629;
    *(uint8_t*)0x7fff001fef36 = t630;
    *(uint8_t*)0x7fff001fef35 = t631;
    *(uint8_t*)0x7fff001fef34 = t632;
    *(uint8_t*)0x7fff001fef33 = t633;
    *(uint8_t*)0x7fff001fef32 = t634;
    *(uint8_t*)0x7fff001fef31 = t635;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t636;
    *(uint8_t*)0x7fff001fef66 = t637;
    *(uint8_t*)0x7fff001fef65 = t638;
    *(uint8_t*)0x7fff001fef64 = t639;
    *(uint8_t*)0x7fff001fef63 = t640;
    *(uint8_t*)0x7fff001fef62 = t641;
    *(uint8_t*)0x7fff001fef61 = t642;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t643;
    *(uint8_t*)0x7fff001fef7e = t644;
    *(uint8_t*)0x7fff001fef7d = t645;
    *(uint8_t*)0x7fff001fef7c = t646;
    *(uint8_t*)0x7fff001fef7b = t647;
    *(uint8_t*)0x7fff001fef7a = t648;
    *(uint8_t*)0x7fff001fef79 = t649;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t650;
    *(uint8_t*)0x7fff001fefbe = t651;
    *(uint8_t*)0x7fff001fefbd = t652;
    *(uint8_t*)0x7fff001fefbc = t653;
    *(uint8_t*)0x7fff001fefbb = t654;
    *(uint8_t*)0x7fff001fefba = t655;
    *(uint8_t*)0x7fff001fefb9 = t656;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bf208: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180221752: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180221763: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807eefd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t650;
    *(uint8_t*)0x7fff001fee36 = t651;
    *(uint8_t*)0x7fff001fee35 = t652;
    *(uint8_t*)0x7fff001fee34 = t653;
    *(uint8_t*)0x7fff001fee33 = t654;
    *(uint8_t*)0x7fff001fee32 = t655;
    *(uint8_t*)0x7fff001fee31 = t656;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807eefe3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1807eefef: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t657;
    *(uint8_t*)0x7fff001fedd6 = t658;
    *(uint8_t*)0x7fff001fedd5 = t659;
    *(uint8_t*)0x7fff001fedd4 = t660;
    *(uint8_t*)0x7fff001fedd3 = t661;
    *(uint8_t*)0x7fff001fedd2 = t662;
    *(uint8_t*)0x7fff001fedd1 = t663;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1807eeff8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t664;
    *(uint8_t*)0x7fff001fed2e = t665;
    *(uint8_t*)0x7fff001fed2d = t666;
    *(uint8_t*)0x7fff001fed2c = t667;
    *(uint8_t*)0x7fff001fed2b = t668;
    *(uint8_t*)0x7fff001fed2a = t669;
    *(uint8_t*)0x7fff001fed29 = t670;
    *(uint64_t*)0x7fff001fed28 = v2820;

    // 0x1807ef004: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v2833;

    // 0x1807ef027: cmp r12, rax
    *(bytes<0>*)<sym> = 0xede340381a9dec84;

    // 0x1807ef03a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x1807ef07b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1807ef086: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t671;
    *(uint8_t*)0x7fff001fed3e = t672;
    *(uint8_t*)0x7fff001fed3d = t673;
    *(uint8_t*)0x7fff001fed3c = t674;
    *(uint8_t*)0x7fff001fed3b = t675;
    *(uint8_t*)0x7fff001fed3a = t676;
    *(uint8_t*)0x7fff001fed39 = t677;
    *(uint64_t*)0x7fff001fed38 = v2953;

    // 0x1807ef098: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t678;
    *(uint8_t*)0x7fff001fed36 = t679;
    *(uint8_t*)0x7fff001fed35 = t680;
    *(uint8_t*)0x7fff001fed34 = t681;
    *(uint8_t*)0x7fff001fed33 = t682;
    *(uint8_t*)0x7fff001fed32 = t683;
    *(uint8_t*)0x7fff001fed31 = t684;
    *(uint64_t*)0x7fff001fed30 = v2970;

    // 0x1807ef0a6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t685;
    *(uint8_t*)0x7fff001fed26 = t686;
    *(uint8_t*)0x7fff001fed25 = t687;
    *(uint8_t*)0x7fff001fed24 = t688;
    *(uint8_t*)0x7fff001fed23 = t689;
    *(uint8_t*)0x7fff001fed22 = t690;
    *(uint8_t*)0x7fff001fed21 = t691;
    *(uint64_t*)0x7fff001fed20 = v2983;

    // 0x1807ef0b4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t692;
    *(uint8_t*)0x7fff001fed16 = t693;
    *(uint8_t*)0x7fff001fed15 = t694;
    *(uint8_t*)0x7fff001fed14 = t695;
    *(uint8_t*)0x7fff001fed13 = t696;
    *(uint8_t*)0x7fff001fed12 = t697;
    *(uint8_t*)0x7fff001fed11 = t698;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x1807ef0c2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t699;
    *(uint8_t*)0x7fff001fed1e = t700;
    *(uint8_t*)0x7fff001fed1d = t701;
    *(uint8_t*)0x7fff001fed1c = t702;
    *(uint8_t*)0x7fff001fed1b = t703;
    *(uint8_t*)0x7fff001fed1a = t704;
    *(uint8_t*)0x7fff001fed19 = t705;
    *(uint64_t*)0x7fff001fed18 = v3009;

    // 0x1807ef0d0: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3022;

    // 0x1807ef0de: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t706;
    *(uint8_t*)0x7fff001fed06 = t707;
    *(uint8_t*)0x7fff001fed05 = t708;
    *(uint8_t*)0x7fff001fed04 = t709;
    *(uint8_t*)0x7fff001fed03 = t710;
    *(uint8_t*)0x7fff001fed02 = t711;
    *(uint8_t*)0x7fff001fed01 = t712;
    *(uint64_t*)0x7fff001fed00 = v3035;

    // 0x1807ef0ec: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t713;
    *(uint8_t*)0x7fff001feda6 = t714;
    *(uint8_t*)0x7fff001feda5 = t715;
    *(uint8_t*)0x7fff001feda4 = t716;
    *(uint8_t*)0x7fff001feda3 = t717;
    *(uint8_t*)0x7fff001feda2 = t718;
    *(uint8_t*)0x7fff001feda1 = t719;
    *(uint64_t*)0x7fff001feda0 = v3048;

    // 0x1807ef0fa: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3061;

    // 0x1807ef108: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3074;

    // 0x1807ef116: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3087;

    // 0x1807ef124: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t720;
    *(uint8_t*)0x7fff001fecde = t721;
    *(uint8_t*)0x7fff001fecdd = t722;
    *(uint8_t*)0x7fff001fecdc = t723;
    *(uint8_t*)0x7fff001fecdb = t724;
    *(uint8_t*)0x7fff001fecda = t725;
    *(uint8_t*)0x7fff001fecd9 = t726;
    *(uint64_t*)0x7fff001fecd8 = v3100;

    // 0x1807ef12b: mov qword ptr [rdi + r11], r8
    *(uint64_t*)0x7fff001fecc0 = v2934;

    // 0x1807ef17c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1807ef22c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x11150ca682152f6d;

    // 0x1807ef23f: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x11150ca682152f6e;

    // 0x1807ef245: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3393;

    // 0x1807ef25c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x9749789285c947f4;

    // 0x1807ef263: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3425;

    // 0x1807ef271: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x9749789285c947f3;

    // 0x1807ef2c3: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3534;

    // 0x1807ef2ce: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3547;

    // 0x1807ef2d9: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3560;

    // 0x1807ef2e4: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3573;

    // 0x1807ef2ef: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3586;

    // 0x1807ef304: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3601;

    // 0x1807ef352: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2867;

    // 0x1807ef36b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3723;

    // 0x1807ef407: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3880;

    // 0x1807ef41b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3905;

    // 0x1807ef448: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3851;

    // 0x1807ef452: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef45e: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef487: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef49b: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef4a2: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef4c9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4204;

    // 0x1807ef4d7: mov eax, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x1807ef4da: and eax, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    *(bytes<0>*)<sym> = t729;

    // 0x1807ef4e4: and r10d, r14d
    *(bytes<0>*)<sym> = t730;

    // 0x1807ef4ee: mov esi, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x1807ef4f0: and esi, r14d
    *(bytes<0>*)<sym> = t732;

    // 0x1807ef4f3: cmp r10d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x1807ef4f6: adc ecx, 0
    *(bytes<0>*)<sym> = t734;

    // 0x1807ef502: and eax, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x1807ef50c: cmp eax, esi
    *(bytes<0>*)<sym> = t736;

    // 0x1807ef511: movzx eax, cl
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x1807ef538: mov ecx, r8d
    *(bytes<0>*)<sym> = t727;

    // 0x1807ef53b: and ecx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1807ef53d: and edx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x1807ef546: mov ebx, r9d
    *(bytes<0>*)<sym> = t741;

    // 0x1807ef549: and ebx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1807ef54b: cmp edx, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1807ef54d: adc r9d, 0
    *(bytes<0>*)<sym> = t744;

    // 0x1807ef551: and eax, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x1807ef562: cmp eax, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x1807ef575: movzx ecx, cx
    *(bytes<0>*)<sym> = t747;
    *(bytes<0>*)<sym> = t748;

    // 0x1807ef5ab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t749;
    *(uint8_t*)0x7fff001fedde = t750;
    *(uint8_t*)0x7fff001feddd = t751;
    *(uint8_t*)0x7fff001feddc = t752;
    *(uint8_t*)0x7fff001feddb = t753;
    *(uint8_t*)0x7fff001fedda = t754;
    *(uint8_t*)0x7fff001fedd9 = t755;
    *(uint64_t*)0x7fff001fedd8 = v4562;

    // 0x1807ef61a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4685;

    // 0x1807ef625: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4712;

    // 0x1807ef659: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x22727f4;

    // 0x1807ef665: cmp edx, r10d
    *(bytes<0>*)<sym> = 0xdd8d80c;

    // 0x1807ef699: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x224dd91;

    // 0x1807ef69f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0xddb226f;

    // 0x1807ef6ae: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0xddb226e;

    // 0x1807ef7b8: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v5019;

    // 0x1807ef7cd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t756;
    *(uint8_t*)0x7fff001fedf6 = t757;
    *(uint8_t*)0x7fff001fedf5 = t758;
    *(uint8_t*)0x7fff001fedf4 = t759;
    *(uint8_t*)0x7fff001fedf3 = t760;
    *(uint8_t*)0x7fff001fedf2 = t761;
    *(uint8_t*)0x7fff001fedf1 = t762;
    *(uint64_t*)0x7fff001fedf0 = v5289;

    // 0x1807ef7d4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t763;
    *(uint8_t*)0x7fff001fed6e = t764;
    *(uint8_t*)0x7fff001fed6d = t765;
    *(uint8_t*)0x7fff001fed6c = t766;
    *(uint8_t*)0x7fff001fed6b = t767;
    *(uint8_t*)0x7fff001fed6a = t768;
    *(uint8_t*)0x7fff001fed69 = t769;
    *(uint64_t*)0x7fff001fed68 = v5308;

    // 0x1807ef827: cmp r11, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x1807ef836: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint32_t*)0x7fff001ff048 = 0x0;

    // 0x1807ef84a: and ecx, edi
    *(bytes<0>*)<sym> = t771;

    // 0x1807ef84f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t772;
    *(uint8_t*)0x7fff001fed7e = t773;
    *(uint8_t*)0x7fff001fed7d = t774;
    *(uint8_t*)0x7fff001fed7c = t775;
    *(uint8_t*)0x7fff001fed7b = t776;
    *(uint8_t*)0x7fff001fed7a = t777;
    *(uint8_t*)0x7fff001fed79 = t778;
    *(uint64_t*)0x7fff001fed78 = v5440;

    // 0x1807ef911: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5666;

    // 0x1807ef93d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5433;

    // 0x1807ef975: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6e849c4b1e48b652;

    // 0x1807ef9ab: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5854;

    // 0x1807ef9bc: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5883;

    // 0x1807efa8b: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x1807efaa8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6162;

    // 0x1807efaf7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5fa907a619183b8;

    // 0x1807efb2e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6318;

    // 0x1807efb3f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t779;
    *(uint8_t*)0x7fff001fed9e = t780;
    *(uint8_t*)0x7fff001fed9d = t781;
    *(uint8_t*)0x7fff001fed9c = t782;
    *(uint8_t*)0x7fff001fed9b = t783;
    *(uint8_t*)0x7fff001fed9a = t784;
    *(uint8_t*)0x7fff001fed99 = t785;
    *(uint64_t*)0x7fff001fed98 = v5941;

    // 0x1807efb49: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t786;
    *(uint8_t*)0x7fff001fed96 = t787;
    *(uint8_t*)0x7fff001fed95 = t788;
    *(uint8_t*)0x7fff001fed94 = t789;
    *(uint8_t*)0x7fff001fed93 = t790;
    *(uint8_t*)0x7fff001fed92 = t791;
    *(uint8_t*)0x7fff001fed91 = t792;
    *(uint64_t*)0x7fff001fed90 = v6179;

    // 0x1807efc37: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6630;

    // 0x1807efc7a: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001ff027 = t793;
    *(uint8_t*)0x7fff001ff026 = t794;
    *(uint8_t*)0x7fff001ff025 = t795;
    *(uint8_t*)0x7fff001ff024 = t796;
    *(uint8_t*)0x7fff001ff023 = t797;
    *(uint8_t*)0x7fff001ff022 = t798;
    *(uint8_t*)0x7fff001ff021 = t799;
    *(uint64_t*)0x7fff001ff020 = v6702;

    // 0x1807efc95: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc0868ea2294120;

    // 0x1807efcdb: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6818;

    // 0x1807efd21: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t800;
    *(uint8_t*)0x7fff001fede6 = t801;
    *(uint8_t*)0x7fff001fede5 = t802;
    *(uint8_t*)0x7fff001fede4 = t803;
    *(uint8_t*)0x7fff001fede3 = t804;
    *(uint8_t*)0x7fff001fede2 = t805;
    *(uint8_t*)0x7fff001fede1 = t806;
    *(uint64_t*)0x7fff001fede0 = v6910;

    // 0x1807efd25: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t800;
    *(uint8_t*)0x7fff001fee46 = t801;
    *(uint8_t*)0x7fff001fee45 = t802;
    *(uint8_t*)0x7fff001fee44 = t803;
    *(uint8_t*)0x7fff001fee43 = t804;
    *(uint8_t*)0x7fff001fee42 = t805;
    *(uint8_t*)0x7fff001fee41 = t806;
    *(uint64_t*)0x7fff001fee40 = v6910;

    // 0x1807efd41: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6763;

    // 0x1807efd4f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t807;
    *(uint8_t*)0x7fff001fee4e = t808;
    *(uint8_t*)0x7fff001fee4d = t809;
    *(uint8_t*)0x7fff001fee4c = t810;
    *(uint8_t*)0x7fff001fee4b = t811;
    *(uint8_t*)0x7fff001fee4a = t812;
    *(uint8_t*)0x7fff001fee49 = t813;
    *(uint64_t*)0x7fff001fee48 = v6980;

    // 0x1807efd95: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t814;
    *(uint8_t*)0x7fff001fee7e = t815;
    *(uint8_t*)0x7fff001fee7d = t816;
    *(uint8_t*)0x7fff001fee7c = t817;
    *(uint8_t*)0x7fff001fee7b = t818;
    *(uint8_t*)0x7fff001fee7a = t819;
    *(uint8_t*)0x7fff001fee79 = t820;
    *(uint64_t*)0x7fff001fee78 = v7083;

    // 0x1807efdaf: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v7118;

    // 0x1807efde9: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v7205;

    // 0x1807efe06: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t821;
    *(uint8_t*)0x7fff001feefe = t822;
    *(uint8_t*)0x7fff001feefd = t823;
    *(uint8_t*)0x7fff001feefc = t824;
    *(uint8_t*)0x7fff001feefb = t825;
    *(uint8_t*)0x7fff001feefa = t826;
    *(uint8_t*)0x7fff001feef9 = t827;
    *(uint64_t*)0x7fff001feef8 = v7240;

    // 0x1807efe26: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t828;
    *(uint8_t*)0x7fff001fef0e = t829;
    *(uint8_t*)0x7fff001fef0d = t830;
    *(uint8_t*)0x7fff001fef0c = t831;
    *(uint8_t*)0x7fff001fef0b = t832;
    *(uint8_t*)0x7fff001fef0a = t833;
    *(uint8_t*)0x7fff001fef09 = t834;
    *(uint64_t*)0x7fff001fef08 = v7275;

    // 0x1807efe34: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6978;

    // 0x1807efe3f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t835;
    *(uint8_t*)0x7fff001fef36 = t836;
    *(uint8_t*)0x7fff001fef35 = t837;
    *(uint8_t*)0x7fff001fef34 = t838;
    *(uint8_t*)0x7fff001fef33 = t839;
    *(uint8_t*)0x7fff001fef32 = t840;
    *(uint8_t*)0x7fff001fef31 = t841;
    *(uint64_t*)0x7fff001fef30 = v7319;

    // 0x1807efe5f: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v7354;

    // 0x1807efebc: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t842;
    *(uint8_t*)0x7fff001fef66 = t843;
    *(uint8_t*)0x7fff001fef65 = t844;
    *(uint8_t*)0x7fff001fef64 = t845;
    *(uint8_t*)0x7fff001fef63 = t846;
    *(uint8_t*)0x7fff001fef62 = t847;
    *(uint8_t*)0x7fff001fef61 = t848;
    *(uint64_t*)0x7fff001fef60 = v7397;

    // 0x1807efedf: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t849;
    *(uint8_t*)0x7fff001fef7e = t850;
    *(uint8_t*)0x7fff001fef7d = t851;
    *(uint8_t*)0x7fff001fef7c = t852;
    *(uint8_t*)0x7fff001fef7b = t853;
    *(uint8_t*)0x7fff001fef7a = t854;
    *(uint8_t*)0x7fff001fef79 = t855;
    *(uint64_t*)0x7fff001fef78 = v7423;

    // 0x1807efee7: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v7494;

    // 0x1807efeef: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7486;

    // 0x1807effb3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7690;

    // 0x1807f0028: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v7861;

    // 0x1807f0048: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t856;
    *(uint8_t*)0x7fff001fefbe = t857;
    *(uint8_t*)0x7fff001fefbd = t858;
    *(uint8_t*)0x7fff001fefbc = t859;
    *(uint8_t*)0x7fff001fefbb = t860;
    *(uint8_t*)0x7fff001fefba = t861;
    *(uint8_t*)0x7fff001fefb9 = t862;
    *(uint64_t*)0x7fff001fefb8 = v7896;

    // 0x1807f0081: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t863;
    *(uint8_t*)0x7fff001fefde = t864;
    *(uint8_t*)0x7fff001fefdd = t865;
    *(uint8_t*)0x7fff001fefdc = t866;
    *(uint8_t*)0x7fff001fefdb = t867;
    *(uint8_t*)0x7fff001fefda = t868;
    *(uint8_t*)0x7fff001fefd9 = t869;
    *(uint64_t*)0x7fff001fefd8 = v7967;

    // 0x1807f00b7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8036;

    // 0x1807f00ec: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8089;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t870;
    *(uint8_t*)0x7fff001feff6 = t871;
    *(uint8_t*)0x7fff001feff5 = t872;
    *(uint8_t*)0x7fff001feff4 = t873;
    *(uint8_t*)0x7fff001feff3 = t874;
    *(uint8_t*)0x7fff001feff2 = t875;
    *(uint8_t*)0x7fff001feff1 = t876;
    *(uint64_t*)0x7fff001feff0 = v8284;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t877;
    *(uint8_t*)0x7fff001fefee = t878;
    *(uint8_t*)0x7fff001fefed = t879;
    *(uint8_t*)0x7fff001fefec = t880;
    *(uint8_t*)0x7fff001fefeb = t881;
    *(uint8_t*)0x7fff001fefea = t882;
    *(uint8_t*)0x7fff001fefe9 = t883;
    *(uint64_t*)0x7fff001fefe8 = v8288;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v8308;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v8298;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t891;
    *(uint8_t*)0x7fff001fefd6 = t892;
    *(uint8_t*)0x7fff001fefd5 = t893;
    *(uint8_t*)0x7fff001fefd4 = t894;
    *(uint8_t*)0x7fff001fefd3 = t895;
    *(uint8_t*)0x7fff001fefd2 = t896;
    *(uint8_t*)0x7fff001fefd1 = t897;
    *(uint64_t*)0x7fff001fefd0 = v8304;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t898;
    *(uint8_t*)0x7fff001fefce = t899;
    *(uint8_t*)0x7fff001fefcd = t900;
    *(uint8_t*)0x7fff001fefcc = t901;
    *(uint8_t*)0x7fff001fefcb = t902;
    *(uint8_t*)0x7fff001fefca = t903;
    *(uint8_t*)0x7fff001fefc9 = t904;
    *(uint64_t*)0x7fff001fefc8 = v8262;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t905;
    *(uint8_t*)0x7fff001fefc6 = t906;
    *(uint8_t*)0x7fff001fefc5 = t907;
    *(uint8_t*)0x7fff001fefc4 = t908;
    *(uint8_t*)0x7fff001fefc3 = t909;
    *(uint8_t*)0x7fff001fefc2 = t910;
    *(uint8_t*)0x7fff001fefc1 = t911;
    *(uint64_t*)0x7fff001fefc0 = v8318;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t912;
    *(uint8_t*)0x7fff001fefbe = t913;
    *(uint8_t*)0x7fff001fefbd = t914;
    *(uint8_t*)0x7fff001fefbc = t915;
    *(uint8_t*)0x7fff001fefbb = t916;
    *(uint8_t*)0x7fff001fefba = t917;
    *(uint8_t*)0x7fff001fefb9 = t918;
    *(uint64_t*)0x7fff001fefb8 = v8296;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8450;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t919;
    *(uint8_t*)0x7fff001fee4e = t920;
    *(uint8_t*)0x7fff001fee4d = t921;
    *(uint8_t*)0x7fff001fee4c = t922;
    *(uint8_t*)0x7fff001fee4b = t923;
    *(uint8_t*)0x7fff001fee4a = t924;
    *(uint8_t*)0x7fff001fee49 = t925;
    *(uint64_t*)0x7fff001fee48 = v8508;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8316;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v8577;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t926;
    *(uint8_t*)0x7fff001fee7e = t927;
    *(uint8_t*)0x7fff001fee7d = t928;
    *(uint8_t*)0x7fff001fee7c = t929;
    *(uint8_t*)0x7fff001fee7b = t930;
    *(uint8_t*)0x7fff001fee7a = t931;
    *(uint8_t*)0x7fff001fee79 = t932;
    *(uint64_t*)0x7fff001fee78 = v8478;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v8591;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t933;
    *(uint8_t*)0x7fff001fee26 = t934;
    *(uint8_t*)0x7fff001fee25 = t935;
    *(uint8_t*)0x7fff001fee24 = t936;
    *(uint8_t*)0x7fff001fee23 = t937;
    *(uint8_t*)0x7fff001fee22 = t938;
    *(uint8_t*)0x7fff001fee21 = t939;
    *(uint64_t*)0x7fff001fee20 = v8502;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v8702;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t940;
    *(uint8_t*)0x7fff001feebe = t941;
    *(uint8_t*)0x7fff001feebd = t942;
    *(uint8_t*)0x7fff001feebc = t943;
    *(uint8_t*)0x7fff001feebb = t944;
    *(uint8_t*)0x7fff001feeba = t945;
    *(uint8_t*)0x7fff001feeb9 = t946;
    *(uint64_t*)0x7fff001feeb8 = v8471;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8452;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v8280;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t947;
    *(uint8_t*)0x7fff001feee6 = t948;
    *(uint8_t*)0x7fff001feee5 = t949;
    *(uint8_t*)0x7fff001feee4 = t950;
    *(uint8_t*)0x7fff001feee3 = t951;
    *(uint8_t*)0x7fff001feee2 = t952;
    *(uint8_t*)0x7fff001feee1 = t953;
    *(uint64_t*)0x7fff001feee0 = v8523;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t954;
    *(uint8_t*)0x7fff001feefe = t955;
    *(uint8_t*)0x7fff001feefd = t956;
    *(uint8_t*)0x7fff001feefc = t957;
    *(uint8_t*)0x7fff001feefb = t958;
    *(uint8_t*)0x7fff001feefa = t959;
    *(uint8_t*)0x7fff001feef9 = t960;
    *(uint64_t*)0x7fff001feef8 = v8520;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8718;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8866;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t961;
    *(uint8_t*)0x7fff001fef0e = t962;
    *(uint8_t*)0x7fff001fef0d = t963;
    *(uint8_t*)0x7fff001fef0c = t964;
    *(uint8_t*)0x7fff001fef0b = t965;
    *(uint8_t*)0x7fff001fef0a = t966;
    *(uint8_t*)0x7fff001fef09 = t967;
    *(uint64_t*)0x7fff001fef08 = v8290;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t968;
    *(uint8_t*)0x7fff001fef36 = t969;
    *(uint8_t*)0x7fff001fef35 = t970;
    *(uint8_t*)0x7fff001fef34 = t971;
    *(uint8_t*)0x7fff001fef33 = t972;
    *(uint8_t*)0x7fff001fef32 = t973;
    *(uint8_t*)0x7fff001fef31 = t974;
    *(uint64_t*)0x7fff001fef30 = v8715;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8514;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t975;
    *(uint8_t*)0x7fff001fef66 = t976;
    *(uint8_t*)0x7fff001fef65 = t977;
    *(uint8_t*)0x7fff001fef64 = t978;
    *(uint8_t*)0x7fff001fef63 = t979;
    *(uint8_t*)0x7fff001fef62 = t980;
    *(uint8_t*)0x7fff001fef61 = t981;
    *(uint64_t*)0x7fff001fef60 = v8511;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t982;
    *(uint8_t*)0x7fff001fef7e = t983;
    *(uint8_t*)0x7fff001fef7d = t984;
    *(uint8_t*)0x7fff001fef7c = t985;
    *(uint8_t*)0x7fff001fef7b = t986;
    *(uint8_t*)0x7fff001fef7a = t987;
    *(uint8_t*)0x7fff001fef79 = t988;
    *(uint64_t*)0x7fff001fef78 = v8517;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8879;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t989;
    *(uint8_t*)0x7fff001fefbe = t990;
    *(uint8_t*)0x7fff001fefbd = t991;
    *(uint8_t*)0x7fff001fefbc = t992;
    *(uint8_t*)0x7fff001fefbb = t993;
    *(uint8_t*)0x7fff001fefba = t994;
    *(uint8_t*)0x7fff001fefb9 = t995;
    *(uint64_t*)0x7fff001fefb8 = v8505;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8322;

    // 0x1803ed72b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9145;

    // 0x1816e4367: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9178;

    // 0x1816e4378: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9199;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t989;
    *(uint8_t*)0x7fff001fee36 = t990;
    *(uint8_t*)0x7fff001fee35 = t991;
    *(uint8_t*)0x7fff001fee34 = t992;
    *(uint8_t*)0x7fff001fee33 = t993;
    *(uint8_t*)0x7fff001fee32 = t994;
    *(uint8_t*)0x7fff001fee31 = t995;
    *(uint64_t*)0x7fff001fee30 = v8505;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4b68a29a051cad;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v9294;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd4b68a29a051cae;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9328;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9425;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9262;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9451;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9701;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v9767;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe49d31c13910ba76;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t996;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t997;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v9809;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xa9473ec8729b2f8e;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v9940;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9723;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v9260;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10087;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t998;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t999;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t1000;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t1001;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t1002;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t1003;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t1004;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t1005;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t1006;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t1007;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t1008;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t1009;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t1010;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t1011;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t1013;
    *(bytes<0>*)<sym> = t1014;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t1015;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t1016;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t1017;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t1018;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t1019;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t1020;
    *(uint8_t*)0x7fff001fedce = t1021;
    *(uint8_t*)0x7fff001fedcd = t1022;
    *(uint8_t*)0x7fff001fedcc = t1023;
    *(uint8_t*)0x7fff001fedcb = t1024;
    *(uint8_t*)0x7fff001fedca = t1025;
    *(uint8_t*)0x7fff001fedc9 = t1026;
    *(uint64_t*)0x7fff001fedc8 = v10312;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t1027;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t1028;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t1029;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t1030;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t1031;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t1032;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10541;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1033;
    *(uint8_t*)0x7fff001fedf6 = t1034;
    *(uint8_t*)0x7fff001fedf5 = t1035;
    *(uint8_t*)0x7fff001fedf4 = t1036;
    *(uint8_t*)0x7fff001fedf3 = t1037;
    *(uint8_t*)0x7fff001fedf2 = t1038;
    *(uint8_t*)0x7fff001fedf1 = t1039;
    *(uint64_t*)0x7fff001fedf0 = v10554;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t1040;
    *(uint8_t*)0x7fff001fed76 = t1041;
    *(uint8_t*)0x7fff001fed75 = t1042;
    *(uint8_t*)0x7fff001fed74 = t1043;
    *(uint8_t*)0x7fff001fed73 = t1044;
    *(uint8_t*)0x7fff001fed72 = t1045;
    *(uint8_t*)0x7fff001fed71 = t1046;
    *(uint64_t*)0x7fff001fed70 = v10567;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v10580;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t1047;
    *(uint8_t*)0x7fff001fed7e = t1048;
    *(uint8_t*)0x7fff001fed7d = t1049;
    *(uint8_t*)0x7fff001fed7c = t1050;
    *(uint8_t*)0x7fff001fed7b = t1051;
    *(uint8_t*)0x7fff001fed7a = t1052;
    *(uint8_t*)0x7fff001fed79 = t1053;
    *(uint64_t*)0x7fff001fed78 = v10593;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t1054;
    *(uint8_t*)0x7fff001fed5e = t1055;
    *(uint8_t*)0x7fff001fed5d = t1056;
    *(uint8_t*)0x7fff001fed5c = t1057;
    *(uint8_t*)0x7fff001fed5b = t1058;
    *(uint8_t*)0x7fff001fed5a = t1059;
    *(uint8_t*)0x7fff001fed59 = t1060;
    *(uint64_t*)0x7fff001fed58 = v10606;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t1061;
    *(uint8_t*)0x7fff001fed66 = t1062;
    *(uint8_t*)0x7fff001fed65 = t1063;
    *(uint8_t*)0x7fff001fed64 = t1064;
    *(uint8_t*)0x7fff001fed63 = t1065;
    *(uint8_t*)0x7fff001fed62 = t1066;
    *(uint8_t*)0x7fff001fed61 = t1067;
    *(uint64_t*)0x7fff001fed60 = v10619;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v10632;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t1068;
    *(uint8_t*)0x7fff001fede6 = t1069;
    *(uint8_t*)0x7fff001fede5 = t1070;
    *(uint8_t*)0x7fff001fede4 = t1071;
    *(uint8_t*)0x7fff001fede3 = t1072;
    *(uint8_t*)0x7fff001fede2 = t1073;
    *(uint8_t*)0x7fff001fede1 = t1074;
    *(uint64_t*)0x7fff001fede0 = v10645;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t1075;
    *(bytes<0>*)<sym> = t1076;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1077;
    *(uint8_t*)0x7fff001fedee = t1078;
    *(uint8_t*)0x7fff001feded = t1079;
    *(uint8_t*)0x7fff001fedec = t1080;
    *(uint8_t*)0x7fff001fedeb = t1081;
    *(uint8_t*)0x7fff001fedea = t1082;
    *(uint8_t*)0x7fff001fede9 = t1083;
    *(uint64_t*)0x7fff001fede8 = v10721;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10880;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v10666;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10662;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v9141;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11456;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v11431;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v11853;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v12007;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v12287;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v11327;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint64_t*)0x7fff001ff020 = v11609;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v12480;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v12748;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v12999;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13149;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13182;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13217;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v13274;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint64_t*)0x7fff001fee40 = v12999;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1084;
    *(uint8_t*)0x7fff001fee7e = t1085;
    *(uint8_t*)0x7fff001fee7d = t1086;
    *(uint8_t*)0x7fff001fee7c = t1087;
    *(uint8_t*)0x7fff001fee7b = t1088;
    *(uint8_t*)0x7fff001fee7a = t1089;
    *(uint8_t*)0x7fff001fee79 = t1090;
    *(uint64_t*)0x7fff001fee78 = v13318;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v13527;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v13694;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t1091;
    *(uint8_t*)0x7fff001feee6 = t1092;
    *(uint8_t*)0x7fff001feee5 = t1093;
    *(uint8_t*)0x7fff001feee4 = t1094;
    *(uint8_t*)0x7fff001feee3 = t1095;
    *(uint8_t*)0x7fff001feee2 = t1096;
    *(uint8_t*)0x7fff001feee1 = t1097;
    *(uint64_t*)0x7fff001feee0 = v13443;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1098;
    *(uint8_t*)0x7fff001fef0e = t1099;
    *(uint8_t*)0x7fff001fef0d = t1100;
    *(uint8_t*)0x7fff001fef0c = t1101;
    *(uint8_t*)0x7fff001fef0b = t1102;
    *(uint8_t*)0x7fff001fef0a = t1103;
    *(uint8_t*)0x7fff001fef09 = t1104;
    *(uint64_t*)0x7fff001fef08 = v13822;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v13921;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v13950;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1105;
    *(uint8_t*)0x7fff001feff6 = t1106;
    *(uint8_t*)0x7fff001feff5 = t1107;
    *(uint8_t*)0x7fff001feff4 = t1108;
    *(uint8_t*)0x7fff001feff3 = t1109;
    *(uint8_t*)0x7fff001feff2 = t1110;
    *(uint8_t*)0x7fff001feff1 = t1111;
    *(uint64_t*)0x7fff001feff0 = v14085;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1112;
    *(uint8_t*)0x7fff001fefee = t1113;
    *(uint8_t*)0x7fff001fefed = t1114;
    *(uint8_t*)0x7fff001fefec = t1115;
    *(uint8_t*)0x7fff001fefeb = t1116;
    *(uint8_t*)0x7fff001fefea = t1117;
    *(uint8_t*)0x7fff001fefe9 = t1118;
    *(uint64_t*)0x7fff001fefe8 = v14089;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1119;
    *(uint8_t*)0x7fff001fefe6 = t1120;
    *(uint8_t*)0x7fff001fefe5 = t1121;
    *(uint8_t*)0x7fff001fefe4 = t1122;
    *(uint8_t*)0x7fff001fefe3 = t1123;
    *(uint8_t*)0x7fff001fefe2 = t1124;
    *(uint8_t*)0x7fff001fefe1 = t1125;
    *(uint64_t*)0x7fff001fefe0 = v14109;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v14099;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1126;
    *(uint8_t*)0x7fff001fefd6 = t1127;
    *(uint8_t*)0x7fff001fefd5 = t1128;
    *(uint8_t*)0x7fff001fefd4 = t1129;
    *(uint8_t*)0x7fff001fefd3 = t1130;
    *(uint8_t*)0x7fff001fefd2 = t1131;
    *(uint8_t*)0x7fff001fefd1 = t1132;
    *(uint64_t*)0x7fff001fefd0 = v14105;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1133;
    *(uint8_t*)0x7fff001fefce = t1134;
    *(uint8_t*)0x7fff001fefcd = t1135;
    *(uint8_t*)0x7fff001fefcc = t1136;
    *(uint8_t*)0x7fff001fefcb = t1137;
    *(uint8_t*)0x7fff001fefca = t1138;
    *(uint8_t*)0x7fff001fefc9 = t1139;
    *(uint64_t*)0x7fff001fefc8 = v14063;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1140;
    *(uint8_t*)0x7fff001fefc6 = t1141;
    *(uint8_t*)0x7fff001fefc5 = t1142;
    *(uint8_t*)0x7fff001fefc4 = t1143;
    *(uint8_t*)0x7fff001fefc3 = t1144;
    *(uint8_t*)0x7fff001fefc2 = t1145;
    *(uint8_t*)0x7fff001fefc1 = t1146;
    *(uint64_t*)0x7fff001fefc0 = v14119;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1147;
    *(uint8_t*)0x7fff001fefbe = t1148;
    *(uint8_t*)0x7fff001fefbd = t1149;
    *(uint8_t*)0x7fff001fefbc = t1150;
    *(uint8_t*)0x7fff001fefbb = t1151;
    *(uint8_t*)0x7fff001fefba = t1152;
    *(uint8_t*)0x7fff001fefb9 = t1153;
    *(uint64_t*)0x7fff001fefb8 = v14097;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1154;
    *(uint8_t*)0x7fff001fee4e = t1155;
    *(uint8_t*)0x7fff001fee4d = t1156;
    *(uint8_t*)0x7fff001fee4c = t1157;
    *(uint8_t*)0x7fff001fee4b = t1158;
    *(uint8_t*)0x7fff001fee4a = t1159;
    *(uint8_t*)0x7fff001fee49 = t1160;
    *(uint64_t*)0x7fff001fee48 = v14309;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14117;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v14378;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t1161;
    *(uint8_t*)0x7fff001fee7e = t1162;
    *(uint8_t*)0x7fff001fee7d = t1163;
    *(uint8_t*)0x7fff001fee7c = t1164;
    *(uint8_t*)0x7fff001fee7b = t1165;
    *(uint8_t*)0x7fff001fee7a = t1166;
    *(uint8_t*)0x7fff001fee79 = t1167;
    *(uint64_t*)0x7fff001fee78 = v14279;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v14392;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1168;
    *(uint8_t*)0x7fff001fee26 = t1169;
    *(uint8_t*)0x7fff001fee25 = t1170;
    *(uint8_t*)0x7fff001fee24 = t1171;
    *(uint8_t*)0x7fff001fee23 = t1172;
    *(uint8_t*)0x7fff001fee22 = t1173;
    *(uint8_t*)0x7fff001fee21 = t1174;
    *(uint64_t*)0x7fff001fee20 = v14303;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v14503;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t1175;
    *(uint8_t*)0x7fff001feebe = t1176;
    *(uint8_t*)0x7fff001feebd = t1177;
    *(uint8_t*)0x7fff001feebc = t1178;
    *(uint8_t*)0x7fff001feebb = t1179;
    *(uint8_t*)0x7fff001feeba = t1180;
    *(uint8_t*)0x7fff001feeb9 = t1181;
    *(uint64_t*)0x7fff001feeb8 = v14272;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v14253;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v14081;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t1182;
    *(uint8_t*)0x7fff001feee6 = t1183;
    *(uint8_t*)0x7fff001feee5 = t1184;
    *(uint8_t*)0x7fff001feee4 = t1185;
    *(uint8_t*)0x7fff001feee3 = t1186;
    *(uint8_t*)0x7fff001feee2 = t1187;
    *(uint8_t*)0x7fff001feee1 = t1188;
    *(uint64_t*)0x7fff001feee0 = v14324;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1189;
    *(uint8_t*)0x7fff001feefe = t1190;
    *(uint8_t*)0x7fff001feefd = t1191;
    *(uint8_t*)0x7fff001feefc = t1192;
    *(uint8_t*)0x7fff001feefb = t1193;
    *(uint8_t*)0x7fff001feefa = t1194;
    *(uint8_t*)0x7fff001feef9 = t1195;
    *(uint64_t*)0x7fff001feef8 = v14321;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14519;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v14667;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1196;
    *(uint8_t*)0x7fff001fef0e = t1197;
    *(uint8_t*)0x7fff001fef0d = t1198;
    *(uint8_t*)0x7fff001fef0c = t1199;
    *(uint8_t*)0x7fff001fef0b = t1200;
    *(uint8_t*)0x7fff001fef0a = t1201;
    *(uint8_t*)0x7fff001fef09 = t1202;
    *(uint64_t*)0x7fff001fef08 = v14091;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1203;
    *(uint8_t*)0x7fff001fef36 = t1204;
    *(uint8_t*)0x7fff001fef35 = t1205;
    *(uint8_t*)0x7fff001fef34 = t1206;
    *(uint8_t*)0x7fff001fef33 = t1207;
    *(uint8_t*)0x7fff001fef32 = t1208;
    *(uint8_t*)0x7fff001fef31 = t1209;
    *(uint64_t*)0x7fff001fef30 = v14516;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v14315;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1210;
    *(uint8_t*)0x7fff001fef66 = t1211;
    *(uint8_t*)0x7fff001fef65 = t1212;
    *(uint8_t*)0x7fff001fef64 = t1213;
    *(uint8_t*)0x7fff001fef63 = t1214;
    *(uint8_t*)0x7fff001fef62 = t1215;
    *(uint8_t*)0x7fff001fef61 = t1216;
    *(uint64_t*)0x7fff001fef60 = v14312;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1217;
    *(uint8_t*)0x7fff001fef7e = t1218;
    *(uint8_t*)0x7fff001fef7d = t1219;
    *(uint8_t*)0x7fff001fef7c = t1220;
    *(uint8_t*)0x7fff001fef7b = t1221;
    *(uint8_t*)0x7fff001fef7a = t1222;
    *(uint8_t*)0x7fff001fef79 = t1223;
    *(uint64_t*)0x7fff001fef78 = v14318;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v14680;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1224;
    *(uint8_t*)0x7fff001fefbe = t1225;
    *(uint8_t*)0x7fff001fefbd = t1226;
    *(uint8_t*)0x7fff001fefbc = t1227;
    *(uint8_t*)0x7fff001fefbb = t1228;
    *(uint8_t*)0x7fff001fefba = t1229;
    *(uint8_t*)0x7fff001fefb9 = t1230;
    *(uint64_t*)0x7fff001fefb8 = v14306;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14123;

    // 0x1803c155e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14946;

    // 0x180d19784: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14979;

    // 0x180d19795: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15000;

    // 0x180aa56c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t1224;
    *(uint8_t*)0x7fff001fee36 = t1225;
    *(uint8_t*)0x7fff001fee35 = t1226;
    *(uint8_t*)0x7fff001fee34 = t1227;
    *(uint8_t*)0x7fff001fee33 = t1228;
    *(uint8_t*)0x7fff001fee32 = t1229;
    *(uint8_t*)0x7fff001fee31 = t1230;
    *(uint64_t*)0x7fff001fee30 = v14306;

    // 0x180aa56d2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0xd9;
    *(uint8_t*)0x7fff001fed9d = 0xe2;
    *(uint8_t*)0x7fff001fed9c = 0xd9;
    *(uint8_t*)0x7fff001fed9b = 0xc1;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x7e;
    *(uint64_t*)0x7fff001fed98 = v15063;

    // 0x180aa56de: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1231;
    *(uint8_t*)0x7fff001fedbe = t1232;
    *(uint8_t*)0x7fff001fedbd = t1233;
    *(uint8_t*)0x7fff001fedbc = t1234;
    *(uint8_t*)0x7fff001fedbb = t1235;
    *(uint8_t*)0x7fff001fedba = t1236;
    *(uint8_t*)0x7fff001fedb9 = t1237;
    *(uint64_t*)0x7fff001fedb8 = v15076;

    // 0x180aa56e7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1238;
    *(uint8_t*)0x7fff001fed56 = t1239;
    *(uint8_t*)0x7fff001fed55 = t1240;
    *(uint8_t*)0x7fff001fed54 = t1241;
    *(uint8_t*)0x7fff001fed53 = t1242;
    *(uint8_t*)0x7fff001fed52 = t1243;
    *(uint8_t*)0x7fff001fed51 = t1244;
    *(uint64_t*)0x7fff001fed50 = v15089;

    // 0x180aa56f3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1245;
    *(uint8_t*)0x7fff001fed3e = t1246;
    *(uint8_t*)0x7fff001fed3d = t1247;
    *(uint8_t*)0x7fff001fed3c = t1248;
    *(uint8_t*)0x7fff001fed3b = t1249;
    *(uint8_t*)0x7fff001fed3a = t1250;
    *(uint8_t*)0x7fff001fed39 = t1251;
    *(uint64_t*)0x7fff001fed38 = v15102;

    // 0x180aa5720: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6479d0c81d2b37;

    // 0x180aa5733: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd6479d0c81d2b38;

    // 0x180aa573c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v15159;

    // 0x180aa574a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15176;

    // 0x180aa5770: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15242;

    // 0x180aa5782: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v15061;

    // 0x180aa578a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v15272;

    // 0x180aa5798: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v15291;

    // 0x180aa57a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1252;
    *(uint8_t*)0x7fff001fed66 = t1253;
    *(uint8_t*)0x7fff001fed65 = t1254;
    *(uint8_t*)0x7fff001fed64 = t1255;
    *(uint8_t*)0x7fff001fed63 = t1256;
    *(uint8_t*)0x7fff001fed62 = t1257;
    *(uint8_t*)0x7fff001fed61 = t1258;
    *(uint64_t*)0x7fff001fed60 = v15304;

    // 0x180aa57b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1259;
    *(uint8_t*)0x7fff001fedf6 = t1260;
    *(uint8_t*)0x7fff001fedf5 = t1261;
    *(uint8_t*)0x7fff001fedf4 = t1262;
    *(uint8_t*)0x7fff001fedf3 = t1263;
    *(uint8_t*)0x7fff001fedf2 = t1264;
    *(uint8_t*)0x7fff001fedf1 = t1265;
    *(uint64_t*)0x7fff001fedf0 = v15317;

    // 0x180aa57bf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1266;
    *(uint8_t*)0x7fff001fed26 = t1267;
    *(uint8_t*)0x7fff001fed25 = t1268;
    *(uint8_t*)0x7fff001fed24 = t1269;
    *(uint8_t*)0x7fff001fed23 = t1270;
    *(uint8_t*)0x7fff001fed22 = t1271;
    *(uint8_t*)0x7fff001fed21 = t1272;
    *(uint64_t*)0x7fff001fed20 = v15330;

    // 0x180aa57cd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1273;
    *(uint8_t*)0x7fff001fed2e = t1274;
    *(uint8_t*)0x7fff001fed2d = t1275;
    *(uint8_t*)0x7fff001fed2c = t1276;
    *(uint8_t*)0x7fff001fed2b = t1277;
    *(uint8_t*)0x7fff001fed2a = t1278;
    *(uint8_t*)0x7fff001fed29 = t1279;
    *(uint64_t*)0x7fff001fed28 = v15343;

    // 0x180aa57db: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v15356;

    // 0x180aa57e9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1280;
    *(uint8_t*)0x7fff001fed4e = t1281;
    *(uint8_t*)0x7fff001fed4d = t1282;
    *(uint8_t*)0x7fff001fed4c = t1283;
    *(uint8_t*)0x7fff001fed4b = t1284;
    *(uint8_t*)0x7fff001fed4a = t1285;
    *(uint8_t*)0x7fff001fed49 = t1286;
    *(uint64_t*)0x7fff001fed48 = v15369;

    // 0x180aa57f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1287;
    *(uint8_t*)0x7fff001fedd6 = t1288;
    *(uint8_t*)0x7fff001fedd5 = t1289;
    *(uint8_t*)0x7fff001fedd4 = t1290;
    *(uint8_t*)0x7fff001fedd3 = t1291;
    *(uint8_t*)0x7fff001fedd2 = t1292;
    *(uint8_t*)0x7fff001fedd1 = t1293;
    *(uint64_t*)0x7fff001fedd0 = v15382;

    // 0x180aa5802: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v15395;

    // 0x180aa580d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1294;
    *(uint8_t*)0x7fff001fedce = t1295;
    *(uint8_t*)0x7fff001fedcd = t1296;
    *(uint8_t*)0x7fff001fedcc = t1297;
    *(uint8_t*)0x7fff001fedcb = t1298;
    *(uint8_t*)0x7fff001fedca = t1299;
    *(uint8_t*)0x7fff001fedc9 = t1300;
    *(uint64_t*)0x7fff001fedc8 = v15408;

    // 0x180aa593d: mov r15d, esi
    *(bytes<0>*)<sym> = t1301;

    // 0x180aa5940: neg r15d
    *(bytes<0>*)<sym> = t1302;

    // 0x180aa594b: and r15d, ecx
    *(bytes<0>*)<sym> = t1303;

    // 0x180aa5952: add r11d, r14d
    *(bytes<0>*)<sym> = t1304;

    // 0x180aa5958: neg eax
    *(bytes<0>*)<sym> = t1305;

    // 0x180aa595a: and eax, ecx
    *(bytes<0>*)<sym> = t1306;

    // 0x180aa5962: sub r13d, esi
    *(bytes<0>*)<sym> = t1307;

    // 0x180aa5965: and r13d, ecx
    *(bytes<0>*)<sym> = t1308;

    // 0x180aa5968: cmp r13d, r15d
    *(bytes<0>*)<sym> = t1309;

    // 0x180aa596b: sbb r11d, 0
    *(bytes<0>*)<sym> = t1310;

    // 0x180aa596f: neg r11d
    *(bytes<0>*)<sym> = t1311;

    // 0x180aa5972: and r11d, ecx
    *(bytes<0>*)<sym> = t1312;

    // 0x180aa597b: test eax, eax
    *(bytes<0>*)<sym> = v15799;

    // 0x180aa5985: and r15d, r14d
    *(bytes<0>*)<sym> = t1313;

    // 0x180aa5988: or r15d, r13d
    *(bytes<0>*)<sym> = t1314;

    // 0x180aa598b: add r15d, r8d
    *(bytes<0>*)<sym> = t1315;

    // 0x180aa598e: cmp r11d, eax
    *(bytes<0>*)<sym> = t1316;

    // 0x180aa5996: neg r15d
    *(bytes<0>*)<sym> = t1317;

    // 0x180aa5999: shr r15d, 0xd
    *(bytes<0>*)<sym> = t1318;

    // 0x180aa599d: and r15d, 1
    *(bytes<0>*)<sym> = t1319;

    // 0x180aa59a5: mov eax, esi
    *(bytes<0>*)<sym> = t1320;

    // 0x180aa59cc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v16018;

    // 0x180aa59d5: movzx eax, bl
    *(bytes<0>*)<sym> = t1321;
    *(bytes<0>*)<sym> = t1322;

    // 0x180aa59d8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1323;
    *(uint8_t*)0x7fff001feda6 = t1324;
    *(uint8_t*)0x7fff001feda5 = t1325;
    *(uint8_t*)0x7fff001feda4 = t1326;
    *(uint8_t*)0x7fff001feda3 = t1327;
    *(uint8_t*)0x7fff001feda2 = t1328;
    *(uint8_t*)0x7fff001feda1 = t1329;
    *(uint64_t*)0x7fff001feda0 = v16046;

    // 0x180aa59fc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1330;
    *(uint8_t*)0x7fff001fed76 = t1331;
    *(uint8_t*)0x7fff001fed75 = t1332;
    *(uint8_t*)0x7fff001fed74 = t1333;
    *(uint8_t*)0x7fff001fed73 = t1334;
    *(uint8_t*)0x7fff001fed72 = t1335;
    *(uint8_t*)0x7fff001fed71 = t1336;
    *(uint64_t*)0x7fff001fed70 = v16101;

    // 0x180aa5a1c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xeae0b4ecacf6fa17;

    // 0x180aa5a23: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v16140;

    // 0x180aa5a36: cmp r10, rax
    *(bytes<0>*)<sym> = 0xeae0b4ecacf6fa18;

    // 0x180aa5a40: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v16172;

    // 0x180aa5a9f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v15115;

    // 0x180aa5ae7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v16337;

    // 0x180aa5afc: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v16238;

    // 0x180aa5b0c: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180aa5b15: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa5b26: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v16468;

    // 0x180aa5b31: mov dword ptr [rax + rdx], r8d
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x180aa5b39: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t1337;

    // 0x180aa5b3c: and ecx, eax
    *(bytes<0>*)<sym> = t1338;

    // 0x180aa5b4a: cmp ecx, 8
    *(bytes<0>*)<sym> = t1339;

    // 0x180aa5b51: add edx, esi
    *(bytes<0>*)<sym> = t1340;

    // 0x180aa5b67: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t1341;

    // 0x180aa5b71: and r9d, esi
    *(bytes<0>*)<sym> = t1342;

    // 0x180aa5b74: add r9d, edi
    *(bytes<0>*)<sym> = t1343;

    // 0x180aa5b90: mov edx, r8d
    *(bytes<0>*)<sym> = t1344;

    // 0x180aa5b93: and edx, ecx
    *(bytes<0>*)<sym> = t1345;

    // 0x180aa5b95: and eax, ecx
    *(bytes<0>*)<sym> = t1346;

    // 0x180aa5b9e: mov edi, esi
    *(bytes<0>*)<sym> = t1347;

    // 0x180aa5ba0: and edi, ecx
    *(bytes<0>*)<sym> = t1348;

    // 0x180aa5ba2: cmp eax, edx
    *(bytes<0>*)<sym> = t1349;

    // 0x180aa5ba4: adc esi, 0
    *(bytes<0>*)<sym> = t1350;

    // 0x180aa5ba7: and ecx, esi
    *(bytes<0>*)<sym> = t1351;

    // 0x180aa5bb7: cmp ecx, edi
    *(bytes<0>*)<sym> = t1352;

    // 0x180aa5bc9: movzx eax, dl
    *(bytes<0>*)<sym> = t1353;
    *(bytes<0>*)<sym> = t1354;

    // 0x180aa5be0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16760;

    // 0x180aa5c04: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1355;
    *(uint8_t*)0x7fff001fedee = t1356;
    *(uint8_t*)0x7fff001feded = t1357;
    *(uint8_t*)0x7fff001fedec = t1358;
    *(uint8_t*)0x7fff001fedeb = t1359;
    *(uint8_t*)0x7fff001fedea = t1360;
    *(uint8_t*)0x7fff001fede9 = t1361;
    *(uint64_t*)0x7fff001fede8 = v16814;

    // 0x180aa5c15: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v16170;

    // 0x180aa5c40: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0x8c;
    *(uint8_t*)0x7fff001fed85 = 0x8f;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x71;
    *(uint8_t*)0x7fff001fed82 = 0x3a;
    *(uint8_t*)0x7fff001fed81 = 0x96;
    *(uint64_t*)0x7fff001fed80 = v16874;

    // 0x180aa5c62: mov ebx, r10d
    *(bytes<0>*)<sym> = t1362;

    // 0x180aa5d6d: mov ebx, eax
    *(bytes<0>*)<sym> = t1363;

    // 0x180aa5dbd: mov edi, edx
    *(bytes<0>*)<sym> = t1364;

    // 0x180aa5ea5: movzx eax, r12b
    *(bytes<0>*)<sym> = t1365;
    *(bytes<0>*)<sym> = t1366;

    // 0x180aa603a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18076;

    // 0x180aa6080: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v18156;

    // 0x180aa60bd: movzx r10d, sil
    *(bytes<0>*)<sym> = t1367;
    *(bytes<0>*)<sym> = t1368;

    // 0x180aa6192: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff027 = t1369;
    *(uint8_t*)0x7fff001ff026 = t1370;
    *(uint8_t*)0x7fff001ff025 = t1371;
    *(uint8_t*)0x7fff001ff024 = t1372;
    *(uint8_t*)0x7fff001ff023 = t1373;
    *(uint8_t*)0x7fff001ff022 = t1374;
    *(uint8_t*)0x7fff001ff021 = t1375;
    *(uint64_t*)0x7fff001ff020 = v18028;

    // 0x180aa61b0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x626aa56d66a88161;

    // 0x180aa61ed: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v18577;

    // 0x180aa62b1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v18808;

    // 0x180aa62fa: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v18906;

    // 0x180aa6324: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18962;

    // 0x180aa6328: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v18966;

    // 0x180aa6375: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19081;

    // 0x180aa6383: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1376;
    *(uint8_t*)0x7fff001fedfe = t1377;
    *(uint8_t*)0x7fff001fedfd = t1378;
    *(uint8_t*)0x7fff001fedfc = t1379;
    *(uint8_t*)0x7fff001fedfb = t1380;
    *(uint8_t*)0x7fff001fedfa = t1381;
    *(uint8_t*)0x7fff001fedf9 = t1382;
    *(uint64_t*)0x7fff001fedf8 = v19098;

    // 0x180aa63b4: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v17684;

    // 0x180aa63d7: cmp rax, r10
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180aa63de: cmp r10, r11
    *(bytes<0>*)<sym> = v19185;

    // 0x180aa6415: and r11d, r10d
    *(bytes<0>*)<sym> = t1383;

    // 0x180aa644e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t1384;
    *(uint8_t*)0x7fff001fee46 = t1385;
    *(uint8_t*)0x7fff001fee45 = t1386;
    *(uint8_t*)0x7fff001fee44 = t1387;
    *(uint8_t*)0x7fff001fee43 = t1388;
    *(uint8_t*)0x7fff001fee42 = t1389;
    *(uint8_t*)0x7fff001fee41 = t1390;
    *(uint64_t*)0x7fff001fee40 = v19106;

    // 0x180aa6452: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1391;
    *(uint8_t*)0x7fff001fee7e = t1392;
    *(uint8_t*)0x7fff001fee7d = t1393;
    *(uint8_t*)0x7fff001fee7c = t1394;
    *(uint8_t*)0x7fff001fee7b = t1395;
    *(uint8_t*)0x7fff001fee7a = t1396;
    *(uint8_t*)0x7fff001fee79 = t1397;
    *(uint64_t*)0x7fff001fee78 = v19393;

    // 0x180aa64ea: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1398;
    *(uint8_t*)0x7fff001feebe = t1399;
    *(uint8_t*)0x7fff001feebd = t1400;
    *(uint8_t*)0x7fff001feebc = t1401;
    *(uint8_t*)0x7fff001feebb = t1402;
    *(uint8_t*)0x7fff001feeba = t1403;
    *(uint8_t*)0x7fff001feeb9 = t1404;
    *(uint64_t*)0x7fff001feeb8 = v19599;

    // 0x180aa650c: cmp qword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = v18156;

    // 0x180aa6582: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19541;

    // 0x180aa65d0: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1405;
    *(uint8_t*)0x7fff001feec6 = t1406;
    *(uint8_t*)0x7fff001feec5 = t1407;
    *(uint8_t*)0x7fff001feec4 = t1408;
    *(uint8_t*)0x7fff001feec3 = t1409;
    *(uint8_t*)0x7fff001feec2 = t1410;
    *(uint8_t*)0x7fff001feec1 = t1411;
    *(uint64_t*)0x7fff001feec0 = v19895;

    // 0x180aa6639: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t1412;
    *(uint8_t*)0x7fff001feefe = t1413;
    *(uint8_t*)0x7fff001feefd = t1414;
    *(uint8_t*)0x7fff001feefc = t1415;
    *(uint8_t*)0x7fff001feefb = t1416;
    *(uint8_t*)0x7fff001feefa = t1417;
    *(uint8_t*)0x7fff001feef9 = t1418;
    *(uint64_t*)0x7fff001feef8 = v20058;

    // 0x180aa669f: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t1419;
    *(uint8_t*)0x7fff001fef0e = t1420;
    *(uint8_t*)0x7fff001fef0d = t1421;
    *(uint8_t*)0x7fff001fef0c = t1422;
    *(uint8_t*)0x7fff001fef0b = t1423;
    *(uint8_t*)0x7fff001fef0a = t1424;
    *(uint8_t*)0x7fff001fef09 = t1425;
    *(uint64_t*)0x7fff001fef08 = v20215;

    // 0x180aa66be: mov qword ptr [r12 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v20262;

    // 0x180aa66ef: mov qword ptr [r12 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v20334;

    // 0x180aa6706: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v18808;

    // 0x180aa6739: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t1426;
    *(uint8_t*)0x7fff001fefbe = t1427;
    *(uint8_t*)0x7fff001fefbd = t1428;
    *(uint8_t*)0x7fff001fefbc = t1429;
    *(uint8_t*)0x7fff001fefbb = t1430;
    *(uint8_t*)0x7fff001fefba = t1431;
    *(uint8_t*)0x7fff001fefb9 = t1432;
    *(uint64_t*)0x7fff001fefb8 = v20427;

    // 0x180aa6766: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v20464;

    // 0x180aa677f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v20493;

    // 0x1803dd8a4: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd8a9;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1433;
    *(uint8_t*)0x7fff001feff6 = t1434;
    *(uint8_t*)0x7fff001feff5 = t1435;
    *(uint8_t*)0x7fff001feff4 = t1436;
    *(uint8_t*)0x7fff001feff3 = t1437;
    *(uint8_t*)0x7fff001feff2 = t1438;
    *(uint8_t*)0x7fff001feff1 = t1439;
    *(uint64_t*)0x7fff001feff0 = v20666;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1440;
    *(uint8_t*)0x7fff001fefee = t1441;
    *(uint8_t*)0x7fff001fefed = t1442;
    *(uint8_t*)0x7fff001fefec = t1443;
    *(uint8_t*)0x7fff001fefeb = t1444;
    *(uint8_t*)0x7fff001fefea = t1445;
    *(uint8_t*)0x7fff001fefe9 = t1446;
    *(uint64_t*)0x7fff001fefe8 = v20670;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1447;
    *(uint8_t*)0x7fff001fefe6 = t1448;
    *(uint8_t*)0x7fff001fefe5 = t1449;
    *(uint8_t*)0x7fff001fefe4 = t1450;
    *(uint8_t*)0x7fff001fefe3 = t1451;
    *(uint8_t*)0x7fff001fefe2 = t1452;
    *(uint8_t*)0x7fff001fefe1 = t1453;
    *(uint64_t*)0x7fff001fefe0 = v20690;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v20680;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1454;
    *(uint8_t*)0x7fff001fefd6 = t1455;
    *(uint8_t*)0x7fff001fefd5 = t1456;
    *(uint8_t*)0x7fff001fefd4 = t1457;
    *(uint8_t*)0x7fff001fefd3 = t1458;
    *(uint8_t*)0x7fff001fefd2 = t1459;
    *(uint8_t*)0x7fff001fefd1 = t1460;
    *(uint64_t*)0x7fff001fefd0 = v20686;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1461;
    *(uint8_t*)0x7fff001fefce = t1462;
    *(uint8_t*)0x7fff001fefcd = t1463;
    *(uint8_t*)0x7fff001fefcc = t1464;
    *(uint8_t*)0x7fff001fefcb = t1465;
    *(uint8_t*)0x7fff001fefca = t1466;
    *(uint8_t*)0x7fff001fefc9 = t1467;
    *(uint64_t*)0x7fff001fefc8 = v20644;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1468;
    *(uint8_t*)0x7fff001fefc6 = t1469;
    *(uint8_t*)0x7fff001fefc5 = t1470;
    *(uint8_t*)0x7fff001fefc4 = t1471;
    *(uint8_t*)0x7fff001fefc3 = t1472;
    *(uint8_t*)0x7fff001fefc2 = t1473;
    *(uint8_t*)0x7fff001fefc1 = t1474;
    *(uint64_t*)0x7fff001fefc0 = v20700;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1475;
    *(uint8_t*)0x7fff001fefbe = t1476;
    *(uint8_t*)0x7fff001fefbd = t1477;
    *(uint8_t*)0x7fff001fefbc = t1478;
    *(uint8_t*)0x7fff001fefbb = t1479;
    *(uint8_t*)0x7fff001fefba = t1480;
    *(uint8_t*)0x7fff001fefb9 = t1481;
    *(uint64_t*)0x7fff001fefb8 = v20678;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v20832;

    // 0x1803dd8b1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd8b6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1482;
    *(uint8_t*)0x7fff001fee4e = t1483;
    *(uint8_t*)0x7fff001fee4d = t1484;
    *(uint8_t*)0x7fff001fee4c = t1485;
    *(uint8_t*)0x7fff001fee4b = t1486;
    *(uint8_t*)0x7fff001fee4a = t1487;
    *(uint8_t*)0x7fff001fee49 = t1488;
    *(uint64_t*)0x7fff001fee48 = v20890;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v20698;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20959;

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
    *(uint8_t*)0x7fff001fee7f = t1489;
    *(uint8_t*)0x7fff001fee7e = t1490;
    *(uint8_t*)0x7fff001fee7d = t1491;
    *(uint8_t*)0x7fff001fee7c = t1492;
    *(uint8_t*)0x7fff001fee7b = t1493;
    *(uint8_t*)0x7fff001fee7a = t1494;
    *(uint8_t*)0x7fff001fee79 = t1495;
    *(uint64_t*)0x7fff001fee78 = v20860;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20973;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1496;
    *(uint8_t*)0x7fff001fee26 = t1497;
    *(uint8_t*)0x7fff001fee25 = t1498;
    *(uint8_t*)0x7fff001fee24 = t1499;
    *(uint8_t*)0x7fff001fee23 = t1500;
    *(uint8_t*)0x7fff001fee22 = t1501;
    *(uint8_t*)0x7fff001fee21 = t1502;
    *(uint64_t*)0x7fff001fee20 = v20884;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v21084;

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
    *(uint8_t*)0x7fff001feebf = t1503;
    *(uint8_t*)0x7fff001feebe = t1504;
    *(uint8_t*)0x7fff001feebd = t1505;
    *(uint8_t*)0x7fff001feebc = t1506;
    *(uint8_t*)0x7fff001feebb = t1507;
    *(uint8_t*)0x7fff001feeba = t1508;
    *(uint8_t*)0x7fff001feeb9 = t1509;
    *(uint64_t*)0x7fff001feeb8 = v20853;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x94;
    *(uint8_t*)0x7fff001feec6 = 0xd0;
    *(uint8_t*)0x7fff001feec5 = 0x49;
    *(uint8_t*)0x7fff001feec4 = 0xbb;
    *(uint8_t*)0x7fff001feec3 = 0x13;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0x11;
    *(uint64_t*)0x7fff001feec0 = v20834;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20662;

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
    *(uint8_t*)0x7fff001feee7 = t1510;
    *(uint8_t*)0x7fff001feee6 = t1511;
    *(uint8_t*)0x7fff001feee5 = t1512;
    *(uint8_t*)0x7fff001feee4 = t1513;
    *(uint8_t*)0x7fff001feee3 = t1514;
    *(uint8_t*)0x7fff001feee2 = t1515;
    *(uint8_t*)0x7fff001feee1 = t1516;
    *(uint64_t*)0x7fff001feee0 = v20905;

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
    *(uint8_t*)0x7fff001feeff = t1517;
    *(uint8_t*)0x7fff001feefe = t1518;
    *(uint8_t*)0x7fff001feefd = t1519;
    *(uint8_t*)0x7fff001feefc = t1520;
    *(uint8_t*)0x7fff001feefb = t1521;
    *(uint8_t*)0x7fff001feefa = t1522;
    *(uint8_t*)0x7fff001feef9 = t1523;
    *(uint64_t*)0x7fff001feef8 = v20902;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21100;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21248;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t1524;
    *(uint8_t*)0x7fff001fef0e = t1525;
    *(uint8_t*)0x7fff001fef0d = t1526;
    *(uint8_t*)0x7fff001fef0c = t1527;
    *(uint8_t*)0x7fff001fef0b = t1528;
    *(uint8_t*)0x7fff001fef0a = t1529;
    *(uint8_t*)0x7fff001fef09 = t1530;
    *(uint64_t*)0x7fff001fef08 = v20672;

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
    *(uint8_t*)0x7fff001fef37 = t1531;
    *(uint8_t*)0x7fff001fef36 = t1532;
    *(uint8_t*)0x7fff001fef35 = t1533;
    *(uint8_t*)0x7fff001fef34 = t1534;
    *(uint8_t*)0x7fff001fef33 = t1535;
    *(uint8_t*)0x7fff001fef32 = t1536;
    *(uint8_t*)0x7fff001fef31 = t1537;
    *(uint64_t*)0x7fff001fef30 = v21097;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v20896;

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
    *(uint8_t*)0x7fff001fef67 = t1538;
    *(uint8_t*)0x7fff001fef66 = t1539;
    *(uint8_t*)0x7fff001fef65 = t1540;
    *(uint8_t*)0x7fff001fef64 = t1541;
    *(uint8_t*)0x7fff001fef63 = t1542;
    *(uint8_t*)0x7fff001fef62 = t1543;
    *(uint8_t*)0x7fff001fef61 = t1544;
    *(uint64_t*)0x7fff001fef60 = v20893;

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
    *(uint8_t*)0x7fff001fef7f = t1545;
    *(uint8_t*)0x7fff001fef7e = t1546;
    *(uint8_t*)0x7fff001fef7d = t1547;
    *(uint8_t*)0x7fff001fef7c = t1548;
    *(uint8_t*)0x7fff001fef7b = t1549;
    *(uint8_t*)0x7fff001fef7a = t1550;
    *(uint8_t*)0x7fff001fef79 = t1551;
    *(uint64_t*)0x7fff001fef78 = v20899;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21261;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1552;
    *(uint8_t*)0x7fff001fefbe = t1553;
    *(uint8_t*)0x7fff001fefbd = t1554;
    *(uint8_t*)0x7fff001fefbc = t1555;
    *(uint8_t*)0x7fff001fefbb = t1556;
    *(uint8_t*)0x7fff001fefba = t1557;
    *(uint8_t*)0x7fff001fefb9 = t1558;
    *(uint64_t*)0x7fff001fefb8 = v20887;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v20704;

    // 0x1803dd8c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21527;

    // 0x180b613ff: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x47;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xaf;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0x61;
    *(uint8_t*)0x7fff001fee42 = 0xf6;
    *(uint8_t*)0x7fff001fee41 = 0x24;
    *(uint64_t*)0x7fff001fee40 = v21560;

    // 0x180b61410: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x51;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0x6e;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0xf9;
    *(uint64_t*)0x7fff001fefd8 = v21581;

    // 0x1807eefd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t1552;
    *(uint8_t*)0x7fff001fee36 = t1553;
    *(uint8_t*)0x7fff001fee35 = t1554;
    *(uint8_t*)0x7fff001fee34 = t1555;
    *(uint8_t*)0x7fff001fee33 = t1556;
    *(uint8_t*)0x7fff001fee32 = t1557;
    *(uint8_t*)0x7fff001fee31 = t1558;
    *(uint64_t*)0x7fff001fee30 = v20887;

    // 0x1807eefe3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x47;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0xaf;
    *(uint8_t*)0x7fff001fedac = 0x40;
    *(uint8_t*)0x7fff001fedab = 0x61;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0x24;
    *(uint64_t*)0x7fff001feda8 = v21644;

    // 0x1807eefef: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1559;
    *(uint8_t*)0x7fff001fedd6 = t1560;
    *(uint8_t*)0x7fff001fedd5 = t1561;
    *(uint8_t*)0x7fff001fedd4 = t1562;
    *(uint8_t*)0x7fff001fedd3 = t1563;
    *(uint8_t*)0x7fff001fedd2 = t1564;
    *(uint8_t*)0x7fff001fedd1 = t1565;
    *(uint64_t*)0x7fff001fedd0 = v21657;

    // 0x1807eeff8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1566;
    *(uint8_t*)0x7fff001fed2e = t1567;
    *(uint8_t*)0x7fff001fed2d = t1568;
    *(uint8_t*)0x7fff001fed2c = t1569;
    *(uint8_t*)0x7fff001fed2b = t1570;
    *(uint8_t*)0x7fff001fed2a = t1571;
    *(uint8_t*)0x7fff001fed29 = t1572;
    *(uint64_t*)0x7fff001fed28 = v21670;

    // 0x1807ef004: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v21683;

    // 0x1807ef027: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7fd0d477c158c502;

    // 0x1807ef03a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v21696;

    // 0x1807ef07b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v21642;

    // 0x1807ef086: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1573;
    *(uint8_t*)0x7fff001fed3e = t1574;
    *(uint8_t*)0x7fff001fed3d = t1575;
    *(uint8_t*)0x7fff001fed3c = t1576;
    *(uint8_t*)0x7fff001fed3b = t1577;
    *(uint8_t*)0x7fff001fed3a = t1578;
    *(uint8_t*)0x7fff001fed39 = t1579;
    *(uint64_t*)0x7fff001fed38 = v21803;

    // 0x1807ef098: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x94;
    *(uint8_t*)0x7fff001fed36 = 0xd0;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0xbb;
    *(uint8_t*)0x7fff001fed33 = 0x13;
    *(uint8_t*)0x7fff001fed32 = 0x31;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v21820;

    // 0x1807ef0a6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1580;
    *(uint8_t*)0x7fff001fed26 = t1581;
    *(uint8_t*)0x7fff001fed25 = t1582;
    *(uint8_t*)0x7fff001fed24 = t1583;
    *(uint8_t*)0x7fff001fed23 = t1584;
    *(uint8_t*)0x7fff001fed22 = t1585;
    *(uint8_t*)0x7fff001fed21 = t1586;
    *(uint64_t*)0x7fff001fed20 = v21833;

    // 0x1807ef0b4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1587;
    *(uint8_t*)0x7fff001fed16 = t1588;
    *(uint8_t*)0x7fff001fed15 = t1589;
    *(uint8_t*)0x7fff001fed14 = t1590;
    *(uint8_t*)0x7fff001fed13 = t1591;
    *(uint8_t*)0x7fff001fed12 = t1592;
    *(uint8_t*)0x7fff001fed11 = t1593;
    *(uint64_t*)0x7fff001fed10 = v21846;

    // 0x1807ef0c2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1594;
    *(uint8_t*)0x7fff001fed1e = t1595;
    *(uint8_t*)0x7fff001fed1d = t1596;
    *(uint8_t*)0x7fff001fed1c = t1597;
    *(uint8_t*)0x7fff001fed1b = t1598;
    *(uint8_t*)0x7fff001fed1a = t1599;
    *(uint8_t*)0x7fff001fed19 = t1600;
    *(uint64_t*)0x7fff001fed18 = v21859;

    // 0x1807ef0d0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v21872;

    // 0x1807ef0de: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1601;
    *(uint8_t*)0x7fff001fed06 = t1602;
    *(uint8_t*)0x7fff001fed05 = t1603;
    *(uint8_t*)0x7fff001fed04 = t1604;
    *(uint8_t*)0x7fff001fed03 = t1605;
    *(uint8_t*)0x7fff001fed02 = t1606;
    *(uint8_t*)0x7fff001fed01 = t1607;
    *(uint64_t*)0x7fff001fed00 = v21885;

    // 0x1807ef0ec: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1608;
    *(uint8_t*)0x7fff001feda6 = t1609;
    *(uint8_t*)0x7fff001feda5 = t1610;
    *(uint8_t*)0x7fff001feda4 = t1611;
    *(uint8_t*)0x7fff001feda3 = t1612;
    *(uint8_t*)0x7fff001feda2 = t1613;
    *(uint8_t*)0x7fff001feda1 = t1614;
    *(uint64_t*)0x7fff001feda0 = v21898;

    // 0x1807ef0fa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21911;

    // 0x1807ef108: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21924;

    // 0x1807ef116: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21937;

    // 0x1807ef124: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t1615;
    *(uint8_t*)0x7fff001fecde = t1616;
    *(uint8_t*)0x7fff001fecdd = t1617;
    *(uint8_t*)0x7fff001fecdc = t1618;
    *(uint8_t*)0x7fff001fecdb = t1619;
    *(uint8_t*)0x7fff001fecda = t1620;
    *(uint8_t*)0x7fff001fecd9 = t1621;
    *(uint64_t*)0x7fff001fecd8 = v21950;

    // 0x1807ef12b: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fecc7 = 0x9d;
    *(uint8_t*)0x7fff001fecc6 = 0x10;
    *(uint8_t*)0x7fff001fecc5 = 0xe1;
    *(uint8_t*)0x7fff001fecc4 = 0x97;
    *(uint64_t*)0x7fff001fecc0 = v21784;

    // 0x1807ef17c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v21761;

    // 0x1807ef22c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa302a0e628d007eb;

    // 0x1807ef22f: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1807ef23f: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xa302a0e628d007ec;

    // 0x1807ef245: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22243;

    // 0x1807ef25c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x29370cd22c842072;

    // 0x1807ef263: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22275;

    // 0x1807ef271: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x29370cd22c842071;

    // 0x1807ef278: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1807ef2c3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0x10;
    *(uint8_t*)0x7fff001fed65 = 0xe1;
    *(uint8_t*)0x7fff001fed64 = 0x97;
    *(uint8_t*)0x7fff001fed63 = 0x73;
    *(uint8_t*)0x7fff001fed62 = 0x22;
    *(uint8_t*)0x7fff001fed61 = 0x10;
    *(uint64_t*)0x7fff001fed60 = v22384;

    // 0x1807ef2ce: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x9d;
    *(uint8_t*)0x7fff001fece6 = 0x10;
    *(uint8_t*)0x7fff001fece5 = 0xe1;
    *(uint8_t*)0x7fff001fece4 = 0x97;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x22;
    *(uint8_t*)0x7fff001fece1 = 0x10;
    *(uint64_t*)0x7fff001fece0 = v22397;

    // 0x1807ef2d9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x9d;
    *(uint8_t*)0x7fff001fed5e = 0x10;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0x97;
    *(uint8_t*)0x7fff001fed5b = 0x73;
    *(uint8_t*)0x7fff001fed5a = 0x22;
    *(uint8_t*)0x7fff001fed59 = 0x10;
    *(uint64_t*)0x7fff001fed58 = v22410;

    // 0x1807ef2e4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x9d;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0xe1;
    *(uint8_t*)0x7fff001fed44 = 0x97;
    *(uint8_t*)0x7fff001fed43 = 0x73;
    *(uint8_t*)0x7fff001fed42 = 0x22;
    *(uint8_t*)0x7fff001fed41 = 0x10;
    *(uint64_t*)0x7fff001fed40 = v22423;

    // 0x1807ef2ef: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xe1;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x73;
    *(uint8_t*)0x7fff001fed4a = 0x22;
    *(uint8_t*)0x7fff001fed49 = 0x10;
    *(uint64_t*)0x7fff001fed48 = v22436;

    // 0x1807ef304: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22451;

    // 0x1807ef352: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21717;

    // 0x1807ef36b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22573;

    // 0x1807ef407: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v22730;

    // 0x1807ef41b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x1a;
    *(uint8_t*)0x7fff001fedb6 = 0x12;
    *(uint8_t*)0x7fff001fedb5 = 0x2c;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xda;
    *(uint8_t*)0x7fff001fedb2 = 0x69;
    *(uint8_t*)0x7fff001fedb1 = 0xa8;
    *(uint64_t*)0x7fff001fedb0 = v22755;

    // 0x1807ef448: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x73;
    *(uint8_t*)0x7fff001fee02 = 0x22;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v22701;

    // 0x1807ef452: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x6f7a;

    // 0x1807ef45e: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x1086;

    // 0x1807ef487: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x19bb;

    // 0x1807ef49b: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x6644;

    // 0x1807ef4a2: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x19bc;

    // 0x1807ef4c9: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23054;

    // 0x1807ef4d7: mov eax, r8d
    *(bytes<0>*)<sym> = t1622;

    // 0x1807ef4da: and eax, r14d
    *(bytes<0>*)<sym> = t1623;

    // 0x1807ef4dd: lea edx, [r8 + 8]
    *(bytes<0>*)<sym> = t1624;

    // 0x1807ef4e4: and r10d, r14d
    *(bytes<0>*)<sym> = t1625;

    // 0x1807ef4ee: mov esi, ecx
    *(bytes<0>*)<sym> = t1626;

    // 0x1807ef4f0: and esi, r14d
    *(bytes<0>*)<sym> = t1627;

    // 0x1807ef4f3: cmp r10d, eax
    *(bytes<0>*)<sym> = t1628;

    // 0x1807ef4f6: adc ecx, 0
    *(bytes<0>*)<sym> = t1629;

    // 0x1807ef502: and eax, r14d
    *(bytes<0>*)<sym> = t1630;

    // 0x1807ef50c: cmp eax, esi
    *(bytes<0>*)<sym> = t1631;

    // 0x1807ef511: movzx eax, cl
    *(bytes<0>*)<sym> = t1632;
    *(bytes<0>*)<sym> = t1633;

    // 0x1807ef538: mov ecx, r8d
    *(bytes<0>*)<sym> = t1622;

    // 0x1807ef53b: and ecx, eax
    *(bytes<0>*)<sym> = t1634;

    // 0x1807ef53d: and edx, eax
    *(bytes<0>*)<sym> = t1635;

    // 0x1807ef546: mov ebx, r9d
    *(bytes<0>*)<sym> = t1636;

    // 0x1807ef549: and ebx, eax
    *(bytes<0>*)<sym> = t1637;

    // 0x1807ef54b: cmp edx, ecx
    *(bytes<0>*)<sym> = t1638;

    // 0x1807ef54d: adc r9d, 0
    *(bytes<0>*)<sym> = t1639;

    // 0x1807ef551: and eax, r9d
    *(bytes<0>*)<sym> = t1640;

    // 0x1807ef562: cmp eax, ebx
    *(bytes<0>*)<sym> = t1641;

    // 0x1807ef575: movzx ecx, cx
    *(bytes<0>*)<sym> = t1642;
    *(bytes<0>*)<sym> = t1643;

    // 0x1807ef5ab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t1644;
    *(uint8_t*)0x7fff001fedde = t1645;
    *(uint8_t*)0x7fff001feddd = t1646;
    *(uint8_t*)0x7fff001feddc = t1647;
    *(uint8_t*)0x7fff001feddb = t1648;
    *(uint8_t*)0x7fff001fedda = t1649;
    *(uint8_t*)0x7fff001fedd9 = t1650;
    *(uint64_t*)0x7fff001fedd8 = v23412;

    // 0x1807ef61a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v23535;

    // 0x1807ef625: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23562;

    // 0x1807ef659: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef665: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef699: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef69f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef6ae: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ef7b8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23869;

    // 0x1807ef7cd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v24139;

    // 0x1807ef7d4: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t1651;
    *(uint8_t*)0x7fff001fed6e = t1652;
    *(uint8_t*)0x7fff001fed6d = t1653;
    *(uint8_t*)0x7fff001fed6c = t1654;
    *(uint8_t*)0x7fff001fed6b = t1655;
    *(uint8_t*)0x7fff001fed6a = t1656;
    *(uint8_t*)0x7fff001fed69 = t1657;
    *(uint64_t*)0x7fff001fed68 = v24158;

    // 0x1807ef827: cmp r11, rcx
    *(bytes<0>*)<sym> = t1658;

    // 0x1807ef836: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1807ef84a: and ecx, edi
    *(bytes<0>*)<sym> = t1659;

    // 0x1807ef84f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t1660;
    *(uint8_t*)0x7fff001fed7e = t1661;
    *(uint8_t*)0x7fff001fed7d = t1662;
    *(uint8_t*)0x7fff001fed7c = t1663;
    *(uint8_t*)0x7fff001fed7b = t1664;
    *(uint8_t*)0x7fff001fed7a = t1665;
    *(uint8_t*)0x7fff001fed79 = t1666;
    *(uint64_t*)0x7fff001fed78 = v24290;

    // 0x1807ef904: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xc6;

    // 0x1807ef911: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v24516;

    // 0x1807ef93d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v24283;
```
