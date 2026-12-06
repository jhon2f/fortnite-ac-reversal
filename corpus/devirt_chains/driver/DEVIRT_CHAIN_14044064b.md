# Devirtualized pseudocode — chain driver_14044064b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044064b` |
| seed | `0x86e477eca4678e49` |
| insns_emulated | `2584` |
| expected_insns | `2523` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140466dff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2291 |
| raw mem_writes | 2626 |
| stmts after lifting | 4917 |
| constant-only writes before fold | 2646 |
| constant-only writes after fold  | 2646 |
| byte-stores coalesced | 275 |
| stmts killed by DCE | 2090 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4264 ^ v4262)
    t2 = (v4268 * v4262)
    t3 = (v4279 >> 0x3c)
    t4 = (v4288 >> 0x20)
    t5 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
    t6 = (v4306 ^ v4304)
    t7 = (v4308 * v4304)
    t8 = (v4319 >> 0x3c)
    t9 = (v4328 >> 0x20)
   t10 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t11 = (v4297 ^ v4275)
   t12 = (v4344 * v4262)
   t13 = (v4337 ^ v4315)
   t14 = (v4355 * v4304)
   t15 = (v4362 ^ v4351)
   t16 = (v4373 + v4366)
   t17 = (v4385 ^ v4383)
   t18 = (v4387 * v4383)
   t19 = (v4398 >> 0x3c)
   t20 = (v4407 >> 0x20)
   t21 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t22 = (v4416 ^ v4394)
   t23 = (v4423 * v4383)
   t24 = (v4430 ^ v4351)
   t25 = (v4441 ^ v4434)
   t26 = (v4452 ^ v4450)
   t27 = (v4465 * v4450)
   t28 = (v4476 >> 0x3c)
   t29 = (v4485 >> 0x20)
   t30 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t31 = (v4494 ^ v4472)
   t32 = (v4501 * v4450)
   t33 = (v4508 ^ v4351)
   t34 = (v4519 ^ v4512)
   t35 = (v4521 | v4443)
   t36 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
   t37 = (v4546 ^ v4544)
   t38 = (v4548 * v4544)
   t39 = (v4559 >> 0x3c)
   t40 = (v4568 >> 0x20)
   t41 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
   t42 = (v4577 ^ v4555)
   t43 = (v4707 * v4544)
   t44 = (v4714 ^ v4351)
   t45 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4784)
   t47 = (v4785 * v4375)
   t48 = (v4845 - v4792)
   t49 = (v4847 + 0xab3da)
   t50 = (v4792 + v4586)
   t51 = (v4792 + v4863)
   t52 = (v4888 - v4880)
   t53 = (v4940 + v4890)
   t54 = (v4880 + v5202)
   t55 = (v5291 - v5298)
   t56 = (v5314 + v5306)
   t57 = (v5328 - v5298)
   t58 = (v5350 ^ v5346)
   t59 = (v5352 * v5346)
   t60 = (v5363 >> 0x3c)
   t61 = (v5372 >> 0x20)
   t62 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
   t63 = (v5390 ^ v5388)
   t64 = (v5392 * v5388)
   t65 = (v5403 >> 0x3c)
   t66 = (v5412 >> 0x20)
   t67 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t68 = (v5381 ^ v5359)
   t69 = (v5428 * v5346)
   t70 = (v5421 ^ v5399)
   t71 = (v5439 * v5388)
   t72 = (v5435 ^ v5446)
   t73 = (v5457 ^ v5459)
   t74 = (v5461 * v5459)
   t75 = (v5472 >> 0x3c)
   t76 = (v5481 >> 0x20)
   t77 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
   t78 = (v5497 ^ v5450)
   t79 = (v5490 ^ v5468)
   t80 = (v5506 * v5459)
   t81 = (v5513 ^ v5446)
   t82 = (v5524 ^ v5517)
   t83 = (v5526 | v5499)
   t84 = (v5542 ^ v5540)
   t85 = (v5544 * v5540)
   t86 = (v5555 >> 0x3c)
   t87 = (v5564 >> 0x20)
   t88 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
   t89 = (v5573 ^ v5551)
   t90 = (v5580 * v5540)
   t91 = (v5587 ^ v5446)
   t92 = (v5598 ^ v5591)
   t93 = (v5600 | v5533)
   t94 = concat(0x0, ((v5649 == 1) ? 0x1 : 0x0))
   t95 = (v5759 ^ v5757)
   t96 = (v5761 * v5757)
   t97 = (v5772 >> 0x3c)
   t98 = (v5781 >> 0x20)
   t99 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t100 = (v5790 ^ v5768)
  t101 = (v5797 * v5757)
  t102 = (v5804 ^ v5446)
  t103 = (v5826 - v5298)
  t104 = (v5852 + v5844)
  t105 = (v5942 - v5298)
  t106 = (v5996 + v5988)
  t107 = (v4863 + v4867)
  t108 = (v6006 + v5202)
  t109 = zext<?>(v6082)
  t110 = zext<?>(v6085)
  t111 = (v6093 >> 0x1e)
  t112 = concat(0x0, ((v6111 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6119)
  t114 = (v6128 << 0x1e)
  t115 = (v6086 | v6130)
  t116 = (v5348 >> 0x3c)
  t117 = concat(extract<63:8>(v6120), ((v6156 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((v6111 == 1) ? 0x1 : 0x0) & ((v6156 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((v6111 == 1) ? 0x1 : 0x0) & ((v6156 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6144)))
  t120 = (v6175 & v6137)
  t121 = zext<?>(v6185)
  t122 = (v6186 << 0x3c)
  t123 = (v6177 | v6188)
  t124 = (v6270 - v6202)
  t125 = (v6208 - v6272)
  t126 = (v6335 - v6331)
  t127 = (v6351 + v6343)
  t128 = (v6285 - v6331)
  t129 = (v6331 + v6272)
  t130 = (v6414 + v6412)
  t131 = (v6416 + 0xffffffffffeeec57)
  t132 = (v6465 - v6217)
  t133 = (v6475 + v6467)
  t134 = (v6487 + v6511)
  t135 = (v6534 - v6536)
  t136 = (v6684 + v6536)
  t137 = (v6694 - v6680)
  t138 = (v6625 ^ v6724)
  t139 = (v6749 - v6745)
  t140 = (v6710 + v6836)
  t141 = (v6765 + v6745)
  t142 = (v6949 - v6726)
  t143 = (v6959 - v6726)
  t144 = (v6969 + v6726)
  t145 = (v6961 - v6969)
  t146 = (v6951 - v6969)
  t147 = (v7038 + v7036)
  t148 = (v7175 - v7177)
  t149 = (v7187 + v7179)
  t150 = (v7234 + v4867)
  t151 = (v7419 + v6424)
  t152 = (v8942 ^ v8940)
  t153 = (v8946 * v8940)
  t154 = (v8957 >> 0x3c)
  t155 = (v8966 >> 0x20)
  t156 = (v8968 >> (zext<64>(extract<7:0>(v8959)) & 0x3f))
  t157 = (v8984 ^ v8982)
  t158 = (v8986 * v8982)
  t159 = (v8997 >> 0x3c)
  t160 = (v9006 >> 0x20)
  t161 = (v9008 >> (zext<64>(extract<7:0>(v8999)) & 0x3f))
  t162 = (v8975 ^ v8953)
  t163 = (v9022 * v8940)
  t164 = (v9015 ^ v8993)
  t165 = (v9033 * v8982)
  t166 = (v9040 ^ v9029)
  t167 = (v9051 + v9044)
  t168 = (v9063 ^ v9061)
  t169 = (v9065 * v9061)
  t170 = (v9076 >> 0x3c)
  t171 = (v9085 >> 0x20)
  t172 = (v9087 >> (zext<64>(extract<7:0>(v9078)) & 0x3f))
  t173 = (v9094 ^ v9072)
  t174 = (v9101 * v9061)
  t175 = (v9108 ^ v9029)
  t176 = (v9119 ^ v9112)
  t177 = (v9130 ^ v9128)
  t178 = (v9143 * v9128)
  t179 = (v9154 >> 0x3c)
  t180 = (v9163 >> 0x20)
  t181 = (v9165 >> (zext<64>(extract<7:0>(v9156)) & 0x3f))
  t182 = (v9172 ^ v9150)
  t183 = (v9179 * v9128)
  t184 = (v9186 ^ v9029)
  t185 = (v9197 ^ v9190)
  t186 = (v9199 | v9121)
  t187 = concat(0x0, ((v9218 == 1) ? 0x1 : 0x0))
  t188 = (v9224 ^ v9222)
  t189 = (v9226 * v9222)
  t190 = (v9237 >> 0x3c)
  t191 = (v9246 >> 0x20)
  t192 = (v9248 >> (zext<64>(extract<7:0>(v9239)) & 0x3f))
  t193 = (v9255 ^ v9233)
  t194 = (v9385 * v9222)
  t195 = (v9392 ^ v9029)
  t196 = concat(0x0, ((v9418 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v9462)
  t198 = (v9463 * v9053)
  t199 = (v9523 - v9470)
  t200 = (v9525 + 0xab3da)
  t201 = (v9470 + v9264)
  t202 = (v9566 - v9558)
  t203 = (v9618 + v9568)
  t204 = (v9969 - v9976)
  t205 = (v9992 + v9984)
  t206 = (v10006 - v9976)
  t207 = (v10028 ^ v10024)
  t208 = (v10030 * v10024)
  t209 = (v10041 >> 0x3c)
  t210 = (v10050 >> 0x20)
  t211 = (v10052 >> (zext<64>(extract<7:0>(v10043)) & 0x3f))
  t212 = (v10068 ^ v10066)
  t213 = (v10070 * v10066)
  t214 = (v10081 >> 0x3c)
  t215 = (v10090 >> 0x20)
  t216 = (v10092 >> (zext<64>(extract<7:0>(v10083)) & 0x3f))
  t217 = (v10059 ^ v10037)
  t218 = (v10106 * v10024)
  t219 = (v10099 ^ v10077)
  t220 = (v10117 * v10066)
  t221 = (v10113 ^ v10124)
  t222 = (v10135 ^ v10137)
  t223 = (v10139 * v10137)
  t224 = (v10150 >> 0x3c)
  t225 = (v10159 >> 0x20)
  t226 = (v10161 >> (zext<64>(extract<7:0>(v10152)) & 0x3f))
  t227 = (v10175 ^ v10128)
  t228 = (v10168 ^ v10146)
  t229 = (v10184 * v10137)
  t230 = (v10191 ^ v10124)
  t231 = (v10202 ^ v10195)
  t232 = (v10204 | v10177)
  t233 = (v10220 ^ v10218)
  t234 = (v10222 * v10218)
  t235 = (v10233 >> 0x3c)
  t236 = (v10242 >> 0x20)
  t237 = (v10244 >> (zext<64>(extract<7:0>(v10235)) & 0x3f))
  t238 = (v10251 ^ v10229)
  t239 = (v10258 * v10218)
  t240 = (v10265 ^ v10124)
  t241 = (v10276 ^ v10269)
  t242 = (v10278 | v10211)
  t243 = concat(0x0, ((v10327 == 1) ? 0x1 : 0x0))
  t244 = (v10437 ^ v10435)
  t245 = (v10439 * v10435)
  t246 = (v10450 >> 0x3c)
  t247 = (v10459 >> 0x20)
  t248 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t249 = (v10468 ^ v10446)
  t250 = (v10475 * v10435)
  t251 = (v10482 ^ v10124)
  t252 = (v10504 - v9976)
  t253 = (v10530 + v10522)
  t254 = (v10620 - v9976)
  t255 = (v10674 + v10666)
  t256 = zext<?>(v10760)
  t257 = zext<?>(v10763)
  t258 = (v10771 >> 0x1e)
  t259 = concat(0x0, ((v10789 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v10797)
  t261 = (v10806 << 0x1e)
  t262 = (v10764 | v10808)
  t263 = (v10026 >> 0x3c)
  t264 = concat(extract<63:8>(v10798), ((v10834 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((v10789 == 1) ? 0x1 : 0x0) & ((v10834 == 1) ? 0x1 : 0x0)))
  t266 = concat(0x0, ((((v10789 == 1) ? 0x1 : 0x0) & ((v10834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10822)))
  t267 = (v10853 & v10815)
  t268 = zext<?>(v10863)
  t269 = (v10864 << 0x3c)
  t270 = (v10855 | v10866)
  t271 = (v10948 - v10880)
  t272 = (v10886 - v10950)
  t273 = (v11013 - v11009)
  t274 = (v11029 + v11021)
  t275 = (v10963 - v11009)
  t276 = (v11009 + v10950)
  t277 = (v11092 + v11090)
  t278 = (v11094 + 0xffffffffffeeec57)
  t279 = (v11143 - v10895)
  t280 = (v11153 + v11145)
  t281 = (v11165 + v11189)
  t282 = (v11212 - v11214)
  t283 = (v11362 + v11214)
  t284 = (v11303 ^ v11402)
  t285 = (v11627 - v11404)
  t286 = (v11637 - v11404)
  t287 = (v11647 + v11404)
  t288 = (v11639 - v11647)
  t289 = (v11629 - v11647)
  t290 = (v11716 + v11714)
  t291 = (v11736 + v11728)
  t292 = (v11746 + v11738)
  t293 = (v11728 + v10620)
  t294 = (v11818 + v11810)
  t295 = (v11853 - v11855)
  t296 = (v11865 + v11857)
  t297 = (v11912 + v9545)
  t298 = (v12097 + v11102)
  t299 = zext<?>(v12211)
  t300 = zext<?>(v12362)
  t301 = zext<?>(v12423)
  t302 = zext<?>(v12454)
  t303 = zext<?>(v12485)
  t304 = zext<?>(v12816)
  t305 = zext<?>(v12907)
  t306 = (v12960 + v12958)
  t307 = (v12981 + v12958)
  t308 = (v12962 + 0x140003dc3)
  t309 = (v13010 + v13002)
  t310 = (v13050 ^ v13048)
  t311 = (v13071 - v13052)
  t312 = concat(0x0, (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, (((~(v13419) & ~(v13423)) == 1) ? 0x1 : 0x0))
  t314 = concat(0x0, ((v13445 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v13474)
  t316 = concat(extract<63:8>(v13475), (((v13445 == 1) ? 0x1 : 0x0) | (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0)))
  t317 = zext<?>(v13485)
  t318 = (v13466 - v13052)
  t319 = (v13488 - v13372)
  t320 = (v13496 * v13486)
  t321 = (v13052 + v13044)
  t322 = (v13521 + v13372)
  t323 = (v13531 + v13504)
  t324 = (v13558 ^ v13048)
  t325 = (v13569 + v13560)
  t326 = (v13598 ^ v13596)
  t327 = (v13600 * v13596)
  t328 = (v13611 >> 0x3c)
  t329 = (v13620 >> 0x20)
  t330 = (v13622 >> (zext<64>(extract<7:0>(v13613)) & 0x3f))
  t331 = (v13638 ^ v13636)
  t332 = (v13640 * v13636)
  t333 = (v13651 >> 0x3c)
  t334 = (v13660 >> 0x20)
  t335 = (v13662 >> (zext<64>(extract<7:0>(v13653)) & 0x3f))
  t336 = (v13629 ^ v13607)
  t337 = (v13676 * v13596)
  t338 = (v13669 ^ v13647)
  t339 = (v13687 * v13636)
  t340 = (v13694 ^ v13683)
  t341 = (v13705 + v13698)
  t342 = (v13717 ^ v13715)
  t343 = (v13719 * v13715)
  t344 = (v13730 >> 0x3c)
  t345 = (v13739 >> 0x20)
  t346 = (v13741 >> (zext<64>(extract<7:0>(v13732)) & 0x3f))
  t347 = (v13748 ^ v13726)
  t348 = (v13755 * v13715)
  t349 = (v13762 ^ v13683)
  t350 = (v13773 ^ v13766)
  t351 = (v13784 ^ v13782)
  t352 = (v13799 * v13782)
  t353 = (v13810 >> 0x3c)
  t354 = (v13819 >> 0x20)
  t355 = (v13821 >> (zext<64>(extract<7:0>(v13812)) & 0x3f))
  t356 = (v13828 ^ v13806)
  t357 = (v13835 * v13782)
  t358 = (v13846 ^ v13048)
  t359 = (v13866 - v13848)
  t360 = (v13876 + v13868)
  t361 = (v13868 + v11193)
  t362 = (v13842 ^ v13683)
  t363 = (v13923 ^ v13916)
  t364 = (v13925 | v13775)
  t365 = concat(0x0, ((v13944 == 1) ? 0x1 : 0x0))
  t366 = (v13950 ^ v13948)
  t367 = (v13952 * v13948)
  t368 = (v13963 >> 0x3c)
  t369 = (v13972 >> 0x20)
  t370 = (v13974 >> (zext<64>(extract<7:0>(v13965)) & 0x3f))
  t371 = (v13981 ^ v13959)
  t372 = (v13988 * v13948)
  t373 = (v13995 ^ v13683)
  t374 = concat(0x0, ((v14021 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v14025)
  t376 = (v14026 * v13707)
  t377 = zext<?>(v14311)
  t378 = zext<?>(v14314)
  t379 = zext<?>(v14317)
  t380 = (v14336 - v14033)
  t381 = (v14338 + 0xedfbc)
  t382 = (v14346 * v14318)
  t383 = zext<?>(v14416)
  t384 = (v14466 + v14033)
  t385 = (v14033 + v14354)
  t386 = (v14517 - v14498)
  t387 = (v14527 + v14519)
  t388 = (v14529 * v14424)
  t389 = zext<?>(v14813)
  t390 = concat(extract<63:8>(v14814), (extract<7:0>(v14309) & (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0)))
  t391 = (v14836 + v14798)
  t392 = (v14846 - v14838)
  t393 = zext<?>(v14859)
  t394 = (v14848 * v14860)
  t395 = (v14969 - v14856)
  t396 = (v14982 - v14873)
  t397 = (v14998 + v14990)
  t398 = concat(0x0, (((~(v15023) & ~(v15027)) == 1) ? 0x1 : 0x0))
  t399 = (v15153 + v14856)
  t400 = (v15174 - v15166)
  t401 = zext<?>(v15405)
  t402 = concat(extract<63:8>(v15406), (extract<7:0>(v15403) & (((~(v15023) & ~(v15027)) == 1) ? 0x1 : 0x0)))
  t403 = zext<?>(v15418)
  t404 = (v15176 * v15419)
  t405 = (v15510 - v14856)
  t406 = (v15517 - v14873)
  t407 = (v15533 - v15432)
  t408 = (v15549 + v15541)
  t409 = (v14354 + v15559)
  t410 = (v15561 + v14798)
  t411 = (v15569 + v15153)
  t412 = (v15577 + v15432)
  t413 = (v15593 + v15585)
  t414 = (v15615 ^ v15403)
  t415 = zext<?>(v15624)
  t416 = concat(extract<63:8>(v15625), ~(extract<7:0>(v15403)))
  t417 = zext<?>(v15630)
  t418 = zext<?>(v15633)
  t419 = (v15634 | v13451)
  t420 = (v15655 + v13848)
  t421 = (v15641 | v15676)
  t422 = (v15687 | v15648)
  t423 = (v15694 | v15701)
  t424 = (v15710 * v15703)
  t425 = (v15712 + v15657)
  t426 = (v15735 * v15703)
  t427 = (v15737 + v15657)
  t428 = (v15762 * v15703)
  t429 = -(v15793)
  t430 = (v15797 * v15648)
  t431 = (v15805 + v15793)
  t432 = (v15832 * v15703)
  t433 = (v15863 - v15617)
  t434 = (v15873 + v15865)
  t435 = (v15875 + v14448)
  t436 = (v15883 * v15701)
  t437 = (v15865 - v15891)
  t438 = (v15903 + v15895)
  t439 = (v15895 + v14962)
  t440 = (v15905 * v15676)
  t441 = (v15913 - v15921)
  t442 = (v15937 + v15935)
  t443 = (v15891 + v15617)
  t444 = (v15947 + v15921)
  t445 = (v15963 + v15955)
  t446 = (v16002 + v15559)
  t447 = (v16029 * v16031)
  t448 = (v16031 * v16037)
  t449 = (v16043 | v15701)
  t450 = (v16057 + v16039)
  t451 = (v16050 * v16059)
  t452 = (v16039 - v16067)
  t453 = (v16079 + v16071)
  t454 = (v16081 * v15648)
  t455 = (v16033 + v16000)
  t456 = (v16093 + v16067)
  t457 = (v16101 + v16089)
  t458 = (v16117 + v16109)
  t459 = (v16119 + v15607)
  t460 = extract<63:56>(v2048)
  t461 = extract<55:48>(v2048)
  t462 = extract<47:40>(v2048)
  t463 = extract<39:32>(v2048)
  t464 = extract<31:24>(v2048)
  t465 = extract<23:16>(v2048)
  t466 = extract<15:8>(v2048)
  t467 = extract<63:56>(v2050)
  t468 = extract<55:48>(v2050)
  t469 = extract<47:40>(v2050)
  t470 = extract<39:32>(v2050)
  t471 = extract<31:24>(v2050)
  t472 = extract<23:16>(v2050)
  t473 = extract<15:8>(v2050)
  t474 = extract<63:56>(v2054)
  t475 = extract<55:48>(v2054)
  t476 = extract<47:40>(v2054)
  t477 = extract<39:32>(v2054)
  t478 = extract<31:24>(v2054)
  t479 = extract<23:16>(v2054)
  t480 = extract<15:8>(v2054)
  t481 = extract<63:56>(v2058)
  t482 = extract<55:48>(v2058)
  t483 = extract<47:40>(v2058)
  t484 = extract<39:32>(v2058)
  t485 = extract<31:24>(v2058)
  t486 = extract<23:16>(v2058)
  t487 = extract<15:8>(v2058)
  t488 = extract<63:56>(v2056)
  t489 = extract<55:48>(v2056)
  t490 = extract<47:40>(v2056)
  t491 = extract<39:32>(v2056)
  t492 = extract<31:24>(v2056)
  t493 = extract<23:16>(v2056)
  t494 = extract<15:8>(v2056)
  t495 = extract<63:56>(v2051)
  t496 = extract<55:48>(v2051)
  t497 = extract<47:40>(v2051)
  t498 = extract<39:32>(v2051)
  t499 = extract<31:24>(v2051)
  t500 = extract<23:16>(v2051)
  t501 = extract<15:8>(v2051)
  t502 = extract<63:56>(v2053)
  t503 = extract<55:48>(v2053)
  t504 = extract<47:40>(v2053)
  t505 = extract<39:32>(v2053)
  t506 = extract<31:24>(v2053)
  t507 = extract<23:16>(v2053)
  t508 = extract<15:8>(v2053)
  t509 = extract<63:56>(v2055)
  t510 = extract<55:48>(v2055)
  t511 = extract<47:40>(v2055)
  t512 = extract<39:32>(v2055)
  t513 = extract<31:24>(v2055)
  t514 = extract<23:16>(v2055)
  t515 = extract<15:8>(v2055)
  t516 = extract<63:56>(v2057)
  t517 = extract<55:48>(v2057)
  t518 = extract<47:40>(v2057)
  t519 = extract<39:32>(v2057)
  t520 = extract<31:24>(v2057)
  t521 = extract<23:16>(v2057)
  t522 = extract<15:8>(v2057)
  t523 = extract<63:56>(v2403)
  t524 = extract<55:48>(v2403)
  t525 = extract<47:40>(v2403)
  t526 = extract<39:32>(v2403)
  t527 = extract<31:24>(v2403)
  t528 = extract<23:16>(v2403)
  t529 = extract<15:8>(v2403)
  t530 = extract<63:56>(v2059)
  t531 = extract<55:48>(v2059)
  t532 = extract<47:40>(v2059)
  t533 = extract<39:32>(v2059)
  t534 = extract<31:24>(v2059)
  t535 = extract<23:16>(v2059)
  t536 = extract<15:8>(v2059)
  t537 = extract<63:56>(v2049)
  t538 = extract<55:48>(v2049)
  t539 = extract<47:40>(v2049)
  t540 = extract<39:32>(v2049)
  t541 = extract<31:24>(v2049)
  t542 = extract<23:16>(v2049)
  t543 = extract<15:8>(v2049)
  t544 = extract<63:56>(v4266)
  t545 = extract<55:48>(v4266)
  t546 = extract<47:40>(v4266)
  t547 = extract<39:32>(v4266)
  t548 = extract<31:24>(v4266)
  t549 = extract<23:16>(v4266)
  t550 = extract<15:8>(v4266)
  t551 = extract<63:56>(v4599)
  t552 = extract<55:48>(v4599)
  t553 = extract<47:40>(v4599)
  t554 = extract<39:32>(v4599)
  t555 = extract<31:24>(v4599)
  t556 = extract<23:16>(v4599)
  t557 = extract<15:8>(v4599)
  t558 = extract<63:56>(v4612)
  t559 = extract<55:48>(v4612)
  t560 = extract<47:40>(v4612)
  t561 = extract<39:32>(v4612)
  t562 = extract<31:24>(v4612)
  t563 = extract<23:16>(v4612)
  t564 = extract<15:8>(v4612)
  t565 = extract<63:56>(v4627)
  t566 = extract<55:48>(v4627)
  t567 = extract<47:40>(v4627)
  t568 = extract<39:32>(v4627)
  t569 = extract<31:24>(v4627)
  t570 = extract<23:16>(v4627)
  t571 = extract<15:8>(v4627)
  t572 = extract<63:56>(v4640)
  t573 = extract<55:48>(v4640)
  t574 = extract<47:40>(v4640)
  t575 = extract<39:32>(v4640)
  t576 = extract<31:24>(v4640)
  t577 = extract<23:16>(v4640)
  t578 = extract<15:8>(v4640)
  t579 = extract<63:56>(v4653)
  t580 = extract<55:48>(v4653)
  t581 = extract<47:40>(v4653)
  t582 = extract<39:32>(v4653)
  t583 = extract<31:24>(v4653)
  t584 = extract<23:16>(v4653)
  t585 = extract<15:8>(v4653)
  t586 = extract<63:56>(v4666)
  t587 = extract<55:48>(v4666)
  t588 = extract<47:40>(v4666)
  t589 = extract<39:32>(v4666)
  t590 = extract<31:24>(v4666)
  t591 = extract<23:16>(v4666)
  t592 = extract<15:8>(v4666)
  t593 = extract<63:56>(v4679)
  t594 = extract<55:48>(v4679)
  t595 = extract<47:40>(v4679)
  t596 = extract<39:32>(v4679)
  t597 = extract<31:24>(v4679)
  t598 = extract<23:16>(v4679)
  t599 = extract<15:8>(v4679)
  t600 = (v4718 - v4725)
  t601 = (extract<31:0>(v4742) & extract<31:0>(v4542))
  t602 = extract<63:56>(v4867)
  t603 = extract<55:48>(v4867)
  t604 = extract<47:40>(v4867)
  t605 = extract<39:32>(v4867)
  t606 = extract<31:24>(v4867)
  t607 = extract<23:16>(v4867)
  t608 = extract<15:8>(v4867)
  t609 = extract<63:56>(v5808)
  t610 = extract<55:48>(v5808)
  t611 = extract<47:40>(v5808)
  t612 = extract<39:32>(v5808)
  t613 = extract<31:24>(v5808)
  t614 = extract<23:16>(v5808)
  t615 = extract<15:8>(v5808)
  t616 = extract<63:56>(v6063)
  t617 = extract<55:48>(v6063)
  t618 = extract<47:40>(v6063)
  t619 = extract<39:32>(v6063)
  t620 = extract<31:24>(v6063)
  t621 = extract<23:16>(v6063)
  t622 = extract<15:8>(v6063)
  t623 = extract<31:0>((0x78 + v5348))
  t624 = (v6082 & 0x3fffffff)
  t625 = (v6085 - 0x78)
  t626 = (extract<31:0>(v6095) + extract<31:0>(v6117))
  t627 = (v6119 & 0x3fffffff)
  t628 = ((((v6111 == 1) ? 0x1 : 0x0) & ((v6156 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6144))
  t629 = zext<?>(v6184)
  t630 = extract<63:56>(v6202)
  t631 = extract<55:48>(v6202)
  t632 = extract<47:40>(v6202)
  t633 = extract<39:32>(v6202)
  t634 = extract<31:24>(v6202)
  t635 = extract<23:16>(v6202)
  t636 = extract<15:8>(v6202)
  t637 = extract<63:56>(v6424)
  t638 = extract<55:48>(v6424)
  t639 = extract<47:40>(v6424)
  t640 = extract<39:32>(v6424)
  t641 = extract<31:24>(v6424)
  t642 = extract<23:16>(v6424)
  t643 = extract<15:8>(v6424)
  t644 = extract<63:56>(v6404)
  t645 = extract<55:48>(v6404)
  t646 = extract<47:40>(v6404)
  t647 = extract<39:32>(v6404)
  t648 = extract<31:24>(v6404)
  t649 = extract<23:16>(v6404)
  t650 = extract<15:8>(v6404)
  t651 = extract<63:56>(v6515)
  t652 = extract<55:48>(v6515)
  t653 = extract<47:40>(v6515)
  t654 = extract<39:32>(v6515)
  t655 = extract<31:24>(v6515)
  t656 = extract<23:16>(v6515)
  t657 = extract<15:8>(v6515)
  t658 = extract<63:56>(v6546)
  t659 = extract<55:48>(v6546)
  t660 = extract<47:40>(v6546)
  t661 = extract<39:32>(v6546)
  t662 = extract<31:24>(v6546)
  t663 = extract<23:16>(v6546)
  t664 = extract<15:8>(v6546)
  t665 = extract<63:56>(v6815)
  t666 = extract<55:48>(v6815)
  t667 = extract<47:40>(v6815)
  t668 = extract<39:32>(v6815)
  t669 = extract<31:24>(v6815)
  t670 = extract<23:16>(v6815)
  t671 = extract<15:8>(v6815)
  t672 = extract<63:56>(v6844)
  t673 = extract<55:48>(v6844)
  t674 = extract<47:40>(v6844)
  t675 = extract<39:32>(v6844)
  t676 = extract<31:24>(v6844)
  t677 = extract<23:16>(v6844)
  t678 = extract<15:8>(v6844)
  t679 = extract<63:56>(v6686)
  t680 = extract<55:48>(v6686)
  t681 = extract<47:40>(v6686)
  t682 = extract<39:32>(v6686)
  t683 = extract<31:24>(v6686)
  t684 = extract<23:16>(v6686)
  t685 = extract<15:8>(v6686)
  t686 = extract<63:56>(v6901)
  t687 = extract<55:48>(v6901)
  t688 = extract<47:40>(v6901)
  t689 = extract<39:32>(v6901)
  t690 = extract<31:24>(v6901)
  t691 = extract<23:16>(v6901)
  t692 = extract<15:8>(v6901)
  t693 = extract<63:56>(v6928)
  t694 = extract<55:48>(v6928)
  t695 = extract<47:40>(v6928)
  t696 = extract<39:32>(v6928)
  t697 = extract<31:24>(v6928)
  t698 = extract<23:16>(v6928)
  t699 = extract<15:8>(v6928)
  t700 = extract<63:56>(v7017)
  t701 = extract<55:48>(v7017)
  t702 = extract<47:40>(v7017)
  t703 = extract<39:32>(v7017)
  t704 = extract<31:24>(v7017)
  t705 = extract<23:16>(v7017)
  t706 = extract<15:8>(v7017)
  t707 = extract<63:56>(v7242)
  t708 = extract<55:48>(v7242)
  t709 = extract<47:40>(v7242)
  t710 = extract<39:32>(v7242)
  t711 = extract<31:24>(v7242)
  t712 = extract<23:16>(v7242)
  t713 = extract<15:8>(v7242)
  t714 = extract<63:56>(v7443)
  t715 = extract<55:48>(v7443)
  t716 = extract<47:40>(v7443)
  t717 = extract<39:32>(v7443)
  t718 = extract<31:24>(v7443)
  t719 = extract<23:16>(v7443)
  t720 = extract<15:8>(v7443)
  t721 = extract<63:56>(v8944)
  t722 = extract<55:48>(v8944)
  t723 = extract<47:40>(v8944)
  t724 = extract<39:32>(v8944)
  t725 = extract<31:24>(v8944)
  t726 = extract<23:16>(v8944)
  t727 = extract<15:8>(v8944)
  t728 = extract<63:56>(v9264)
  t729 = extract<55:48>(v9264)
  t730 = extract<47:40>(v9264)
  t731 = extract<39:32>(v9264)
  t732 = extract<31:24>(v9264)
  t733 = extract<23:16>(v9264)
  t734 = extract<15:8>(v9264)
  t735 = extract<63:56>(v9277)
  t736 = extract<55:48>(v9277)
  t737 = extract<47:40>(v9277)
  t738 = extract<39:32>(v9277)
  t739 = extract<31:24>(v9277)
  t740 = extract<23:16>(v9277)
  t741 = extract<15:8>(v9277)
  t742 = extract<63:56>(v9290)
  t743 = extract<55:48>(v9290)
  t744 = extract<47:40>(v9290)
  t745 = extract<39:32>(v9290)
  t746 = extract<31:24>(v9290)
  t747 = extract<23:16>(v9290)
  t748 = extract<15:8>(v9290)
  t749 = extract<63:56>(v9305)
  t750 = extract<55:48>(v9305)
  t751 = extract<47:40>(v9305)
  t752 = extract<39:32>(v9305)
  t753 = extract<31:24>(v9305)
  t754 = extract<23:16>(v9305)
  t755 = extract<15:8>(v9305)
  t756 = extract<63:56>(v9318)
  t757 = extract<55:48>(v9318)
  t758 = extract<47:40>(v9318)
  t759 = extract<39:32>(v9318)
  t760 = extract<31:24>(v9318)
  t761 = extract<23:16>(v9318)
  t762 = extract<15:8>(v9318)
  t763 = extract<63:56>(v9331)
  t764 = extract<55:48>(v9331)
  t765 = extract<47:40>(v9331)
  t766 = extract<39:32>(v9331)
  t767 = extract<31:24>(v9331)
  t768 = extract<23:16>(v9331)
  t769 = extract<15:8>(v9331)
  t770 = extract<63:56>(v9344)
  t771 = extract<55:48>(v9344)
  t772 = extract<47:40>(v9344)
  t773 = extract<39:32>(v9344)
  t774 = extract<31:24>(v9344)
  t775 = extract<23:16>(v9344)
  t776 = extract<15:8>(v9344)
  t777 = extract<63:56>(v9357)
  t778 = extract<55:48>(v9357)
  t779 = extract<47:40>(v9357)
  t780 = extract<39:32>(v9357)
  t781 = extract<31:24>(v9357)
  t782 = extract<23:16>(v9357)
  t783 = extract<15:8>(v9357)
  t784 = (v9396 - v9403)
  t785 = (extract<31:0>(v9420) & extract<31:0>(v9220))
  t786 = extract<63:56>(v9545)
  t787 = extract<55:48>(v9545)
  t788 = extract<47:40>(v9545)
  t789 = extract<39:32>(v9545)
  t790 = extract<31:24>(v9545)
  t791 = extract<23:16>(v9545)
  t792 = extract<15:8>(v9545)
  t793 = extract<63:56>(v10486)
  t794 = extract<55:48>(v10486)
  t795 = extract<47:40>(v10486)
  t796 = extract<39:32>(v10486)
  t797 = extract<31:24>(v10486)
  t798 = extract<23:16>(v10486)
  t799 = extract<15:8>(v10486)
  t800 = extract<63:56>(v10741)
  t801 = extract<55:48>(v10741)
  t802 = extract<47:40>(v10741)
  t803 = extract<39:32>(v10741)
  t804 = extract<31:24>(v10741)
  t805 = extract<23:16>(v10741)
  t806 = extract<15:8>(v10741)
  t807 = extract<31:0>((0x78 + v10026))
  t808 = (v10760 & 0x3fffffff)
  t809 = (v10763 - 0x78)
  t810 = (extract<31:0>(v10773) + extract<31:0>(v10795))
  t811 = (v10797 & 0x3fffffff)
  t812 = ((((v10789 == 1) ? 0x1 : 0x0) & ((v10834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10822))
  t813 = zext<?>(v10862)
  t814 = extract<63:56>(v10880)
  t815 = extract<55:48>(v10880)
  t816 = extract<47:40>(v10880)
  t817 = extract<39:32>(v10880)
  t818 = extract<31:24>(v10880)
  t819 = extract<23:16>(v10880)
  t820 = extract<15:8>(v10880)
  t821 = extract<63:56>(v11102)
  t822 = extract<55:48>(v11102)
  t823 = extract<47:40>(v11102)
  t824 = extract<39:32>(v11102)
  t825 = extract<31:24>(v11102)
  t826 = extract<23:16>(v11102)
  t827 = extract<15:8>(v11102)
  t828 = extract<63:56>(v11082)
  t829 = extract<55:48>(v11082)
  t830 = extract<47:40>(v11082)
  t831 = extract<39:32>(v11082)
  t832 = extract<31:24>(v11082)
  t833 = extract<23:16>(v11082)
  t834 = extract<15:8>(v11082)
  t835 = extract<63:56>(v11193)
  t836 = extract<55:48>(v11193)
  t837 = extract<47:40>(v11193)
  t838 = extract<39:32>(v11193)
  t839 = extract<31:24>(v11193)
  t840 = extract<23:16>(v11193)
  t841 = extract<15:8>(v11193)
  t842 = extract<63:56>(v11224)
  t843 = extract<55:48>(v11224)
  t844 = extract<47:40>(v11224)
  t845 = extract<39:32>(v11224)
  t846 = extract<31:24>(v11224)
  t847 = extract<23:16>(v11224)
  t848 = extract<15:8>(v11224)
  t849 = extract<63:56>(v11364)
  t850 = extract<55:48>(v11364)
  t851 = extract<47:40>(v11364)
  t852 = extract<39:32>(v11364)
  t853 = extract<31:24>(v11364)
  t854 = extract<23:16>(v11364)
  t855 = extract<15:8>(v11364)
  t856 = extract<63:56>(v11695)
  t857 = extract<55:48>(v11695)
  t858 = extract<47:40>(v11695)
  t859 = extract<39:32>(v11695)
  t860 = extract<31:24>(v11695)
  t861 = extract<23:16>(v11695)
  t862 = extract<15:8>(v11695)
  t863 = extract<63:56>(v11920)
  t864 = extract<55:48>(v11920)
  t865 = extract<47:40>(v11920)
  t866 = extract<39:32>(v11920)
  t867 = extract<31:24>(v11920)
  t868 = extract<23:16>(v11920)
  t869 = extract<15:8>(v11920)
  t870 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11704, v11705, v11706, v11707, v11708, v11709, v11710, v11711)
  t871 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t872 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t873 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11553, v11554, v11555, v11556, v11557, v11558, v11559, v11560)
  t874 = concat(v11542, v11543, v11544, v11545, v11546, v11547, v11548, v11549, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t875 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11202, v11203, v11204, v11205, v11206, v11207, v11208, v11209)
  t876 = concat(v11133, v11134, v11135, v11136, v11137, v11138, v11139, v11140, v11122, v11123, v11124, v11125, v11126, v11127, v11128, v11129)
  t877 = extract<63:56>(v12962)
  t878 = extract<55:48>(v12962)
  t879 = extract<47:40>(v12962)
  t880 = extract<39:32>(v12962)
  t881 = extract<31:24>(v12962)
  t882 = extract<23:16>(v12962)
  t883 = extract<15:8>(v12962)
  t884 = extract<63:56>(v12983)
  t885 = extract<55:48>(v12983)
  t886 = extract<47:40>(v12983)
  t887 = extract<39:32>(v12983)
  t888 = extract<31:24>(v12983)
  t889 = extract<23:16>(v12983)
  t890 = extract<15:8>(v12983)
  t891 = extract<63:56>(v12121)
  t892 = extract<55:48>(v12121)
  t893 = extract<47:40>(v12121)
  t894 = extract<39:32>(v12121)
  t895 = extract<31:24>(v12121)
  t896 = extract<23:16>(v12121)
  t897 = extract<15:8>(v12121)
  t898 = (v13048 - v13376)
  t899 = (v13048 - v13408)
  t900 = extract<31:0>(v13425)
  t901 = (v13048 - v13434)
  t902 = extract<31:0>(v13451)
  t903 = (((v13445 == 1) ? 0x1 : 0x0) | (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0))
  t904 = zext<?>(v13484)
  t905 = extract<63:56>(v13539)
  t906 = extract<55:48>(v13539)
  t907 = extract<47:40>(v13539)
  t908 = extract<39:32>(v13539)
  t909 = extract<31:24>(v13539)
  t910 = extract<23:16>(v13539)
  t911 = extract<15:8>(v13539)
  t912 = extract<63:56>(v13577)
  t913 = extract<55:48>(v13577)
  t914 = extract<47:40>(v13577)
  t915 = extract<39:32>(v13577)
  t916 = extract<31:24>(v13577)
  t917 = extract<23:16>(v13577)
  t918 = extract<15:8>(v13577)
  t919 = extract<63:56>(v13529)
  t920 = extract<55:48>(v13529)
  t921 = extract<47:40>(v13529)
  t922 = extract<39:32>(v13529)
  t923 = extract<31:24>(v13529)
  t924 = extract<23:16>(v13529)
  t925 = extract<15:8>(v13529)
  t926 = extract<63:56>(v13848)
  t927 = extract<55:48>(v13848)
  t928 = extract<47:40>(v13848)
  t929 = extract<39:32>(v13848)
  t930 = extract<31:24>(v13848)
  t931 = extract<23:16>(v13848)
  t932 = extract<15:8>(v13848)
  t933 = extract<63:56>(v13878)
  t934 = extract<55:48>(v13878)
  t935 = extract<47:40>(v13878)
  t936 = extract<39:32>(v13878)
  t937 = extract<31:24>(v13878)
  t938 = extract<23:16>(v13878)
  t939 = extract<15:8>(v13878)
  t940 = extract<63:56>(v13897)
  t941 = extract<55:48>(v13897)
  t942 = extract<47:40>(v13897)
  t943 = extract<39:32>(v13897)
  t944 = extract<31:24>(v13897)
  t945 = extract<23:16>(v13897)
  t946 = extract<15:8>(v13897)
  t947 = (v13999 - v14006)
  t948 = (extract<31:0>(v14023) & extract<31:0>(v13946))
  t949 = extract<31:0>(v14309)
  t950 = (v14311 & v14314)
  t951 = extract<63:56>(v14318)
  t952 = extract<55:48>(v14318)
  t953 = extract<47:40>(v14318)
  t954 = extract<39:32>(v14318)
  t955 = extract<31:24>(v14317)
  t956 = extract<23:16>(v14317)
  t957 = extract<15:8>(v14317)
  t958 = (0x1 & v14314)
  t959 = extract<63:56>(v14417)
  t960 = extract<55:48>(v14417)
  t961 = extract<47:40>(v14417)
  t962 = extract<39:32>(v14417)
  t963 = extract<31:24>(v14416)
  t964 = extract<23:16>(v14416)
  t965 = extract<15:8>(v14416)
  t966 = extract<63:56>(v14466)
  t967 = extract<55:48>(v14466)
  t968 = extract<47:40>(v14466)
  t969 = extract<39:32>(v14466)
  t970 = extract<31:24>(v14466)
  t971 = extract<23:16>(v14466)
  t972 = extract<15:8>(v14466)
  t973 = extract<63:56>(v14479)
  t974 = extract<55:48>(v14479)
  t975 = extract<47:40>(v14479)
  t976 = extract<39:32>(v14479)
  t977 = extract<31:24>(v14479)
  t978 = extract<23:16>(v14479)
  t979 = extract<15:8>(v14479)
  t980 = extract<63:56>(v14498)
  t981 = extract<55:48>(v14498)
  t982 = extract<47:40>(v14498)
  t983 = extract<39:32>(v14498)
  t984 = extract<31:24>(v14498)
  t985 = extract<23:16>(v14498)
  t986 = extract<15:8>(v14498)
  t987 = extract<63:56>(v14798)
  t988 = extract<55:48>(v14798)
  t989 = extract<47:40>(v14798)
  t990 = extract<39:32>(v14798)
  t991 = extract<31:24>(v14798)
  t992 = extract<23:16>(v14798)
  t993 = extract<15:8>(v14798)
  t994 = extract<63:56>(v14309)
  t995 = extract<55:48>(v14309)
  t996 = extract<47:40>(v14309)
  t997 = extract<39:32>(v14309)
  t998 = extract<31:24>(v14309)
  t999 = extract<23:16>(v14309)
  t1000 = extract<15:8>(v14309)
  t1001 = (extract<7:0>(v14309) & (((~(v13387) & ~(v13391)) == 1) ? 0x1 : 0x0))
  t1002 = zext<?>(v14858)
  t1003 = extract<63:56>(v14860)
  t1004 = extract<55:48>(v14860)
  t1005 = extract<47:40>(v14860)
  t1006 = extract<39:32>(v14860)
  t1007 = extract<31:24>(v14859)
  t1008 = extract<23:16>(v14859)
  t1009 = extract<15:8>(v14859)
  t1010 = extract<63:56>(v14856)
  t1011 = extract<55:48>(v14856)
  t1012 = extract<47:40>(v14856)
  t1013 = extract<39:32>(v14856)
  t1014 = extract<31:24>(v14856)
  t1015 = extract<23:16>(v14856)
  t1016 = extract<15:8>(v14856)
  t1017 = (v14309 - v15012)
  t1018 = extract<63:56>(v15097)
  t1019 = extract<55:48>(v15097)
  t1020 = extract<47:40>(v15097)
  t1021 = extract<39:32>(v15097)
  t1022 = extract<31:24>(v15097)
  t1023 = extract<23:16>(v15097)
  t1024 = extract<15:8>(v15097)
  t1025 = extract<63:56>(v15110)
  t1026 = extract<55:48>(v15110)
  t1027 = extract<47:40>(v15110)
  t1028 = extract<39:32>(v15110)
  t1029 = extract<31:24>(v15110)
  t1030 = extract<23:16>(v15110)
  t1031 = extract<15:8>(v15110)
  t1032 = extract<63:56>(v15140)
  t1033 = extract<55:48>(v15140)
  t1034 = extract<47:40>(v15140)
  t1035 = extract<39:32>(v15140)
  t1036 = extract<31:24>(v15140)
  t1037 = extract<23:16>(v15140)
  t1038 = extract<15:8>(v15140)
  t1039 = extract<63:56>(v15153)
  t1040 = extract<55:48>(v15153)
  t1041 = extract<47:40>(v15153)
  t1042 = extract<39:32>(v15153)
  t1043 = extract<31:24>(v15153)
  t1044 = extract<23:16>(v15153)
  t1045 = extract<15:8>(v15153)
  t1046 = extract<31:0>(v15403)
  t1047 = (extract<7:0>(v15403) & (((~(v15023) & ~(v15027)) == 1) ? 0x1 : 0x0))
  t1048 = zext<?>(v15417)
  t1049 = extract<63:56>(v15419)
  t1050 = extract<55:48>(v15419)
  t1051 = extract<47:40>(v15419)
  t1052 = extract<39:32>(v15419)
  t1053 = extract<31:24>(v15418)
  t1054 = extract<23:16>(v15418)
  t1055 = extract<15:8>(v15418)
  t1056 = ~(extract<7:0>(v15403))
  t1057 = zext<?>(v15629)
  t1058 = (v15630 & 0x1)
  t1059 = extract<63:56>(v15607)
  t1060 = extract<55:48>(v15607)
  t1061 = extract<47:40>(v15607)
  t1062 = extract<39:32>(v15607)
  t1063 = extract<31:24>(v15607)
  t1064 = extract<23:16>(v15607)
  t1065 = extract<15:8>(v15607)
  t1066 = extract<63:56>(v15716)
  t1067 = extract<55:48>(v15716)
  t1068 = extract<47:40>(v15716)
  t1069 = extract<39:32>(v15716)
  t1070 = extract<31:24>(v15716)
  t1071 = extract<23:16>(v15716)
  t1072 = extract<15:8>(v15716)
  t1073 = extract<63:56>(v15741)
  t1074 = extract<55:48>(v15741)
  t1075 = extract<47:40>(v15741)
  t1076 = extract<39:32>(v15741)
  t1077 = extract<31:24>(v15741)
  t1078 = extract<23:16>(v15741)
  t1079 = extract<15:8>(v15741)
  t1080 = extract<63:56>(v15774)
  t1081 = extract<55:48>(v15774)
  t1082 = extract<47:40>(v15774)
  t1083 = extract<39:32>(v15774)
  t1084 = extract<31:24>(v15774)
  t1085 = extract<23:16>(v15774)
  t1086 = extract<15:8>(v15774)
  t1087 = extract<63:56>(v15809)
  t1088 = extract<55:48>(v15809)
  t1089 = extract<47:40>(v15809)
  t1090 = extract<39:32>(v15809)
  t1091 = extract<31:24>(v15809)
  t1092 = extract<23:16>(v15809)
  t1093 = extract<15:8>(v15809)
  t1094 = extract<63:56>(v15844)
  t1095 = extract<55:48>(v15844)
  t1096 = extract<47:40>(v15844)
  t1097 = extract<39:32>(v15844)
  t1098 = extract<31:24>(v15844)
  t1099 = extract<23:16>(v15844)
  t1100 = extract<15:8>(v15844)
  t1101 = extract<63:56>(v15979)
  t1102 = extract<55:48>(v15979)
  t1103 = extract<47:40>(v15979)
  t1104 = extract<39:32>(v15979)
  t1105 = extract<31:24>(v15979)
  t1106 = extract<23:16>(v15979)
  t1107 = extract<15:8>(v15979)
  t1108 = extract<63:56>(v16010)
  t1109 = extract<55:48>(v16010)
  t1110 = extract<47:40>(v16010)
  t1111 = extract<39:32>(v16010)
  t1112 = extract<31:24>(v16010)
  t1113 = extract<23:16>(v16010)
  t1114 = extract<15:8>(v16010)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411af073: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c07188: mov rbp, rsp
    rbp = v2770;

    // 0x142c07199: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142c071a5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142c071b4: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142c07215: mov rsi, rdx
    rsi = v2922;

    // 0x142c07229: mov r10, r9
    r10 = v2940;

    // 0x142c0722c: xor r10, rbx
    r10 = v2942;

    // 0x142c07233: mov rcx, r10
    rcx = v2953;

    // 0x142c0723a: mov r14, r10
    r14 = v2953;

    // 0x142c0724e: mov rax, r9
    rax = v2940;

    // 0x142c07251: xor rax, r11
    rax = v2982;

    // 0x142c07258: mov rcx, rax
    rcx = v2993;

    // 0x142c0725f: mov r13, rax
    r13 = v2993;

    // 0x142c0729e: mov r10, r9
    r10 = v2940;

    // 0x142c072a1: xor r10, rsi
    r10 = v3070;

    // 0x142c072a8: mov rcx, r10
    rcx = v3081;

    // 0x142c072af: mov r11, r10
    r11 = v3081;

    // 0x142c072b6: shr r11, cl
    r11 = v3096;

    // 0x142c072d2: or rcx, rax
    rcx = v3063;

    // 0x142c072e3: mov r10, r9
    r10 = v2940;

    // 0x142c072e6: xor r10, rax
    r10 = v3153;

    // 0x142c072ed: mov rcx, r10
    rcx = v3164;

    // 0x142c072f4: mov r11, r10
    r11 = v3164;

    // 0x142c07333: imul r8, rax
    r8 = v3024;

    // 0x142c0733a: imul rsi, r15
    rsi = v3265;

    // 0x142c0734a: mov r15, qword ptr [rbp - 0x20]
    r15 = v2829;

    // 0x142c07389: mov r11, r9
    r11 = v2940;

    // 0x142c0738c: xor r11, rax
    r11 = v3345;

    // 0x142c07393: mov rcx, r11
    rcx = v3356;

    // 0x142c0739a: mov r10, r11
    r10 = v3356;

    // 0x142c073c2: mov rdx, r9
    rdx = v2940;

    // 0x142c073c5: xor rdx, rax
    rdx = v3406;

    // 0x142c073cc: mov rcx, rdx
    rcx = v3417;

    // 0x142c073d3: mov rbx, rdx
    rbx = v3417;

    // 0x142c073fe: mov r10, r9
    r10 = v2940;

    // 0x142c07405: xor r10, rax
    r10 = v3473;

    // 0x142c0740c: mov rcx, r10
    rcx = v3495;

    // 0x142c07413: mov r11, r10
    r11 = v3495;

    // 0x142c0741a: shr r11, cl
    r11 = v3510;

    // 0x142c0743a: or rcx, rdx
    rcx = v3466;

    // 0x142c0744a: xor r9, rdx
    r9 = v3578;

    // 0x142c07451: mov rcx, r9
    rcx = v3587;

    // 0x142c07458: mov r11, r9
    r11 = v3587;

    // 0x142c07487: imul r8, rcx
    r8 = v3387;

    // 0x142c074a1: mov r10, qword ptr [rbp - 0x18]
    r10 = v2803;

    // 0x142c074b3: add r12, rax
    r12 = v3714;

    // 0x142c074e1: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x142c074e8: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x142c0750c: mov r11, qword ptr [rbp - 0x28]
    r11 = v2898;

    // 0x142c07510: imul rcx, r11
    rcx = v3807;

    // 0x142c07538: add rax, rdx
    rax = v3866;

    // 0x142c07552: mov rdx, rcx
    rdx = v3897;

    // 0x142c07565: imul rsi, r11
    rsi = v3917;

    // 0x142c07569: mov r13, r11
    r13 = v3832;

    // 0x142c07583: mov rdx, rcx
    rdx = v3897;

    // 0x142c07596: imul rsi, r11
    rsi = v3979;

    // 0x142c075b1: mov rdx, rcx
    rdx = v3897;

    // 0x142c075c4: imul rsi, r11
    rsi = v4039;

    // 0x142c075df: mov rdx, rcx
    rdx = v3897;

    // 0x142c075f2: imul rsi, r11
    rsi = v4099;

    // 0x142c0760d: mov rdx, rcx
    rdx = v3897;

    // 0x142c07620: imul rsi, r11
    rsi = v4159;

    // 0x142c0763b: mov r12, r15
    r12 = v3286;

    // 0x142c07651: imul rdx, r11
    rdx = v4219;

    // 0x142c0765c: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x142c07660: mov r15, r8
    r15 = v3784;

    // 0x142c0766d: mov r8, rcx
    r8 = v4258;

    // 0x142c07670: mov r9, rcx
    r9 = v4258;

    // 0x142c07673: xor r8, rsi
    r8 = t1;

    // 0x142c07676: imul r8, rsi
    r8 = t2;

    // 0x142c0767a: mov rcx, r8
    rcx = v4275;

    // 0x142c0767d: shr rcx, 0x3c
    rcx = t3;

    // 0x142c07681: mov rdi, r8
    rdi = v4275;

    // 0x142c07684: shr rdi, 0x20
    rdi = t4;

    // 0x142c07688: shr rdi, cl
    rdi = t5;

    // 0x142c07695: mov r10, r9
    r10 = v4266;

    // 0x142c07698: xor r10, rdx
    r10 = t6;

    // 0x142c0769b: imul r10, rdx
    r10 = t7;

    // 0x142c0769f: mov rcx, r10
    rcx = v4315;

    // 0x142c076a2: shr rcx, 0x3c
    rcx = t8;

    // 0x142c076a6: mov r11, r10
    r11 = v4315;

    // 0x142c076a9: shr r11, 0x20
    r11 = t9;

    // 0x142c076ad: shr r11, cl
    r11 = t10;

    // 0x142c076b0: xor rdi, r8
    rdi = t11;

    // 0x142c076b3: imul rdi, rsi
    rdi = t12;

    // 0x142c076b7: xor r11, r10
    r11 = t13;

    // 0x142c076ba: imul r11, rdx
    r11 = t14;

    // 0x142c076be: xor r11, rdi
    r11 = t15;

    // 0x142c076cb: add r8, r11
    r8 = t16;

    // 0x142c076d8: mov rsi, r9
    rsi = v4266;

    // 0x142c076db: xor rsi, rdx
    rsi = t17;

    // 0x142c076de: imul rsi, rdx
    rsi = t18;

    // 0x142c076e2: mov rcx, rsi
    rcx = v4394;

    // 0x142c076e5: shr rcx, 0x3c
    rcx = t19;

    // 0x142c076e9: mov r10, rsi
    r10 = v4394;

    // 0x142c076ec: shr r10, 0x20
    r10 = t20;

    // 0x142c076f0: shr r10, cl
    r10 = t21;

    // 0x142c076f3: xor r10, rsi
    r10 = t22;

    // 0x142c076f6: imul r10, rdx
    r10 = t23;

    // 0x142c076fa: xor r10, rdi
    r10 = t24;

    // 0x142c07707: xor rdx, r10
    rdx = t25;

    // 0x142c07714: mov r10, r9
    r10 = v4266;

    // 0x142c0771e: xor r10, rsi
    r10 = t26;

    // 0x142c07721: imul r10, rsi
    r10 = t27;

    // 0x142c07725: mov rcx, r10
    rcx = v4472;

    // 0x142c07728: shr rcx, 0x3c
    rcx = t28;

    // 0x142c0772c: mov r11, r10
    r11 = v4472;

    // 0x142c0772f: shr r11, 0x20
    r11 = t29;

    // 0x142c07733: shr r11, cl
    r11 = t30;

    // 0x142c07736: xor r11, r10
    r11 = t31;

    // 0x142c07739: imul r11, rsi
    r11 = t32;

    // 0x142c0773d: xor r11, rdi
    r11 = t33;

    // 0x142c0774a: xor rcx, r11
    rcx = t34;

    // 0x142c0774f: or rcx, rdx
    rcx = t35;

    // 0x142c07752: sete bl
    rbx = t36;

    // 0x142c0775f: mov rsi, r9
    rsi = v4266;

    // 0x142c07762: xor rsi, rdx
    rsi = t37;

    // 0x142c07765: imul rsi, rdx
    rsi = t38;

    // 0x142c07769: mov rcx, rsi
    rcx = v4555;

    // 0x142c0776c: shr rcx, 0x3c
    rcx = t39;

    // 0x142c07770: mov r11, rsi
    r11 = v4555;

    // 0x142c07773: shr r11, 0x20
    r11 = t40;

    // 0x142c07777: shr r11, cl
    r11 = t41;

    // 0x142c0777a: mov r10, r15
    r10 = v4260;

    // 0x142c0777d: mov r9, qword ptr [r15]
    r9 = v2710;

    // 0x142c07787: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x142c07792: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x142c077a1: mov rcx, qword ptr [r10 + 0x88]
    rcx = v2058;

    // 0x142c077ac: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x142c077b7: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x142c077c5: mov rcx, qword ptr [r10 + 0x158]
    rcx = v2059;

    // 0x142c077d3: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x142c077eb: mov r10, qword ptr [rbp - 0x10]
    r10 = v3737;

    // 0x142c077f3: xor r11, rsi
    r11 = t42;

    // 0x142c077f6: imul r11, rdx
    r11 = t43;

    // 0x142c077fa: xor r11, rdi
    r11 = t44;

    // 0x142c0780d: sete r10b
    r10 = t45;

    // 0x142c0781b: mov rax, qword ptr [rbp - 8]
    rax = v2940;

    // 0x142c0781f: xor rax, rsi
    rax = v4744;

    // 0x142c07826: mov rcx, rax
    rcx = v4755;

    // 0x142c0782d: mov rdx, rax
    rdx = v4755;

    // 0x142c07837: and r10d, ebx
    r10 = t46;

    // 0x142c0783a: imul r10, r8
    r10 = t47;

    // 0x142c07866: sub r12, r10
    r12 = t48;

    // 0x142c07869: add r12, 0xab3da
    r12 = t49;

    // 0x142c07870: imul r12, rax
    r12 = v4855;

    // 0x142c07874: lea rax, [r10 + r9]
    rax = t50;

    // 0x142c0787f: add r10, r12
    r10 = t51;

    // 0x142c07882: mov rax, rdx
    rax = v4807;

    // 0x142c07885: sub rax, r10
    rax = t52;

    // 0x142c07892: mov rsi, r15
    rsi = v4625;

    // 0x142c07895: mov r8, r15
    r8 = v4625;

    // 0x142c0789f: mov rcx, r8
    rcx = v4911;

    // 0x142c078a6: mov rdx, r8
    rdx = v4911;

    // 0x142c078ba: add r15, rax
    r15 = t53;

    // 0x142c078ce: mov r8, rsi
    r8 = v4900;

    // 0x142c078d8: mov rcx, r8
    rcx = v4972;

    // 0x142c078df: mov rdi, r8
    rdi = v4972;

    // 0x142c078e6: shr rdi, cl
    rdi = v4987;

    // 0x142c078fd: mov r9, rsi
    r9 = v4900;

    // 0x142c07907: mov rcx, r9
    rcx = v5030;

    // 0x142c0790e: mov rax, r9
    rax = v5030;

    // 0x142c0792f: mov r9, rsi
    r9 = v4900;

    // 0x142c07939: mov rdi, rsi
    rdi = v4900;

    // 0x142c0794d: mov rcx, rdi
    rcx = v5110;

    // 0x142c07954: mov r8, rdi
    r8 = v5110;

    // 0x142c07985: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3225;

    // 0x142c07990: imul r15, rsi
    r15 = v4942;

    // 0x142c079a7: mov rdi, r9
    rdi = v5086;

    // 0x142c079b1: mov rcx, rdi
    rcx = v5233;

    // 0x142c079b8: mov r8, rdi
    r8 = v5233;

    // 0x142c079d3: add r10, r15
    r10 = t54;

    // 0x142c079d6: sub r8, r10
    r8 = t55;

    // 0x142c079e3: add rdi, r8
    rdi = t56;

    // 0x142c079f4: sub r8, r10
    r8 = t57;

    // 0x142c079f7: sub r8, rdi
    r8 = v5330;

    // 0x142c07a04: mov r11, qword ptr [rbp - 0x80]
    r11 = v4627;

    // 0x142c07a08: mov rax, r11
    rax = v5348;

    // 0x142c07a0b: xor rax, rbx
    rax = t58;

    // 0x142c07a0e: imul rax, rbx
    rax = t59;

    // 0x142c07a12: mov rcx, rax
    rcx = v5359;

    // 0x142c07a15: shr rcx, 0x3c
    rcx = t60;

    // 0x142c07a19: mov r9, rax
    r9 = v5359;

    // 0x142c07a1c: shr r9, 0x20
    r9 = t61;

    // 0x142c07a20: shr r9, cl
    r9 = t62;

    // 0x142c07a2d: mov rdx, r11
    rdx = v5348;

    // 0x142c07a30: xor rdx, r13
    rdx = t63;

    // 0x142c07a33: imul rdx, r13
    rdx = t64;

    // 0x142c07a37: mov rcx, rdx
    rcx = v5399;

    // 0x142c07a3a: shr rcx, 0x3c
    rcx = t65;

    // 0x142c07a3e: mov rsi, rdx
    rsi = v5399;

    // 0x142c07a41: shr rsi, 0x20
    rsi = t66;

    // 0x142c07a45: shr rsi, cl
    rsi = t67;

    // 0x142c07a48: xor r9, rax
    r9 = t68;

    // 0x142c07a4b: imul r9, rbx
    r9 = t69;

    // 0x142c07a4f: xor rsi, rdx
    rsi = t70;

    // 0x142c07a52: imul rsi, r13
    rsi = t71;

    // 0x142c07a56: xor r9, rsi
    r9 = t72;

    // 0x142c07a59: mov rax, r11
    rax = v5348;

    // 0x142c07a66: xor rax, rbx
    rax = t73;

    // 0x142c07a69: imul rax, rbx
    rax = t74;

    // 0x142c07a6d: mov rcx, rax
    rcx = v5468;

    // 0x142c07a70: shr rcx, 0x3c
    rcx = t75;

    // 0x142c07a74: mov rdx, rax
    rdx = v5468;

    // 0x142c07a77: shr rdx, 0x20
    rdx = t76;

    // 0x142c07a7b: shr rdx, cl
    rdx = t77;

    // 0x142c07a88: xor rcx, r9
    rcx = t78;

    // 0x142c07a8b: xor rdx, rax
    rdx = t79;

    // 0x142c07a8e: imul rdx, rbx
    rdx = t80;

    // 0x142c07a92: xor rdx, rsi
    rdx = t81;

    // 0x142c07a9f: xor r9, rdx
    r9 = t82;

    // 0x142c07aa2: or r9, rcx
    r9 = t83;

    // 0x142c07aaf: mov rdx, r11
    rdx = v5348;

    // 0x142c07ab2: xor rdx, rax
    rdx = t84;

    // 0x142c07ab5: imul rdx, rax
    rdx = t85;

    // 0x142c07ab9: mov rcx, rdx
    rcx = v5551;

    // 0x142c07abc: shr rcx, 0x3c
    rcx = t86;

    // 0x142c07ac0: mov rbx, rdx
    rbx = v5551;

    // 0x142c07ac3: shr rbx, 0x20
    rbx = t87;

    // 0x142c07ac7: shr rbx, cl
    rbx = t88;

    // 0x142c07aca: xor rbx, rdx
    rbx = t89;

    // 0x142c07acd: imul rbx, rax
    rbx = t90;

    // 0x142c07ad1: xor rbx, rsi
    rbx = t91;

    // 0x142c07ade: xor rax, rbx
    rax = t92;

    // 0x142c07ae1: mov r14, qword ptr [rbp - 0x68]
    r14 = v3326;

    // 0x142c07ae8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2829;

    // 0x142c07afb: or rax, r9
    rax = t93;

    // 0x142c07b08: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3939;

    // 0x142c07b21: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3999;

    // 0x142c07b3a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4059;

    // 0x142c07b50: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4119;

    // 0x142c07b66: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4179;

    // 0x142c07b7c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4239;

    // 0x142c07b88: sete dl
    rdx = t94;

    // 0x142c07b8b: mov r13, rdx
    r13 = v5753;

    // 0x142c07b98: mov rdx, r11
    rdx = v5348;

    // 0x142c07b9b: xor rdx, rax
    rdx = t95;

    // 0x142c07b9e: imul rdx, rax
    rdx = t96;

    // 0x142c07ba2: mov rcx, rdx
    rcx = v5768;

    // 0x142c07ba5: shr rcx, 0x3c
    rcx = t97;

    // 0x142c07ba9: mov r9, rdx
    r9 = v5768;

    // 0x142c07bac: shr r9, 0x20
    r9 = t98;

    // 0x142c07bb0: shr r9, cl
    r9 = t99;

    // 0x142c07bb3: xor r9, rdx
    r9 = t100;

    // 0x142c07bb6: imul r9, rax
    r9 = t101;

    // 0x142c07bba: xor r9, rsi
    r9 = t102;

    // 0x142c07bc1: mov rcx, r9
    rcx = v5808;

    // 0x142c07bc4: sub rcx, r10
    rcx = t103;

    // 0x142c07bc7: sub rcx, rdi
    rcx = v5828;

    // 0x142c07bca: sub rcx, r8
    rcx = v5836;

    // 0x142c07bd7: add rax, rcx
    rax = t104;

    // 0x142c07be4: mov r9, qword ptr [rbp - 8]
    r9 = v2940;

    // 0x142c07be8: xor r9, rdx
    r9 = v5862;

    // 0x142c07bef: mov rcx, r9
    rcx = v5873;

    // 0x142c07bf6: mov rsi, r9
    rsi = v5873;

    // 0x142c07c00: mov rcx, r14
    rcx = v5607;

    // 0x142c07c0a: mov r14, qword ptr [rbp - 0x78]
    r14 = v3648;

    // 0x142c07c20: sub rsi, r10
    rsi = t105;

    // 0x142c07c27: sub rsi, rdi
    rsi = v5960;

    // 0x142c07c2a: sub rsi, r8
    rsi = v5972;

    // 0x142c07c2d: sub rsi, rax
    rsi = v5980;

    // 0x142c07c3a: add rdx, rsi
    rdx = t106;

    // 0x142c07c3d: add r12, qword ptr [rbp - 0x88]
    r12 = t107;

    // 0x142c07c44: add r12, r15
    r12 = t108;

    // 0x142c07c47: add r12, rdi
    r12 = v6014;

    // 0x142c07c4a: add r12, r8
    r12 = v6022;

    // 0x142c07c4d: add r12, rax
    r12 = v6030;

    // 0x142c07c54: mov r13, r14
    r13 = v5924;

    // 0x142c07c5b: add r12, rdx
    r12 = v6038;

    // 0x142c07c62: lea ecx, [r11 + 0x78]
    rcx = t109;

    // 0x142c07c66: and ecx, 0x3fffffff
    rcx = t110;

    // 0x142c07c6c: mov rax, r11
    rax = v5348;

    // 0x142c07c6f: shr rax, 0x1e
    rax = t111;

    // 0x142c07c78: setb dl
    rdx = t112;

    // 0x142c07c7b: add eax, edx
    rax = t113;

    // 0x142c07c7d: mov rsi, rax
    rsi = v6120;

    // 0x142c07c80: shl rsi, 0x1e
    rsi = t114;

    // 0x142c07c84: or rcx, rsi
    rcx = t115;

    // 0x142c07c87: shr r11, 0x3c
    r11 = t116;

    // 0x142c07c90: sete al
    rax = t117;

    // 0x142c07c93: and dl, al
    rdx = t118;

    // 0x142c07c95: add dl, r11b
    rdx = t119;

    // 0x142c07ca2: and rax, rcx
    rax = t120;

    // 0x142c07ca5: movzx ecx, dl
    rcx = t121;

    // 0x142c07ca8: shl rcx, 0x3c
    rcx = t122;

    // 0x142c07cac: or rax, rcx
    rax = t123;

    // 0x142c07caf: mov rdi, rax
    rdi = v6195;

    // 0x142c07cbc: mov rax, rbx
    rax = v5611;

    // 0x142c07ccf: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2673;

    // 0x142c07cff: mov rax, qword ptr [rbp - 0xc8]
    rax = v4599;

    // 0x142c07d06: mov r9, rdi
    r9 = v6202;

    // 0x142c07d10: sub rax, rdi
    rax = t124;

    // 0x142c07d19: mov r10, qword ptr [rbp - 0x10]
    r10 = v5262;

    // 0x142c07d1d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2868;

    // 0x142c07d24: or r10, rdi
    r10 = v6304;

    // 0x142c07d27: mov r12, qword ptr [rbp - 0x40]
    r12 = v5184;

    // 0x142c07d2b: or r10, r12
    r10 = v6313;

    // 0x142c07d2e: or r10, rcx
    r10 = v6315;

    // 0x142c07d31: mov r8, r10
    r8 = v6322;

    // 0x142c07d34: imul r8, rax
    r8 = v6285;

    // 0x142c07d38: sub rsi, r9
    rsi = t125;

    // 0x142c07d3b: sub rsi, r8
    rsi = t126;

    // 0x142c07d48: add r15, rsi
    r15 = t127;

    // 0x142c07d4b: sub rax, r8
    rax = t128;

    // 0x142c07d4e: lea rsi, [r8 + r9]
    rsi = t129;

    // 0x142c07d52: mov r14, qword ptr [rbp - 0x28]
    r14 = v5620;

    // 0x142c07d5a: add rsi, r15
    rsi = v6369;

    // 0x142c07d5d: sub rax, r15
    rax = v6361;

    // 0x142c07d60: or r13, qword ptr [rbp - 8]
    r13 = v5904;

    // 0x142c07d68: add rax, rsi
    rax = v6377;

    // 0x142c07d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6063;

    // 0x142c07d79: add rsi, r8
    rsi = t130;

    // 0x142c07d7c: add rsi, -0x1113a9
    rsi = t131;

    // 0x142c07d8e: mov rax, qword ptr [rbp - 0xd0]
    rax = v4612;

    // 0x142c07d95: sub rax, rdx
    rax = t132;

    // 0x142c07da2: add r8, rax
    r8 = t133;

    // 0x142c07db2: or rcx, r13
    rcx = v6393;

    // 0x142c07db5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3296;

    // 0x142c07dbc: or rdx, rcx
    rdx = v6502;

    // 0x142c07dbf: imul r8, rdx
    r8 = v6477;

    // 0x142c07dc3: add rax, r8
    rax = t134;

    // 0x142c07dca: mov rax, qword ptr [rbp - 0x18]
    rax = v4640;

    // 0x142c07dce: mov r8, qword ptr [rbp - 0x80]
    r8 = v4627;

    // 0x142c07dd2: sub rax, r8
    rax = t135;

    // 0x142c07dd5: imul rax, rdx
    rax = v6538;

    // 0x142c07ddd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2816;

    // 0x142c07de4: mov r11, qword ptr [rbp - 0x48]
    r11 = v6228;

    // 0x142c07df8: mov rsi, rdi
    rsi = v6304;

    // 0x142c07dfb: or rsi, r14
    rsi = v6371;

    // 0x142c07dfe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5262;

    // 0x142c07e02: or rsi, rdx
    rsi = v6592;

    // 0x142c07e05: mov rdi, r12
    rdi = v6313;

    // 0x142c07e08: or rsi, r12
    rsi = v6313;

    // 0x142c07e0b: or rsi, rcx
    rsi = v6603;

    // 0x142c07e0e: imul rsi, rax
    rsi = v6575;

    // 0x142c07e12: mov r12, rsi
    r12 = v6617;

    // 0x142c07e22: mov rax, qword ptr [rbp - 0x90]
    rax = v4900;

    // 0x142c07e29: sub rax, qword ptr [rbp - 0x30]
    rax = v6633;

    // 0x142c07e2d: mov rcx, r14
    rcx = v6371;

    // 0x142c07e30: or rcx, rdx
    rcx = v6592;

    // 0x142c07e33: or rcx, rdi
    rcx = v6601;

    // 0x142c07e36: or rcx, r13
    rcx = v6652;

    // 0x142c07e39: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5689;

    // 0x142c07e3d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6202;

    // 0x142c07e44: sub r14, rdx
    r14 = v6668;

    // 0x142c07e47: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4827;

    // 0x142c07e4e: imul r14, rsi
    r14 = v6670;

    // 0x142c07e52: mov r11, qword ptr [rbp - 0x18]
    r11 = v6546;

    // 0x142c07e56: add r11, r8
    r11 = t136;

    // 0x142c07e59: sub r8, rdx
    r8 = v6536;

    // 0x142c07e5c: sub r8, r14
    r8 = t137;

    // 0x142c07e5f: imul r8, rcx
    r8 = v6702;

    // 0x142c07e66: mov r15, r12
    r15 = v6714;

    // 0x142c07e69: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4666;

    // 0x142c07e70: xor r9, rdi
    r9 = t138;

    // 0x142c07e73: mov r12, r9
    r12 = v6726;

    // 0x142c07e76: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5672;

    // 0x142c07e7d: sub r12, rdx
    r12 = v6733;

    // 0x142c07e80: imul r12, rsi
    r12 = v6737;

    // 0x142c07e84: sub rdi, rdx
    rdi = v6724;

    // 0x142c07e87: sub rdi, r12
    rdi = t139;

    // 0x142c07e8a: imul rdi, rcx
    rdi = v6757;

    // 0x142c07e91: imul rax, rcx
    rax = v6635;

    // 0x142c07e95: add rax, qword ptr [rbp - 0x30]
    rax = v6776;

    // 0x142c07e9d: mov rax, qword ptr [rbp - 0x100]
    rax = v4266;

    // 0x142c07ea4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5723;

    // 0x142c07ea8: sub rax, rsi
    rax = v6799;

    // 0x142c07eab: imul rax, rcx
    rax = v6803;

    // 0x142c07eaf: add rax, rsi
    rax = v6811;

    // 0x142c07eb6: mov rax, qword ptr [rbp - 0x38]
    rax = v5689;

    // 0x142c07eba: add rax, r14
    rax = v6680;

    // 0x142c07ebd: add r8, rax
    r8 = t140;

    // 0x142c07ed5: mov rax, qword ptr [rbp - 0xf0]
    rax = v4653;

    // 0x142c07edc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5655;

    // 0x142c07ee3: sub rax, rsi
    rax = v6885;

    // 0x142c07ee6: imul rax, rcx
    rax = v6889;

    // 0x142c07eea: add rax, rsi
    rax = v6897;

    // 0x142c07ef4: add rdi, r12
    rdi = t141;

    // 0x142c07ef7: add rdi, rdx
    rdi = v6920;

    // 0x142c07f01: mov r12, rbx
    r12 = v6224;

    // 0x142c07f04: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4679;

    // 0x142c07f0b: sub rsi, r9
    rsi = t142;

    // 0x142c07f0e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4900;

    // 0x142c07f15: sub rcx, r9
    rcx = t143;

    // 0x142c07f18: imul r10, rsi
    r10 = v6951;

    // 0x142c07f1c: lea rax, [r10 + r9]
    rax = t144;

    // 0x142c07f20: sub rcx, r10
    rcx = t145;

    // 0x142c07f23: sub rsi, r10
    rsi = t146;

    // 0x142c07f26: mov r8, qword ptr [rbp - 0x28]
    r8 = v5620;

    // 0x142c07f2e: add rax, rcx
    rax = v6973;

    // 0x142c07f31: sub rsi, rcx
    rsi = v6983;

    // 0x142c07f38: add rsi, rax
    rsi = v6997;

    // 0x142c07f42: mov rax, qword ptr [rbp - 0xe0]
    rax = v4586;

    // 0x142c07f49: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5808;

    // 0x142c07f4d: add rdi, rax
    rdi = t147;

    // 0x142c07f50: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5740;

    // 0x142c07f54: sub rax, rsi
    rax = v7036;

    // 0x142c07f57: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4807;

    // 0x142c07f72: mov r14, qword ptr [rbp - 0x40]
    r14 = v5184;

    // 0x142c07f76: imul rcx, r14
    rcx = v7070;

    // 0x142c07f7a: add rsi, rcx
    rsi = v7088;

    // 0x142c07f8d: mov r10, qword ptr [rbp - 8]
    r10 = v5904;

    // 0x142c07f95: add rsi, rcx
    rsi = v7092;

    // 0x142c07f98: sub rax, rcx
    rax = v7100;

    // 0x142c07fa8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5924;

    // 0x142c07fb0: add rcx, rsi
    rcx = v7124;

    // 0x142c07fbb: mov rcx, rdi
    rcx = v7040;

    // 0x142c07fbe: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6248;

    // 0x142c07fc5: sub rcx, rdx
    rcx = t148;

    // 0x142c07fd2: add rax, rcx
    rax = t149;

    // 0x142c07fe6: add rcx, rax
    rcx = v7199;

    // 0x142c07ffb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3786;

    // 0x142c08005: add rax, qword ptr [rbp - 0x88]
    rax = t150;

    // 0x142c08014: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4827;

    // 0x142c0801b: mov rax, r9
    rax = v7261;

    // 0x142c08028: imul r9, rcx
    r9 = v7265;

    // 0x142c0803a: imul rcx, r14
    rcx = v7273;

    // 0x142c08048: imul rax, rdx
    rax = v7279;

    // 0x142c08057: sub r9, rdx
    r9 = v7285;

    // 0x142c0806b: sub r9, rdi
    r9 = v7305;

    // 0x142c0807f: sub r9, r8
    r9 = v7327;

    // 0x142c0808f: add rax, rdx
    rax = v7377;

    // 0x142c08092: add rax, rdi
    rax = v7385;

    // 0x142c08095: add rax, r8
    rax = v7393;

    // 0x142c08098: add rax, r9
    rax = v7401;

    // 0x142c080a8: add rcx, qword ptr [rbp - 0x20]
    rcx = t151;

    // 0x142c080b3: pop rbp
    rbp = v2057;

    // 0x142c07188: mov rbp, rsp
    rbp = v7448;

    // 0x142c07199: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142c071a5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6722;

    // 0x142c071b4: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7156;

    // 0x142c07215: mov rsi, rdx
    rsi = v7600;

    // 0x142c07229: mov r10, r9
    r10 = v7618;

    // 0x142c0722c: xor r10, rbx
    r10 = v7620;

    // 0x142c07233: mov rcx, r10
    rcx = v7631;

    // 0x142c0723a: mov r14, r10
    r14 = v7631;

    // 0x142c0724e: mov rax, r9
    rax = v7618;

    // 0x142c07251: xor rax, r11
    rax = v7660;

    // 0x142c07258: mov rcx, rax
    rcx = v7671;

    // 0x142c0725f: mov r13, rax
    r13 = v7671;

    // 0x142c0729e: mov r10, r9
    r10 = v7618;

    // 0x142c072a1: xor r10, rsi
    r10 = v7748;

    // 0x142c072a8: mov rcx, r10
    rcx = v7759;

    // 0x142c072af: mov r11, r10
    r11 = v7759;

    // 0x142c072b6: shr r11, cl
    r11 = v7774;

    // 0x142c072d2: or rcx, rax
    rcx = v7741;

    // 0x142c072e3: mov r10, r9
    r10 = v7618;

    // 0x142c072e6: xor r10, rax
    r10 = v7831;

    // 0x142c072ed: mov rcx, r10
    rcx = v7842;

    // 0x142c072f4: mov r11, r10
    r11 = v7842;

    // 0x142c07333: imul r8, rax
    r8 = v7702;

    // 0x142c0734a: mov r15, qword ptr [rbp - 0x20]
    r15 = v7507;

    // 0x142c07389: mov r11, r9
    r11 = v7618;

    // 0x142c0738c: xor r11, rax
    r11 = v8023;

    // 0x142c07393: mov rcx, r11
    rcx = v8034;

    // 0x142c0739a: mov r10, r11
    r10 = v8034;

    // 0x142c073c2: mov rdx, r9
    rdx = v7618;

    // 0x142c073c5: xor rdx, rax
    rdx = v8084;

    // 0x142c073cc: mov rcx, rdx
    rcx = v8095;

    // 0x142c073d3: mov rbx, rdx
    rbx = v8095;

    // 0x142c073fe: mov r10, r9
    r10 = v7618;

    // 0x142c07405: xor r10, rax
    r10 = v8151;

    // 0x142c0740c: mov rcx, r10
    rcx = v8173;

    // 0x142c07413: mov r11, r10
    r11 = v8173;

    // 0x142c0741a: shr r11, cl
    r11 = v8188;

    // 0x142c0743a: or rcx, rdx
    rcx = v8144;

    // 0x142c0744a: xor r9, rdx
    r9 = v8256;

    // 0x142c07451: mov rcx, r9
    rcx = v8265;

    // 0x142c07458: mov r11, r9
    r11 = v8265;

    // 0x142c07487: imul r8, rcx
    r8 = v8065;

    // 0x142c07491: sub rdi, rsi
    rdi = v8356;

    // 0x142c074a1: mov r10, qword ptr [rbp - 0x18]
    r10 = v7481;

    // 0x142c074a8: add r12, rsi
    r12 = v8384;

    // 0x142c074b3: add r12, rax
    r12 = v8392;

    // 0x142c074e1: mov r8, qword ptr [rbp - 0x98]
    r8 = v6947;

    // 0x142c074e8: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x142c0750c: mov r11, qword ptr [rbp - 0x28]
    r11 = v7576;

    // 0x142c07514: sub rsi, rcx
    rsi = v8502;

    // 0x142c07524: add rcx, rax
    rcx = v8455;

    // 0x142c07538: add rax, rdx
    rax = v8552;

    // 0x142c07552: mov rdx, rcx
    rdx = v8575;

    // 0x142c07569: mov r13, r11
    r13 = v8510;

    // 0x142c0756f: add rdi, rsi
    rdi = v8609;

    // 0x142c07583: mov rdx, rcx
    rdx = v8575;

    // 0x142c0759d: add r9, rsi
    r9 = v8669;

    // 0x142c075b1: mov rdx, rcx
    rdx = v8575;

    // 0x142c075cb: add r9, rsi
    r9 = v8729;

    // 0x142c075df: mov rdx, rcx
    rdx = v8575;

    // 0x142c075f9: add rdi, rsi
    rdi = v8789;

    // 0x142c0760d: mov rdx, rcx
    rdx = v8575;

    // 0x142c07627: add rdi, rsi
    rdi = v8849;

    // 0x142c0763b: mov r12, r15
    r12 = v7964;

    // 0x142c07655: add rsi, rdx
    rsi = v8905;

    // 0x142c0765c: mov rcx, qword ptr [r8 + 0x50]
    rcx = v6815;

    // 0x142c07660: mov r15, r8
    r15 = v8462;

    // 0x142c0766d: mov r8, rcx
    r8 = v8936;

    // 0x142c07670: mov r9, rcx
    r9 = v8936;

    // 0x142c07673: xor r8, rsi
    r8 = t152;

    // 0x142c07676: imul r8, rsi
    r8 = t153;

    // 0x142c0767a: mov rcx, r8
    rcx = v8953;

    // 0x142c0767d: shr rcx, 0x3c
    rcx = t154;

    // 0x142c07681: mov rdi, r8
    rdi = v8953;

    // 0x142c07684: shr rdi, 0x20
    rdi = t155;

    // 0x142c07688: shr rdi, cl
    rdi = t156;

    // 0x142c07695: mov r10, r9
    r10 = v8944;

    // 0x142c07698: xor r10, rdx
    r10 = t157;

    // 0x142c0769b: imul r10, rdx
    r10 = t158;

    // 0x142c0769f: mov rcx, r10
    rcx = v8993;

    // 0x142c076a2: shr rcx, 0x3c
    rcx = t159;

    // 0x142c076a6: mov r11, r10
    r11 = v8993;

    // 0x142c076a9: shr r11, 0x20
    r11 = t160;

    // 0x142c076ad: shr r11, cl
    r11 = t161;

    // 0x142c076b0: xor rdi, r8
    rdi = t162;

    // 0x142c076b3: imul rdi, rsi
    rdi = t163;

    // 0x142c076b7: xor r11, r10
    r11 = t164;

    // 0x142c076ba: imul r11, rdx
    r11 = t165;

    // 0x142c076be: xor r11, rdi
    r11 = t166;

    // 0x142c076cb: add r8, r11
    r8 = t167;

    // 0x142c076d8: mov rsi, r9
    rsi = v8944;

    // 0x142c076db: xor rsi, rdx
    rsi = t168;

    // 0x142c076de: imul rsi, rdx
    rsi = t169;

    // 0x142c076e2: mov rcx, rsi
    rcx = v9072;

    // 0x142c076e5: shr rcx, 0x3c
    rcx = t170;

    // 0x142c076e9: mov r10, rsi
    r10 = v9072;

    // 0x142c076ec: shr r10, 0x20
    r10 = t171;

    // 0x142c076f0: shr r10, cl
    r10 = t172;

    // 0x142c076f3: xor r10, rsi
    r10 = t173;

    // 0x142c076f6: imul r10, rdx
    r10 = t174;

    // 0x142c076fa: xor r10, rdi
    r10 = t175;

    // 0x142c07707: xor rdx, r10
    rdx = t176;

    // 0x142c07714: mov r10, r9
    r10 = v8944;

    // 0x142c0771e: xor r10, rsi
    r10 = t177;

    // 0x142c07721: imul r10, rsi
    r10 = t178;

    // 0x142c07725: mov rcx, r10
    rcx = v9150;

    // 0x142c07728: shr rcx, 0x3c
    rcx = t179;

    // 0x142c0772c: mov r11, r10
    r11 = v9150;

    // 0x142c0772f: shr r11, 0x20
    r11 = t180;

    // 0x142c07733: shr r11, cl
    r11 = t181;

    // 0x142c07736: xor r11, r10
    r11 = t182;

    // 0x142c07739: imul r11, rsi
    r11 = t183;

    // 0x142c0773d: xor r11, rdi
    r11 = t184;

    // 0x142c0774a: xor rcx, r11
    rcx = t185;

    // 0x142c0774f: or rcx, rdx
    rcx = t186;

    // 0x142c07752: sete bl
    rbx = t187;

    // 0x142c0775f: mov rsi, r9
    rsi = v8944;

    // 0x142c07762: xor rsi, rdx
    rsi = t188;

    // 0x142c07765: imul rsi, rdx
    rsi = t189;

    // 0x142c07769: mov rcx, rsi
    rcx = v9233;

    // 0x142c0776c: shr rcx, 0x3c
    rcx = t190;

    // 0x142c07770: mov r11, rsi
    r11 = v9233;

    // 0x142c07773: shr r11, 0x20
    r11 = t191;

    // 0x142c07777: shr r11, cl
    r11 = t192;

    // 0x142c0777a: mov r10, r15
    r10 = v8938;

    // 0x142c0777d: mov r9, qword ptr [r15]
    r9 = v6424;

    // 0x142c07787: mov rcx, qword ptr [r15 + 8]
    rcx = v6404;

    // 0x142c07792: mov rcx, qword ptr [r15 + 0x30]
    rcx = v6515;

    // 0x142c0779d: mov r15, qword ptr [r15 + 0x48]
    r15 = v6780;

    // 0x142c077a1: mov rcx, qword ptr [r10 + 0x88]
    rcx = v6844;

    // 0x142c077ac: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v6686;

    // 0x142c077b7: mov rcx, qword ptr [r10 + 0x150]
    rcx = v6901;

    // 0x142c077c5: mov rcx, qword ptr [r10 + 0x158]
    rcx = v6928;

    // 0x142c077d3: mov rcx, qword ptr [r10 + 0x170]
    rcx = v7017;

    // 0x142c077eb: mov r10, qword ptr [rbp - 0x10]
    r10 = v8415;

    // 0x142c077f3: xor r11, rsi
    r11 = t193;

    // 0x142c077f6: imul r11, rdx
    r11 = t194;

    // 0x142c077fa: xor r11, rdi
    r11 = t195;

    // 0x142c0780d: sete r10b
    r10 = t196;

    // 0x142c0781b: mov rax, qword ptr [rbp - 8]
    rax = v7618;

    // 0x142c0781f: xor rax, rsi
    rax = v9422;

    // 0x142c07826: mov rcx, rax
    rcx = v9433;

    // 0x142c0782d: mov rdx, rax
    rdx = v9433;

    // 0x142c07837: and r10d, ebx
    r10 = t197;

    // 0x142c0783a: imul r10, r8
    r10 = t198;

    // 0x142c07866: sub r12, r10
    r12 = t199;

    // 0x142c07869: add r12, 0xab3da
    r12 = t200;

    // 0x142c07874: lea rax, [r10 + r9]
    rax = t201;

    // 0x142c0787f: add r10, r12
    r10 = v9470;

    // 0x142c07882: mov rax, rdx
    rax = v9485;

    // 0x142c07885: sub rax, r10
    rax = t202;

    // 0x142c07892: mov rsi, r15
    rsi = v9303;

    // 0x142c07895: mov r8, r15
    r8 = v9303;

    // 0x142c0789f: mov rcx, r8
    rcx = v9589;

    // 0x142c078a6: mov rdx, r8
    rdx = v9589;

    // 0x142c078ba: add r15, rax
    r15 = t203;

    // 0x142c078ce: mov r8, rsi
    r8 = v9578;

    // 0x142c078d8: mov rcx, r8
    rcx = v9650;

    // 0x142c078df: mov rdi, r8
    rdi = v9650;

    // 0x142c078e6: shr rdi, cl
    rdi = v9665;

    // 0x142c078fd: mov r9, rsi
    r9 = v9578;

    // 0x142c07907: mov rcx, r9
    rcx = v9708;

    // 0x142c0790e: mov rax, r9
    rax = v9708;

    // 0x142c0792f: mov r9, rsi
    r9 = v9578;

    // 0x142c07939: mov rdi, rsi
    rdi = v9578;

    // 0x142c0794d: mov rcx, rdi
    rcx = v9788;

    // 0x142c07954: mov r8, rdi
    r8 = v9788;

    // 0x142c07985: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7903;

    // 0x142c079a7: mov rdi, r9
    rdi = v9764;

    // 0x142c079b1: mov rcx, rdi
    rcx = v9911;

    // 0x142c079b8: mov r8, rdi
    r8 = v9911;

    // 0x142c079d3: add r10, r15
    r10 = v9558;

    // 0x142c079d6: sub r8, r10
    r8 = t204;

    // 0x142c079e3: add rdi, r8
    rdi = t205;

    // 0x142c079f4: sub r8, r10
    r8 = t206;

    // 0x142c079f7: sub r8, rdi
    r8 = v10008;

    // 0x142c07a04: mov r11, qword ptr [rbp - 0x80]
    r11 = v9305;

    // 0x142c07a08: mov rax, r11
    rax = v10026;

    // 0x142c07a0b: xor rax, rbx
    rax = t207;

    // 0x142c07a0e: imul rax, rbx
    rax = t208;

    // 0x142c07a12: mov rcx, rax
    rcx = v10037;

    // 0x142c07a15: shr rcx, 0x3c
    rcx = t209;

    // 0x142c07a19: mov r9, rax
    r9 = v10037;

    // 0x142c07a1c: shr r9, 0x20
    r9 = t210;

    // 0x142c07a20: shr r9, cl
    r9 = t211;

    // 0x142c07a2d: mov rdx, r11
    rdx = v10026;

    // 0x142c07a30: xor rdx, r13
    rdx = t212;

    // 0x142c07a33: imul rdx, r13
    rdx = t213;

    // 0x142c07a37: mov rcx, rdx
    rcx = v10077;

    // 0x142c07a3a: shr rcx, 0x3c
    rcx = t214;

    // 0x142c07a3e: mov rsi, rdx
    rsi = v10077;

    // 0x142c07a41: shr rsi, 0x20
    rsi = t215;

    // 0x142c07a45: shr rsi, cl
    rsi = t216;

    // 0x142c07a48: xor r9, rax
    r9 = t217;

    // 0x142c07a4b: imul r9, rbx
    r9 = t218;

    // 0x142c07a4f: xor rsi, rdx
    rsi = t219;

    // 0x142c07a52: imul rsi, r13
    rsi = t220;

    // 0x142c07a56: xor r9, rsi
    r9 = t221;

    // 0x142c07a59: mov rax, r11
    rax = v10026;

    // 0x142c07a66: xor rax, rbx
    rax = t222;

    // 0x142c07a69: imul rax, rbx
    rax = t223;

    // 0x142c07a6d: mov rcx, rax
    rcx = v10146;

    // 0x142c07a70: shr rcx, 0x3c
    rcx = t224;

    // 0x142c07a74: mov rdx, rax
    rdx = v10146;

    // 0x142c07a77: shr rdx, 0x20
    rdx = t225;

    // 0x142c07a7b: shr rdx, cl
    rdx = t226;

    // 0x142c07a88: xor rcx, r9
    rcx = t227;

    // 0x142c07a8b: xor rdx, rax
    rdx = t228;

    // 0x142c07a8e: imul rdx, rbx
    rdx = t229;

    // 0x142c07a92: xor rdx, rsi
    rdx = t230;

    // 0x142c07a9f: xor r9, rdx
    r9 = t231;

    // 0x142c07aa2: or r9, rcx
    r9 = t232;

    // 0x142c07aaf: mov rdx, r11
    rdx = v10026;

    // 0x142c07ab2: xor rdx, rax
    rdx = t233;

    // 0x142c07ab5: imul rdx, rax
    rdx = t234;

    // 0x142c07ab9: mov rcx, rdx
    rcx = v10229;

    // 0x142c07abc: shr rcx, 0x3c
    rcx = t235;

    // 0x142c07ac0: mov rbx, rdx
    rbx = v10229;

    // 0x142c07ac3: shr rbx, 0x20
    rbx = t236;

    // 0x142c07ac7: shr rbx, cl
    rbx = t237;

    // 0x142c07aca: xor rbx, rdx
    rbx = t238;

    // 0x142c07acd: imul rbx, rax
    rbx = t239;

    // 0x142c07ad1: xor rbx, rsi
    rbx = t240;

    // 0x142c07ade: xor rax, rbx
    rax = t241;

    // 0x142c07ae1: mov r14, qword ptr [rbp - 0x68]
    r14 = v8004;

    // 0x142c07ae8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7507;

    // 0x142c07afb: or rax, r9
    rax = t242;

    // 0x142c07b08: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8617;

    // 0x142c07b21: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8677;

    // 0x142c07b3a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8737;

    // 0x142c07b50: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8797;

    // 0x142c07b66: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8857;

    // 0x142c07b7c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8917;

    // 0x142c07b88: sete dl
    rdx = t243;

    // 0x142c07b8b: mov r13, rdx
    r13 = v10431;

    // 0x142c07b98: mov rdx, r11
    rdx = v10026;

    // 0x142c07b9b: xor rdx, rax
    rdx = t244;

    // 0x142c07b9e: imul rdx, rax
    rdx = t245;

    // 0x142c07ba2: mov rcx, rdx
    rcx = v10446;

    // 0x142c07ba5: shr rcx, 0x3c
    rcx = t246;

    // 0x142c07ba9: mov r9, rdx
    r9 = v10446;

    // 0x142c07bac: shr r9, 0x20
    r9 = t247;

    // 0x142c07bb0: shr r9, cl
    r9 = t248;

    // 0x142c07bb3: xor r9, rdx
    r9 = t249;

    // 0x142c07bb6: imul r9, rax
    r9 = t250;

    // 0x142c07bba: xor r9, rsi
    r9 = t251;

    // 0x142c07bc1: mov rcx, r9
    rcx = v10486;

    // 0x142c07bc4: sub rcx, r10
    rcx = t252;

    // 0x142c07bc7: sub rcx, rdi
    rcx = v10506;

    // 0x142c07bca: sub rcx, r8
    rcx = v10514;

    // 0x142c07bd7: add rax, rcx
    rax = t253;

    // 0x142c07be4: mov r9, qword ptr [rbp - 8]
    r9 = v7618;

    // 0x142c07be8: xor r9, rdx
    r9 = v10540;

    // 0x142c07bef: mov rcx, r9
    rcx = v10551;

    // 0x142c07bf6: mov rsi, r9
    rsi = v10551;

    // 0x142c07c00: mov rcx, r14
    rcx = v10285;

    // 0x142c07c0a: mov r14, qword ptr [rbp - 0x78]
    r14 = v8326;

    // 0x142c07c20: sub rsi, r10
    rsi = t254;

    // 0x142c07c27: sub rsi, rdi
    rsi = v10638;

    // 0x142c07c2a: sub rsi, r8
    rsi = v10650;

    // 0x142c07c2d: sub rsi, rax
    rsi = v10658;

    // 0x142c07c3a: add rdx, rsi
    rdx = t255;

    // 0x142c07c3d: add r12, qword ptr [rbp - 0x88]
    r12 = v9545;

    // 0x142c07c44: add r12, r15
    r12 = v10684;

    // 0x142c07c47: add r12, rdi
    r12 = v10692;

    // 0x142c07c4a: add r12, r8
    r12 = v10700;

    // 0x142c07c4d: add r12, rax
    r12 = v10708;

    // 0x142c07c54: mov r13, r14
    r13 = v10602;

    // 0x142c07c5b: add r12, rdx
    r12 = v10716;

    // 0x142c07c62: lea ecx, [r11 + 0x78]
    rcx = t256;

    // 0x142c07c66: and ecx, 0x3fffffff
    rcx = t257;

    // 0x142c07c6c: mov rax, r11
    rax = v10026;

    // 0x142c07c6f: shr rax, 0x1e
    rax = t258;

    // 0x142c07c78: setb dl
    rdx = t259;

    // 0x142c07c7b: add eax, edx
    rax = t260;

    // 0x142c07c7d: mov rsi, rax
    rsi = v10798;

    // 0x142c07c80: shl rsi, 0x1e
    rsi = t261;

    // 0x142c07c84: or rcx, rsi
    rcx = t262;

    // 0x142c07c87: shr r11, 0x3c
    r11 = t263;

    // 0x142c07c90: sete al
    rax = t264;

    // 0x142c07c93: and dl, al
    rdx = t265;

    // 0x142c07c95: add dl, r11b
    rdx = t266;

    // 0x142c07ca2: and rax, rcx
    rax = t267;

    // 0x142c07ca5: movzx ecx, dl
    rcx = t268;

    // 0x142c07ca8: shl rcx, 0x3c
    rcx = t269;

    // 0x142c07cac: or rax, rcx
    rax = t270;

    // 0x142c07caf: mov rdi, rax
    rdi = v10873;

    // 0x142c07cbc: mov rax, rbx
    rax = v10289;

    // 0x142c07ccf: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6947;

    // 0x142c07cff: mov rax, qword ptr [rbp - 0xc8]
    rax = v9277;

    // 0x142c07d06: mov r9, rdi
    r9 = v10880;

    // 0x142c07d10: sub rax, rdi
    rax = t271;

    // 0x142c07d19: mov r10, qword ptr [rbp - 0x10]
    r10 = v9940;

    // 0x142c07d1d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v7546;

    // 0x142c07d24: or r10, rdi
    r10 = v10982;

    // 0x142c07d27: mov r12, qword ptr [rbp - 0x40]
    r12 = v9862;

    // 0x142c07d2b: or r10, r12
    r10 = v10984;

    // 0x142c07d2e: or r10, rcx
    r10 = v10993;

    // 0x142c07d31: mov r8, r10
    r8 = v11000;

    // 0x142c07d34: imul r8, rax
    r8 = v10963;

    // 0x142c07d38: sub rsi, r9
    rsi = t272;

    // 0x142c07d3b: sub rsi, r8
    rsi = t273;

    // 0x142c07d48: add r15, rsi
    r15 = t274;

    // 0x142c07d4b: sub rax, r8
    rax = t275;

    // 0x142c07d4e: lea rsi, [r8 + r9]
    rsi = t276;

    // 0x142c07d52: mov r14, qword ptr [rbp - 0x28]
    r14 = v10298;

    // 0x142c07d5a: add rsi, r15
    rsi = v11047;

    // 0x142c07d5d: sub rax, r15
    rax = v11039;

    // 0x142c07d60: or r13, qword ptr [rbp - 8]
    r13 = v10582;

    // 0x142c07d68: add rax, rsi
    rax = v11055;

    // 0x142c07d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10741;

    // 0x142c07d79: add rsi, r8
    rsi = t277;

    // 0x142c07d7c: add rsi, -0x1113a9
    rsi = t278;

    // 0x142c07d8e: mov rax, qword ptr [rbp - 0xd0]
    rax = v9290;

    // 0x142c07d95: sub rax, rdx
    rax = t279;

    // 0x142c07da2: add r8, rax
    r8 = t280;

    // 0x142c07db2: or rcx, r13
    rcx = v11071;

    // 0x142c07db5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7974;

    // 0x142c07dbc: or rdx, rcx
    rdx = v11180;

    // 0x142c07dbf: imul r8, rdx
    r8 = v11155;

    // 0x142c07dc3: add rax, r8
    rax = t281;

    // 0x142c07dca: mov rax, qword ptr [rbp - 0x18]
    rax = v9318;

    // 0x142c07dce: mov r8, qword ptr [rbp - 0x80]
    r8 = v9305;

    // 0x142c07dd2: sub rax, r8
    rax = t282;

    // 0x142c07dd5: imul rax, rdx
    rax = v11216;

    // 0x142c07ddd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7494;

    // 0x142c07de4: mov r11, qword ptr [rbp - 0x48]
    r11 = v10906;

    // 0x142c07df8: mov rsi, rdi
    rsi = v10982;

    // 0x142c07dfb: or rsi, r14
    rsi = v11261;

    // 0x142c07dfe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9940;

    // 0x142c07e02: or rsi, rdx
    rsi = v11263;

    // 0x142c07e05: mov rdi, r12
    rdi = v10991;

    // 0x142c07e08: or rsi, r12
    rsi = v11272;

    // 0x142c07e0b: or rsi, rcx
    rsi = v11281;

    // 0x142c07e0e: imul rsi, rax
    rsi = v11253;

    // 0x142c07e12: mov r12, rsi
    r12 = v11295;

    // 0x142c07e22: mov rax, qword ptr [rbp - 0x90]
    rax = v9578;

    // 0x142c07e29: sub rax, qword ptr [rbp - 0x30]
    rax = v11311;

    // 0x142c07e2d: mov rcx, r14
    rcx = v11049;

    // 0x142c07e30: or rcx, rdx
    rcx = v11270;

    // 0x142c07e33: or rcx, rdi
    rcx = v11279;

    // 0x142c07e36: or rcx, r13
    rcx = v11071;

    // 0x142c07e39: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10367;

    // 0x142c07e3d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10880;

    // 0x142c07e44: sub r14, rdx
    r14 = v11346;

    // 0x142c07e47: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9505;

    // 0x142c07e52: mov r11, qword ptr [rbp - 0x18]
    r11 = v11224;

    // 0x142c07e56: add r11, r8
    r11 = t283;

    // 0x142c07e59: sub r8, rdx
    r8 = v11214;

    // 0x142c07e5c: sub r8, r14
    r8 = v11372;

    // 0x142c07e66: mov r15, r12
    r15 = v11392;

    // 0x142c07e69: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9344;

    // 0x142c07e70: xor r9, rdi
    r9 = t284;

    // 0x142c07e73: mov r12, r9
    r12 = v11404;

    // 0x142c07e76: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10350;

    // 0x142c07e7d: sub r12, rdx
    r12 = v11411;

    // 0x142c07e84: sub rdi, rdx
    rdi = v11402;

    // 0x142c07e87: sub rdi, r12
    rdi = v11427;

    // 0x142c07e8e: or rcx, rsi
    rcx = v11356;

    // 0x142c07e95: add rax, qword ptr [rbp - 0x30]
    rax = v10384;

    // 0x142c07e9d: mov rax, qword ptr [rbp - 0x100]
    rax = v8944;

    // 0x142c07ea4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10401;

    // 0x142c07ea8: sub rax, rsi
    rax = v11477;

    // 0x142c07eaf: add rax, rsi
    rax = v11479;

    // 0x142c07eb6: mov rax, qword ptr [rbp - 0x38]
    rax = v10367;

    // 0x142c07eba: add rax, r14
    rax = v11358;

    // 0x142c07ebd: add r8, rax
    r8 = v11514;

    // 0x142c07ed5: mov rax, qword ptr [rbp - 0xf0]
    rax = v9331;

    // 0x142c07edc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10333;

    // 0x142c07ee3: sub rax, rsi
    rax = v11563;

    // 0x142c07eea: add rax, rsi
    rax = v11565;

    // 0x142c07ef4: add rdi, r12
    rdi = v11423;

    // 0x142c07ef7: add rdi, rdx
    rdi = v11413;

    // 0x142c07f01: mov r12, rbx
    r12 = v10902;

    // 0x142c07f04: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9357;

    // 0x142c07f0b: sub rsi, r9
    rsi = t285;

    // 0x142c07f0e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9578;

    // 0x142c07f15: sub rcx, r9
    rcx = t286;

    // 0x142c07f18: imul r10, rsi
    r10 = v11629;

    // 0x142c07f1c: lea rax, [r10 + r9]
    rax = t287;

    // 0x142c07f20: sub rcx, r10
    rcx = t288;

    // 0x142c07f23: sub rsi, r10
    rsi = t289;

    // 0x142c07f26: mov r8, qword ptr [rbp - 0x28]
    r8 = v10298;

    // 0x142c07f2e: add rax, rcx
    rax = v11651;

    // 0x142c07f31: sub rsi, rcx
    rsi = v11661;

    // 0x142c07f38: add rsi, rax
    rsi = v11675;

    // 0x142c07f42: mov rax, qword ptr [rbp - 0xe0]
    rax = v9264;

    // 0x142c07f49: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10486;

    // 0x142c07f4d: add rdi, rax
    rdi = t290;

    // 0x142c07f50: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10418;

    // 0x142c07f54: sub rax, rsi
    rax = v11714;

    // 0x142c07f57: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9485;

    // 0x142c07f5e: add rdx, rax
    rdx = t291;

    // 0x142c07f6b: add rcx, rdx
    rcx = t292;

    // 0x142c07f6e: add rax, qword ptr [rbp - 0x70]
    rax = t293;

    // 0x142c07f72: mov r14, qword ptr [rbp - 0x40]
    r14 = v9862;

    // 0x142c07f7a: add rsi, rcx
    rsi = v11766;

    // 0x142c07f7d: sub rax, rcx
    rax = v11756;

    // 0x142c07f8a: sub rcx, rsi
    rcx = v11786;

    // 0x142c07f8d: mov r10, qword ptr [rbp - 8]
    r10 = v10582;

    // 0x142c07f95: add rsi, rcx
    rsi = v11798;

    // 0x142c07f98: sub rax, rcx
    rax = v11778;

    // 0x142c07fa5: add rcx, rax
    rcx = t294;

    // 0x142c07fa8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10602;

    // 0x142c07fb0: add rcx, rsi
    rcx = v11802;

    // 0x142c07fbb: mov rcx, rdi
    rcx = v11718;

    // 0x142c07fbe: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10926;

    // 0x142c07fc5: sub rcx, rdx
    rcx = t295;

    // 0x142c07fd2: add rax, rcx
    rax = t296;

    // 0x142c07fe6: add rcx, rax
    rcx = v11877;

    // 0x142c07ffb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8464;

    // 0x142c08005: add rax, qword ptr [rbp - 0x88]
    rax = t297;

    // 0x142c08014: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9505;

    // 0x142c0801b: mov rax, r9
    rax = v11939;

    // 0x142c08036: lea rcx, [r9 + r11]
    rcx = v11949;

    // 0x142c0804c: sub r9, rcx
    r9 = v11945;

    // 0x142c0804f: add rdx, r9
    rdx = v11957;

    // 0x142c08057: sub r9, rdx
    r9 = v11963;

    // 0x142c08064: add rdi, r9
    rdi = v11991;

    // 0x142c0806b: sub r9, rdi
    r9 = v11983;

    // 0x142c08078: add r8, r9
    r8 = v12013;

    // 0x142c0807f: sub r9, r8
    r9 = v12005;

    // 0x142c08082: add r9, r11
    r9 = v11949;

    // 0x142c08089: add rax, rsi
    rax = v11910;

    // 0x142c0808c: add rax, rcx
    rax = v12047;

    // 0x142c0808f: add rax, rdx
    rax = v12055;

    // 0x142c08092: add rax, rdi
    rax = v12063;

    // 0x142c08095: add rax, r8
    rax = v12071;

    // 0x142c08098: add rax, r9
    rax = v12079;

    // 0x142c080a8: add rcx, qword ptr [rbp - 0x20]
    rcx = t298;

    // 0x142c080b3: pop rbp
    rbp = v7443;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11889;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11920;

    // 0x14038d65a: mov rsp, r12
    rsp = v11625;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t299;
    zmm0 = t300;
    zmm0 = t301;
    zmm0 = t302;
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;

    // 0x14038d691: mov r12, rsp
    r12 = v12930;

    // 0x14133fe6e: mov rax, qword ptr [r12]
    rax = v11102;

    // 0x14133fe7c: add rcx, rax
    rcx = t306;

    // 0x14133fe8d: add rdx, rax
    rdx = t307;

    // 0x14133fe98: add rcx, qword ptr [r12 + 0xc0]
    rcx = t308;

    // 0x14133feaa: add rax, rcx
    rax = t309;

    // 0x1429dbf94: mov rbp, rsp
    rbp = v13022;

    // 0x1429dbfaf: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v12983;

    // 0x1429dbfc1: xor rax, r14
    rax = t310;

    // 0x1429dbfe5: mov r8, rsi
    r8 = v13046;

    // 0x1429dbfe8: xor r8, rdx
    r8 = v13079;

    // 0x1429dbfef: mov rcx, r8
    rcx = v13090;

    // 0x1429dbff6: mov r15, r8
    r15 = v13090;

    // 0x1429dc000: sub r9, rax
    r9 = t311;

    // 0x1429dc014: mov r8, rsi
    r8 = v13046;

    // 0x1429dc017: xor r8, rdx
    r8 = v13138;

    // 0x1429dc01e: mov rcx, r8
    rcx = v13149;

    // 0x1429dc025: mov r10, r8
    r10 = v13149;

    // 0x1429dc050: mov r10, rsi
    r10 = v13046;

    // 0x1429dc053: xor r10, rdx
    r10 = v13205;

    // 0x1429dc05a: mov rcx, r10
    rcx = v13216;

    // 0x1429dc061: mov r11, r10
    r11 = v13216;

    // 0x1429dc084: or rcx, r8
    rcx = v13198;

    // 0x1429dc094: mov r10, rsi
    r10 = v13046;

    // 0x1429dc097: xor r10, r8
    r10 = v13288;

    // 0x1429dc09e: mov rcx, r10
    rcx = v13299;

    // 0x1429dc0a5: mov rbx, r10
    rbx = v13299;

    // 0x1429dc0d0: imul r9, r11
    r9 = v13119;

    // 0x1429dc0e3: seta dl
    rdx = t312;

    // 0x1429dc0e6: mov r8, rdx
    r8 = v13393;

    // 0x1429dc0fc: seta dl
    rdx = t313;

    // 0x1429dc111: setb dl
    rdx = t314;

    // 0x1429dc125: mov ecx, edx
    rcx = t315;

    // 0x1429dc127: or cl, r8b
    rcx = t316;

    // 0x1429dc12a: movzx ecx, cl
    rcx = t317;

    // 0x1429dc12d: sub rdi, rax
    rdi = t318;

    // 0x1429dc130: sub rdi, r9
    rdi = t319;

    // 0x1429dc133: imul rdi, rcx
    rdi = t320;

    // 0x1429dc146: add rax, r13
    rax = t321;

    // 0x1429dc149: mov rbx, qword ptr [r12 + 0x170]
    rbx = v11695;

    // 0x1429dc151: add rax, r9
    rax = t322;

    // 0x1429dc154: add rax, rdi
    rax = t323;

    // 0x1429dc165: xor rax, r14
    rax = t324;

    // 0x1429dc175: add rdx, rax
    rdx = t325;

    // 0x1429dc186: mov rdi, rbx
    rdi = v13529;

    // 0x1429dc189: xor rdi, rdx
    rdi = t326;

    // 0x1429dc18c: imul rdi, rdx
    rdi = t327;

    // 0x1429dc190: mov rcx, rdi
    rcx = v13607;

    // 0x1429dc193: shr rcx, 0x3c
    rcx = t328;

    // 0x1429dc197: mov rax, rdi
    rax = v13607;

    // 0x1429dc19a: shr rax, 0x20
    rax = t329;

    // 0x1429dc19e: shr rax, cl
    rax = t330;

    // 0x1429dc1ab: mov r9, rbx
    r9 = v13529;

    // 0x1429dc1ae: xor r9, r8
    r9 = t331;

    // 0x1429dc1b1: imul r9, r8
    r9 = t332;

    // 0x1429dc1b5: mov rcx, r9
    rcx = v13647;

    // 0x1429dc1b8: shr rcx, 0x3c
    rcx = t333;

    // 0x1429dc1bc: mov r10, r9
    r10 = v13647;

    // 0x1429dc1bf: shr r10, 0x20
    r10 = t334;

    // 0x1429dc1c3: shr r10, cl
    r10 = t335;

    // 0x1429dc1c6: xor rax, rdi
    rax = t336;

    // 0x1429dc1c9: imul rax, rdx
    rax = t337;

    // 0x1429dc1cd: xor r10, r9
    r10 = t338;

    // 0x1429dc1d0: imul r10, r8
    r10 = t339;

    // 0x1429dc1d4: xor r10, rax
    r10 = t340;

    // 0x1429dc1e1: add rdx, r10
    rdx = t341;

    // 0x1429dc1ee: mov r8, rbx
    r8 = v13529;

    // 0x1429dc1f1: xor r8, rdi
    r8 = t342;

    // 0x1429dc1f4: imul r8, rdi
    r8 = t343;

    // 0x1429dc1f8: mov rcx, r8
    rcx = v13726;

    // 0x1429dc1fb: shr rcx, 0x3c
    rcx = t344;

    // 0x1429dc1ff: mov r9, r8
    r9 = v13726;

    // 0x1429dc202: shr r9, 0x20
    r9 = t345;

    // 0x1429dc206: shr r9, cl
    r9 = t346;

    // 0x1429dc209: xor r9, r8
    r9 = t347;

    // 0x1429dc20c: imul r9, rdi
    r9 = t348;

    // 0x1429dc210: xor r9, rax
    r9 = t349;

    // 0x1429dc21d: xor rdi, r9
    rdi = t350;

    // 0x1429dc22a: mov r9, rbx
    r9 = v13529;

    // 0x1429dc22d: mov r13, rbx
    r13 = v13529;

    // 0x1429dc237: xor r9, r8
    r9 = t351;

    // 0x1429dc23a: imul r9, r8
    r9 = t352;

    // 0x1429dc23e: mov rcx, r9
    rcx = v13806;

    // 0x1429dc241: shr rcx, 0x3c
    rcx = t353;

    // 0x1429dc245: mov r10, r9
    r10 = v13806;

    // 0x1429dc248: shr r10, 0x20
    r10 = t354;

    // 0x1429dc24c: shr r10, cl
    r10 = t355;

    // 0x1429dc24f: xor r10, r9
    r10 = t356;

    // 0x1429dc252: imul r10, r8
    r10 = t357;

    // 0x1429dc260: xor r8, r14
    r8 = t358;

    // 0x1429dc274: sub rcx, r8
    rcx = t359;

    // 0x1429dc277: mov r8, qword ptr [r12 + 8]
    r8 = v11082;

    // 0x1429dc27c: add r8, rcx
    r8 = t360;

    // 0x1429dc286: add rcx, qword ptr [r12 + 0x30]
    rcx = t361;

    // 0x1429dc292: xor r10, rax
    r10 = t362;

    // 0x1429dc29f: xor rcx, r10
    rcx = t363;

    // 0x1429dc2a4: or rcx, rdi
    rcx = t364;

    // 0x1429dc2a7: sete bl
    rbx = t365;

    // 0x1429dc2b4: mov r8, r13
    r8 = v13786;

    // 0x1429dc2b7: xor r8, rdi
    r8 = t366;

    // 0x1429dc2ba: imul r8, rdi
    r8 = t367;

    // 0x1429dc2be: mov rcx, r8
    rcx = v13959;

    // 0x1429dc2c1: shr rcx, 0x3c
    rcx = t368;

    // 0x1429dc2c5: mov r9, r8
    r9 = v13959;

    // 0x1429dc2c8: shr r9, 0x20
    r9 = t369;

    // 0x1429dc2cc: shr r9, cl
    r9 = t370;

    // 0x1429dc2cf: xor r9, r8
    r9 = t371;

    // 0x1429dc2d2: imul r9, rdi
    r9 = t372;

    // 0x1429dc2d6: xor r9, rax
    r9 = t373;

    // 0x1429dc2e9: sete r13b
    r13 = t374;

    // 0x1429dc2ed: and r13d, ebx
    r13 = t375;

    // 0x1429dc2f0: imul r13, rdx
    r13 = t376;

    // 0x1429dc306: mov rdi, r10
    rdi = v14037;

    // 0x1429dc309: xor rdi, rdx
    rdi = v14039;

    // 0x1429dc310: mov rcx, rdi
    rcx = v14050;

    // 0x1429dc317: mov rax, rdi
    rax = v14050;

    // 0x1429dc32b: mov r9, r10
    r9 = v14037;

    // 0x1429dc32e: xor r9, r8
    r9 = v14079;

    // 0x1429dc335: mov rcx, r9
    rcx = v14090;

    // 0x1429dc33c: mov rbx, r9
    rbx = v14090;

    // 0x1429dc372: mov r8, r10
    r8 = v14037;

    // 0x1429dc375: xor r8, rdi
    r8 = v14157;

    // 0x1429dc37c: mov rcx, r8
    rcx = v14179;

    // 0x1429dc383: mov r9, r8
    r9 = v14179;

    // 0x1429dc3ae: mov r9, r10
    r9 = v14037;

    // 0x1429dc3b1: xor r9, rdi
    r9 = v14235;

    // 0x1429dc3b8: mov rcx, r9
    rcx = v14246;

    // 0x1429dc3bf: mov rbx, r9
    rbx = v14246;

    // 0x1429dc3e3: mov rdi, r14
    rdi = v13048;

    // 0x1429dc3e6: mov ecx, edi
    rcx = t377;

    // 0x1429dc3e8: mov ebx, dword ptr [rbp - 8]
    rbx = t378;

    // 0x1429dc3eb: and ecx, ebx
    rcx = t379;

    // 0x1429dc3fe: sub r14, r13
    r14 = t380;

    // 0x1429dc401: add r14, 0xedfbc
    r14 = t381;

    // 0x1429dc408: imul r14, rcx
    r14 = t382;

    // 0x1429dc41a: mov r8, rax
    r8 = v14369;

    // 0x1429dc427: xor rsi, rax
    rsi = v14378;

    // 0x1429dc42e: mov rcx, rsi
    rcx = v14387;

    // 0x1429dc435: mov rdx, rsi
    rdx = v14387;

    // 0x1429dc43f: and r8d, ebx
    r8 = t383;

    // 0x1429dc442: mov r10, r8
    r10 = v14417;

    // 0x1429dc45a: mov rax, qword ptr [r12]
    rax = v12962;

    // 0x1429dc462: add rax, r13
    rax = t384;

    // 0x1429dc469: add r13, r14
    r13 = t385;

    // 0x1429dc470: mov rax, rdx
    rax = v14448;

    // 0x1429dc473: sub rax, r13
    rax = t386;

    // 0x1429dc480: add r15, rax
    r15 = t387;

    // 0x1429dc492: mov r8, rsi
    r8 = v14537;

    // 0x1429dc495: xor r8, rdx
    r8 = v14539;

    // 0x1429dc49c: mov rcx, r8
    rcx = v14550;

    // 0x1429dc4a3: mov rax, r8
    rax = v14550;

    // 0x1429dc4b7: mov r11, rsi
    r11 = v14537;

    // 0x1429dc4ba: xor r11, r9
    r11 = v14579;

    // 0x1429dc4c1: mov rcx, r11
    rcx = v14590;

    // 0x1429dc4c8: mov rbx, r11
    rbx = v14590;

    // 0x1429dc4fa: mov r9, rsi
    r9 = v14537;

    // 0x1429dc4fd: xor r9, r8
    r9 = v14657;

    // 0x1429dc504: mov rcx, r9
    rcx = v14668;

    // 0x1429dc50b: mov r11, r9
    r11 = v14668;

    // 0x1429dc536: mov r11, rsi
    r11 = v14537;

    // 0x1429dc539: xor r11, r9
    r11 = v14724;

    // 0x1429dc540: mov rcx, r11
    rcx = v14735;

    // 0x1429dc547: mov rbx, r11
    rbx = v14735;

    // 0x1429dc56b: imul r15, r10
    r15 = t388;

    // 0x1429dc573: mov edx, edi
    rdx = t389;

    // 0x1429dc579: mov r13, qword ptr [rbp - 0x20]
    r13 = v13393;

    // 0x1429dc57d: and dl, r13b
    rdx = t390;

    // 0x1429dc580: mov r9, qword ptr [rbp - 8]
    r9 = v14498;

    // 0x1429dc584: add r9, r15
    r9 = t391;

    // 0x1429dc591: sub r15, r9
    r15 = t392;

    // 0x1429dc594: mov r10, r9
    r10 = v14838;

    // 0x1429dc597: movzx edx, dl
    rdx = t393;

    // 0x1429dc59e: imul r15, rdx
    r15 = t394;

    // 0x1429dc5b4: xor rsi, r9
    rsi = v14893;

    // 0x1429dc5bb: mov rcx, rsi
    rcx = v14902;

    // 0x1429dc5c2: mov r11, rsi
    r11 = v14902;

    // 0x1429dc5cc: mov rcx, r13
    rcx = v14827;

    // 0x1429dc5df: mov rax, r11
    rax = v14962;

    // 0x1429dc5e6: sub rax, r10
    rax = t395;

    // 0x1429dc5e9: sub rax, r15
    rax = t396;

    // 0x1429dc5f6: add rbx, rax
    rbx = t397;

    // 0x1429dc60c: seta cl
    rcx = t398;

    // 0x1429dc61d: mov r8, qword ptr [rbp - 0x60]
    r8 = v14037;

    // 0x1429dc621: mov r13, r8
    r13 = v15044;

    // 0x1429dc624: xor r13, rax
    r13 = v15042;

    // 0x1429dc62b: mov rcx, r13
    rcx = v15055;

    // 0x1429dc632: mov rdi, r13
    rdi = v15055;

    // 0x1429dc639: shr rdi, cl
    rdi = v15070;

    // 0x1429dc645: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v11364;

    // 0x1429dc651: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1429dc673: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13539;

    // 0x1429dc677: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13577;

    // 0x1429dc67f: lea rcx, [r15 + rbx]
    rcx = v14873;

    // 0x1429dc687: add rcx, r10
    rcx = t399;

    // 0x1429dc694: sub r10, rcx
    r10 = t400;

    // 0x1429dc6a8: mov rsi, r8
    rsi = v15044;

    // 0x1429dc6ab: xor rsi, rax
    rsi = v15195;

    // 0x1429dc6b2: mov rcx, rsi
    rcx = v15206;

    // 0x1429dc6b9: mov r13, rsi
    r13 = v15206;

    // 0x1429dc6e4: mov rdx, r8
    rdx = v15044;

    // 0x1429dc6e7: xor rdx, r13
    rdx = v15262;

    // 0x1429dc6ee: mov rcx, rdx
    rcx = v15273;

    // 0x1429dc6f5: mov rax, rdx
    rax = v15273;

    // 0x1429dc713: mov rdx, r8
    rdx = v15044;

    // 0x1429dc716: xor rdx, r9
    rdx = v15320;

    // 0x1429dc71d: mov rcx, rdx
    rcx = v15331;

    // 0x1429dc724: mov r13, rdx
    r13 = v15331;

    // 0x1429dc755: mov r9, qword ptr [rbp - 0x28]
    r9 = v14309;

    // 0x1429dc759: mov edx, r9d
    rdx = t401;

    // 0x1429dc75c: mov r13, qword ptr [rbp - 0x30]
    r13 = v15029;

    // 0x1429dc760: and dl, r13b
    rdx = t402;

    // 0x1429dc763: movzx edx, dl
    rdx = t403;

    // 0x1429dc76a: imul r10, rdx
    r10 = t404;

    // 0x1429dc783: mov rdx, r8
    rdx = v15044;

    // 0x1429dc786: xor rdx, rax
    rdx = v15459;

    // 0x1429dc78d: mov rcx, rdx
    rcx = v15470;

    // 0x1429dc794: mov rsi, rdx
    rsi = v15470;

    // 0x1429dc7a8: sub rsi, qword ptr [rbp - 8]
    rsi = t405;

    // 0x1429dc7ac: sub rsi, r15
    rsi = t406;

    // 0x1429dc7af: sub rsi, rbx
    rsi = v15525;

    // 0x1429dc7b2: sub rsi, r10
    rsi = t407;

    // 0x1429dc7bf: add rax, rsi
    rax = t408;

    // 0x1429dc7c2: mov r15, qword ptr [rbp - 0x78]
    r15 = v14479;

    // 0x1429dc7c6: add r14, r15
    r14 = t409;

    // 0x1429dc7c9: add r14, qword ptr [rbp - 0x38]
    r14 = t410;

    // 0x1429dc7cd: add r14, qword ptr [rbp - 0x18]
    r14 = t411;

    // 0x1429dc7d1: add r14, r10
    r14 = t412;

    // 0x1429dc7de: add rcx, r14
    rcx = t413;

    // 0x1429dc7e5: add rcx, rax
    rcx = v15595;

    // 0x1429dc7f2: xor rax, r9
    rax = t414;

    // 0x1429dc7f5: mov edx, r9d
    rdx = t415;

    // 0x1429dc7f8: not dl
    rdx = t416;

    // 0x1429dc7fa: movzx edx, dl
    rdx = t417;

    // 0x1429dc7fd: and edx, 1
    rdx = t418;

    // 0x1429dc800: or rdx, qword ptr [rbp - 0xb8]
    rdx = t419;

    // 0x1429dc807: or r13, qword ptr [rbp - 0x10]
    r13 = v15419;

    // 0x1429dc815: add rsi, qword ptr [rbp - 0x98]
    rsi = t420;

    // 0x1429dc820: mov r10, qword ptr [rbp - 0x68]
    r10 = v14860;

    // 0x1429dc824: or rdx, r10
    rdx = t421;

    // 0x1429dc827: mov rbx, qword ptr [rbp - 0x20]
    rbx = v14933;

    // 0x1429dc82b: or rdx, rbx
    rdx = v15678;

    // 0x1429dc82e: or rdx, r13
    rdx = t422;

    // 0x1429dc831: mov r9, qword ptr [rbp - 0x70]
    r9 = v14417;

    // 0x1429dc835: or rdx, r9
    rdx = t423;

    // 0x1429dc838: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v13878;

    // 0x1429dc83f: imul rdi, rdx
    rdi = t424;

    // 0x1429dc843: add rdi, rsi
    rdi = t425;

    // 0x1429dc84b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13897;

    // 0x1429dc852: imul rdi, rdx
    rdi = t426;

    // 0x1429dc856: add rdi, rsi
    rdi = t427;

    // 0x1429dc85e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15097;

    // 0x1429dc862: sub rdi, r8
    rdi = v15760;

    // 0x1429dc865: imul rdi, rdx
    rdi = t428;

    // 0x1429dc869: add rdi, r8
    rdi = v15770;

    // 0x1429dc874: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15110;

    // 0x1429dc878: mov rdi, qword ptr [rbp - 0x48]
    rdi = v15123;

    // 0x1429dc87c: sub rdi, rsi
    rdi = t429;

    // 0x1429dc87f: imul rdi, r13
    rdi = t430;

    // 0x1429dc883: add rdi, rsi
    rdi = t431;

    // 0x1429dc88e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13529;

    // 0x1429dc895: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15084;

    // 0x1429dc899: sub rsi, rdi
    rsi = v15828;

    // 0x1429dc89c: imul rsi, rdx
    rsi = t432;

    // 0x1429dc8a0: add rsi, rdi
    rsi = v15840;

    // 0x1429dc8ab: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14466;

    // 0x1429dc8af: sub rdi, rax
    rdi = t433;

    // 0x1429dc8bc: add rdx, rdi
    rdx = t434;

    // 0x1429dc8bf: add rdx, qword ptr [rbp - 0x88]
    rdx = t435;

    // 0x1429dc8c6: imul rdx, r9
    rdx = t436;

    // 0x1429dc8ca: sub rdi, rdx
    rdi = t437;

    // 0x1429dc8d7: add rsi, rdi
    rsi = t438;

    // 0x1429dc8da: add rdi, r11
    rdi = t439;

    // 0x1429dc8dd: imul rsi, r10
    rsi = t440;

    // 0x1429dc8e1: mov r11, r10
    r11 = v15676;

    // 0x1429dc8e4: sub rdi, rsi
    rdi = t441;

    // 0x1429dc8e7: mov r10, rdi
    r10 = v15927;

    // 0x1429dc8f4: add rdi, r10
    rdi = t442;

    // 0x1429dc8f7: add rdx, rax
    rdx = t443;

    // 0x1429dc8fa: add rdx, rsi
    rdx = t444;

    // 0x1429dc907: add rax, rdx
    rax = t445;

    // 0x1429dc90a: mov rsi, rbx
    rsi = v15685;

    // 0x1429dc911: add rax, rdi
    rax = v15965;

    // 0x1429dc926: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13508;

    // 0x1429dc930: add rax, r15
    rax = t446;

    // 0x1429dc945: mov r8, qword ptr [rbp - 0x90]
    r8 = v14318;

    // 0x1429dc94c: imul rax, r8
    rax = t447;

    // 0x1429dc95a: imul r8, rdx
    r8 = t448;

    // 0x1429dc95e: or rsi, r11
    rsi = v15925;

    // 0x1429dc961: or rsi, r9
    rsi = t449;

    // 0x1429dc96e: add rdx, r8
    rdx = t450;

    // 0x1429dc971: imul rsi, rdx
    rsi = t451;

    // 0x1429dc975: sub r8, rsi
    r8 = t452;

    // 0x1429dc982: add rdx, r8
    rdx = t453;

    // 0x1429dc985: imul rdx, r13
    rdx = t454;

    // 0x1429dc989: add rax, rdi
    rax = t455;

    // 0x1429dc98c: add rax, rsi
    rax = t456;

    // 0x1429dc98f: add rax, rdx
    rax = t457;

    // 0x1429dc99c: add rdx, rax
    rdx = t458;

    // 0x1429dc99f: add rdx, rcx
    rdx = t459;

    // 0x1429dc9a9: pop rbp
    rbp = v12121;

    // 0x140466def: mov rsp, r12
    rsp = v12939;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15716;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15741;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15774;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15809;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15844;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140466dff: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t474;
    *(uint8_t*)0x7fff001fee96 = t475;
    *(uint8_t*)0x7fff001fee95 = t476;
    *(uint8_t*)0x7fff001fee94 = t477;
    *(uint8_t*)0x7fff001fee93 = t478;
    *(uint8_t*)0x7fff001fee92 = t479;
    *(uint8_t*)0x7fff001fee91 = t480;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t481;
    *(uint8_t*)0x7fff001feece = t482;
    *(uint8_t*)0x7fff001feecd = t483;
    *(uint8_t*)0x7fff001feecc = t484;
    *(uint8_t*)0x7fff001feecb = t485;
    *(uint8_t*)0x7fff001feeca = t486;
    *(uint8_t*)0x7fff001feec9 = t487;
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
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t502;
    *(uint8_t*)0x7fff001fef3e = t503;
    *(uint8_t*)0x7fff001fef3d = t504;
    *(uint8_t*)0x7fff001fef3c = t505;
    *(uint8_t*)0x7fff001fef3b = t506;
    *(uint8_t*)0x7fff001fef3a = t507;
    *(uint8_t*)0x7fff001fef39 = t508;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t509;
    *(uint8_t*)0x7fff001fef46 = t510;
    *(uint8_t*)0x7fff001fef45 = t511;
    *(uint8_t*)0x7fff001fef44 = t512;
    *(uint8_t*)0x7fff001fef43 = t513;
    *(uint8_t*)0x7fff001fef42 = t514;
    *(uint8_t*)0x7fff001fef41 = t515;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t516;
    *(uint8_t*)0x7fff001fef66 = t517;
    *(uint8_t*)0x7fff001fef65 = t518;
    *(uint8_t*)0x7fff001fef64 = t519;
    *(uint8_t*)0x7fff001fef63 = t520;
    *(uint8_t*)0x7fff001fef62 = t521;
    *(uint8_t*)0x7fff001fef61 = t522;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140440662: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411af084: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411af095: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c07187: push rbp
    *(uint8_t*)0x7fff001fee37 = t516;
    *(uint8_t*)0x7fff001fee36 = t517;
    *(uint8_t*)0x7fff001fee35 = t518;
    *(uint8_t*)0x7fff001fee34 = t519;
    *(uint8_t*)0x7fff001fee33 = t520;
    *(uint8_t*)0x7fff001fee32 = t521;
    *(uint8_t*)0x7fff001fee31 = t522;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c07192: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x142c071a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2803;

    // 0x142c071ad: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v2816;

    // 0x142c071bc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x142c071d9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2945a3127080b4af;

    // 0x142c071df: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v2868;

    // 0x142c071f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2945a3127080b4b0;

    // 0x142c071fa: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2898;

    // 0x142c07312: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0731f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3225;

    // 0x142c0734e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2ad73b6ee72f57d;

    // 0x142c07354: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3296;

    // 0x142c07368: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2ad73b6ee72f57e;

    // 0x142c07401: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2940;

    // 0x142c07424: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3453;

    // 0x142c07476: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c07483: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3648;

    // 0x142c074ab: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3326;

    // 0x142c074b6: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3737;

    // 0x142c074ef: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3786;

    // 0x142c07572: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3939;

    // 0x142c075a0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3999;

    // 0x142c075ce: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4059;

    // 0x142c075fc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4119;

    // 0x142c0762a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4179;

    // 0x142c07658: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4239;

    // 0x142c07717: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t544;
    *(uint8_t*)0x7fff001fed36 = t545;
    *(uint8_t*)0x7fff001fed35 = t546;
    *(uint8_t*)0x7fff001fed34 = t547;
    *(uint8_t*)0x7fff001fed33 = t548;
    *(uint8_t*)0x7fff001fed32 = t549;
    *(uint8_t*)0x7fff001fed31 = t550;
    *(uint64_t*)0x7fff001fed30 = v4266;

    // 0x142c07780: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4586;

    // 0x142c0778b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v4599;

    // 0x142c07796: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t558;
    *(uint8_t*)0x7fff001fed66 = t559;
    *(uint8_t*)0x7fff001fed65 = t560;
    *(uint8_t*)0x7fff001fed64 = t561;
    *(uint8_t*)0x7fff001fed63 = t562;
    *(uint8_t*)0x7fff001fed62 = t563;
    *(uint8_t*)0x7fff001fed61 = t564;
    *(uint64_t*)0x7fff001fed60 = v4612;

    // 0x142c077a8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t565;
    *(uint8_t*)0x7fff001fedb6 = t566;
    *(uint8_t*)0x7fff001fedb5 = t567;
    *(uint8_t*)0x7fff001fedb4 = t568;
    *(uint8_t*)0x7fff001fedb3 = t569;
    *(uint8_t*)0x7fff001fedb2 = t570;
    *(uint8_t*)0x7fff001fedb1 = t571;
    *(uint64_t*)0x7fff001fedb0 = v4627;

    // 0x142c077b3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t572;
    *(uint8_t*)0x7fff001fee1e = t573;
    *(uint8_t*)0x7fff001fee1d = t574;
    *(uint8_t*)0x7fff001fee1c = t575;
    *(uint8_t*)0x7fff001fee1b = t576;
    *(uint8_t*)0x7fff001fee1a = t577;
    *(uint8_t*)0x7fff001fee19 = t578;
    *(uint64_t*)0x7fff001fee18 = v4640;

    // 0x142c077be: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t579;
    *(uint8_t*)0x7fff001fed46 = t580;
    *(uint8_t*)0x7fff001fed45 = t581;
    *(uint8_t*)0x7fff001fed44 = t582;
    *(uint8_t*)0x7fff001fed43 = t583;
    *(uint8_t*)0x7fff001fed42 = t584;
    *(uint8_t*)0x7fff001fed41 = t585;
    *(uint64_t*)0x7fff001fed40 = v4653;

    // 0x142c077cc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t586;
    *(uint8_t*)0x7fff001fed4e = t587;
    *(uint8_t*)0x7fff001fed4d = t588;
    *(uint8_t*)0x7fff001fed4c = t589;
    *(uint8_t*)0x7fff001fed4b = t590;
    *(uint8_t*)0x7fff001fed4a = t591;
    *(uint8_t*)0x7fff001fed49 = t592;
    *(uint64_t*)0x7fff001fed48 = v4666;

    // 0x142c077da: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t593;
    *(uint8_t*)0x7fff001fed3e = t594;
    *(uint8_t*)0x7fff001fed3d = t595;
    *(uint8_t*)0x7fff001fed3c = t596;
    *(uint8_t*)0x7fff001fed3b = t597;
    *(uint8_t*)0x7fff001fed3a = t598;
    *(uint8_t*)0x7fff001fed39 = t599;
    *(uint64_t*)0x7fff001fed38 = v4679;

    // 0x142c077ef: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x1b;
    *(uint8_t*)0x7fff001fed09 = 0x5c;
    *(uint64_t*)0x7fff001fed08 = v3878;

    // 0x142c0780a: cmp r11, rax
    *(bytes<0>*)<sym> = t600;

    // 0x142c07837: and r10d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x142c07848: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4807;

    // 0x142c07855: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4827;

    // 0x142c07878: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t602;
    *(uint8_t*)0x7fff001fedae = t603;
    *(uint8_t*)0x7fff001fedad = t604;
    *(uint8_t*)0x7fff001fedac = t605;
    *(uint8_t*)0x7fff001fedab = t606;
    *(uint8_t*)0x7fff001fedaa = t607;
    *(uint8_t*)0x7fff001feda9 = t608;
    *(uint64_t*)0x7fff001feda8 = v4867;

    // 0x142c07932: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4900;

    // 0x142c0798c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5184;

    // 0x142c079c5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5262;

    // 0x142c07af1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5620;

    // 0x142c07b10: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5655;

    // 0x142c07b29: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5672;

    // 0x142c07b42: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5689;

    // 0x142c07b58: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5706;

    // 0x142c07b6e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5723;

    // 0x142c07b84: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5740;

    // 0x142c07bbd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t609;
    *(uint8_t*)0x7fff001fedde = t610;
    *(uint8_t*)0x7fff001feddd = t611;
    *(uint8_t*)0x7fff001feddc = t612;
    *(uint8_t*)0x7fff001feddb = t613;
    *(uint8_t*)0x7fff001fedda = t614;
    *(uint8_t*)0x7fff001fedd9 = t615;
    *(uint64_t*)0x7fff001fedd8 = v5808;

    // 0x142c07c06: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5904;

    // 0x142c07c1c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5942;

    // 0x142c07c57: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v5924;

    // 0x142c07c5e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t616;
    *(uint8_t*)0x7fff001fedce = t617;
    *(uint8_t*)0x7fff001fedcd = t618;
    *(uint8_t*)0x7fff001fedcc = t619;
    *(uint8_t*)0x7fff001fedcb = t620;
    *(uint8_t*)0x7fff001fedca = t621;
    *(uint8_t*)0x7fff001fedc9 = t622;
    *(uint64_t*)0x7fff001fedc8 = v6063;

    // 0x142c07c62: lea ecx, [r11 + 0x78]
    *(bytes<0>*)<sym> = t623;

    // 0x142c07c66: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t624;

    // 0x142c07c75: cmp ecx, 0x78
    *(bytes<0>*)<sym> = t625;

    // 0x142c07c7b: add eax, edx
    *(bytes<0>*)<sym> = t626;

    // 0x142c07c8b: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t627;

    // 0x142c07ca5: movzx ecx, dl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x142c07ce3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6228;

    // 0x142c07cf4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6248;

    // 0x142c07d09: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t630;
    *(uint8_t*)0x7fff001fed8e = t631;
    *(uint8_t*)0x7fff001fed8d = t632;
    *(uint8_t*)0x7fff001fed8c = t633;
    *(uint8_t*)0x7fff001fed8b = t634;
    *(uint8_t*)0x7fff001fed8a = t635;
    *(uint8_t*)0x7fff001fed89 = t636;
    *(uint64_t*)0x7fff001fed88 = v6202;

    // 0x142c07d83: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t637;
    *(uint8_t*)0x7fff001fee16 = t638;
    *(uint8_t*)0x7fff001fee15 = t639;
    *(uint8_t*)0x7fff001fee14 = t640;
    *(uint8_t*)0x7fff001fee13 = t641;
    *(uint8_t*)0x7fff001fee12 = t642;
    *(uint8_t*)0x7fff001fee11 = t643;
    *(uint64_t*)0x7fff001fee10 = v6424;

    // 0x142c07d87: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t637;
    *(uint8_t*)0x7fff001fee46 = t638;
    *(uint8_t*)0x7fff001fee45 = t639;
    *(uint8_t*)0x7fff001fee44 = t640;
    *(uint8_t*)0x7fff001fee43 = t641;
    *(uint8_t*)0x7fff001fee42 = t642;
    *(uint8_t*)0x7fff001fee41 = t643;
    *(uint64_t*)0x7fff001fee40 = v6424;

    // 0x142c07d8a: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
    *(uint64_t*)0x7fff001fee48 = v6404;

    // 0x142c07dc6: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v6515;

    // 0x142c07dd9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v6546;

    // 0x142c07e99: mov qword ptr [rbx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v6780;

    // 0x142c07eb2: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t665;
    *(uint8_t*)0x7fff001fee96 = t666;
    *(uint8_t*)0x7fff001fee95 = t667;
    *(uint8_t*)0x7fff001fee94 = t668;
    *(uint8_t*)0x7fff001fee93 = t669;
    *(uint8_t*)0x7fff001fee92 = t670;
    *(uint8_t*)0x7fff001fee91 = t671;
    *(uint64_t*)0x7fff001fee90 = v6815;

    // 0x142c07ec0: mov qword ptr [rbx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t672;
    *(uint8_t*)0x7fff001feece = t673;
    *(uint8_t*)0x7fff001feecd = t674;
    *(uint8_t*)0x7fff001feecc = t675;
    *(uint8_t*)0x7fff001feecb = t676;
    *(uint8_t*)0x7fff001feeca = t677;
    *(uint8_t*)0x7fff001feec9 = t678;
    *(uint64_t*)0x7fff001feec8 = v6844;

    // 0x142c07ec7: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v6686;

    // 0x142c07ece: mov qword ptr [rbx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v6722;

    // 0x142c07eed: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t686;
    *(uint8_t*)0x7fff001fef96 = t687;
    *(uint8_t*)0x7fff001fef95 = t688;
    *(uint8_t*)0x7fff001fef94 = t689;
    *(uint8_t*)0x7fff001fef93 = t690;
    *(uint8_t*)0x7fff001fef92 = t691;
    *(uint8_t*)0x7fff001fef91 = t692;
    *(uint64_t*)0x7fff001fef90 = v6901;

    // 0x142c07efa: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t693;
    *(uint8_t*)0x7fff001fef9e = t694;
    *(uint8_t*)0x7fff001fef9d = t695;
    *(uint8_t*)0x7fff001fef9c = t696;
    *(uint8_t*)0x7fff001fef9b = t697;
    *(uint8_t*)0x7fff001fef9a = t698;
    *(uint8_t*)0x7fff001fef99 = t699;
    *(uint64_t*)0x7fff001fef98 = v6928;

    // 0x142c07f3b: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t700;
    *(uint8_t*)0x7fff001fefb6 = t701;
    *(uint8_t*)0x7fff001fefb5 = t702;
    *(uint8_t*)0x7fff001fefb4 = t703;
    *(uint8_t*)0x7fff001fefb3 = t704;
    *(uint8_t*)0x7fff001fefb2 = t705;
    *(uint8_t*)0x7fff001fefb1 = t706;
    *(uint64_t*)0x7fff001fefb0 = v7017;

    // 0x142c07fb3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7156;

    // 0x142c07fe9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7211;

    // 0x142c0800c: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t707;
    *(uint8_t*)0x7fff001fefee = t708;
    *(uint8_t*)0x7fff001fefed = t709;
    *(uint8_t*)0x7fff001fefec = t710;
    *(uint8_t*)0x7fff001fefeb = t711;
    *(uint8_t*)0x7fff001fefea = t712;
    *(uint8_t*)0x7fff001fefe9 = t713;
    *(uint64_t*)0x7fff001fefe8 = v7242;

    // 0x142c07187: push rbp
    *(uint8_t*)0x7fff001fee37 = t714;
    *(uint8_t*)0x7fff001fee36 = t715;
    *(uint8_t*)0x7fff001fee35 = t716;
    *(uint8_t*)0x7fff001fee34 = t717;
    *(uint8_t*)0x7fff001fee33 = t718;
    *(uint8_t*)0x7fff001fee32 = t719;
    *(uint8_t*)0x7fff001fee31 = t720;
    *(uint64_t*)0x7fff001fee30 = v7443;

    // 0x142c07192: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v6947;

    // 0x142c071a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7481;

    // 0x142c071ad: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7494;

    // 0x142c071bc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7507;

    // 0x142c071d9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7a456f9b501ef95;

    // 0x142c071df: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7546;

    // 0x142c071f3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7a456f9b501ef96;

    // 0x142c071fa: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7576;

    // 0x142c07312: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0731f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7903;

    // 0x142c0734e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb10c279e32f43063;

    // 0x142c07354: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7974;

    // 0x142c07368: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb10c279e32f43064;

    // 0x142c07401: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7618;

    // 0x142c07424: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v8131;

    // 0x142c07476: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c07483: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8326;

    // 0x142c074ab: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v8004;

    // 0x142c074b6: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v8415;

    // 0x142c074ef: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v8464;

    // 0x142c07572: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8617;

    // 0x142c075a0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8677;

    // 0x142c075ce: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8737;

    // 0x142c075fc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8797;

    // 0x142c0762a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8857;

    // 0x142c07658: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8917;

    // 0x142c07717: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t721;
    *(uint8_t*)0x7fff001fed36 = t722;
    *(uint8_t*)0x7fff001fed35 = t723;
    *(uint8_t*)0x7fff001fed34 = t724;
    *(uint8_t*)0x7fff001fed33 = t725;
    *(uint8_t*)0x7fff001fed32 = t726;
    *(uint8_t*)0x7fff001fed31 = t727;
    *(uint64_t*)0x7fff001fed30 = v8944;

    // 0x142c07780: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t728;
    *(uint8_t*)0x7fff001fed56 = t729;
    *(uint8_t*)0x7fff001fed55 = t730;
    *(uint8_t*)0x7fff001fed54 = t731;
    *(uint8_t*)0x7fff001fed53 = t732;
    *(uint8_t*)0x7fff001fed52 = t733;
    *(uint8_t*)0x7fff001fed51 = t734;
    *(uint64_t*)0x7fff001fed50 = v9264;

    // 0x142c0778b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t735;
    *(uint8_t*)0x7fff001fed6e = t736;
    *(uint8_t*)0x7fff001fed6d = t737;
    *(uint8_t*)0x7fff001fed6c = t738;
    *(uint8_t*)0x7fff001fed6b = t739;
    *(uint8_t*)0x7fff001fed6a = t740;
    *(uint8_t*)0x7fff001fed69 = t741;
    *(uint64_t*)0x7fff001fed68 = v9277;

    // 0x142c07796: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t742;
    *(uint8_t*)0x7fff001fed66 = t743;
    *(uint8_t*)0x7fff001fed65 = t744;
    *(uint8_t*)0x7fff001fed64 = t745;
    *(uint8_t*)0x7fff001fed63 = t746;
    *(uint8_t*)0x7fff001fed62 = t747;
    *(uint8_t*)0x7fff001fed61 = t748;
    *(uint64_t*)0x7fff001fed60 = v9290;

    // 0x142c077a8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t749;
    *(uint8_t*)0x7fff001fedb6 = t750;
    *(uint8_t*)0x7fff001fedb5 = t751;
    *(uint8_t*)0x7fff001fedb4 = t752;
    *(uint8_t*)0x7fff001fedb3 = t753;
    *(uint8_t*)0x7fff001fedb2 = t754;
    *(uint8_t*)0x7fff001fedb1 = t755;
    *(uint64_t*)0x7fff001fedb0 = v9305;

    // 0x142c077b3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t756;
    *(uint8_t*)0x7fff001fee1e = t757;
    *(uint8_t*)0x7fff001fee1d = t758;
    *(uint8_t*)0x7fff001fee1c = t759;
    *(uint8_t*)0x7fff001fee1b = t760;
    *(uint8_t*)0x7fff001fee1a = t761;
    *(uint8_t*)0x7fff001fee19 = t762;
    *(uint64_t*)0x7fff001fee18 = v9318;

    // 0x142c077be: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t763;
    *(uint8_t*)0x7fff001fed46 = t764;
    *(uint8_t*)0x7fff001fed45 = t765;
    *(uint8_t*)0x7fff001fed44 = t766;
    *(uint8_t*)0x7fff001fed43 = t767;
    *(uint8_t*)0x7fff001fed42 = t768;
    *(uint8_t*)0x7fff001fed41 = t769;
    *(uint64_t*)0x7fff001fed40 = v9331;

    // 0x142c077cc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t770;
    *(uint8_t*)0x7fff001fed4e = t771;
    *(uint8_t*)0x7fff001fed4d = t772;
    *(uint8_t*)0x7fff001fed4c = t773;
    *(uint8_t*)0x7fff001fed4b = t774;
    *(uint8_t*)0x7fff001fed4a = t775;
    *(uint8_t*)0x7fff001fed49 = t776;
    *(uint64_t*)0x7fff001fed48 = v9344;

    // 0x142c077da: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t777;
    *(uint8_t*)0x7fff001fed3e = t778;
    *(uint8_t*)0x7fff001fed3d = t779;
    *(uint8_t*)0x7fff001fed3c = t780;
    *(uint8_t*)0x7fff001fed3b = t781;
    *(uint8_t*)0x7fff001fed3a = t782;
    *(uint8_t*)0x7fff001fed39 = t783;
    *(uint64_t*)0x7fff001fed38 = v9357;

    // 0x142c077ef: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001ff040 = v8556;

    // 0x142c0780a: cmp r11, rax
    *(bytes<0>*)<sym> = t784;

    // 0x142c07837: and r10d, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x142c07848: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0xa1;
    *(uint8_t*)0x7fff001fed5d = 0xe1;
    *(uint8_t*)0x7fff001fed5c = 0x6f;
    *(uint8_t*)0x7fff001fed5b = 0xc9;
    *(uint8_t*)0x7fff001fed5a = 0x57;
    *(uint8_t*)0x7fff001fed59 = 0xe9;
    *(uint64_t*)0x7fff001fed58 = v9485;

    // 0x142c07855: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9505;

    // 0x142c07878: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t786;
    *(uint8_t*)0x7fff001fedae = t787;
    *(uint8_t*)0x7fff001fedad = t788;
    *(uint8_t*)0x7fff001fedac = t789;
    *(uint8_t*)0x7fff001fedab = t790;
    *(uint8_t*)0x7fff001fedaa = t791;
    *(uint8_t*)0x7fff001feda9 = t792;
    *(uint64_t*)0x7fff001feda8 = v9545;

    // 0x142c07932: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v9578;

    // 0x142c0798c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9862;

    // 0x142c079c5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9940;

    // 0x142c07af1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10298;

    // 0x142c07b10: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10333;

    // 0x142c07b29: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10350;

    // 0x142c07b42: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10367;

    // 0x142c07b58: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10384;

    // 0x142c07b6e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10401;

    // 0x142c07b84: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10418;

    // 0x142c07bbd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t793;
    *(uint8_t*)0x7fff001fedde = t794;
    *(uint8_t*)0x7fff001feddd = t795;
    *(uint8_t*)0x7fff001feddc = t796;
    *(uint8_t*)0x7fff001feddb = t797;
    *(uint8_t*)0x7fff001fedda = t798;
    *(uint8_t*)0x7fff001fedd9 = t799;
    *(uint64_t*)0x7fff001fedd8 = v10486;

    // 0x142c07c06: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v10582;

    // 0x142c07c1c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x58;
    *(uint8_t*)0x7fff001fedc6 = 0x6b;
    *(uint8_t*)0x7fff001fedc5 = 0xc3;
    *(uint8_t*)0x7fff001fedc4 = 0xd8;
    *(uint8_t*)0x7fff001fedc3 = 0xd8;
    *(uint8_t*)0x7fff001fedc2 = 0x56;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v10620;

    // 0x142c07c57: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10602;

    // 0x142c07c5e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t800;
    *(uint8_t*)0x7fff001fedce = t801;
    *(uint8_t*)0x7fff001fedcd = t802;
    *(uint8_t*)0x7fff001fedcc = t803;
    *(uint8_t*)0x7fff001fedcb = t804;
    *(uint8_t*)0x7fff001fedca = t805;
    *(uint8_t*)0x7fff001fedc9 = t806;
    *(uint64_t*)0x7fff001fedc8 = v10741;

    // 0x142c07c62: lea ecx, [r11 + 0x78]
    *(bytes<0>*)<sym> = t807;

    // 0x142c07c66: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t808;

    // 0x142c07c75: cmp ecx, 0x78
    *(bytes<0>*)<sym> = t809;

    // 0x142c07c7b: add eax, edx
    *(bytes<0>*)<sym> = t810;

    // 0x142c07c8b: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t811;

    // 0x142c07ca5: movzx ecx, dl
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x142c07ce3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10906;

    // 0x142c07cf4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x16;
    *(uint8_t*)0x7fff001fed86 = 0x97;
    *(uint8_t*)0x7fff001fed85 = 0x4f;
    *(uint8_t*)0x7fff001fed84 = 0x6;
    *(uint8_t*)0x7fff001fed83 = 0x48;
    *(uint8_t*)0x7fff001fed82 = 0x11;
    *(uint8_t*)0x7fff001fed81 = 0x3f;
    *(uint64_t*)0x7fff001fed80 = v10926;

    // 0x142c07d09: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t814;
    *(uint8_t*)0x7fff001fed8e = t815;
    *(uint8_t*)0x7fff001fed8d = t816;
    *(uint8_t*)0x7fff001fed8c = t817;
    *(uint8_t*)0x7fff001fed8b = t818;
    *(uint8_t*)0x7fff001fed8a = t819;
    *(uint8_t*)0x7fff001fed89 = t820;
    *(uint64_t*)0x7fff001fed88 = v10880;

    // 0x142c07d83: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t821;
    *(uint8_t*)0x7fff001fee16 = t822;
    *(uint8_t*)0x7fff001fee15 = t823;
    *(uint8_t*)0x7fff001fee14 = t824;
    *(uint8_t*)0x7fff001fee13 = t825;
    *(uint8_t*)0x7fff001fee12 = t826;
    *(uint8_t*)0x7fff001fee11 = t827;
    *(uint64_t*)0x7fff001fee10 = v11102;

    // 0x142c07d87: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t821;
    *(uint8_t*)0x7fff001fee46 = t822;
    *(uint8_t*)0x7fff001fee45 = t823;
    *(uint8_t*)0x7fff001fee44 = t824;
    *(uint8_t*)0x7fff001fee43 = t825;
    *(uint8_t*)0x7fff001fee42 = t826;
    *(uint8_t*)0x7fff001fee41 = t827;
    *(uint64_t*)0x7fff001fee40 = v11102;

    // 0x142c07d8a: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t828;
    *(uint8_t*)0x7fff001fee4e = t829;
    *(uint8_t*)0x7fff001fee4d = t830;
    *(uint8_t*)0x7fff001fee4c = t831;
    *(uint8_t*)0x7fff001fee4b = t832;
    *(uint8_t*)0x7fff001fee4a = t833;
    *(uint8_t*)0x7fff001fee49 = t834;
    *(uint64_t*)0x7fff001fee48 = v11082;

    // 0x142c07dc6: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t835;
    *(uint8_t*)0x7fff001fee76 = t836;
    *(uint8_t*)0x7fff001fee75 = t837;
    *(uint8_t*)0x7fff001fee74 = t838;
    *(uint8_t*)0x7fff001fee73 = t839;
    *(uint8_t*)0x7fff001fee72 = t840;
    *(uint8_t*)0x7fff001fee71 = t841;
    *(uint64_t*)0x7fff001fee70 = v11193;

    // 0x142c07dd9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t842;
    *(uint8_t*)0x7fff001fee1e = t843;
    *(uint8_t*)0x7fff001fee1d = t844;
    *(uint8_t*)0x7fff001fee1c = t845;
    *(uint8_t*)0x7fff001fee1b = t846;
    *(uint8_t*)0x7fff001fee1a = t847;
    *(uint8_t*)0x7fff001fee19 = t848;
    *(uint64_t*)0x7fff001fee18 = v11224;

    // 0x142c07e99: mov qword ptr [rbx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v11458;

    // 0x142c07eb2: mov qword ptr [rbx + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v11493;

    // 0x142c07ec0: mov qword ptr [rbx + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v11522;

    // 0x142c07ec7: mov qword ptr [rbx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t849;
    *(uint8_t*)0x7fff001fef2e = t850;
    *(uint8_t*)0x7fff001fef2d = t851;
    *(uint8_t*)0x7fff001fef2c = t852;
    *(uint8_t*)0x7fff001fef2b = t853;
    *(uint8_t*)0x7fff001fef2a = t854;
    *(uint8_t*)0x7fff001fef29 = t855;
    *(uint64_t*)0x7fff001fef28 = v11364;

    // 0x142c07ece: mov qword ptr [rbx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v11400;

    // 0x142c07eed: mov qword ptr [rbx + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11579;

    // 0x142c07efa: mov qword ptr [rbx + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v11606;

    // 0x142c07f3b: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t856;
    *(uint8_t*)0x7fff001fefb6 = t857;
    *(uint8_t*)0x7fff001fefb5 = t858;
    *(uint8_t*)0x7fff001fefb4 = t859;
    *(uint8_t*)0x7fff001fefb3 = t860;
    *(uint8_t*)0x7fff001fefb2 = t861;
    *(uint8_t*)0x7fff001fefb1 = t862;
    *(uint64_t*)0x7fff001fefb0 = v11695;

    // 0x142c07fb3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11834;

    // 0x142c07fe9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11889;

    // 0x142c0800c: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t863;
    *(uint8_t*)0x7fff001fefee = t864;
    *(uint8_t*)0x7fff001fefed = t865;
    *(uint8_t*)0x7fff001fefec = t866;
    *(uint8_t*)0x7fff001fefeb = t867;
    *(uint8_t*)0x7fff001fefea = t868;
    *(uint8_t*)0x7fff001fefe9 = t869;
    *(uint64_t*)0x7fff001fefe8 = v11920;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12125;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v11704;
    *(uint8_t*)0x7fff001ff02e = v11705;
    *(uint8_t*)0x7fff001ff02d = v11706;
    *(uint8_t*)0x7fff001ff02c = v11707;
    *(uint8_t*)0x7fff001ff02b = v11708;
    *(uint8_t*)0x7fff001ff02a = v11709;
    *(uint8_t*)0x7fff001ff029 = v11710;
    *(uint128_t*)0x7fff001ff028 = v12211;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v12362;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t872;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v12423;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t873;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v11553;
    *(uint8_t*)0x7fff001fefae = v11554;
    *(uint8_t*)0x7fff001fefad = v11555;
    *(uint8_t*)0x7fff001fefac = v11556;
    *(uint8_t*)0x7fff001fefab = v11557;
    *(uint8_t*)0x7fff001fefaa = v11558;
    *(uint8_t*)0x7fff001fefa9 = v11559;
    *(uint128_t*)0x7fff001fefa8 = v12454;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t874;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v11542;
    *(uint8_t*)0x7fff001fefa6 = v11543;
    *(uint8_t*)0x7fff001fefa5 = v11544;
    *(uint8_t*)0x7fff001fefa4 = v11545;
    *(uint8_t*)0x7fff001fefa3 = v11546;
    *(uint8_t*)0x7fff001fefa2 = v11547;
    *(uint8_t*)0x7fff001fefa1 = v11548;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v12485;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t875;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v11202;
    *(uint8_t*)0x7fff001feeee = v11203;
    *(uint8_t*)0x7fff001feeed = v11204;
    *(uint8_t*)0x7fff001feeec = v11205;
    *(uint8_t*)0x7fff001feeeb = v11206;
    *(uint8_t*)0x7fff001feeea = v11207;
    *(uint8_t*)0x7fff001feee9 = v11208;
    *(uint128_t*)0x7fff001feee8 = v12816;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t876;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v11133;
    *(uint8_t*)0x7fff001feec6 = v11134;
    *(uint8_t*)0x7fff001feec5 = v11135;
    *(uint8_t*)0x7fff001feec4 = v11136;
    *(uint8_t*)0x7fff001feec3 = v11137;
    *(uint8_t*)0x7fff001feec2 = v11138;
    *(uint8_t*)0x7fff001feec1 = v11139;
    *(uint8_t*)0x7fff001feebf = v11122;
    *(uint8_t*)0x7fff001feebe = v11123;
    *(uint8_t*)0x7fff001feebd = v11124;
    *(uint8_t*)0x7fff001feebc = v11125;
    *(uint8_t*)0x7fff001feebb = v11126;
    *(uint8_t*)0x7fff001feeba = v11127;
    *(uint8_t*)0x7fff001feeb9 = v11128;
    *(uint128_t*)0x7fff001feeb8 = v12907;

    // 0x14133fe7f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t877;
    *(uint8_t*)0x7fff001feebe = t878;
    *(uint8_t*)0x7fff001feebd = t879;
    *(uint8_t*)0x7fff001feebc = t880;
    *(uint8_t*)0x7fff001feebb = t881;
    *(uint8_t*)0x7fff001feeba = t882;
    *(uint8_t*)0x7fff001feeb9 = t883;
    *(uint64_t*)0x7fff001feeb8 = v12962;

    // 0x14133fe90: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t884;
    *(uint8_t*)0x7fff001ff05e = t885;
    *(uint8_t*)0x7fff001ff05d = t886;
    *(uint8_t*)0x7fff001ff05c = t887;
    *(uint8_t*)0x7fff001ff05b = t888;
    *(uint8_t*)0x7fff001ff05a = t889;
    *(uint8_t*)0x7fff001ff059 = t890;
    *(uint64_t*)0x7fff001ff058 = v12983;

    // 0x1429dbf93: push rbp
    *(uint8_t*)0x7fff001feea7 = t891;
    *(uint8_t*)0x7fff001feea6 = t892;
    *(uint8_t*)0x7fff001feea5 = t893;
    *(uint8_t*)0x7fff001feea4 = t894;
    *(uint8_t*)0x7fff001feea3 = t895;
    *(uint8_t*)0x7fff001feea2 = t896;
    *(uint8_t*)0x7fff001feea1 = t897;
    *(uint64_t*)0x7fff001feea0 = v12121;

    // 0x1429dc0c6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429dc0e0: cmp r14, rcx
    *(bytes<0>*)<sym> = t898;

    // 0x1429dc0e9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee80 = v13393;

    // 0x1429dc0f9: cmp r14, rcx
    *(bytes<0>*)<sym> = t899;

    // 0x1429dc0ff: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee98 = t900;

    // 0x1429dc10e: cmp r14, rcx
    *(bytes<0>*)<sym> = t901;

    // 0x1429dc114: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13451;

    // 0x1429dc125: mov ecx, edx
    *(bytes<0>*)<sym> = t902;

    // 0x1429dc12a: movzx ecx, cl
    *(bytes<0>*)<sym> = t903;
    *(bytes<0>*)<sym> = t904;

    // 0x1429dc13f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v13508;

    // 0x1429dc157: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee8f = t905;
    *(uint8_t*)0x7fff001fee8e = t906;
    *(uint8_t*)0x7fff001fee8d = t907;
    *(uint8_t*)0x7fff001fee8c = t908;
    *(uint8_t*)0x7fff001fee8b = t909;
    *(uint8_t*)0x7fff001fee8a = t910;
    *(uint8_t*)0x7fff001fee89 = t911;
    *(uint64_t*)0x7fff001fee88 = v13539;

    // 0x1429dc178: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee97 = t912;
    *(uint8_t*)0x7fff001fee96 = t913;
    *(uint8_t*)0x7fff001fee95 = t914;
    *(uint8_t*)0x7fff001fee94 = t915;
    *(uint8_t*)0x7fff001fee93 = t916;
    *(uint8_t*)0x7fff001fee92 = t917;
    *(uint8_t*)0x7fff001fee91 = t918;
    *(uint64_t*)0x7fff001fee90 = v13577;

    // 0x1429dc230: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fedf7 = t919;
    *(uint8_t*)0x7fff001fedf6 = t920;
    *(uint8_t*)0x7fff001fedf5 = t921;
    *(uint8_t*)0x7fff001fedf4 = t922;
    *(uint8_t*)0x7fff001fedf3 = t923;
    *(uint8_t*)0x7fff001fedf2 = t924;
    *(uint8_t*)0x7fff001fedf1 = t925;
    *(uint64_t*)0x7fff001fedf0 = v13529;

    // 0x1429dc263: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fee0f = t926;
    *(uint8_t*)0x7fff001fee0e = t927;
    *(uint8_t*)0x7fff001fee0d = t928;
    *(uint8_t*)0x7fff001fee0c = t929;
    *(uint8_t*)0x7fff001fee0b = t930;
    *(uint8_t*)0x7fff001fee0a = t931;
    *(uint8_t*)0x7fff001fee09 = t932;
    *(uint64_t*)0x7fff001fee08 = v13848;

    // 0x1429dc27f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fee07 = t933;
    *(uint8_t*)0x7fff001fee06 = t934;
    *(uint8_t*)0x7fff001fee05 = t935;
    *(uint8_t*)0x7fff001fee04 = t936;
    *(uint8_t*)0x7fff001fee03 = t937;
    *(uint8_t*)0x7fff001fee02 = t938;
    *(uint8_t*)0x7fff001fee01 = t939;
    *(uint64_t*)0x7fff001fee00 = v13878;

    // 0x1429dc28b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedff = t940;
    *(uint8_t*)0x7fff001fedfe = t941;
    *(uint8_t*)0x7fff001fedfd = t942;
    *(uint8_t*)0x7fff001fedfc = t943;
    *(uint8_t*)0x7fff001fedfb = t944;
    *(uint8_t*)0x7fff001fedfa = t945;
    *(uint8_t*)0x7fff001fedf9 = t946;
    *(uint64_t*)0x7fff001fedf8 = v13897;

    // 0x1429dc2e6: cmp r9, rax
    *(bytes<0>*)<sym> = t947;

    // 0x1429dc2ed: and r13d, ebx
    *(bytes<0>*)<sym> = t948;

    // 0x1429dc36e: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v14037;

    // 0x1429dc3e6: mov ecx, edi
    *(bytes<0>*)<sym> = t949;

    // 0x1429dc3e8: mov ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t900;

    // 0x1429dc3eb: and ecx, ebx
    *(bytes<0>*)<sym> = t950;

    // 0x1429dc3ed: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee17 = t951;
    *(uint8_t*)0x7fff001fee16 = t952;
    *(uint8_t*)0x7fff001fee15 = t953;
    *(uint8_t*)0x7fff001fee14 = t954;
    *(uint8_t*)0x7fff001fee13 = t955;
    *(uint8_t*)0x7fff001fee12 = t956;
    *(uint8_t*)0x7fff001fee11 = t957;
    *(uint64_t*)0x7fff001fee10 = v14318;

    // 0x1429dc43f: and r8d, ebx
    *(bytes<0>*)<sym> = t958;

    // 0x1429dc445: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fee37 = t959;
    *(uint8_t*)0x7fff001fee36 = t960;
    *(uint8_t*)0x7fff001fee35 = t961;
    *(uint8_t*)0x7fff001fee34 = t962;
    *(uint8_t*)0x7fff001fee33 = t963;
    *(uint8_t*)0x7fff001fee32 = t964;
    *(uint8_t*)0x7fff001fee31 = t965;
    *(uint64_t*)0x7fff001fee30 = v14417;

    // 0x1429dc453: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee1f = 0xe5;
    *(uint8_t*)0x7fff001fee1e = 0x4b;
    *(uint8_t*)0x7fff001fee1d = 0x7a;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0xc7;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0x85;
    *(uint64_t*)0x7fff001fee18 = v14448;

    // 0x1429dc45e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee27 = t966;
    *(uint8_t*)0x7fff001fee26 = t967;
    *(uint8_t*)0x7fff001fee25 = t968;
    *(uint8_t*)0x7fff001fee24 = t969;
    *(uint8_t*)0x7fff001fee23 = t970;
    *(uint8_t*)0x7fff001fee22 = t971;
    *(uint8_t*)0x7fff001fee21 = t972;
    *(uint64_t*)0x7fff001fee20 = v14466;

    // 0x1429dc465: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee2f = t973;
    *(uint8_t*)0x7fff001fee2e = t974;
    *(uint8_t*)0x7fff001fee2d = t975;
    *(uint8_t*)0x7fff001fee2c = t976;
    *(uint8_t*)0x7fff001fee2b = t977;
    *(uint8_t*)0x7fff001fee2a = t978;
    *(uint8_t*)0x7fff001fee29 = t979;
    *(uint64_t*)0x7fff001fee28 = v14479;

    // 0x1429dc46c: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee9f = t980;
    *(uint8_t*)0x7fff001fee9e = t981;
    *(uint8_t*)0x7fff001fee9d = t982;
    *(uint8_t*)0x7fff001fee9c = t983;
    *(uint8_t*)0x7fff001fee9b = t984;
    *(uint8_t*)0x7fff001fee9a = t985;
    *(uint8_t*)0x7fff001fee99 = t986;
    *(uint64_t*)0x7fff001fee98 = v14498;

    // 0x1429dc56f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fee6f = t987;
    *(uint8_t*)0x7fff001fee6e = t988;
    *(uint8_t*)0x7fff001fee6d = t989;
    *(uint8_t*)0x7fff001fee6c = t990;
    *(uint8_t*)0x7fff001fee6b = t991;
    *(uint8_t*)0x7fff001fee6a = t992;
    *(uint8_t*)0x7fff001fee69 = t993;
    *(uint64_t*)0x7fff001fee68 = v14798;

    // 0x1429dc573: mov edx, edi
    *(bytes<0>*)<sym> = t949;

    // 0x1429dc575: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee7f = t994;
    *(uint8_t*)0x7fff001fee7e = t995;
    *(uint8_t*)0x7fff001fee7d = t996;
    *(uint8_t*)0x7fff001fee7c = t997;
    *(uint8_t*)0x7fff001fee7b = t998;
    *(uint8_t*)0x7fff001fee7a = t999;
    *(uint8_t*)0x7fff001fee79 = t1000;
    *(uint64_t*)0x7fff001fee78 = v14309;

    // 0x1429dc597: movzx edx, dl
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x1429dc59a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fee3f = t1003;
    *(uint8_t*)0x7fff001fee3e = t1004;
    *(uint8_t*)0x7fff001fee3d = t1005;
    *(uint8_t*)0x7fff001fee3c = t1006;
    *(uint8_t*)0x7fff001fee3b = t1007;
    *(uint8_t*)0x7fff001fee3a = t1008;
    *(uint8_t*)0x7fff001fee39 = t1009;
    *(uint64_t*)0x7fff001fee38 = v14860;

    // 0x1429dc5d1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14933;

    // 0x1429dc5e2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee9f = t1010;
    *(uint8_t*)0x7fff001fee9e = t1011;
    *(uint8_t*)0x7fff001fee9d = t1012;
    *(uint8_t*)0x7fff001fee9c = t1013;
    *(uint8_t*)0x7fff001fee9b = t1014;
    *(uint8_t*)0x7fff001fee9a = t1015;
    *(uint8_t*)0x7fff001fee99 = t1016;
    *(uint64_t*)0x7fff001fee98 = v14856;

    // 0x1429dc609: cmp rdi, rax
    *(bytes<0>*)<sym> = t1017;

    // 0x1429dc60f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v15029;

    // 0x1429dc641: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v15084;

    // 0x1429dc64d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee67 = t1018;
    *(uint8_t*)0x7fff001fee66 = t1019;
    *(uint8_t*)0x7fff001fee65 = t1020;
    *(uint8_t*)0x7fff001fee64 = t1021;
    *(uint8_t*)0x7fff001fee63 = t1022;
    *(uint8_t*)0x7fff001fee62 = t1023;
    *(uint8_t*)0x7fff001fee61 = t1024;
    *(uint64_t*)0x7fff001fee60 = v15097;

    // 0x1429dc659: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee57 = t1025;
    *(uint8_t*)0x7fff001fee56 = t1026;
    *(uint8_t*)0x7fff001fee55 = t1027;
    *(uint8_t*)0x7fff001fee54 = t1028;
    *(uint8_t*)0x7fff001fee53 = t1029;
    *(uint8_t*)0x7fff001fee52 = t1030;
    *(uint8_t*)0x7fff001fee51 = t1031;
    *(uint64_t*)0x7fff001fee50 = v15110;

    // 0x1429dc665: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v15123;

    // 0x1429dc67b: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fedd7 = t1032;
    *(uint8_t*)0x7fff001fedd6 = t1033;
    *(uint8_t*)0x7fff001fedd5 = t1034;
    *(uint8_t*)0x7fff001fedd4 = t1035;
    *(uint8_t*)0x7fff001fedd3 = t1036;
    *(uint8_t*)0x7fff001fedd2 = t1037;
    *(uint8_t*)0x7fff001fedd1 = t1038;
    *(uint64_t*)0x7fff001fedd0 = v15140;

    // 0x1429dc683: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee8f = t1039;
    *(uint8_t*)0x7fff001fee8e = t1040;
    *(uint8_t*)0x7fff001fee8d = t1041;
    *(uint8_t*)0x7fff001fee8c = t1042;
    *(uint8_t*)0x7fff001fee8b = t1043;
    *(uint8_t*)0x7fff001fee8a = t1044;
    *(uint8_t*)0x7fff001fee89 = t1045;
    *(uint64_t*)0x7fff001fee88 = v15153;

    // 0x1429dc759: mov edx, r9d
    *(bytes<0>*)<sym> = t1046;

    // 0x1429dc763: movzx edx, dl
    *(bytes<0>*)<sym> = t1047;
    *(bytes<0>*)<sym> = t1048;

    // 0x1429dc766: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee97 = t1049;
    *(uint8_t*)0x7fff001fee96 = t1050;
    *(uint8_t*)0x7fff001fee95 = t1051;
    *(uint8_t*)0x7fff001fee94 = t1052;
    *(uint8_t*)0x7fff001fee93 = t1053;
    *(uint8_t*)0x7fff001fee92 = t1054;
    *(uint8_t*)0x7fff001fee91 = t1055;
    *(uint64_t*)0x7fff001fee90 = v15419;

    // 0x1429dc7f5: mov edx, r9d
    *(bytes<0>*)<sym> = t1046;

    // 0x1429dc7fa: movzx edx, dl
    *(bytes<0>*)<sym> = t1056;
    *(bytes<0>*)<sym> = t1057;

    // 0x1429dc7fd: and edx, 1
    *(bytes<0>*)<sym> = t1058;

    // 0x1429dc81c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t1059;
    *(uint8_t*)0x7fff001feebe = t1060;
    *(uint8_t*)0x7fff001feebd = t1061;
    *(uint8_t*)0x7fff001feebc = t1062;
    *(uint8_t*)0x7fff001feebb = t1063;
    *(uint8_t*)0x7fff001feeba = t1064;
    *(uint8_t*)0x7fff001feeb9 = t1065;
    *(uint64_t*)0x7fff001feeb8 = v15607;

    // 0x1429dc846: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feec7 = t1066;
    *(uint8_t*)0x7fff001feec6 = t1067;
    *(uint8_t*)0x7fff001feec5 = t1068;
    *(uint8_t*)0x7fff001feec4 = t1069;
    *(uint8_t*)0x7fff001feec3 = t1070;
    *(uint8_t*)0x7fff001feec2 = t1071;
    *(uint8_t*)0x7fff001feec1 = t1072;
    *(uint64_t*)0x7fff001feec0 = v15716;

    // 0x1429dc859: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001feeef = t1073;
    *(uint8_t*)0x7fff001feeee = t1074;
    *(uint8_t*)0x7fff001feeed = t1075;
    *(uint8_t*)0x7fff001feeec = t1076;
    *(uint8_t*)0x7fff001feeeb = t1077;
    *(uint8_t*)0x7fff001feeea = t1078;
    *(uint8_t*)0x7fff001feee9 = t1079;
    *(uint64_t*)0x7fff001feee8 = v15741;

    // 0x1429dc86c: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fefa7 = t1080;
    *(uint8_t*)0x7fff001fefa6 = t1081;
    *(uint8_t*)0x7fff001fefa5 = t1082;
    *(uint8_t*)0x7fff001fefa4 = t1083;
    *(uint8_t*)0x7fff001fefa3 = t1084;
    *(uint8_t*)0x7fff001fefa2 = t1085;
    *(uint8_t*)0x7fff001fefa1 = t1086;
    *(uint64_t*)0x7fff001fefa0 = v15774;

    // 0x1429dc886: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fefbf = t1087;
    *(uint8_t*)0x7fff001fefbe = t1088;
    *(uint8_t*)0x7fff001fefbd = t1089;
    *(uint8_t*)0x7fff001fefbc = t1090;
    *(uint8_t*)0x7fff001fefbb = t1091;
    *(uint8_t*)0x7fff001fefba = t1092;
    *(uint8_t*)0x7fff001fefb9 = t1093;
    *(uint64_t*)0x7fff001fefb8 = v15809;

    // 0x1429dc8a3: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff02f = t1094;
    *(uint8_t*)0x7fff001ff02e = t1095;
    *(uint8_t*)0x7fff001ff02d = t1096;
    *(uint8_t*)0x7fff001ff02c = t1097;
    *(uint8_t*)0x7fff001ff02b = t1098;
    *(uint8_t*)0x7fff001ff02a = t1099;
    *(uint8_t*)0x7fff001ff029 = t1100;
    *(uint64_t*)0x7fff001ff028 = v15844;

    // 0x1429dc914: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = t1101;
    *(uint8_t*)0x7fff001ff056 = t1102;
    *(uint8_t*)0x7fff001ff055 = t1103;
    *(uint8_t*)0x7fff001ff054 = t1104;
    *(uint8_t*)0x7fff001ff053 = t1105;
    *(uint8_t*)0x7fff001ff052 = t1106;
    *(uint8_t*)0x7fff001ff051 = t1107;
    *(uint64_t*)0x7fff001ff050 = v15979;

    // 0x1429dc933: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff05f = t1108;
    *(uint8_t*)0x7fff001ff05e = t1109;
    *(uint8_t*)0x7fff001ff05d = t1110;
    *(uint8_t*)0x7fff001ff05c = t1111;
    *(uint8_t*)0x7fff001ff05b = t1112;
    *(uint8_t*)0x7fff001ff05a = t1113;
    *(uint8_t*)0x7fff001ff059 = t1114;
    *(uint64_t*)0x7fff001ff058 = v16010;

    // 0x140466df2: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x46;
    *(uint8_t*)0x7fff001feeb1 = 0x6d;
    *(uint64_t*)0x7fff001feeb0 = 0x140466df7;
```
