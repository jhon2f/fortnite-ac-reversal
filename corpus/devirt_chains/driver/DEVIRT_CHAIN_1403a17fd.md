# Devirtualized pseudocode — chain driver_1403a17fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a17fd` |
| seed | `0xa4a994815338530f` |
| insns_emulated | `2870` |
| expected_insns | `771` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403aa5c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2518 |
| raw mem_writes | 3217 |
| stmts after lifting | 5735 |
| constant-only writes before fold | 3543 |
| constant-only writes after fold  | 3543 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 2818 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xff51afd7ed558ccd
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2805)
    t2 = (v2851 + v2805)
    t3 = (v2928 - v2805)
    t4 = (v2921 + v2930)
    t5 = (v2938 - v2851)
    t6 = (v2954 + v2946)
    t7 = (v2855 + v2964)
    t8 = (v3049 + v2930)
    t9 = (v3069 - v2851)
   t10 = (v3077 - v2964)
   t11 = (v3106 + v3087)
   t12 = (v4450 ^ v4448)
   t13 = (v4452 * v4448)
   t14 = (v4463 >> 0x3c)
   t15 = (v4472 >> 0x20)
   t16 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t17 = (v4490 ^ v4488)
   t18 = (v4492 * v4488)
   t19 = (v4503 >> 0x3c)
   t20 = (v4512 >> 0x20)
   t21 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t22 = (v4481 ^ v4459)
   t23 = (v4528 * v4448)
   t24 = (v4521 ^ v4499)
   t25 = (v4539 * v4488)
   t26 = (v4535 ^ v4546)
   t27 = (v4557 ^ v4550)
   t28 = (v4568 ^ v4566)
   t29 = (v4570 * v4566)
   t30 = (v4581 >> 0x3c)
   t31 = (v4590 >> 0x20)
   t32 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t33 = (v4599 ^ v4577)
   t34 = (v4606 * v4566)
   t35 = (v4613 ^ v4546)
   t36 = (v4624 ^ v4617)
   t37 = (v4626 | v4559)
   t38 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
   t39 = (v4689 ^ v4687)
   t40 = (v4691 * v4687)
   t41 = (v4702 >> 0x3c)
   t42 = (v4711 >> 0x20)
   t43 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t44 = (v4720 ^ v4698)
   t45 = (v4727 * v4687)
   t46 = concat(0x0, (0x1 & ((v4683 == 1) ? 0x1 : 0x0)))
   t47 = (v4734 ^ v4546)
   t48 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4774)
   t50 = (v3715 ^ v4777)
   t51 = (v4779 * v4777)
   t52 = (v4790 >> 0x3c)
   t53 = (v4799 >> 0x20)
   t54 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t55 = zext<?>(v4815)
   t56 = (v4808 ^ v4786)
   t57 = (v4834 * v4777)
   t58 = (v4841 ^ v4546)
   t59 = (v4871 - v4863)
   t60 = (v4881 + v4873)
   t61 = (v4883 * v4816)
   t62 = (v4891 + v4863)
   t63 = (v4905 ^ v4903)
   t64 = (v4907 * v4903)
   t65 = (v4918 >> 0x3c)
   t66 = (v4927 >> 0x20)
   t67 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t68 = (v4936 ^ v4914)
   t69 = (v4952 ^ v4950)
   t70 = (v4954 * v4950)
   t71 = (v4965 >> 0x3c)
   t72 = (v4974 >> 0x20)
   t73 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t74 = (v4943 * v4903)
   t75 = (v4983 ^ v4961)
   t76 = (v4994 * v4950)
   t77 = (v5001 ^ v4990)
   t78 = (v5014 ^ v5012)
   t79 = (v5016 * v5012)
   t80 = (v5027 >> 0x3c)
   t81 = (v5036 >> 0x20)
   t82 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t83 = (v5052 ^ v5005)
   t84 = (v5045 ^ v5023)
   t85 = (v5061 * v5012)
   t86 = (v5068 ^ v4990)
   t87 = (v5079 ^ v5072)
   t88 = (v5097 - v4895)
   t89 = (v5081 | v5054)
   t90 = concat(extract<63:8>(v5124), ((v5129 == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v5124), (((v5129 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v5153 ^ v5140)
   t93 = (v5155 * v5140)
   t94 = (v5166 >> 0x3c)
   t95 = (v5175 >> 0x20)
   t96 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t97 = (v5184 ^ v5162)
   t98 = (v5191 * v5140)
   t99 = (v5198 ^ v4990)
  t100 = concat(0x0, ((v5224 == 1) ? 0x1 : 0x0))
  t101 = (v3730 ^ v5230)
  t102 = (v5232 * v5230)
  t103 = (v5243 >> 0x3c)
  t104 = (v5252 >> 0x20)
  t105 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t106 = zext<?>(v5269)
  t107 = zext<?>(v5272)
  t108 = (v5261 ^ v5239)
  t109 = (v5293 * v5230)
  t110 = (v5300 ^ v4990)
  t111 = (v5304 - v4895)
  t112 = (v5311 - v5120)
  t113 = (v5327 + v5319)
  t114 = (v5341 ^ v5337)
  t115 = (v5343 * v5337)
  t116 = (v5354 >> 0x3c)
  t117 = (v5363 >> 0x20)
  t118 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t119 = (v5381 ^ v5379)
  t120 = (v5383 * v5379)
  t121 = (v5394 >> 0x3c)
  t122 = (v5403 >> 0x20)
  t123 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
  t124 = (v5372 ^ v5350)
  t125 = (v5419 * v5337)
  t126 = (v5412 ^ v5390)
  t127 = (v5430 * v5379)
  t128 = (v5437 ^ v5426)
  t129 = (v5448 ^ v5441)
  t130 = (v5459 ^ v5457)
  t131 = (v5461 * v5457)
  t132 = (v5472 >> 0x3c)
  t133 = (v5481 >> 0x20)
  t134 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t135 = (v5490 ^ v5468)
  t136 = (v5497 * v5457)
  t137 = (v5504 ^ v5426)
  t138 = (v5515 ^ v5508)
  t139 = (v5526 ^ v5524)
  t140 = (v5530 * v5524)
  t141 = (v5541 >> 0x3c)
  t142 = (v5550 >> 0x20)
  t143 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t144 = (v5517 | v5450)
  t145 = (v5559 ^ v5537)
  t146 = (v5573 * v5524)
  t147 = (v5580 ^ v5426)
  t148 = (v5591 ^ v5584)
  t149 = (v5329 * v5280)
  t150 = (v5120 + v5600)
  t151 = (v5615 + v4895)
  t152 = (v5625 - v5617)
  t153 = (v5593 | v5566)
  t154 = concat(0x0, ((v5646 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5652)
  t156 = (v5662 ^ v5660)
  t157 = (v5664 * v5660)
  t158 = (v5675 >> 0x3c)
  t159 = (v5684 >> 0x20)
  t160 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
  t161 = (v5693 ^ v5671)
  t162 = (v5700 * v5660)
  t163 = (v5707 ^ v5426)
  t164 = (v5711 - v4895)
  t165 = (v5718 - v5120)
  t166 = (v5726 - v5600)
  t167 = (v5734 - v5637)
  t168 = (v5750 + v5742)
  t169 = (v5617 + v5760)
  t170 = (v5762 + v5637)
  t171 = (v5778 + v5770)
  t172 = (v5752 * v5653)
  t173 = (v5780 + v5788)
  t174 = (v5865 - v5863)
  t175 = (v5824 ^ v3730)
  t176 = (v5875 - v5863)
  t177 = (v5917 * v5867)
  t178 = (v5882 - v5921)
  t179 = (v5867 - v5921)
  t180 = (v5921 + v5863)
  t181 = (v5941 + v5949)
  t182 = (v5933 - v5949)
  t183 = (v5961 * v5653)
  t184 = (v5982 + v5953)
  t185 = (v5635 | v5969)
  t186 = (v6043 | v6045)
  t187 = (v6096 | v6041)
  t188 = (v6103 | v6034)
  t189 = (v6123 | v6130)
  t190 = (v6026 * v6132)
  t191 = (v6178 - v5863)
  t192 = (v6171 * v6180)
  t193 = (v6188 + v5863)
  t194 = (v6204 * v6132)
  t195 = (v5919 | v6110)
  t196 = (v6246 * v6235)
  t197 = (v6254 + v6244)
  t198 = (v6281 * v6132)
  t199 = (v6316 * v6132)
  t200 = (v6370 * v6047)
  t201 = (v6074 + v4845)
  t202 = (v6401 - v6092)
  t203 = (v6417 + v6409)
  t204 = (v6419 * v4816)
  t205 = (v6441 + v6427)
  t206 = (v6130 | v5107)
  t207 = (v6494 * v6047)
  t208 = (v6502 * v6047)
  t209 = (v6514 + v6510)
  t210 = (v6516 * v6487)
  t211 = (v6510 - v6524)
  t212 = (v6538 + v6536)
  t213 = (v6540 * v6034)
  t214 = (v6496 + v3586)
  t215 = (v6552 + v6524)
  t216 = (v6560 + v6548)
  t217 = (v6576 + v6568)
  t218 = (v6578 + v5792)
  t219 = (v6772 * v6770)
  t220 = (v6778 >> 0x20)
  t221 = (v6787 >> 0x3c)
  t222 = (v6796 >> (zext<64>(extract<7:0>(v6789)) & 0x3f))
  t223 = (v7620 - v7584)
  t224 = (v7707 - v7584)
  t225 = (v7700 + v7709)
  t226 = (v7733 + v7725)
  t227 = (v7828 + v7709)
  t228 = (v7885 + v7866)
  t229 = (v9229 ^ v9227)
  t230 = (v9231 * v9227)
  t231 = (v9242 >> 0x3c)
  t232 = (v9251 >> 0x20)
  t233 = (v9253 >> (zext<64>(extract<7:0>(v9244)) & 0x3f))
  t234 = (v9269 ^ v9267)
  t235 = (v9271 * v9267)
  t236 = (v9282 >> 0x3c)
  t237 = (v9291 >> 0x20)
  t238 = (v9293 >> (zext<64>(extract<7:0>(v9284)) & 0x3f))
  t239 = (v9260 ^ v9238)
  t240 = (v9307 * v9227)
  t241 = (v9300 ^ v9278)
  t242 = (v9318 * v9267)
  t243 = (v9314 ^ v9325)
  t244 = (v9336 ^ v9329)
  t245 = (v9347 ^ v9345)
  t246 = (v9349 * v9345)
  t247 = (v9360 >> 0x3c)
  t248 = (v9369 >> 0x20)
  t249 = (v9371 >> (zext<64>(extract<7:0>(v9362)) & 0x3f))
  t250 = (v9378 ^ v9356)
  t251 = (v9385 * v9345)
  t252 = (v9392 ^ v9325)
  t253 = (v9403 ^ v9396)
  t254 = (v9405 | v9338)
  t255 = concat(0x0, ((v9462 == 1) ? 0x1 : 0x0))
  t256 = (v9468 ^ v9466)
  t257 = (v9470 * v9466)
  t258 = (v9481 >> 0x3c)
  t259 = (v9490 >> 0x20)
  t260 = (v9492 >> (zext<64>(extract<7:0>(v9483)) & 0x3f))
  t261 = (v9499 ^ v9477)
  t262 = (v9506 * v9466)
  t263 = (v9513 ^ v9325)
  t264 = concat(0x0, ((v9546 == 1) ? 0x1 : 0x0))
  t265 = (v8494 ^ v9554)
  t266 = (v9556 * v9554)
  t267 = (v9567 >> 0x3c)
  t268 = (v9576 >> 0x20)
  t269 = (v9578 >> (zext<64>(extract<7:0>(v9569)) & 0x3f))
  t270 = (v9585 ^ v9563)
  t271 = (v9610 * v9554)
  t272 = (v9617 ^ v9325)
  t273 = (v9657 + v9649)
  t274 = (v9681 ^ v9679)
  t275 = (v9683 * v9679)
  t276 = (v9694 >> 0x3c)
  t277 = (v9703 >> 0x20)
  t278 = (v9705 >> (zext<64>(extract<7:0>(v9696)) & 0x3f))
  t279 = (v9712 ^ v9690)
  t280 = (v9728 ^ v9726)
  t281 = (v9730 * v9726)
  t282 = (v9741 >> 0x3c)
  t283 = (v9750 >> 0x20)
  t284 = (v9752 >> (zext<64>(extract<7:0>(v9743)) & 0x3f))
  t285 = (v9719 * v9679)
  t286 = (v9759 ^ v9737)
  t287 = (v9770 * v9726)
  t288 = (v9777 ^ v9766)
  t289 = (v9790 ^ v9788)
  t290 = (v9792 * v9788)
  t291 = (v9803 >> 0x3c)
  t292 = (v9812 >> 0x20)
  t293 = (v9814 >> (zext<64>(extract<7:0>(v9805)) & 0x3f))
  t294 = (v9828 ^ v9781)
  t295 = (v9821 ^ v9799)
  t296 = (v9837 * v9788)
  t297 = (v9844 ^ v9766)
  t298 = (v9855 ^ v9848)
  t299 = (v9857 | v9830)
  t300 = concat(extract<63:8>(v9900), ((v9905 == 1) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v9900), 0x0)
  t302 = (v9929 ^ v9916)
  t303 = (v9931 * v9916)
  t304 = (v9942 >> 0x3c)
  t305 = (v9951 >> 0x20)
  t306 = (v9953 >> (zext<64>(extract<7:0>(v9944)) & 0x3f))
  t307 = (v9960 ^ v9938)
  t308 = (v9967 * v9916)
  t309 = (v9974 ^ v9766)
  t310 = concat(0x0, ((v10000 == 1) ? 0x1 : 0x0))
  t311 = (v8509 ^ v10006)
  t312 = (v10008 * v10006)
  t313 = (v10019 >> 0x3c)
  t314 = (v10028 >> 0x20)
  t315 = (v10030 >> (zext<64>(extract<7:0>(v10021)) & 0x3f))
  t316 = (v10037 ^ v10015)
  t317 = (v10066 * v10006)
  t318 = (v10073 ^ v9766)
  t319 = (v10100 + v10092)
  t320 = (v10114 ^ v10110)
  t321 = (v10116 * v10110)
  t322 = (v10127 >> 0x3c)
  t323 = (v10136 >> 0x20)
  t324 = (v10138 >> (zext<64>(extract<7:0>(v10129)) & 0x3f))
  t325 = (v10154 ^ v10152)
  t326 = (v10156 * v10152)
  t327 = (v10167 >> 0x3c)
  t328 = (v10176 >> 0x20)
  t329 = (v10178 >> (zext<64>(extract<7:0>(v10169)) & 0x3f))
  t330 = (v10145 ^ v10123)
  t331 = (v10192 * v10110)
  t332 = (v10185 ^ v10163)
  t333 = (v10203 * v10152)
  t334 = (v10210 ^ v10199)
  t335 = (v10221 ^ v10214)
  t336 = (v10232 ^ v10230)
  t337 = (v10234 * v10230)
  t338 = (v10245 >> 0x3c)
  t339 = (v10254 >> 0x20)
  t340 = (v10256 >> (zext<64>(extract<7:0>(v10247)) & 0x3f))
  t341 = (v10263 ^ v10241)
  t342 = (v10270 * v10230)
  t343 = (v10277 ^ v10199)
  t344 = (v10288 ^ v10281)
  t345 = (v10299 ^ v10297)
  t346 = (v10303 * v10297)
  t347 = (v10314 >> 0x3c)
  t348 = (v10323 >> 0x20)
  t349 = (v10325 >> (zext<64>(extract<7:0>(v10316)) & 0x3f))
  t350 = (v10290 | v10223)
  t351 = (v10332 ^ v10310)
  t352 = (v10346 * v10297)
  t353 = (v10353 ^ v10199)
  t354 = (v10364 ^ v10357)
  t355 = (v10366 | v10339)
  t356 = concat(0x0, ((v10419 == 1) ? 0x1 : 0x0))
  t357 = (v10434 ^ v10432)
  t358 = (v10436 * v10432)
  t359 = (v10447 >> 0x3c)
  t360 = (v10456 >> 0x20)
  t361 = (v10458 >> (zext<64>(extract<7:0>(v10449)) & 0x3f))
  t362 = (v10465 ^ v10443)
  t363 = (v10472 * v10432)
  t364 = (v10479 ^ v10199)
  t365 = (v10522 + v10514)
  t366 = (v10637 - v10635)
  t367 = (v10596 ^ v8509)
  t368 = (v10647 - v10635)
  t369 = (v10654 - v10693)
  t370 = (v10639 - v10693)
  t371 = (v10693 + v10635)
  t372 = (v10950 - v10635)
  t373 = (v10960 + v10635)
  t374 = (v10846 + v9621)
  t375 = (v11189 + v11181)
  t376 = zext<?>(v11466)
  t377 = zext<?>(v11617)
  t378 = zext<?>(v11678)
  t379 = zext<?>(v11709)
  t380 = zext<?>(v11740)
  t381 = zext<?>(v12071)
  t382 = zext<?>(v12162)
  t383 = -(v16242)
  t384 = (v16295 - v16302)
  t385 = -(v16302)
  t386 = (v16378 & v16242)
  t387 = (v16380 + v16380)
  t388 = (v16242 + v16395)
  t389 = (v16397 - v16387)
  t390 = (v16399 & v16409)
  t391 = (v16418 >> 0x29)
  t392 = (v16427 >> 0x28)
  t393 = zext<?>(v16436)
  t394 = zext<?>(v16452)
  t395 = (v16401 & v16409)
  t396 = zext<?>(v16476)
  t397 = zext<?>(v16502)
  t398 = (v16503 << 0x29)
  t399 = (v16511 | v16461)
  t400 = (v16525 - v16527)
  t401 = -(v16527)
  t402 = (v16829 >> 0x7)
  t403 = (v16838 & v16831)
  t404 = zext<?>(v16847)
  t405 = zext<?>(v16850)
  t406 = zext<?>(v16858)
  t407 = (v16859 | v16840)
  t408 = (v16873 << 0x28)
  t409 = zext<?>(v16882)
  t410 = (v16883 << 0x21)
  t411 = (v16890 | v16875)
  t412 = (v16904 & v16897)
  t413 = (v16913 + v16897)
  t414 = (v16897 & v16913)
  t415 = (v16915 - v16924)
  t416 = (v16926 & v16936)
  t417 = (v16945 >> 0x29)
  t418 = (v16866 >> 0x1)
  t419 = zext<?>(v16961)
  t420 = zext<?>(v16964)
  t421 = zext<?>(v16980)
  t422 = (v16928 & v16936)
  t423 = zext<?>(v17004)
  t424 = (v17005 << 0x29)
  t425 = (v17013 | v16989)
  t426 = concat(extract<63:8>(v16906), 0xe8)
  t427 = concat(extract<63:8>(v16913), 0x1)
  t428 = concat(extract<63:8>(v16906), 0xe9)
  t429 = concat(extract<63:8>(v16965), 0x1)
  t430 = -(v17020)
  t431 = (v17100 + v17020)
  t432 = (v17177 - v17215)
  t433 = (v17217 + v17208)
  t434 = -(v17215)
  t435 = -(v16518)
  t436 = (v17455 + v16518)
  t437 = -(v17469)
  t438 = (v17481 + v17469)
  t439 = (v17506 - v17504)
  t440 = concat(extract<63:8>(v16518), 0xe8)
  t441 = concat(extract<63:8>(v16518), 0xe9)
  t442 = concat(extract<63:8>(v17493), 0x1)
  t443 = (v17688 + v17504)
  t444 = extract<63:56>(v2048)
  t445 = extract<55:48>(v2048)
  t446 = extract<47:40>(v2048)
  t447 = extract<39:32>(v2048)
  t448 = extract<31:24>(v2048)
  t449 = extract<23:16>(v2048)
  t450 = extract<15:8>(v2048)
  t451 = extract<63:56>(v2050)
  t452 = extract<55:48>(v2050)
  t453 = extract<47:40>(v2050)
  t454 = extract<39:32>(v2050)
  t455 = extract<31:24>(v2050)
  t456 = extract<23:16>(v2050)
  t457 = extract<15:8>(v2050)
  t458 = extract<63:56>(v2054)
  t459 = extract<55:48>(v2054)
  t460 = extract<47:40>(v2054)
  t461 = extract<39:32>(v2054)
  t462 = extract<31:24>(v2054)
  t463 = extract<23:16>(v2054)
  t464 = extract<15:8>(v2054)
  t465 = extract<63:56>(v2058)
  t466 = extract<55:48>(v2058)
  t467 = extract<47:40>(v2058)
  t468 = extract<39:32>(v2058)
  t469 = extract<31:24>(v2058)
  t470 = extract<23:16>(v2058)
  t471 = extract<15:8>(v2058)
  t472 = extract<63:56>(v2056)
  t473 = extract<55:48>(v2056)
  t474 = extract<47:40>(v2056)
  t475 = extract<39:32>(v2056)
  t476 = extract<31:24>(v2056)
  t477 = extract<23:16>(v2056)
  t478 = extract<15:8>(v2056)
  t479 = extract<63:56>(v2051)
  t480 = extract<55:48>(v2051)
  t481 = extract<47:40>(v2051)
  t482 = extract<39:32>(v2051)
  t483 = extract<31:24>(v2051)
  t484 = extract<23:16>(v2051)
  t485 = extract<15:8>(v2051)
  t486 = extract<63:56>(v2053)
  t487 = extract<55:48>(v2053)
  t488 = extract<47:40>(v2053)
  t489 = extract<39:32>(v2053)
  t490 = extract<31:24>(v2053)
  t491 = extract<23:16>(v2053)
  t492 = extract<15:8>(v2053)
  t493 = extract<63:56>(v2055)
  t494 = extract<55:48>(v2055)
  t495 = extract<47:40>(v2055)
  t496 = extract<39:32>(v2055)
  t497 = extract<31:24>(v2055)
  t498 = extract<23:16>(v2055)
  t499 = extract<15:8>(v2055)
  t500 = extract<63:56>(v2057)
  t501 = extract<55:48>(v2057)
  t502 = extract<47:40>(v2057)
  t503 = extract<39:32>(v2057)
  t504 = extract<31:24>(v2057)
  t505 = extract<23:16>(v2057)
  t506 = extract<15:8>(v2057)
  t507 = extract<63:56>(v2403)
  t508 = extract<55:48>(v2403)
  t509 = extract<47:40>(v2403)
  t510 = extract<39:32>(v2403)
  t511 = extract<31:24>(v2403)
  t512 = extract<23:16>(v2403)
  t513 = extract<15:8>(v2403)
  t514 = extract<63:56>(v2059)
  t515 = extract<55:48>(v2059)
  t516 = extract<47:40>(v2059)
  t517 = extract<39:32>(v2059)
  t518 = extract<31:24>(v2059)
  t519 = extract<23:16>(v2059)
  t520 = extract<15:8>(v2059)
  t521 = extract<63:56>(v2049)
  t522 = extract<55:48>(v2049)
  t523 = extract<47:40>(v2049)
  t524 = extract<39:32>(v2049)
  t525 = extract<31:24>(v2049)
  t526 = extract<23:16>(v2049)
  t527 = extract<15:8>(v2049)
  t528 = extract<63:56>(v2968)
  t529 = extract<55:48>(v2968)
  t530 = extract<47:40>(v2968)
  t531 = extract<39:32>(v2968)
  t532 = extract<31:24>(v2968)
  t533 = extract<23:16>(v2968)
  t534 = extract<15:8>(v2968)
  t535 = extract<63:56>(v3676)
  t536 = extract<55:48>(v3676)
  t537 = extract<47:40>(v3676)
  t538 = extract<39:32>(v3676)
  t539 = extract<31:24>(v3676)
  t540 = extract<23:16>(v3676)
  t541 = extract<15:8>(v3676)
  t542 = extract<63:56>(v3689)
  t543 = extract<55:48>(v3689)
  t544 = extract<47:40>(v3689)
  t545 = extract<39:32>(v3689)
  t546 = extract<31:24>(v3689)
  t547 = extract<23:16>(v3689)
  t548 = extract<15:8>(v3689)
  t549 = extract<63:56>(v3702)
  t550 = extract<55:48>(v3702)
  t551 = extract<47:40>(v3702)
  t552 = extract<39:32>(v3702)
  t553 = extract<31:24>(v3702)
  t554 = extract<23:16>(v3702)
  t555 = extract<15:8>(v3702)
  t556 = extract<63:56>(v3717)
  t557 = extract<55:48>(v3717)
  t558 = extract<47:40>(v3717)
  t559 = extract<39:32>(v3717)
  t560 = extract<31:24>(v3717)
  t561 = extract<23:16>(v3717)
  t562 = extract<15:8>(v3717)
  t563 = extract<63:56>(v3732)
  t564 = extract<55:48>(v3732)
  t565 = extract<47:40>(v3732)
  t566 = extract<39:32>(v3732)
  t567 = extract<31:24>(v3732)
  t568 = extract<23:16>(v3732)
  t569 = extract<15:8>(v3732)
  t570 = (v4745 - v4752)
  t571 = (0x1 & ((v4683 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v4773)
  t573 = (extract<31:0>(v4771) & v4774)
  t574 = extract<63:56>(v4816)
  t575 = extract<55:48>(v4816)
  t576 = extract<47:40>(v4816)
  t577 = extract<39:32>(v4816)
  t578 = extract<31:24>(v4815)
  t579 = extract<23:16>(v4815)
  t580 = extract<15:8>(v4815)
  t581 = extract<63:56>(v4845)
  t582 = extract<55:48>(v4845)
  t583 = extract<47:40>(v4845)
  t584 = extract<39:32>(v4845)
  t585 = extract<31:24>(v4845)
  t586 = extract<23:16>(v4845)
  t587 = extract<15:8>(v4845)
  t588 = extract<63:56>(v3730)
  t589 = extract<55:48>(v3730)
  t590 = extract<47:40>(v3730)
  t591 = extract<39:32>(v3730)
  t592 = extract<31:24>(v3730)
  t593 = extract<23:16>(v3730)
  t594 = extract<15:8>(v3730)
  t595 = (v5202 - v5209)
  t596 = (((v5129 == 1) ? 0x1 : 0x0) & 0x1)
  t597 = zext<?>(v5268)
  t598 = (extract<31:0>(v5228) & v5269)
  t599 = extract<63:56>(v5273)
  t600 = extract<55:48>(v5273)
  t601 = extract<47:40>(v5273)
  t602 = extract<39:32>(v5273)
  t603 = extract<31:24>(v5272)
  t604 = extract<23:16>(v5272)
  t605 = extract<15:8>(v5272)
  t606 = (extract<31:0>(v5650) & 0x1)
  t607 = extract<63:56>(v5792)
  t608 = extract<55:48>(v5792)
  t609 = extract<47:40>(v5792)
  t610 = extract<39:32>(v5792)
  t611 = extract<31:24>(v5792)
  t612 = extract<23:16>(v5792)
  t613 = extract<15:8>(v5792)
  t614 = extract<63:56>(v5653)
  t615 = extract<55:48>(v5653)
  t616 = extract<47:40>(v5653)
  t617 = extract<39:32>(v5653)
  t618 = extract<31:24>(v5652)
  t619 = extract<23:16>(v5652)
  t620 = extract<15:8>(v5652)
  t621 = extract<63:56>(v5800)
  t622 = extract<55:48>(v5800)
  t623 = extract<47:40>(v5800)
  t624 = extract<39:32>(v5800)
  t625 = extract<31:24>(v5800)
  t626 = extract<23:16>(v5800)
  t627 = extract<15:8>(v5800)
  t628 = extract<63:56>(v5994)
  t629 = extract<55:48>(v5994)
  t630 = extract<47:40>(v5994)
  t631 = extract<39:32>(v5994)
  t632 = extract<31:24>(v5994)
  t633 = extract<23:16>(v5994)
  t634 = extract<15:8>(v5994)
  t635 = extract<63:56>(v6034)
  t636 = extract<55:48>(v6034)
  t637 = extract<47:40>(v6034)
  t638 = extract<39:32>(v6034)
  t639 = extract<31:24>(v6034)
  t640 = extract<23:16>(v6034)
  t641 = extract<15:8>(v6034)
  t642 = extract<63:56>(v6143)
  t643 = extract<55:48>(v6143)
  t644 = extract<47:40>(v6143)
  t645 = extract<39:32>(v6143)
  t646 = extract<31:24>(v6143)
  t647 = extract<23:16>(v6143)
  t648 = extract<15:8>(v6143)
  t649 = extract<63:56>(v6216)
  t650 = extract<55:48>(v6216)
  t651 = extract<47:40>(v6216)
  t652 = extract<39:32>(v6216)
  t653 = extract<31:24>(v6216)
  t654 = extract<23:16>(v6216)
  t655 = extract<15:8>(v6216)
  t656 = extract<63:56>(v6258)
  t657 = extract<55:48>(v6258)
  t658 = extract<47:40>(v6258)
  t659 = extract<39:32>(v6258)
  t660 = extract<31:24>(v6258)
  t661 = extract<23:16>(v6258)
  t662 = extract<15:8>(v6258)
  t663 = extract<63:56>(v6293)
  t664 = extract<55:48>(v6293)
  t665 = extract<47:40>(v6293)
  t666 = extract<39:32>(v6293)
  t667 = extract<31:24>(v6293)
  t668 = extract<23:16>(v6293)
  t669 = extract<15:8>(v6293)
  t670 = extract<63:56>(v6328)
  t671 = extract<55:48>(v6328)
  t672 = extract<47:40>(v6328)
  t673 = extract<39:32>(v6328)
  t674 = extract<31:24>(v6328)
  t675 = extract<23:16>(v6328)
  t676 = extract<15:8>(v6328)
  t677 = extract<63:56>(v6192)
  t678 = extract<55:48>(v6192)
  t679 = extract<47:40>(v6192)
  t680 = extract<39:32>(v6192)
  t681 = extract<31:24>(v6192)
  t682 = extract<23:16>(v6192)
  t683 = extract<15:8>(v6192)
  t684 = extract<63:56>(v6382)
  t685 = extract<55:48>(v6382)
  t686 = extract<47:40>(v6382)
  t687 = extract<39:32>(v6382)
  t688 = extract<31:24>(v6382)
  t689 = extract<23:16>(v6382)
  t690 = extract<15:8>(v6382)
  t691 = extract<63:56>(v6449)
  t692 = extract<55:48>(v6449)
  t693 = extract<47:40>(v6449)
  t694 = extract<39:32>(v6449)
  t695 = extract<31:24>(v6449)
  t696 = extract<23:16>(v6449)
  t697 = extract<15:8>(v6449)
  t698 = extract<63:56>(v6658)
  t699 = extract<55:48>(v6658)
  t700 = extract<47:40>(v6658)
  t701 = extract<39:32>(v6658)
  t702 = extract<31:24>(v6658)
  t703 = extract<23:16>(v6658)
  t704 = extract<15:8>(v6658)
  t705 = extract<63:56>(v6634)
  t706 = extract<55:48>(v6634)
  t707 = extract<47:40>(v6634)
  t708 = extract<39:32>(v6634)
  t709 = extract<31:24>(v6634)
  t710 = extract<23:16>(v6634)
  t711 = extract<15:8>(v6634)
  t712 = extract<63:56>(v6642)
  t713 = extract<55:48>(v6642)
  t714 = extract<47:40>(v6642)
  t715 = extract<39:32>(v6642)
  t716 = extract<31:24>(v6642)
  t717 = extract<23:16>(v6642)
  t718 = extract<15:8>(v6642)
  t719 = extract<63:56>(v6674)
  t720 = extract<55:48>(v6674)
  t721 = extract<47:40>(v6674)
  t722 = extract<39:32>(v6674)
  t723 = extract<31:24>(v6674)
  t724 = extract<23:16>(v6674)
  t725 = extract<15:8>(v6674)
  t726 = extract<63:56>(v6672)
  t727 = extract<55:48>(v6672)
  t728 = extract<47:40>(v6672)
  t729 = extract<39:32>(v6672)
  t730 = extract<31:24>(v6672)
  t731 = extract<23:16>(v6672)
  t732 = extract<15:8>(v6672)
  t733 = extract<63:56>(v6789)
  t734 = extract<55:48>(v6789)
  t735 = extract<47:40>(v6789)
  t736 = extract<39:32>(v6789)
  t737 = extract<31:24>(v6789)
  t738 = extract<23:16>(v6789)
  t739 = extract<15:8>(v6789)
  t740 = extract<63:56>(v6774)
  t741 = extract<55:48>(v6774)
  t742 = extract<47:40>(v6774)
  t743 = extract<39:32>(v6774)
  t744 = extract<31:24>(v6774)
  t745 = extract<23:16>(v6774)
  t746 = extract<15:8>(v6774)
  t747 = extract<63:56>(v6831)
  t748 = extract<55:48>(v6831)
  t749 = extract<47:40>(v6831)
  t750 = extract<39:32>(v6831)
  t751 = extract<31:24>(v6831)
  t752 = extract<23:16>(v6831)
  t753 = extract<15:8>(v6831)
  t754 = extract<63:56>(v6828)
  t755 = extract<55:48>(v6828)
  t756 = extract<47:40>(v6828)
  t757 = extract<39:32>(v6828)
  t758 = extract<31:24>(v6828)
  t759 = extract<23:16>(v6828)
  t760 = extract<15:8>(v6828)
  t761 = extract<63:56>(v6822)
  t762 = extract<55:48>(v6822)
  t763 = extract<47:40>(v6822)
  t764 = extract<39:32>(v6822)
  t765 = extract<31:24>(v6822)
  t766 = extract<23:16>(v6822)
  t767 = extract<15:8>(v6822)
  t768 = extract<63:56>(v6652)
  t769 = extract<55:48>(v6652)
  t770 = extract<47:40>(v6652)
  t771 = extract<39:32>(v6652)
  t772 = extract<31:24>(v6652)
  t773 = extract<23:16>(v6652)
  t774 = extract<15:8>(v6652)
  t775 = extract<63:56>(v6656)
  t776 = extract<55:48>(v6656)
  t777 = extract<47:40>(v6656)
  t778 = extract<39:32>(v6656)
  t779 = extract<31:24>(v6656)
  t780 = extract<23:16>(v6656)
  t781 = extract<15:8>(v6656)
  t782 = extract<63:56>(v6834)
  t783 = extract<55:48>(v6834)
  t784 = extract<47:40>(v6834)
  t785 = extract<39:32>(v6834)
  t786 = extract<31:24>(v6834)
  t787 = extract<23:16>(v6834)
  t788 = extract<15:8>(v6834)
  t789 = extract<63:56>(v6664)
  t790 = extract<55:48>(v6664)
  t791 = extract<47:40>(v6664)
  t792 = extract<39:32>(v6664)
  t793 = extract<31:24>(v6664)
  t794 = extract<23:16>(v6664)
  t795 = extract<15:8>(v6664)
  t796 = extract<63:56>(v7182)
  t797 = extract<55:48>(v7182)
  t798 = extract<47:40>(v7182)
  t799 = extract<39:32>(v7182)
  t800 = extract<31:24>(v7182)
  t801 = extract<23:16>(v7182)
  t802 = extract<15:8>(v7182)
  t803 = extract<63:56>(v6825)
  t804 = extract<55:48>(v6825)
  t805 = extract<47:40>(v6825)
  t806 = extract<39:32>(v6825)
  t807 = extract<31:24>(v6825)
  t808 = extract<23:16>(v6825)
  t809 = extract<15:8>(v6825)
  t810 = extract<63:56>(v6678)
  t811 = extract<55:48>(v6678)
  t812 = extract<47:40>(v6678)
  t813 = extract<39:32>(v6678)
  t814 = extract<31:24>(v6678)
  t815 = extract<23:16>(v6678)
  t816 = extract<15:8>(v6678)
  t817 = extract<63:56>(v7747)
  t818 = extract<55:48>(v7747)
  t819 = extract<47:40>(v7747)
  t820 = extract<39:32>(v7747)
  t821 = extract<31:24>(v7747)
  t822 = extract<23:16>(v7747)
  t823 = extract<15:8>(v7747)
  t824 = extract<63:56>(v8455)
  t825 = extract<55:48>(v8455)
  t826 = extract<47:40>(v8455)
  t827 = extract<39:32>(v8455)
  t828 = extract<31:24>(v8455)
  t829 = extract<23:16>(v8455)
  t830 = extract<15:8>(v8455)
  t831 = extract<63:56>(v8468)
  t832 = extract<55:48>(v8468)
  t833 = extract<47:40>(v8468)
  t834 = extract<39:32>(v8468)
  t835 = extract<31:24>(v8468)
  t836 = extract<23:16>(v8468)
  t837 = extract<15:8>(v8468)
  t838 = extract<63:56>(v8481)
  t839 = extract<55:48>(v8481)
  t840 = extract<47:40>(v8481)
  t841 = extract<39:32>(v8481)
  t842 = extract<31:24>(v8481)
  t843 = extract<23:16>(v8481)
  t844 = extract<15:8>(v8481)
  t845 = extract<63:56>(v8496)
  t846 = extract<55:48>(v8496)
  t847 = extract<47:40>(v8496)
  t848 = extract<39:32>(v8496)
  t849 = extract<31:24>(v8496)
  t850 = extract<23:16>(v8496)
  t851 = extract<15:8>(v8496)
  t852 = extract<63:56>(v8511)
  t853 = extract<55:48>(v8511)
  t854 = extract<47:40>(v8511)
  t855 = extract<39:32>(v8511)
  t856 = extract<31:24>(v8511)
  t857 = extract<23:16>(v8511)
  t858 = extract<15:8>(v8511)
  t859 = (v9524 - v9531)
  t860 = extract<63:56>(v9621)
  t861 = extract<55:48>(v9621)
  t862 = extract<47:40>(v9621)
  t863 = extract<39:32>(v9621)
  t864 = extract<31:24>(v9621)
  t865 = extract<23:16>(v9621)
  t866 = extract<15:8>(v9621)
  t867 = extract<63:56>(v8509)
  t868 = extract<55:48>(v8509)
  t869 = extract<47:40>(v8509)
  t870 = extract<39:32>(v8509)
  t871 = extract<31:24>(v8509)
  t872 = extract<23:16>(v8509)
  t873 = extract<15:8>(v8509)
  t874 = (v9978 - v9985)
  t875 = extract<63:56>(v10766)
  t876 = extract<55:48>(v10766)
  t877 = extract<47:40>(v10766)
  t878 = extract<39:32>(v10766)
  t879 = extract<31:24>(v10766)
  t880 = extract<23:16>(v10766)
  t881 = extract<15:8>(v10766)
  t882 = extract<63:56>(v10964)
  t883 = extract<55:48>(v10964)
  t884 = extract<47:40>(v10964)
  t885 = extract<39:32>(v10964)
  t886 = extract<31:24>(v10964)
  t887 = extract<23:16>(v10964)
  t888 = extract<15:8>(v10964)
  t889 = concat(v7423, v7424, v7425, v7426, v7427, v7428, v7429, v7430, v11120, v11121, v11122, v11123, v11124, v11125, v11126, v11127)
  t890 = concat(v7314, v7315, v7316, v7317, v7318, v7319, v7320, v7321, v7303, v7304, v7305, v7306, v7307, v7308, v7309, v7310)
  t891 = concat(v7273, v7274, v7275, v7276, v7277, v7278, v7279, v7280, v7262, v7263, v7264, v7265, v7266, v7267, v7268, v7269)
  t892 = concat(v7251, v7252, v7253, v7254, v7255, v7256, v7257, v7258, v11039, v11040, v11041, v11042, v11043, v11044, v11045, v11046)
  t893 = concat(v7229, v7230, v7231, v7232, v7233, v7234, v7235, v7236, v7210, v7211, v7212, v7213, v7214, v7215, v7216, v7217)
  t894 = concat(v6922, v6923, v6924, v6925, v6926, v6927, v6928, v6929, v6903, v6904, v6905, v6906, v6907, v6908, v6909, v6910)
  t895 = concat(v10782, v10783, v10784, v10785, v10786, v10787, v10788, v10789, v10771, v10772, v10773, v10774, v10775, v10776, v10777, v10778)
  t896 = extract<63:56>(v11376)
  t897 = extract<55:48>(v11376)
  t898 = extract<47:40>(v11376)
  t899 = extract<39:32>(v11376)
  t900 = extract<31:24>(v11376)
  t901 = extract<23:16>(v11376)
  t902 = extract<15:8>(v11376)
  t903 = extract<63:56>(v12312)
  t904 = extract<55:48>(v12312)
  t905 = extract<47:40>(v12312)
  t906 = extract<39:32>(v12312)
  t907 = extract<31:24>(v12312)
  t908 = extract<23:16>(v12312)
  t909 = extract<15:8>(v12312)
  t910 = extract<63:56>(v12480)
  t911 = extract<55:48>(v12480)
  t912 = extract<47:40>(v12480)
  t913 = extract<39:32>(v12480)
  t914 = extract<31:24>(v12480)
  t915 = extract<23:16>(v12480)
  t916 = extract<15:8>(v12480)
  t917 = extract<63:56>(v12521)
  t918 = extract<55:48>(v12521)
  t919 = extract<47:40>(v12521)
  t920 = extract<39:32>(v12521)
  t921 = extract<31:24>(v12521)
  t922 = extract<23:16>(v12521)
  t923 = extract<15:8>(v12521)
  t924 = extract<63:56>(v12547)
  t925 = extract<55:48>(v12547)
  t926 = extract<47:40>(v12547)
  t927 = extract<39:32>(v12547)
  t928 = extract<31:24>(v12547)
  t929 = extract<23:16>(v12547)
  t930 = extract<15:8>(v12547)
  t931 = extract<63:56>(v12586)
  t932 = extract<55:48>(v12586)
  t933 = extract<47:40>(v12586)
  t934 = extract<39:32>(v12586)
  t935 = extract<31:24>(v12586)
  t936 = extract<23:16>(v12586)
  t937 = extract<15:8>(v12586)
  t938 = extract<63:56>(v16359)
  t939 = extract<55:48>(v16359)
  t940 = extract<47:40>(v16359)
  t941 = extract<39:32>(v16359)
  t942 = extract<31:24>(v16359)
  t943 = extract<23:16>(v16359)
  t944 = extract<15:8>(v16359)
  t945 = (extract<31:0>(v16429) & 0x2370f3)
  t946 = (v16411 - v16395)
  t947 = (extract<31:0>(v16420) + zext<?>(v16446))
  t948 = (v16411 - v16461)
  t949 = (v16452 - (v16436 + zext<?>(v16470)))
  t950 = (v16476 + 0x11b879)
  t951 = extract<31:0>(v16827)
  t952 = (v16847 & 0xfff80)
  t953 = (v16850 >> 0x7)
  t954 = (extract<31:0>(v16827) & 0x7f)
  t955 = extract<31:0>(v16947)
  t956 = (v16961 & extract<31:0>(v16954))
  t957 = (v16938 - v16906)
  t958 = ((extract<31:0>(v16947) + extract<31:0>(v16954)) + zext<?>(v16974))
  t959 = (v16938 - v16989)
  t960 = (v16980 - (v16964 + zext<?>(v16998)))
  t961 = extract<63:56>(v17104)
  t962 = extract<55:48>(v17104)
  t963 = extract<47:40>(v17104)
  t964 = extract<39:32>(v17104)
  t965 = extract<31:24>(v17104)
  t966 = extract<23:16>(v17104)
  t967 = extract<15:8>(v17104)
  t968 = extract<63:56>(v17549)
  t969 = extract<55:48>(v17549)
  t970 = extract<47:40>(v17549)
  t971 = extract<39:32>(v17549)
  t972 = extract<31:24>(v17549)
  t973 = extract<23:16>(v17549)
  t974 = extract<15:8>(v17549)
  t975 = extract<63:56>(v16609)
  t976 = extract<55:48>(v16609)
  t977 = extract<47:40>(v16609)
  t978 = extract<39:32>(v16609)
  t979 = extract<31:24>(v16609)
  t980 = extract<23:16>(v16609)
  t981 = extract<15:8>(v16609)
  t982 = extract<63:56>(v17584)
  t983 = extract<55:48>(v17584)
  t984 = extract<47:40>(v17584)
  t985 = extract<39:32>(v17584)
  t986 = extract<31:24>(v17584)
  t987 = extract<23:16>(v17584)
  t988 = extract<15:8>(v17584)
  t989 = extract<63:56>(v17289)
  t990 = extract<55:48>(v17289)
  t991 = extract<47:40>(v17289)
  t992 = extract<39:32>(v17289)
  t993 = extract<31:24>(v17289)
  t994 = extract<23:16>(v17289)
  t995 = extract<15:8>(v17289)
  t996 = extract<63:56>(v17467)
  t997 = extract<55:48>(v17467)
  t998 = extract<47:40>(v17467)
  t999 = extract<39:32>(v17467)
  t1000 = extract<31:24>(v17467)
  t1001 = extract<23:16>(v17467)
  t1002 = extract<15:8>(v17467)
  t1003 = extract<63:56>(v17493)
  t1004 = extract<55:48>(v17493)
  t1005 = extract<47:40>(v17493)
  t1006 = extract<39:32>(v17493)
  t1007 = extract<31:24>(v17493)
  t1008 = extract<23:16>(v17493)
  t1009 = extract<15:8>(v17493)
  t1010 = extract<63:56>(v17692)
  t1011 = extract<55:48>(v17692)
  t1012 = extract<47:40>(v17692)
  t1013 = extract<39:32>(v17692)
  t1014 = extract<31:24>(v17692)
  t1015 = extract<23:16>(v17692)
  t1016 = extract<15:8>(v17692)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429221a5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141782735: mov rbp, rsp
    rbp = v2770;

    // 0x14178273f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14178274b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141782753: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141782778: mov rax, r15
    rax = v2839;

    // 0x14178277b: sub rax, rcx
    rax = t1;

    // 0x14178277e: imul rax, rdx
    rax = v2843;

    // 0x141782782: lea r10, [rax + rcx]
    r10 = t2;

    // 0x1417827b0: mov rdi, rsi
    rdi = v2904;

    // 0x1417827c4: mov rsi, r9
    rsi = v2792;

    // 0x1417827c7: sub rsi, rcx
    rsi = t3;

    // 0x1417827ca: add rdx, rsi
    rdx = t4;

    // 0x1417827cd: sub rdx, rax
    rdx = t5;

    // 0x1417827da: add rcx, rdx
    rcx = t6;

    // 0x1417827dd: imul rcx, rdi
    rcx = v2956;

    // 0x1417827e1: add r10, rcx
    r10 = t7;

    // 0x141782826: mov r10, r8
    r10 = v2807;

    // 0x14178282d: add rdx, rsi
    rdx = t8;

    // 0x141782830: sub rdx, rax
    rdx = t9;

    // 0x141782833: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14178283b: sub rdx, rcx
    rdx = t10;

    // 0x14178284c: add r12, rdx
    r12 = t11;

    // 0x14178284f: mov rdx, rax
    rdx = v3085;

    // 0x141782886: add r9, rcx
    r9 = v3138;

    // 0x141782889: imul r12, rdi
    r12 = v3108;

    // 0x1417828c2: mov rax, r9
    rax = v3157;

    // 0x1417828c9: mov r11, r9
    r11 = v3157;

    // 0x141782910: mov r13, r9
    r13 = v3157;

    // 0x141782983: mov rax, rcx
    rax = v3529;

    // 0x141782996: mov r11, qword ptr [rbp - 0x28]
    r11 = v2904;

    // 0x14178299a: imul rcx, r11
    rcx = v3559;

    // 0x1417829a8: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x1417829af: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1417829b3: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x1417829e4: imul rdx, qword ptr [rbp - 8]
    rdx = v3625;

    // 0x1417829ec: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1417829f3: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x1417829fe: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141782a09: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x141782a14: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141782a1b: mov rdx, qword ptr [r9 + 0x150]
    rdx = v2403;

    // 0x141782a29: mov r13, qword ptr [r9 + 0x158]
    r13 = v2059;

    // 0x141782a30: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x141782a3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2968;

    // 0x141782a53: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x141782a5a: mov rdx, r15
    rdx = v3769;

    // 0x141782a6d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2826;

    // 0x141782a71: imul rsi, r12
    rsi = v3789;

    // 0x141782a9d: mov rdx, r15
    rdx = v3769;

    // 0x141782ab0: imul rsi, r12
    rsi = v3855;

    // 0x141782adc: mov rdx, r15
    rdx = v3769;

    // 0x141782aef: imul rsi, r12
    rsi = v3919;

    // 0x141782b1b: mov rdx, r15
    rdx = v3769;

    // 0x141782b2e: imul rsi, r12
    rsi = v3983;

    // 0x141782b6d: imul rdx, r12
    rdx = v4045;

    // 0x141782b8c: mov rdi, rcx
    rdi = v4075;

    // 0x141782b8f: mov r8, rcx
    r8 = v4075;

    // 0x141782b92: xor rdi, rdx
    rdi = v4077;

    // 0x141782b99: mov rcx, rdi
    rcx = v4090;

    // 0x141782ba0: mov rsi, rdi
    rsi = v4090;

    // 0x141782bb7: mov r9, r8
    r9 = v4081;

    // 0x141782bba: mov r10, r8
    r10 = v4081;

    // 0x141782bbd: xor r9, rdi
    r9 = v4126;

    // 0x141782bc4: mov rcx, r9
    rcx = v4139;

    // 0x141782bcb: mov r8, r9
    r8 = v4139;

    // 0x141782bed: mov r9, r10
    r9 = v4130;

    // 0x141782bf0: mov rbx, r10
    rbx = v4130;

    // 0x141782bf3: xor r9, rdx
    r9 = v4190;

    // 0x141782bfa: mov rcx, r9
    rcx = v4203;

    // 0x141782c01: mov r10, r9
    r10 = v4203;

    // 0x141782c39: mov r9, rbx
    r9 = v4194;

    // 0x141782c43: xor r9, rdx
    r9 = v4269;

    // 0x141782c4a: mov rcx, r9
    rcx = v4291;

    // 0x141782c51: mov r10, r9
    r10 = v4291;

    // 0x141782c84: mov r9, rbx
    r9 = v4194;

    // 0x141782c87: xor r9, r8
    r9 = v4363;

    // 0x141782c8e: mov rcx, r9
    rcx = v4374;

    // 0x141782c95: mov r10, r9
    r10 = v4374;

    // 0x141782cc4: mov rbx, rcx
    rbx = v4442;

    // 0x141782cd1: mov r8, rax
    r8 = v3715;

    // 0x141782cd4: xor r8, rdi
    r8 = t12;

    // 0x141782cd7: imul r8, rdi
    r8 = t13;

    // 0x141782cdb: mov rcx, r8
    rcx = v4459;

    // 0x141782cde: shr rcx, 0x3c
    rcx = t14;

    // 0x141782ce2: mov rdx, r8
    rdx = v4459;

    // 0x141782ce5: shr rdx, 0x20
    rdx = t15;

    // 0x141782ce9: shr rdx, cl
    rdx = t16;

    // 0x141782cf6: mov r10, rax
    r10 = v3715;

    // 0x141782cf9: xor r10, r9
    r10 = t17;

    // 0x141782cfc: imul r10, r9
    r10 = t18;

    // 0x141782d00: mov rcx, r10
    rcx = v4499;

    // 0x141782d03: shr rcx, 0x3c
    rcx = t19;

    // 0x141782d07: mov rsi, r10
    rsi = v4499;

    // 0x141782d0a: shr rsi, 0x20
    rsi = t20;

    // 0x141782d0e: shr rsi, cl
    rsi = t21;

    // 0x141782d11: xor rdx, r8
    rdx = t22;

    // 0x141782d14: imul rdx, rdi
    rdx = t23;

    // 0x141782d18: xor rsi, r10
    rsi = t24;

    // 0x141782d1b: imul rsi, r9
    rsi = t25;

    // 0x141782d1f: xor rdx, rsi
    rdx = t26;

    // 0x141782d2c: xor r8, rdx
    r8 = t27;

    // 0x141782d39: mov rdi, rax
    rdi = v3715;

    // 0x141782d3c: xor rdi, rdx
    rdi = t28;

    // 0x141782d3f: imul rdi, rdx
    rdi = t29;

    // 0x141782d43: mov rcx, rdi
    rcx = v4577;

    // 0x141782d46: shr rcx, 0x3c
    rcx = t30;

    // 0x141782d4a: mov r9, rdi
    r9 = v4577;

    // 0x141782d4d: shr r9, 0x20
    r9 = t31;

    // 0x141782d51: shr r9, cl
    r9 = t32;

    // 0x141782d54: xor r9, rdi
    r9 = t33;

    // 0x141782d57: imul r9, rdx
    r9 = t34;

    // 0x141782d5b: xor r9, rsi
    r9 = t35;

    // 0x141782d68: xor rcx, r9
    rcx = t36;

    // 0x141782d7f: sub rdi, rbx
    rdi = v4653;

    // 0x141782d86: imul rdi, rdx
    rdi = v4655;

    // 0x141782d8a: or rcx, r8
    rcx = t37;

    // 0x141782d8d: sete dl
    rdx = t38;

    // 0x141782d9a: mov r9, rax
    r9 = v3715;

    // 0x141782d9d: xor r9, r8
    r9 = t39;

    // 0x141782da0: imul r9, r8
    r9 = t40;

    // 0x141782da4: mov rcx, r9
    rcx = v4698;

    // 0x141782da7: shr rcx, 0x3c
    rcx = t41;

    // 0x141782dab: mov r10, r9
    r10 = v4698;

    // 0x141782dae: shr r10, 0x20
    r10 = t42;

    // 0x141782db2: shr r10, cl
    r10 = t43;

    // 0x141782db5: xor r10, r9
    r10 = t44;

    // 0x141782db8: imul r10, r8
    r10 = t45;

    // 0x141782dbc: and r12b, dl
    r12 = t46;

    // 0x141782dbf: xor r10, rsi
    r10 = t47;

    // 0x141782dd1: sete dl
    rdx = t48;

    // 0x141782dd4: mov r9, rdx
    r9 = v4769;

    // 0x141782dd7: movzx edx, r12b
    rdx = t49;

    // 0x141782de5: xor rax, r8
    rax = t50;

    // 0x141782de8: imul rax, r8
    rax = t51;

    // 0x141782dec: mov rcx, rax
    rcx = v4786;

    // 0x141782def: shr rcx, 0x3c
    rcx = t52;

    // 0x141782df3: mov r10, rax
    r10 = v4786;

    // 0x141782df6: shr r10, 0x20
    r10 = t53;

    // 0x141782dfa: shr r10, cl
    r10 = t54;

    // 0x141782dfd: and r9d, edx
    r9 = t55;

    // 0x141782e04: xor r10, rax
    r10 = t56;

    // 0x141782e07: imul r10, r8
    r10 = t57;

    // 0x141782e0b: xor r10, rsi
    r10 = t58;

    // 0x141782e12: add rdi, rbx
    rdi = v4674;

    // 0x141782e15: mov rax, r10
    rax = v4845;

    // 0x141782e18: sub rax, rdi
    rax = t59;

    // 0x141782e25: add r8, rax
    r8 = t60;

    // 0x141782e28: imul r8, r9
    r8 = t61;

    // 0x141782e2c: add r8, rdi
    r8 = t62;

    // 0x141782e39: mov rsi, r13
    rsi = v3730;

    // 0x141782e3c: xor rsi, rdx
    rsi = t63;

    // 0x141782e3f: imul rsi, rdx
    rsi = t64;

    // 0x141782e43: mov rcx, rsi
    rcx = v4914;

    // 0x141782e46: shr rcx, 0x3c
    rcx = t65;

    // 0x141782e4a: mov rax, rsi
    rax = v4914;

    // 0x141782e4d: shr rax, 0x20
    rax = t66;

    // 0x141782e51: shr rax, cl
    rax = t67;

    // 0x141782e54: xor rax, rsi
    rax = t68;

    // 0x141782e61: mov r9, r13
    r9 = v3730;

    // 0x141782e64: xor r9, rdi
    r9 = t69;

    // 0x141782e67: imul r9, rdi
    r9 = t70;

    // 0x141782e6b: mov rcx, r9
    rcx = v4961;

    // 0x141782e6e: shr rcx, 0x3c
    rcx = t71;

    // 0x141782e72: mov rsi, r9
    rsi = v4961;

    // 0x141782e75: shr rsi, 0x20
    rsi = t72;

    // 0x141782e79: shr rsi, cl
    rsi = t73;

    // 0x141782e7c: imul rax, rdx
    rax = t74;

    // 0x141782e80: xor rsi, r9
    rsi = t75;

    // 0x141782e83: imul rsi, rdi
    rsi = t76;

    // 0x141782e87: xor rsi, rax
    rsi = t77;

    // 0x141782e94: mov rdi, r13
    rdi = v3730;

    // 0x141782e97: xor rdi, rdx
    rdi = t78;

    // 0x141782e9a: imul rdi, rdx
    rdi = t79;

    // 0x141782e9e: mov rcx, rdi
    rcx = v5023;

    // 0x141782ea1: shr rcx, 0x3c
    rcx = t80;

    // 0x141782ea5: mov r9, rdi
    r9 = v5023;

    // 0x141782ea8: shr r9, 0x20
    r9 = t81;

    // 0x141782eac: shr r9, cl
    r9 = t82;

    // 0x141782eb9: xor rcx, rsi
    rcx = t83;

    // 0x141782ebc: xor r9, rdi
    r9 = t84;

    // 0x141782ebf: imul r9, rdx
    r9 = t85;

    // 0x141782ec3: xor r9, rax
    r9 = t86;

    // 0x141782ed0: xor rdx, r9
    rdx = t87;

    // 0x141782ee3: sub rbx, r8
    rbx = t88;

    // 0x141782eee: imul rbx, rsi
    rbx = v5099;

    // 0x141782ef2: or rdx, rcx
    rdx = t89;

    // 0x141782ef5: sete dl
    rdx = t90;

    // 0x141782ef8: and dl, r11b
    rdx = t91;

    // 0x141782f09: mov r9, r13
    r9 = v3730;

    // 0x141782f0c: xor r9, rsi
    r9 = t92;

    // 0x141782f0f: imul r9, rsi
    r9 = t93;

    // 0x141782f13: mov rcx, r9
    rcx = v5162;

    // 0x141782f16: shr rcx, 0x3c
    rcx = t94;

    // 0x141782f1a: mov r10, r9
    r10 = v5162;

    // 0x141782f1d: shr r10, 0x20
    r10 = t95;

    // 0x141782f21: shr r10, cl
    r10 = t96;

    // 0x141782f24: xor r10, r9
    r10 = t97;

    // 0x141782f27: imul r10, rsi
    r10 = t98;

    // 0x141782f2b: xor r10, rax
    r10 = t99;

    // 0x141782f3d: sete sil
    rsi = t100;

    // 0x141782f41: mov r11, rsi
    r11 = v5226;

    // 0x141782f4e: xor r13, rsi
    r13 = t101;

    // 0x141782f51: imul r13, rsi
    r13 = t102;

    // 0x141782f55: mov rcx, r13
    rcx = v5239;

    // 0x141782f58: shr rcx, 0x3c
    rcx = t103;

    // 0x141782f5c: mov r10, r13
    r10 = v5239;

    // 0x141782f5f: shr r10, 0x20
    r10 = t104;

    // 0x141782f63: shr r10, cl
    r10 = t105;

    // 0x141782f66: movzx ecx, dl
    rcx = t106;

    // 0x141782f69: and r11d, ecx
    r11 = t107;

    // 0x141782f6c: mov r15, r11
    r15 = v5273;

    // 0x141782f73: xor r10, r13
    r10 = t108;

    // 0x141782f76: imul r10, rsi
    r10 = t109;

    // 0x141782f7a: xor r10, rax
    r10 = t110;

    // 0x141782f7d: sub r10, r8
    r10 = t111;

    // 0x141782f80: sub r10, rbx
    r10 = t112;

    // 0x141782f8d: add rdi, r10
    rdi = t113;

    // 0x141782f9a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141782f9e: mov rdx, rsi
    rdx = v5339;

    // 0x141782fa1: xor rdx, rax
    rdx = t114;

    // 0x141782fa4: imul rdx, rax
    rdx = t115;

    // 0x141782fa8: mov rcx, rdx
    rcx = v5350;

    // 0x141782fab: shr rcx, 0x3c
    rcx = t116;

    // 0x141782faf: mov r10, rdx
    r10 = v5350;

    // 0x141782fb2: shr r10, 0x20
    r10 = t117;

    // 0x141782fb6: shr r10, cl
    r10 = t118;

    // 0x141782fc3: mov r11, rsi
    r11 = v5339;

    // 0x141782fc6: xor r11, r9
    r11 = t119;

    // 0x141782fc9: imul r11, r9
    r11 = t120;

    // 0x141782fcd: mov rcx, r11
    rcx = v5390;

    // 0x141782fd0: shr rcx, 0x3c
    rcx = t121;

    // 0x141782fd4: mov r12, r11
    r12 = v5390;

    // 0x141782fd7: shr r12, 0x20
    r12 = t122;

    // 0x141782fdb: shr r12, cl
    r12 = t123;

    // 0x141782fde: xor r10, rdx
    r10 = t124;

    // 0x141782fe1: imul r10, rax
    r10 = t125;

    // 0x141782fe5: xor r12, r11
    r12 = t126;

    // 0x141782fe8: imul r12, r9
    r12 = t127;

    // 0x141782fec: xor r12, r10
    r12 = t128;

    // 0x141782ff9: xor rax, r12
    rax = t129;

    // 0x141783006: mov r9, rsi
    r9 = v5339;

    // 0x141783009: xor r9, rdx
    r9 = t130;

    // 0x14178300c: imul r9, rdx
    r9 = t131;

    // 0x141783010: mov rcx, r9
    rcx = v5468;

    // 0x141783013: shr rcx, 0x3c
    rcx = t132;

    // 0x141783017: mov r11, r9
    r11 = v5468;

    // 0x14178301a: shr r11, 0x20
    r11 = t133;

    // 0x14178301e: shr r11, cl
    r11 = t134;

    // 0x141783021: xor r11, r9
    r11 = t135;

    // 0x141783024: imul r11, rdx
    r11 = t136;

    // 0x141783028: xor r11, r10
    r11 = t137;

    // 0x141783035: xor r12, r11
    r12 = t138;

    // 0x141783042: mov r9, rsi
    r9 = v5339;

    // 0x141783045: mov r13, rsi
    r13 = v5339;

    // 0x141783048: xor r9, rdx
    r9 = t139;

    // 0x14178304b: imul r9, rdx
    r9 = t140;

    // 0x14178304f: mov rcx, r9
    rcx = v5537;

    // 0x141783052: shr rcx, 0x3c
    rcx = t141;

    // 0x141783056: mov r11, r9
    r11 = v5537;

    // 0x141783059: shr r11, 0x20
    r11 = t142;

    // 0x14178305d: shr r11, cl
    r11 = t143;

    // 0x141783060: or r12, rax
    r12 = t144;

    // 0x141783063: xor r11, r9
    r11 = t145;

    // 0x141783066: imul r11, rdx
    r11 = t146;

    // 0x14178306a: xor r11, r10
    r11 = t147;

    // 0x141783077: xor rcx, r11
    rcx = t148;

    // 0x14178307a: imul rdi, r15
    rdi = t149;

    // 0x14178307e: mov rax, qword ptr [rbp - 8]
    rax = v3034;

    // 0x141783088: lea rdx, [rbx + rdi]
    rdx = t150;

    // 0x14178308c: add rdx, r8
    rdx = t151;

    // 0x141783099: sub rsi, rdx
    rsi = t152;

    // 0x1417830a0: imul rsi, r9
    rsi = v5627;

    // 0x1417830a4: or rcx, r12
    rcx = t153;

    // 0x1417830ad: sete r11b
    r11 = t154;

    // 0x1417830b1: and r11d, eax
    r11 = t155;

    // 0x1417830be: mov rax, r13
    rax = v5528;

    // 0x1417830c1: xor rax, r12
    rax = t156;

    // 0x1417830c4: imul rax, r12
    rax = t157;

    // 0x1417830c8: mov rcx, rax
    rcx = v5671;

    // 0x1417830cb: shr rcx, 0x3c
    rcx = t158;

    // 0x1417830cf: mov r13, rax
    r13 = v5671;

    // 0x1417830d2: shr r13, 0x20
    r13 = t159;

    // 0x1417830d6: shr r13, cl
    r13 = t160;

    // 0x1417830d9: xor r13, rax
    r13 = t161;

    // 0x1417830dc: imul r13, r12
    r13 = t162;

    // 0x1417830e0: xor r13, r10
    r13 = t163;

    // 0x1417830e3: sub r13, r8
    r13 = t164;

    // 0x1417830e6: sub r13, rbx
    r13 = t165;

    // 0x1417830e9: sub r13, rdi
    r13 = t166;

    // 0x1417830ec: sub r13, rsi
    r13 = t167;

    // 0x1417830f9: add rax, r13
    rax = t168;

    // 0x1417830fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3663;

    // 0x141783100: add rdx, rbx
    rdx = t169;

    // 0x141783103: add rdx, rsi
    rdx = t170;

    // 0x141783110: add rcx, rdx
    rcx = t171;

    // 0x141783113: imul rax, r11
    rax = t172;

    // 0x141783117: add rcx, rax
    rcx = t173;

    // 0x14178311a: mov r10, rcx
    r10 = v5792;

    // 0x141783145: mov rax, r14
    rax = v3575;

    // 0x14178315c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141783160: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3676;

    // 0x141783167: sub rdx, rsi
    rdx = t174;

    // 0x14178316a: xor rcx, qword ptr [rbp - 0x38]
    rcx = t175;

    // 0x14178316e: sub rcx, rsi
    rcx = t176;

    // 0x141783179: mov r8, qword ptr [rbp - 0x30]
    r8 = v2874;

    // 0x14178317d: or r8, rdi
    r8 = v5894;

    // 0x141783180: or r8, qword ptr [rbp - 0x10]
    r8 = v5273;

    // 0x141783184: mov rax, r8
    rax = v5910;

    // 0x141783187: mov r13, r8
    r13 = v5910;

    // 0x14178318a: imul rax, rdx
    rax = t177;

    // 0x14178318e: sub rcx, rax
    rcx = t178;

    // 0x141783191: sub rdx, rax
    rdx = t179;

    // 0x141783194: add rax, rsi
    rax = t180;

    // 0x141783197: imul rcx, r9
    rcx = v5925;

    // 0x14178319b: add rax, rcx
    rax = t181;

    // 0x14178319e: sub rdx, rcx
    rdx = t182;

    // 0x1417831a1: mov rcx, r11
    rcx = v5653;

    // 0x1417831a8: imul rdx, r11
    rdx = t183;

    // 0x1417831ac: add rdx, rax
    rdx = t184;

    // 0x1417831af: mov rax, rdx
    rax = v5986;

    // 0x1417831b2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1417831bd: mov r10, rdx
    r10 = v5996;

    // 0x1417831c0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3689;

    // 0x1417831c7: mov r11, qword ptr [rbp - 0x90]
    r11 = v4013;

    // 0x1417831ce: sub rax, r11
    rax = v6022;

    // 0x1417831d1: or r9, rcx
    r9 = t185;

    // 0x1417831d4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4816;

    // 0x1417831d8: mov r14, rdx
    r14 = v6041;

    // 0x1417831db: mov r12, qword ptr [rbp - 0x68]
    r12 = v4635;

    // 0x1417831df: or r14, r12
    r14 = t186;

    // 0x1417831e2: mov r8, rbx
    r8 = v5760;

    // 0x141783207: imul rcx, r12
    rcx = v6084;

    // 0x14178320f: or r12, rdx
    r12 = t187;

    // 0x141783212: mov rdx, r9
    rdx = v6034;

    // 0x141783219: or r12, r9
    r12 = t188;

    // 0x14178321c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5273;

    // 0x141783220: or r12, r9
    r12 = t189;

    // 0x141783223: imul rax, r12
    rax = t190;

    // 0x141783227: add rax, r11
    rax = v6139;

    // 0x14178322e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3004;

    // 0x141783235: or rax, rdi
    rax = v5894;

    // 0x141783238: or rax, qword ptr [rbp - 0x58]
    rax = v5653;

    // 0x14178323c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3732;

    // 0x141783243: sub rdi, rsi
    rdi = t191;

    // 0x141783246: imul rax, rdi
    rax = t192;

    // 0x14178324a: add rax, rsi
    rax = t193;

    // 0x14178324d: mov rdi, rsi
    rdi = v5863;

    // 0x141783250: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3949;

    // 0x141783257: sub rdi, rsi
    rdi = v6200;

    // 0x14178325a: imul rdi, r12
    rdi = t194;

    // 0x14178325e: add rdi, rsi
    rdi = v6212;

    // 0x141783268: or r13, rdx
    r13 = t195;

    // 0x14178326b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3085;

    // 0x141783272: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3529;

    // 0x14178327c: imul rdi, r13
    rdi = t196;

    // 0x141783280: add rdi, r11
    rdi = t197;

    // 0x14178328a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3717;

    // 0x141783291: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3821;

    // 0x141783298: sub r11, rsi
    r11 = v6277;

    // 0x14178329b: imul r11, r12
    r11 = t198;

    // 0x14178329f: add r11, rsi
    r11 = v6289;

    // 0x1417832a9: mov r11, qword ptr [rbp - 0x38]
    r11 = v3730;

    // 0x1417832ad: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3885;

    // 0x1417832b4: sub r11, rdx
    r11 = v6312;

    // 0x1417832b7: imul r11, r12
    r11 = t199;

    // 0x1417832bb: add r11, rdx
    r11 = v6324;

    // 0x1417832cc: mov rax, qword ptr [rbp - 0x88]
    rax = v4194;

    // 0x1417832d3: sub r15, rax
    r15 = v5836;

    // 0x1417832e3: imul rdi, r14
    rdi = t200;

    // 0x1417832e7: add rdi, rax
    rdi = v6378;

    // 0x1417832f1: add r8, qword ptr [rbp - 0x70]
    r8 = t201;

    // 0x1417832f5: sub r8, rcx
    r8 = t202;

    // 0x141783302: add rdx, r8
    rdx = t203;

    // 0x141783305: imul rdx, qword ptr [rbp - 0x18]
    rdx = t204;

    // 0x14178331b: add rsi, rdx
    rsi = t205;

    // 0x141783325: add rbx, qword ptr [rbp - 0x78]
    rbx = v6066;

    // 0x141783330: or r9, qword ptr [rbp - 0x20]
    r9 = t206;

    // 0x14178333e: imul rax, r14
    rax = t207;

    // 0x141783353: imul rdx, r14
    rdx = t208;

    // 0x141783361: add rcx, rdx
    rcx = t209;

    // 0x141783364: imul rcx, r9
    rcx = t210;

    // 0x141783368: sub rdx, rcx
    rdx = t211;

    // 0x14178336b: mov rsi, rdx
    rsi = v6528;

    // 0x141783378: add rdx, rsi
    rdx = t212;

    // 0x14178337b: imul rdx, qword ptr [rbp - 0x30]
    rdx = t213;

    // 0x141783380: add rax, qword ptr [rbp - 0x50]
    rax = t214;

    // 0x141783384: add rax, rcx
    rax = t215;

    // 0x141783387: add rax, rdx
    rax = t216;

    // 0x141783394: add rcx, rax
    rcx = t217;

    // 0x141783397: add rcx, qword ptr [rbp - 0x28]
    rcx = t218;

    // 0x14178339b: mov r12, r10
    r12 = v6020;

    // 0x1417833a5: pop rbp
    rbp = v2057;

    // 0x1403d229b: mov rsp, r12
    rsp = v6594;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5994;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6143;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6216;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6258;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6293;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6328;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6192;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v6622;

    // 0x1401b0df3: mov r8, rcx
    r8 = v6622;

    // 0x1401b0df6: imul r8, rax
    r8 = t219;

    // 0x1401b0dfa: mov r14, r8
    r14 = v6774;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t220;

    // 0x1401b0e01: mov rcx, r8
    rcx = v6774;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t221;

    // 0x1401b0e08: mov r15, r14
    r15 = v6780;

    // 0x1401b0e0b: shr r15, cl
    r15 = t222;

    // 0x1401b0fb1: pop rbx
    rbx = v6672;

    // 0x1401b0fb2: pop rdi
    rdi = v6674;

    // 0x1401b0fb3: pop rsi
    rsi = v6642;

    // 0x1401b0fb4: pop r14
    r14 = v6634;

    // 0x1401b0fb6: pop r15
    r15 = v6658;

    // 0x14038d0ae: pop rax
    rax = v6770;

    // 0x14038d0c9: pop rax
    rax = v7060;

    // 0x14038d18b: pop rbx
    rbx = v6822;

    // 0x14038d18c: pop rax
    rax = v7107;

    // 0x14171c41a: mov rax, qword ptr [r12]
    rax = v7456;

    // 0x141782735: mov rbp, rsp
    rbp = v7549;

    // 0x14178273f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7094;

    // 0x14178274b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6834;

    // 0x141782753: mov r8, qword ptr [r12 + 0x198]
    r8 = v7510;

    // 0x141782778: mov rax, r15
    rax = v7618;

    // 0x14178277b: sub rax, rcx
    rax = t223;

    // 0x141782782: lea r10, [rax + rcx]
    r10 = v7584;

    // 0x1417827b0: mov rdi, rsi
    rdi = v7683;

    // 0x1417827c4: mov rsi, r9
    rsi = v7571;

    // 0x1417827c7: sub rsi, rcx
    rsi = t224;

    // 0x1417827ca: add rdx, rsi
    rdx = t225;

    // 0x1417827cd: sub rdx, rax
    rdx = v7717;

    // 0x1417827da: add rcx, rdx
    rcx = t226;

    // 0x1417827e1: add r10, rcx
    r10 = v7634;

    // 0x141782826: mov r10, r8
    r10 = v7586;

    // 0x14178282d: add rdx, rsi
    rdx = t227;

    // 0x141782830: sub rdx, rax
    rdx = v7848;

    // 0x141782833: mov rax, qword ptr [r12 + 0xf0]
    rax = v7185;

    // 0x14178283b: sub rdx, rcx
    rdx = v7856;

    // 0x14178284c: add r12, rdx
    r12 = t228;

    // 0x14178284f: mov rdx, rax
    rdx = v7864;

    // 0x1417828c2: mov rax, r9
    rax = v7936;

    // 0x1417828c9: mov r11, r9
    r11 = v7936;

    // 0x141782910: mov r13, r9
    r13 = v7936;

    // 0x141782983: mov rax, rcx
    rax = v8308;

    // 0x141782996: mov r11, qword ptr [rbp - 0x28]
    r11 = v7683;

    // 0x1417829a8: mov r14, qword ptr [rbp - 0x60]
    r14 = v7586;

    // 0x1417829af: mov r9, qword ptr [rbp - 0x48]
    r9 = v7452;

    // 0x1417829b3: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v7169;

    // 0x1417829c4: sub rax, rcx
    rax = v8386;

    // 0x1417829d4: add rcx, r8
    rcx = v7950;

    // 0x1417829e9: add rsi, rdx
    rsi = v8430;

    // 0x1417829ec: mov rax, qword ptr [r9]
    rax = v7489;

    // 0x1417829f3: mov rax, qword ptr [r9 + 8]
    rax = v6789;

    // 0x1417829fe: mov rax, qword ptr [r9 + 0x50]
    rax = v6831;

    // 0x141782a09: mov rax, qword ptr [r9 + 0x88]
    rax = v6828;

    // 0x141782a14: mov rax, qword ptr [r9 + 0xe8]
    rax = v6652;

    // 0x141782a1b: mov rdx, qword ptr [r9 + 0x150]
    rdx = v7182;

    // 0x141782a29: mov r13, qword ptr [r9 + 0x158]
    r13 = v6825;

    // 0x141782a30: mov rdx, qword ptr [r9 + 0x170]
    rdx = v6678;

    // 0x141782a3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7747;

    // 0x141782a53: mov r8, qword ptr [rbp - 0x18]
    r8 = v7571;

    // 0x141782a5a: mov rdx, r15
    rdx = v8548;

    // 0x141782a6d: mov r12, qword ptr [rbp - 0x20]
    r12 = v7605;

    // 0x141782a78: add rcx, rsi
    rcx = v8582;

    // 0x141782a9d: mov rdx, r15
    rdx = v8548;

    // 0x141782ab7: add rcx, rsi
    rcx = v8646;

    // 0x141782adc: mov rdx, r15
    rdx = v8548;

    // 0x141782af6: add rcx, rsi
    rcx = v8710;

    // 0x141782b1b: mov rdx, r15
    rdx = v8548;

    // 0x141782b35: add rcx, rsi
    rcx = v8774;

    // 0x141782b71: add rcx, rdx
    rcx = v8832;

    // 0x141782b8c: mov rdi, rcx
    rdi = v8854;

    // 0x141782b8f: mov r8, rcx
    r8 = v8854;

    // 0x141782b92: xor rdi, rdx
    rdi = v8856;

    // 0x141782b99: mov rcx, rdi
    rcx = v8869;

    // 0x141782ba0: mov rsi, rdi
    rsi = v8869;

    // 0x141782bb7: mov r9, r8
    r9 = v8860;

    // 0x141782bba: mov r10, r8
    r10 = v8860;

    // 0x141782bbd: xor r9, rdi
    r9 = v8905;

    // 0x141782bc4: mov rcx, r9
    rcx = v8918;

    // 0x141782bcb: mov r8, r9
    r8 = v8918;

    // 0x141782bed: mov r9, r10
    r9 = v8909;

    // 0x141782bf0: mov rbx, r10
    rbx = v8909;

    // 0x141782bf3: xor r9, rdx
    r9 = v8969;

    // 0x141782bfa: mov rcx, r9
    rcx = v8982;

    // 0x141782c01: mov r10, r9
    r10 = v8982;

    // 0x141782c39: mov r9, rbx
    r9 = v8973;

    // 0x141782c43: xor r9, rdx
    r9 = v9048;

    // 0x141782c4a: mov rcx, r9
    rcx = v9070;

    // 0x141782c51: mov r10, r9
    r10 = v9070;

    // 0x141782c84: mov r9, rbx
    r9 = v8973;

    // 0x141782c87: xor r9, r8
    r9 = v9142;

    // 0x141782c8e: mov rcx, r9
    rcx = v9153;

    // 0x141782c95: mov r10, r9
    r10 = v9153;

    // 0x141782cc4: mov rbx, rcx
    rbx = v9221;

    // 0x141782cd1: mov r8, rax
    r8 = v8494;

    // 0x141782cd4: xor r8, rdi
    r8 = t229;

    // 0x141782cd7: imul r8, rdi
    r8 = t230;

    // 0x141782cdb: mov rcx, r8
    rcx = v9238;

    // 0x141782cde: shr rcx, 0x3c
    rcx = t231;

    // 0x141782ce2: mov rdx, r8
    rdx = v9238;

    // 0x141782ce5: shr rdx, 0x20
    rdx = t232;

    // 0x141782ce9: shr rdx, cl
    rdx = t233;

    // 0x141782cf6: mov r10, rax
    r10 = v8494;

    // 0x141782cf9: xor r10, r9
    r10 = t234;

    // 0x141782cfc: imul r10, r9
    r10 = t235;

    // 0x141782d00: mov rcx, r10
    rcx = v9278;

    // 0x141782d03: shr rcx, 0x3c
    rcx = t236;

    // 0x141782d07: mov rsi, r10
    rsi = v9278;

    // 0x141782d0a: shr rsi, 0x20
    rsi = t237;

    // 0x141782d0e: shr rsi, cl
    rsi = t238;

    // 0x141782d11: xor rdx, r8
    rdx = t239;

    // 0x141782d14: imul rdx, rdi
    rdx = t240;

    // 0x141782d18: xor rsi, r10
    rsi = t241;

    // 0x141782d1b: imul rsi, r9
    rsi = t242;

    // 0x141782d1f: xor rdx, rsi
    rdx = t243;

    // 0x141782d2c: xor r8, rdx
    r8 = t244;

    // 0x141782d39: mov rdi, rax
    rdi = v8494;

    // 0x141782d3c: xor rdi, rdx
    rdi = t245;

    // 0x141782d3f: imul rdi, rdx
    rdi = t246;

    // 0x141782d43: mov rcx, rdi
    rcx = v9356;

    // 0x141782d46: shr rcx, 0x3c
    rcx = t247;

    // 0x141782d4a: mov r9, rdi
    r9 = v9356;

    // 0x141782d4d: shr r9, 0x20
    r9 = t248;

    // 0x141782d51: shr r9, cl
    r9 = t249;

    // 0x141782d54: xor r9, rdi
    r9 = t250;

    // 0x141782d57: imul r9, rdx
    r9 = t251;

    // 0x141782d5b: xor r9, rsi
    r9 = t252;

    // 0x141782d68: xor rcx, r9
    rcx = t253;

    // 0x141782d7f: sub rdi, rbx
    rdi = v9432;

    // 0x141782d8a: or rcx, r8
    rcx = t254;

    // 0x141782d8d: sete dl
    rdx = t255;

    // 0x141782d9a: mov r9, rax
    r9 = v8494;

    // 0x141782d9d: xor r9, r8
    r9 = t256;

    // 0x141782da0: imul r9, r8
    r9 = t257;

    // 0x141782da4: mov rcx, r9
    rcx = v9477;

    // 0x141782da7: shr rcx, 0x3c
    rcx = t258;

    // 0x141782dab: mov r10, r9
    r10 = v9477;

    // 0x141782dae: shr r10, 0x20
    r10 = t259;

    // 0x141782db2: shr r10, cl
    r10 = t260;

    // 0x141782db5: xor r10, r9
    r10 = t261;

    // 0x141782db8: imul r10, r8
    r10 = t262;

    // 0x141782dbf: xor r10, rsi
    r10 = t263;

    // 0x141782dd1: sete dl
    rdx = t264;

    // 0x141782dd4: mov r9, rdx
    r9 = v9548;

    // 0x141782de5: xor rax, r8
    rax = t265;

    // 0x141782de8: imul rax, r8
    rax = t266;

    // 0x141782dec: mov rcx, rax
    rcx = v9563;

    // 0x141782def: shr rcx, 0x3c
    rcx = t267;

    // 0x141782df3: mov r10, rax
    r10 = v9563;

    // 0x141782df6: shr r10, 0x20
    r10 = t268;

    // 0x141782dfa: shr r10, cl
    r10 = t269;

    // 0x141782e04: xor r10, rax
    r10 = t270;

    // 0x141782e07: imul r10, r8
    r10 = t271;

    // 0x141782e0b: xor r10, rsi
    r10 = t272;

    // 0x141782e12: add rdi, rbx
    rdi = v9225;

    // 0x141782e15: mov rax, r10
    rax = v9621;

    // 0x141782e18: sub rax, rdi
    rax = v9647;

    // 0x141782e25: add r8, rax
    r8 = t273;

    // 0x141782e2c: add r8, rdi
    r8 = v9639;

    // 0x141782e39: mov rsi, r13
    rsi = v8509;

    // 0x141782e3c: xor rsi, rdx
    rsi = t274;

    // 0x141782e3f: imul rsi, rdx
    rsi = t275;

    // 0x141782e43: mov rcx, rsi
    rcx = v9690;

    // 0x141782e46: shr rcx, 0x3c
    rcx = t276;

    // 0x141782e4a: mov rax, rsi
    rax = v9690;

    // 0x141782e4d: shr rax, 0x20
    rax = t277;

    // 0x141782e51: shr rax, cl
    rax = t278;

    // 0x141782e54: xor rax, rsi
    rax = t279;

    // 0x141782e61: mov r9, r13
    r9 = v8509;

    // 0x141782e64: xor r9, rdi
    r9 = t280;

    // 0x141782e67: imul r9, rdi
    r9 = t281;

    // 0x141782e6b: mov rcx, r9
    rcx = v9737;

    // 0x141782e6e: shr rcx, 0x3c
    rcx = t282;

    // 0x141782e72: mov rsi, r9
    rsi = v9737;

    // 0x141782e75: shr rsi, 0x20
    rsi = t283;

    // 0x141782e79: shr rsi, cl
    rsi = t284;

    // 0x141782e7c: imul rax, rdx
    rax = t285;

    // 0x141782e80: xor rsi, r9
    rsi = t286;

    // 0x141782e83: imul rsi, rdi
    rsi = t287;

    // 0x141782e87: xor rsi, rax
    rsi = t288;

    // 0x141782e94: mov rdi, r13
    rdi = v8509;

    // 0x141782e97: xor rdi, rdx
    rdi = t289;

    // 0x141782e9a: imul rdi, rdx
    rdi = t290;

    // 0x141782e9e: mov rcx, rdi
    rcx = v9799;

    // 0x141782ea1: shr rcx, 0x3c
    rcx = t291;

    // 0x141782ea5: mov r9, rdi
    r9 = v9799;

    // 0x141782ea8: shr r9, 0x20
    r9 = t292;

    // 0x141782eac: shr r9, cl
    r9 = t293;

    // 0x141782eb9: xor rcx, rsi
    rcx = t294;

    // 0x141782ebc: xor r9, rdi
    r9 = t295;

    // 0x141782ebf: imul r9, rdx
    r9 = t296;

    // 0x141782ec3: xor r9, rax
    r9 = t297;

    // 0x141782ed0: xor rdx, r9
    rdx = t298;

    // 0x141782ee3: sub rbx, r8
    rbx = v9873;

    // 0x141782ef2: or rdx, rcx
    rdx = t299;

    // 0x141782ef5: sete dl
    rdx = t300;

    // 0x141782ef8: and dl, r11b
    rdx = t301;

    // 0x141782f09: mov r9, r13
    r9 = v8509;

    // 0x141782f0c: xor r9, rsi
    r9 = t302;

    // 0x141782f0f: imul r9, rsi
    r9 = t303;

    // 0x141782f13: mov rcx, r9
    rcx = v9938;

    // 0x141782f16: shr rcx, 0x3c
    rcx = t304;

    // 0x141782f1a: mov r10, r9
    r10 = v9938;

    // 0x141782f1d: shr r10, 0x20
    r10 = t305;

    // 0x141782f21: shr r10, cl
    r10 = t306;

    // 0x141782f24: xor r10, r9
    r10 = t307;

    // 0x141782f27: imul r10, rsi
    r10 = t308;

    // 0x141782f2b: xor r10, rax
    r10 = t309;

    // 0x141782f3d: sete sil
    rsi = t310;

    // 0x141782f41: mov r11, rsi
    r11 = v10002;

    // 0x141782f4e: xor r13, rsi
    r13 = t311;

    // 0x141782f51: imul r13, rsi
    r13 = t312;

    // 0x141782f55: mov rcx, r13
    rcx = v10015;

    // 0x141782f58: shr rcx, 0x3c
    rcx = t313;

    // 0x141782f5c: mov r10, r13
    r10 = v10015;

    // 0x141782f5f: shr r10, 0x20
    r10 = t314;

    // 0x141782f63: shr r10, cl
    r10 = t315;

    // 0x141782f6c: mov r15, r11
    r15 = v10046;

    // 0x141782f73: xor r10, r13
    r10 = t316;

    // 0x141782f76: imul r10, rsi
    r10 = t317;

    // 0x141782f7a: xor r10, rax
    r10 = t318;

    // 0x141782f7d: sub r10, r8
    r10 = v10077;

    // 0x141782f80: sub r10, rbx
    r10 = v10084;

    // 0x141782f8d: add rdi, r10
    rdi = t319;

    // 0x141782f9a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8481;

    // 0x141782f9e: mov rdx, rsi
    rdx = v10112;

    // 0x141782fa1: xor rdx, rax
    rdx = t320;

    // 0x141782fa4: imul rdx, rax
    rdx = t321;

    // 0x141782fa8: mov rcx, rdx
    rcx = v10123;

    // 0x141782fab: shr rcx, 0x3c
    rcx = t322;

    // 0x141782faf: mov r10, rdx
    r10 = v10123;

    // 0x141782fb2: shr r10, 0x20
    r10 = t323;

    // 0x141782fb6: shr r10, cl
    r10 = t324;

    // 0x141782fc3: mov r11, rsi
    r11 = v10112;

    // 0x141782fc6: xor r11, r9
    r11 = t325;

    // 0x141782fc9: imul r11, r9
    r11 = t326;

    // 0x141782fcd: mov rcx, r11
    rcx = v10163;

    // 0x141782fd0: shr rcx, 0x3c
    rcx = t327;

    // 0x141782fd4: mov r12, r11
    r12 = v10163;

    // 0x141782fd7: shr r12, 0x20
    r12 = t328;

    // 0x141782fdb: shr r12, cl
    r12 = t329;

    // 0x141782fde: xor r10, rdx
    r10 = t330;

    // 0x141782fe1: imul r10, rax
    r10 = t331;

    // 0x141782fe5: xor r12, r11
    r12 = t332;

    // 0x141782fe8: imul r12, r9
    r12 = t333;

    // 0x141782fec: xor r12, r10
    r12 = t334;

    // 0x141782ff9: xor rax, r12
    rax = t335;

    // 0x141783006: mov r9, rsi
    r9 = v10112;

    // 0x141783009: xor r9, rdx
    r9 = t336;

    // 0x14178300c: imul r9, rdx
    r9 = t337;

    // 0x141783010: mov rcx, r9
    rcx = v10241;

    // 0x141783013: shr rcx, 0x3c
    rcx = t338;

    // 0x141783017: mov r11, r9
    r11 = v10241;

    // 0x14178301a: shr r11, 0x20
    r11 = t339;

    // 0x14178301e: shr r11, cl
    r11 = t340;

    // 0x141783021: xor r11, r9
    r11 = t341;

    // 0x141783024: imul r11, rdx
    r11 = t342;

    // 0x141783028: xor r11, r10
    r11 = t343;

    // 0x141783035: xor r12, r11
    r12 = t344;

    // 0x141783042: mov r9, rsi
    r9 = v10112;

    // 0x141783045: mov r13, rsi
    r13 = v10112;

    // 0x141783048: xor r9, rdx
    r9 = t345;

    // 0x14178304b: imul r9, rdx
    r9 = t346;

    // 0x14178304f: mov rcx, r9
    rcx = v10310;

    // 0x141783052: shr rcx, 0x3c
    rcx = t347;

    // 0x141783056: mov r11, r9
    r11 = v10310;

    // 0x141783059: shr r11, 0x20
    r11 = t348;

    // 0x14178305d: shr r11, cl
    r11 = t349;

    // 0x141783060: or r12, rax
    r12 = t350;

    // 0x141783063: xor r11, r9
    r11 = t351;

    // 0x141783066: imul r11, rdx
    r11 = t352;

    // 0x14178306a: xor r11, r10
    r11 = t353;

    // 0x141783077: xor rcx, r11
    rcx = t354;

    // 0x14178307e: mov rax, qword ptr [rbp - 8]
    rax = v7813;

    // 0x14178308c: add rdx, r8
    rdx = v9671;

    // 0x141783099: sub rsi, rdx
    rsi = v10398;

    // 0x1417830a4: or rcx, r12
    rcx = t355;

    // 0x1417830ad: sete r11b
    r11 = t356;

    // 0x1417830be: mov rax, r13
    rax = v10301;

    // 0x1417830c1: xor rax, r12
    rax = t357;

    // 0x1417830c4: imul rax, r12
    rax = t358;

    // 0x1417830c8: mov rcx, rax
    rcx = v10443;

    // 0x1417830cb: shr rcx, 0x3c
    rcx = t359;

    // 0x1417830cf: mov r13, rax
    r13 = v10443;

    // 0x1417830d2: shr r13, 0x20
    r13 = t360;

    // 0x1417830d6: shr r13, cl
    r13 = t361;

    // 0x1417830d9: xor r13, rax
    r13 = t362;

    // 0x1417830dc: imul r13, r12
    r13 = t363;

    // 0x1417830e0: xor r13, r10
    r13 = t364;

    // 0x1417830e3: sub r13, r8
    r13 = v10483;

    // 0x1417830e6: sub r13, rbx
    r13 = v10490;

    // 0x1417830e9: sub r13, rdi
    r13 = v10498;

    // 0x1417830ec: sub r13, rsi
    r13 = v10506;

    // 0x1417830f9: add rax, r13
    rax = t365;

    // 0x1417830fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8442;

    // 0x141783100: add rdx, rbx
    rdx = v10532;

    // 0x141783103: add rdx, rsi
    rdx = v10534;

    // 0x141783117: add rcx, rax
    rcx = v10552;

    // 0x14178311a: mov r10, rcx
    r10 = v10564;

    // 0x141783145: mov rax, r14
    rax = v8354;

    // 0x14178315c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8481;

    // 0x141783160: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8455;

    // 0x141783167: sub rdx, rsi
    rdx = t366;

    // 0x14178316a: xor rcx, qword ptr [rbp - 0x38]
    rcx = t367;

    // 0x14178316e: sub rcx, rsi
    rcx = t368;

    // 0x141783179: mov r8, qword ptr [rbp - 0x30]
    r8 = v7653;

    // 0x14178317d: or r8, rdi
    r8 = v10673;

    // 0x141783180: or r8, qword ptr [rbp - 0x10]
    r8 = v10675;

    // 0x141783184: mov rax, r8
    rax = v10682;

    // 0x141783187: mov r13, r8
    r13 = v10682;

    // 0x14178318a: imul rax, rdx
    rax = v10639;

    // 0x14178318e: sub rcx, rax
    rcx = t369;

    // 0x141783191: sub rdx, rax
    rdx = t370;

    // 0x141783194: add rax, rsi
    rax = t371;

    // 0x14178319b: add rax, rcx
    rax = v10713;

    // 0x14178319e: sub rdx, rcx
    rdx = v10705;

    // 0x1417831a1: mov rcx, r11
    rcx = v10425;

    // 0x1417831ac: add rdx, rax
    rdx = v10725;

    // 0x1417831af: mov rax, rdx
    rax = v10758;

    // 0x1417831b2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7452;

    // 0x1417831bd: mov r10, rdx
    r10 = v10768;

    // 0x1417831c0: mov rax, qword ptr [rbp - 0xa8]
    rax = v8468;

    // 0x1417831c7: mov r11, qword ptr [rbp - 0x90]
    r11 = v8792;

    // 0x1417831ce: sub rax, r11
    rax = v10794;

    // 0x1417831d1: or r9, rcx
    r9 = v10741;

    // 0x1417831d4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9592;

    // 0x1417831d8: mov r14, rdx
    r14 = v10813;

    // 0x1417831db: mov r12, qword ptr [rbp - 0x68]
    r12 = v9414;

    // 0x1417831df: or r14, r12
    r14 = v10817;

    // 0x1417831e2: mov r8, rbx
    r8 = v10532;

    // 0x14178320b: or r12, qword ptr [rbp - 0x20]
    r12 = v9883;

    // 0x14178320f: or r12, rdx
    r12 = v10813;

    // 0x141783212: mov rdx, r9
    rdx = v10806;

    // 0x141783219: or r12, r9
    r12 = v10806;

    // 0x14178321c: mov r9, qword ptr [rbp - 0x10]
    r9 = v10046;

    // 0x141783220: or r12, r9
    r12 = v10902;

    // 0x141783227: add rax, r11
    rax = v10796;

    // 0x14178322e: mov rax, qword ptr [rbp - 0xe0]
    rax = v7783;

    // 0x141783235: or rax, rdi
    rax = v10934;

    // 0x141783238: or rax, qword ptr [rbp - 0x58]
    rax = v10936;

    // 0x14178323c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8511;

    // 0x141783243: sub rdi, rsi
    rdi = t372;

    // 0x141783246: imul rax, rdi
    rax = v10952;

    // 0x14178324a: add rax, rsi
    rax = t373;

    // 0x14178324d: mov rdi, rsi
    rdi = v10635;

    // 0x141783250: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8728;

    // 0x141783257: sub rdi, rsi
    rdi = v10972;

    // 0x14178325e: add rdi, rsi
    rdi = v10974;

    // 0x141783268: or r13, rdx
    r13 = v10691;

    // 0x14178326b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7864;

    // 0x141783272: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8308;

    // 0x14178327c: imul rdi, r13
    rdi = v11018;

    // 0x14178328a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8496;

    // 0x141783291: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8600;

    // 0x141783298: sub r11, rsi
    r11 = v11049;

    // 0x14178329f: add r11, rsi
    r11 = v11051;

    // 0x1417832a9: mov r11, qword ptr [rbp - 0x38]
    r11 = v8509;

    // 0x1417832ad: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8664;

    // 0x1417832b4: sub r11, rdx
    r11 = v11084;

    // 0x1417832bb: add r11, rdx
    r11 = v11086;

    // 0x1417832cc: mov rax, qword ptr [rbp - 0x88]
    rax = v8973;

    // 0x1417832d3: sub r15, rax
    r15 = v10608;

    // 0x1417832e7: add rdi, rax
    rdi = v11130;

    // 0x1417832f1: add r8, qword ptr [rbp - 0x70]
    r8 = t374;

    // 0x1417832f5: sub r8, rcx
    r8 = v11173;

    // 0x141783302: add rdx, r8
    rdx = t375;

    // 0x14178330a: add rcx, qword ptr [rbp - 8]
    rcx = v10617;

    // 0x14178331b: add rsi, rdx
    rsi = v11213;

    // 0x141783325: add rbx, qword ptr [rbp - 0x78]
    rbx = v10838;

    // 0x141783330: or r9, qword ptr [rbp - 0x20]
    r9 = v9883;

    // 0x141783361: add rcx, rdx
    rcx = v11286;

    // 0x141783368: sub rdx, rcx
    rdx = v11282;

    // 0x14178336b: mov rsi, rdx
    rsi = v11300;

    // 0x141783378: add rdx, rsi
    rdx = v11310;

    // 0x141783380: add rax, qword ptr [rbp - 0x50]
    rax = v8365;

    // 0x141783384: add rax, rcx
    rax = v11324;

    // 0x141783387: add rax, rdx
    rax = v11332;

    // 0x14178339b: mov r12, r10
    r12 = v10792;

    // 0x1417833a5: pop rbp
    rbp = v6664;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11221;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11240;

    // 0x14038d65a: mov rsp, r12
    rsp = v11366;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t376;
    zmm0 = t377;
    zmm0 = t378;
    zmm0 = t379;
    zmm0 = t380;
    zmm0 = t381;
    zmm0 = t382;

    // 0x14038d691: mov r12, rsp
    r12 = v12185;

    // 0x141ccb8dd: mov rbp, rsp
    rbp = v12277;

    // 0x141ccb8e7: mov rax, qword ptr [r12]
    rax = v12217;

    // 0x141ccb8f2: mov rax, qword ptr [r12 + 8]
    rax = v10766;

    // 0x141ccb8fe: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v12238;

    // 0x141ccb974: mov rax, rdx
    rax = v12419;

    // 0x141ccb990: imul rsi, r11
    rsi = v12439;

    // 0x141ccb997: mov rbx, rdi
    rbx = v12369;

    // 0x141ccb99d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v6774;

    // 0x141ccb9c9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v6652;

    // 0x141ccb9e7: mov rdi, qword ptr [r12 + 0x100]
    rdi = v6834;

    // 0x141ccba14: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10964;

    // 0x141ccba4d: mov rsi, rdx
    rsi = v12419;

    // 0x141ccba60: imul rdi, r11
    rdi = v12646;

    // 0x141ccba85: mov rsi, rdx
    rsi = v12419;

    // 0x141ccba98: imul rdi, r11
    rdi = v12708;

    // 0x141ccbabd: mov rsi, rdx
    rsi = v12419;

    // 0x141ccbad0: imul rdi, r11
    rdi = v12770;

    // 0x141ccbae7: mov rsi, rdx
    rsi = v12419;

    // 0x141ccbafa: imul rdi, r11
    rdi = v12819;

    // 0x141ccbb78: mov rdx, r10
    rdx = v12964;

    // 0x141ccbb8e: imul rax, r11
    rax = v12877;

    // 0x141ccbb96: imul rsi, r11
    rsi = v12986;

    // 0x141ccbbb8: mov rax, r15
    rax = v12519;

    // 0x141ccbbbe: mov r8, r10
    r8 = v12964;

    // 0x141ccbbd1: mov r11, qword ptr [rbp - 0x18]
    r11 = v12388;

    // 0x141ccbbe9: sub rdx, rsi
    rdx = v13105;

    // 0x141ccbbf9: mov r15, r13
    r15 = v12367;

    // 0x141ccbc00: add rdi, rsi
    rdi = v13092;

    // 0x141ccbc52: mov r13, r11
    r13 = v13090;

    // 0x141ccbc59: sub rcx, rdx
    rcx = v13213;

    // 0x141ccbc6d: add r11, rdx
    r11 = v13223;

    // 0x141ccbca4: sub rcx, rdx
    rcx = v13305;

    // 0x141ccbcc4: mov r14, r8
    r14 = v13070;

    // 0x141ccbcc7: add r14, rdx
    r14 = v13348;

    // 0x141ccbcca: sub rcx, rdx
    rcx = v13340;

    // 0x141ccbcd5: add r14, rsi
    r14 = v13350;

    // 0x141ccbcdf: sub rcx, rsi
    rcx = v13358;

    // 0x141ccbcef: mov rdx, rax
    rdx = v13410;

    // 0x141ccbd27: mov rsi, rcx
    rsi = v13470;

    // 0x141ccbd2f: mov r9, qword ptr [rbp - 0x98]
    r9 = v12534;

    // 0x141ccbd36: mov r8, r9
    r8 = v13482;

    // 0x141ccbd43: mov rax, rdi
    rax = v13137;

    // 0x141ccbd46: lea rcx, [rdi + rbp]
    rcx = v12289;

    // 0x141ccbd64: lea rax, [r11 + rbp]
    rax = v12289;

    // 0x141ccbd9a: mov rax, r10
    rax = v13638;

    // 0x141ccbdb6: mov rcx, rdi
    rcx = v13674;

    // 0x141ccbe06: mov rsi, rcx
    rsi = v13687;

    // 0x141ccbe31: mov r13, qword ptr [rbp - 0xa0]
    r13 = v12560;

    // 0x141ccbe38: mov r12, qword ptr [rbp - 0x28]
    r12 = v12839;

    // 0x141ccbe48: mov r13, qword ptr [rbp - 0xc8]
    r13 = v12906;

    // 0x141ccbe4f: mov rax, qword ptr [rbp - 0x90]
    rax = v12936;

    // 0x141ccbe56: mov rdx, qword ptr [rbp - 0x80]
    rdx = v12994;

    // 0x141ccbe81: mov r12, qword ptr [rbp - 0x98]
    r12 = v12534;

    // 0x141ccbe88: mov rdx, r12
    rdx = v13976;

    // 0x141ccbead: mov rdx, r14
    rdx = v13715;

    // 0x141ccbeb6: mov rax, qword ptr [rbp - 0x58]
    rax = v13697;

    // 0x141ccbed2: mov r8, qword ptr [rbp - 0x38]
    r8 = v13032;

    // 0x141ccbf3f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13433;

    // 0x141ccbf4a: add rcx, qword ptr [rbp - 0x70]
    rcx = v14282;

    // 0x141ccbf51: mov rdx, rcx
    rdx = v14290;

    // 0x141ccbf73: add rax, rcx
    rax = v14320;

    // 0x141ccbf84: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v12493;

    // 0x141ccbf8b: mov rsi, rbx
    rsi = v14353;

    // 0x141ccbf8e: xor rsi, rdx
    rsi = v14351;

    // 0x141ccbf95: mov rcx, rsi
    rcx = v14364;

    // 0x141ccbf9c: mov rax, rsi
    rax = v14364;

    // 0x141ccbfb3: mov r8, rbx
    r8 = v14353;

    // 0x141ccbfb6: xor r8, rdi
    r8 = v14400;

    // 0x141ccbfbd: mov rcx, r8
    rcx = v14411;

    // 0x141ccbfc4: mov rsi, r8
    rsi = v14411;

    // 0x141ccbfe6: mov r8, rbx
    r8 = v14353;

    // 0x141ccbfe9: xor r8, rdi
    r8 = v14462;

    // 0x141ccbff0: mov rcx, r8
    rcx = v14473;

    // 0x141ccbff7: mov r9, r8
    r9 = v14473;

    // 0x141ccc02f: mov r8, rbx
    r8 = v14353;

    // 0x141ccc032: xor r8, rsi
    r8 = v14539;

    // 0x141ccc039: mov rcx, r8
    rcx = v14550;

    // 0x141ccc040: mov r9, r8
    r9 = v14550;

    // 0x141ccc074: mov r8, rbx
    r8 = v14353;

    // 0x141ccc077: xor r8, rdi
    r8 = v14622;

    // 0x141ccc07e: mov rcx, r8
    rcx = v14633;

    // 0x141ccc085: mov r9, r8
    r9 = v14633;

    // 0x141ccc0a8: mov rax, qword ptr [rbp - 0x48]
    rax = v13511;

    // 0x141ccc0ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13549;

    // 0x141ccc0b0: mov r9, qword ptr [rcx + rax]
    r9 = v13892;

    // 0x141ccc0c4: mov r8, r9
    r8 = v14701;

    // 0x141ccc0ce: mov rcx, r8
    rcx = v14723;

    // 0x141ccc0d5: mov rsi, r8
    rsi = v14723;

    // 0x141ccc0f4: mov r8, r9
    r8 = v14701;

    // 0x141ccc0f7: mov r10, r9
    r10 = v14701;

    // 0x141ccc101: mov rcx, r8
    rcx = v14780;

    // 0x141ccc108: mov rax, r8
    rax = v14780;

    // 0x141ccc129: mov r9, rcx
    r9 = v14829;

    // 0x141ccc13a: mov rsi, r10
    rsi = v14771;

    // 0x141ccc144: mov rcx, rsi
    rcx = v14860;

    // 0x141ccc14b: mov r8, rsi
    r8 = v14860;

    // 0x141ccc16c: mov r8, rcx
    r8 = v14909;

    // 0x141ccc173: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12325;

    // 0x141ccc186: mov r11, qword ptr [rbp - 0x18]
    r11 = v12388;

    // 0x141ccc19b: sub rsi, rdi
    rsi = v14966;

    // 0x141ccc1a2: mov rcx, r9
    rcx = v14836;

    // 0x141ccc1b5: mov r9, r10
    r9 = v14771;

    // 0x141ccc1b8: mov r14, r10
    r14 = v14771;

    // 0x141ccc1c9: mov rcx, r9
    rcx = v15015;

    // 0x141ccc1d0: mov r10, r9
    r10 = v15015;

    // 0x141ccc1e1: mov rcx, r11
    rcx = v14946;

    // 0x141ccc207: mov r10, rdx
    r10 = v15097;

    // 0x141ccc218: mov r8, r14
    r8 = v14995;

    // 0x141ccc222: mov rcx, r8
    rcx = v15128;

    // 0x141ccc229: mov r9, r8
    r9 = v15128;

    // 0x141ccc23d: add rsi, rdi
    rsi = v14752;

    // 0x141ccc240: sub r9, rsi
    r9 = v15168;

    // 0x141ccc25e: mov r8, r12
    r8 = v13976;

    // 0x141ccc268: mov rcx, r8
    rcx = v15216;

    // 0x141ccc26f: mov rdi, r8
    rdi = v15216;

    // 0x141ccc279: add r15, rsi
    r15 = v15175;

    // 0x141ccc28d: mov r8, r12
    r8 = v13976;

    // 0x141ccc297: mov rcx, r8
    rcx = v15275;

    // 0x141ccc29e: mov rax, r8
    rax = v15275;

    // 0x141ccc2bf: mov r9, rcx
    r9 = v15324;

    // 0x141ccc2d0: mov rdi, r12
    rdi = v13976;

    // 0x141ccc2da: mov rcx, rdi
    rcx = v15355;

    // 0x141ccc2e1: mov r8, rdi
    r8 = v15355;

    // 0x141ccc309: mov r8, qword ptr [rbp - 0x30]
    r8 = v13131;

    // 0x141ccc31a: sub rdi, r15
    rdi = v15433;

    // 0x141ccc328: mov rcx, r9
    rcx = v15331;

    // 0x141ccc33f: mov r9, r12
    r9 = v13976;

    // 0x141ccc349: mov rcx, r9
    rcx = v15489;

    // 0x141ccc350: mov r10, r9
    r10 = v15489;

    // 0x141ccc394: mov r8, r12
    r8 = v13976;

    // 0x141ccc39e: mov rcx, r8
    rcx = v15591;

    // 0x141ccc3a5: mov r9, r8
    r9 = v15591;

    // 0x141ccc3c0: mov rax, r9
    rax = v15631;

    // 0x141ccc3c3: sub rax, r15
    rax = v15649;

    // 0x141ccc3c6: sub rax, rdi
    rax = v15651;

    // 0x141ccc3e0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12573;

    // 0x141ccc3e7: mov r10, rdx
    r10 = v15679;

    // 0x141ccc3ea: xor r10, r9
    r10 = v15677;

    // 0x141ccc3f1: mov rcx, r10
    rcx = v15690;

    // 0x141ccc3f8: mov rsi, r10
    rsi = v15690;

    // 0x141ccc40c: mov r14, rdx
    r14 = v15679;

    // 0x141ccc40f: xor r14, r11
    r14 = v15719;

    // 0x141ccc416: mov rcx, r14
    rcx = v15730;

    // 0x141ccc41d: mov rax, r14
    rax = v15730;

    // 0x141ccc424: shr rax, cl
    rax = v15745;

    // 0x141ccc44f: mov r9, rdx
    r9 = v15679;

    // 0x141ccc452: xor r9, rsi
    r9 = v15797;

    // 0x141ccc459: mov rcx, r9
    rcx = v15808;

    // 0x141ccc460: mov r11, r9
    r11 = v15808;

    // 0x141ccc467: shr r11, cl
    r11 = v15823;

    // 0x141ccc488: mov r14, qword ptr [rbp - 0x10]
    r14 = v13162;

    // 0x141ccc493: add rsi, r15
    rsi = v15245;

    // 0x141ccc4a0: sub r9, rsi
    r9 = v15889;

    // 0x141ccc4c3: mov r14, rdx
    r14 = v15679;

    // 0x141ccc4c6: xor r14, r11
    r14 = v15932;

    // 0x141ccc4cd: mov rcx, r14
    rcx = v15943;

    // 0x141ccc4d4: mov r12, r14
    r12 = v15943;

    // 0x141ccc4f7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13566;

    // 0x141ccc4fb: mov r11, qword ptr [rbp - 0x88]
    r11 = v13593;

    // 0x141ccc502: mov rcx, qword ptr [r11 + rcx]
    rcx = v13892;

    // 0x141ccc51a: mov r12, rdx
    r12 = v15679;

    // 0x141ccc51d: xor r12, r11
    r12 = v16026;

    // 0x141ccc524: mov rcx, r12
    rcx = v16037;

    // 0x141ccc52b: mov rdx, r12
    rdx = v16037;

    // 0x141ccc53b: mov r10, rbx
    r10 = v16068;

    // 0x141ccc54f: mov rax, rdx
    rax = v16088;

    // 0x141ccc552: sub rax, r15
    rax = v16106;

    // 0x141ccc555: sub rax, rdi
    rax = v16108;

    // 0x141ccc558: sub rax, r8
    rax = v16116;

    // 0x141ccc55b: sub rax, r9
    rax = v16124;

    // 0x141ccc56b: add rsi, qword ptr [rbp - 0xf0]
    rsi = v12299;

    // 0x141ccc572: add rsi, r9
    rsi = v16150;

    // 0x141ccc582: mov rsi, rax
    rsi = v16168;

    // 0x141ccc585: mov rbx, r13
    rbx = v14929;

    // 0x141ccc590: mov r15, qword ptr [rbp - 0x108]
    r15 = v14771;

    // 0x141ccc597: mov rax, r15
    rax = v16197;

    // 0x141ccc5a8: add rsi, rdx
    rsi = v16176;

    // 0x141ccc5af: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v12312;

    // 0x141ccc5b6: sub rax, rdi
    rax = t383;

    // 0x141ccc5b9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15097;

    // 0x141ccc5bd: or rcx, qword ptr [rbp - 0x40]
    rcx = v14948;

    // 0x141ccc5c5: mov r8, rcx
    r8 = v16254;

    // 0x141ccc5c8: mov r13, qword ptr [rbp - 0x30]
    r13 = v15562;

    // 0x141ccc5cc: or r13, qword ptr [rbp - 0x38]
    r13 = v15443;

    // 0x141ccc5d8: mov rdx, r15
    rdx = v16197;

    // 0x141ccc5de: add rax, rdi
    rax = v16242;

    // 0x141ccc5e1: sub rdx, rax
    rdx = t384;

    // 0x141ccc5e8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12506;

    // 0x141ccc5ec: sub rcx, rax
    rcx = t385;

    // 0x141ccc5ef: sub rcx, rdx
    rcx = v16324;

    // 0x141ccc5f2: add rdx, rax
    rdx = v16302;

    // 0x141ccc5f5: or r10, qword ptr [rbp - 0x28]
    r10 = v15899;

    // 0x141ccc5fd: add rdx, rcx
    rdx = v16340;

    // 0x141ccc611: and rcx, rdi
    rcx = t386;

    // 0x141ccc614: add rcx, rcx
    rcx = t387;

    // 0x141ccc621: lea rax, [rdi + rdx]
    rax = t388;

    // 0x141ccc625: mov rsi, rax
    rsi = v16397;

    // 0x141ccc628: sub rax, rcx
    rax = t389;

    // 0x141ccc635: and rsi, r9
    rsi = t390;

    // 0x141ccc638: mov r14, rdi
    r14 = v16242;

    // 0x141ccc63b: shr r14, 0x29
    r14 = t391;

    // 0x141ccc63f: mov rcx, rdi
    rcx = v16242;

    // 0x141ccc642: shr rcx, 0x28
    rcx = t392;

    // 0x141ccc646: and ecx, 0x2370f3
    rcx = t393;

    // 0x141ccc64f: adc r14d, 0
    r14 = t394;

    // 0x141ccc653: and rax, r9
    rax = t395;

    // 0x141ccc659: sbb r14d, ecx
    r14 = t396;

    // 0x141ccc65c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v13381;

    // 0x141ccc663: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13608;

    // 0x141ccc66a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v14332;

    // 0x141ccc672: add r14d, 0x11b879
    r14 = t397;

    // 0x141ccc679: shl r14, 0x29
    r14 = t398;

    // 0x141ccc67d: or r14, rax
    r14 = t399;

    // 0x141ccc680: mov rax, r14
    rax = v16518;

    // 0x141ccc683: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12480;

    // 0x141ccc68a: sub rax, rcx
    rax = t400;

    // 0x141ccc698: mov r11, qword ptr [rbp - 0xa0]
    r11 = v12560;

    // 0x141ccc69f: sub r11, rcx
    r11 = t401;

    // 0x141ccc6a2: sub r11, rax
    r11 = v16554;

    // 0x141ccc6a9: add r11, rax
    r11 = v16548;

    // 0x141ccc6ac: lea rax, [r11 + rcx]
    rax = v16527;

    // 0x141ccc6b7: mov r12, r10
    r12 = v16348;

    // 0x141ccc6be: add r11, rax
    r11 = v16582;

    // 0x141ccc6ce: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v12493;

    // 0x141ccc6d5: sub rax, rbx
    rax = v16619;

    // 0x141ccc6e5: mov rcx, r15
    rcx = v16197;

    // 0x141ccc6e8: or rcx, rbx
    rcx = v16646;

    // 0x141ccc6eb: lea rax, [r15 + rbx]
    rax = v16197;

    // 0x141ccc6ef: mov r9, rax
    r9 = v16655;

    // 0x141ccc703: mov r10, r15
    r10 = v16197;

    // 0x141ccc70c: mov rcx, rbx
    rcx = v16626;

    // 0x141ccc713: mov rdi, r15
    rdi = v16197;

    // 0x141ccc72f: or rdi, rax
    rdi = v16732;

    // 0x141ccc732: mov r8, rdi
    r8 = v16762;

    // 0x141ccc735: sub r8, rbx
    r8 = v16769;

    // 0x141ccc738: sub r8, rsi
    r8 = v16771;

    // 0x141ccc73f: add r8, rsi
    r8 = v16667;

    // 0x141ccc742: add rbx, r8
    rbx = v16791;

    // 0x141ccc74c: add r8, rbx
    r8 = v16799;

    // 0x141ccc74f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v12480;

    // 0x141ccc756: mov rax, r10
    rax = v16827;

    // 0x141ccc759: shr rax, 7
    rax = t402;

    // 0x141ccc767: and rdx, rax
    rdx = t403;

    // 0x141ccc76a: mov esi, r10d
    rsi = t404;

    // 0x141ccc76d: and esi, 0xfff80
    rsi = t405;

    // 0x141ccc773: shr esi, 7
    rsi = t406;

    // 0x141ccc776: or rsi, rdx
    rsi = t407;

    // 0x141ccc779: mov rax, rsi
    rax = v16866;

    // 0x141ccc77c: shl rax, 0x28
    rax = t408;

    // 0x141ccc780: and r10d, 0x7f
    r10 = t409;

    // 0x141ccc784: shl r10, 0x21
    r10 = t410;

    // 0x141ccc788: or r10, rax
    r10 = t411;

    // 0x141ccc795: and rdx, r10
    rdx = t412;

    // 0x141ccc798: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12586;

    // 0x141ccc79f: lea r9, [rcx + r10]
    r9 = t413;

    // 0x141ccc7a3: and r10, rcx
    r10 = t414;

    // 0x141ccc7a6: mov rax, r10
    rax = v16917;

    // 0x141ccc7a9: mov r10, r9
    r10 = v16915;

    // 0x141ccc7ac: sub r9, rax
    r9 = t415;

    // 0x141ccc7b9: and r10, r12
    r10 = t416;

    // 0x141ccc7bc: mov rax, rcx
    rax = v16913;

    // 0x141ccc7bf: shr rax, 0x29
    rax = t417;

    // 0x141ccc7c3: shr rsi, 1
    rsi = t418;

    // 0x141ccc7c6: mov ebx, eax
    rbx = t419;

    // 0x141ccc7c8: and ebx, esi
    rbx = t420;

    // 0x141ccc7cd: adc eax, esi
    rax = t421;

    // 0x141ccc7cf: and r9, r12
    r9 = t422;

    // 0x141ccc7d5: sbb eax, ebx
    rax = t423;

    // 0x141ccc7d7: shl rax, 0x29
    rax = t424;

    // 0x141ccc7db: or rax, r9
    rax = t425;

    // 0x141ccc7de: mov rsi, qword ptr [rbp - 0x58]
    rsi = v15073;

    // 0x141ccc7e6: mov r9, r13
    r9 = v16269;

    // 0x141ccc7e9: or r9, qword ptr [rbp - 0x10]
    r9 = v16348;

    // 0x141ccc7ed: mov dl, byte ptr [rbp - 0x48]
    rdx = t426;

    // 0x141ccc7f0: mov cl, byte ptr [rbp - 1]
    rcx = t427;

    // 0x141ccc7f3: or dl, cl
    rdx = t428;

    // 0x141ccc7f9: setne bl
    rbx = t429;

    // 0x141ccc7fc: or bl, cl
    rbx = t429;

    // 0x141ccc7fe: and bl, dl
    rbx = t429;

    // 0x141ccc804: mov r10, r12
    r10 = v17079;

    // 0x141ccc807: or r10, r9
    r10 = v17081;

    // 0x141ccc80a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12506;

    // 0x141ccc80e: sub rcx, rax
    rcx = t430;

    // 0x141ccc811: imul rcx, r10
    rcx = v17092;

    // 0x141ccc815: add rcx, rax
    rcx = t431;

    // 0x141ccc81c: mov rcx, r15
    rcx = v16197;

    // 0x141ccc852: mov rcx, qword ptr [rbp - 0x150]
    rcx = v12521;

    // 0x141ccc859: sub r15, rcx
    r15 = t432;

    // 0x141ccc85c: add r15, rax
    r15 = t433;

    // 0x141ccc85f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v16265;

    // 0x141ccc86a: sub rdi, rcx
    rdi = t434;

    // 0x141ccc86d: sub rdi, r15
    rdi = v17239;

    // 0x141ccc874: add rdi, r15
    rdi = v17235;

    // 0x141ccc877: add rcx, rdi
    rcx = v17215;

    // 0x141ccc87d: mov r15, qword ptr [rbp - 0x10]
    r15 = v16348;

    // 0x141ccc885: add rdi, rcx
    rdi = v17267;

    // 0x141ccc8ad: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12534;

    // 0x141ccc8b7: or r13, r12
    r13 = v17079;

    // 0x141ccc8ba: imul r13, rdx
    r13 = v17326;

    // 0x141ccc8dc: add rbx, rcx
    rbx = v17371;

    // 0x141ccc8df: mov rax, qword ptr [rbp - 0x158]
    rax = v12599;

    // 0x141ccc8e6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12906;

    // 0x141ccc8ed: sub rcx, rax
    rcx = v17393;

    // 0x141ccc8f4: mov r15, qword ptr [rbp - 0x160]
    r15 = v12547;

    // 0x141ccc8fb: sub r15, rax
    r15 = v17407;

    // 0x141ccc8fe: add rax, rcx
    rax = v17403;

    // 0x141ccc901: sub r15, rcx
    r15 = v17409;

    // 0x141ccc908: add r15, rax
    r15 = v17417;

    // 0x141ccc90b: mov rax, qword ptr [rbp - 0xa0]
    rax = v12560;

    // 0x141ccc912: sub rax, r14
    rax = t435;

    // 0x141ccc915: imul rax, r10
    rax = v17447;

    // 0x141ccc919: add rax, r14
    rax = t436;

    // 0x141ccc91c: mov r9, rax
    r9 = v17459;

    // 0x141ccc91f: mov rax, qword ptr [rbp - 0xd0]
    rax = v12312;

    // 0x141ccc926: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12573;

    // 0x141ccc92d: sub rcx, rax
    rcx = t437;

    // 0x141ccc930: imul rcx, r10
    rcx = v17473;

    // 0x141ccc934: add rcx, rax
    rcx = t438;

    // 0x141ccc937: mov rax, rcx
    rax = v17485;

    // 0x141ccc93a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v15538;

    // 0x141ccc945: mov r13, qword ptr [rbp - 0x118]
    r13 = v16011;

    // 0x141ccc94c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12586;

    // 0x141ccc953: sub rcx, r13
    rcx = t439;

    // 0x141ccc959: mov r14b, byte ptr [rbp - 0x48]
    r14 = t440;

    // 0x141ccc95d: or r14b, dl
    r14 = t441;

    // 0x141ccc964: mov rsi, qword ptr [rbp - 0x140]
    rsi = v12194;

    // 0x141ccc96b: mov r10, qword ptr [rbp - 0x20]
    r10 = v16223;

    // 0x141ccc972: mov r10, qword ptr [rbp - 0x100]
    r10 = v16359;

    // 0x141ccc985: mov r8, qword ptr [rbp - 0x50]
    r8 = v17104;

    // 0x141ccc9b3: mov r9, rsi
    r9 = v17534;

    // 0x141ccc9b6: setne al
    rax = t442;

    // 0x141ccc9b9: or al, dl
    rax = t442;

    // 0x141ccc9c7: or rax, qword ptr [rbp - 0x10]
    rax = v17674;

    // 0x141ccc9cb: imul rax, rcx
    rax = v17508;

    // 0x141ccc9cf: add rax, r13
    rax = t443;

    // 0x141ccc9d9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v15631;

    // 0x141ccc9e0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16088;

    // 0x141ccc9fe: mov rdx, rcx
    rdx = v17733;

    // 0x141ccca0e: mov r11, qword ptr [rbp - 0x110]
    r11 = v16075;

    // 0x141ccca19: add rcx, rax
    rcx = v17745;

    // 0x141ccca2d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14948;

    // 0x141ccca54: add rcx, r10
    rcx = v17800;

    // 0x141ccca5c: sub r10, rcx
    r10 = v17796;

    // 0x141ccca69: add rdx, r10
    rdx = v17822;

    // 0x141ccca71: sub r10, rdx
    r10 = v17814;

    // 0x141ccca7e: lea rdi, [r10 + rsi]
    rdi = v17844;

    // 0x141ccca87: sub r10, rdi
    r10 = v17836;

    // 0x141ccca94: add r8, r10
    r8 = v17860;

    // 0x141ccca9c: sub r10, r8
    r10 = v17852;

    // 0x141ccca9f: add r10, rsi
    r10 = v17844;

    // 0x141cccaa6: add rax, qword ptr [rbp - 0xe8]
    rax = v12519;

    // 0x141cccaad: add rax, rcx
    rax = v17894;

    // 0x141cccab0: add rax, rdx
    rax = v17902;

    // 0x141cccab3: add rax, rdi
    rax = v17910;

    // 0x141cccab6: add rax, r8
    rax = v17918;

    // 0x141cccab9: add rax, r10
    rax = v17926;

    // 0x141cccacd: mov r12, r9
    r12 = v17652;

    // 0x141cccad7: pop rbp
    rbp = v11376;

    // 0x1403aa5b0: mov rsp, r12
    rsp = v17960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17549;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16609;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16819;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v17584;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17289;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17383;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6656;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17437;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6664;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17467;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17493;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17692;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403aa5c0: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t458;
    *(uint8_t*)0x7fff001fee96 = t459;
    *(uint8_t*)0x7fff001fee95 = t460;
    *(uint8_t*)0x7fff001fee94 = t461;
    *(uint8_t*)0x7fff001fee93 = t462;
    *(uint8_t*)0x7fff001fee92 = t463;
    *(uint8_t*)0x7fff001fee91 = t464;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t465;
    *(uint8_t*)0x7fff001feece = t466;
    *(uint8_t*)0x7fff001feecd = t467;
    *(uint8_t*)0x7fff001feecc = t468;
    *(uint8_t*)0x7fff001feecb = t469;
    *(uint8_t*)0x7fff001feeca = t470;
    *(uint8_t*)0x7fff001feec9 = t471;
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
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t479;
    *(uint8_t*)0x7fff001fef2e = t480;
    *(uint8_t*)0x7fff001fef2d = t481;
    *(uint8_t*)0x7fff001fef2c = t482;
    *(uint8_t*)0x7fff001fef2b = t483;
    *(uint8_t*)0x7fff001fef2a = t484;
    *(uint8_t*)0x7fff001fef29 = t485;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t493;
    *(uint8_t*)0x7fff001fef46 = t494;
    *(uint8_t*)0x7fff001fef45 = t495;
    *(uint8_t*)0x7fff001fef44 = t496;
    *(uint8_t*)0x7fff001fef43 = t497;
    *(uint8_t*)0x7fff001fef42 = t498;
    *(uint8_t*)0x7fff001fef41 = t499;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t507;
    *(uint8_t*)0x7fff001fef96 = t508;
    *(uint8_t*)0x7fff001fef95 = t509;
    *(uint8_t*)0x7fff001fef94 = t510;
    *(uint8_t*)0x7fff001fef93 = t511;
    *(uint8_t*)0x7fff001fef92 = t512;
    *(uint8_t*)0x7fff001fef91 = t513;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t514;
    *(uint8_t*)0x7fff001fef9e = t515;
    *(uint8_t*)0x7fff001fef9d = t516;
    *(uint8_t*)0x7fff001fef9c = t517;
    *(uint8_t*)0x7fff001fef9b = t518;
    *(uint8_t*)0x7fff001fef9a = t519;
    *(uint8_t*)0x7fff001fef99 = t520;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a1814: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429221b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429221c7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141782734: push rbp
    *(uint8_t*)0x7fff001fee37 = t500;
    *(uint8_t*)0x7fff001fee36 = t501;
    *(uint8_t*)0x7fff001fee35 = t502;
    *(uint8_t*)0x7fff001fee34 = t503;
    *(uint8_t*)0x7fff001fee33 = t504;
    *(uint8_t*)0x7fff001fee32 = t505;
    *(uint8_t*)0x7fff001fee31 = t506;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141782747: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141782767: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb050a6519292e39e;

    // 0x14178276d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x141782792: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4933ce7013ad5d55;

    // 0x141782799: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x1417827a9: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4933ce7013ad5d56;

    // 0x1417827b3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x1417827e4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v2968;

    // 0x1417827f4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xbd078349e4e4eb1;

    // 0x1417827fb: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3004;

    // 0x14178280e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xbd078349e4e4eb2;

    // 0x141782815: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x141782829: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14178283e: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141782852: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3085;

    // 0x1417828d9: cmp edx, 0xcb11ac
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417828e6: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782924: cmp edx, 0xa353f1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178292f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782944: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782953: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178297c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3529;

    // 0x1417829ba: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3586;

    // 0x1417829ef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3663;

    // 0x1417829f7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t535;
    *(uint8_t*)0x7fff001fed9e = t536;
    *(uint8_t*)0x7fff001fed9d = t537;
    *(uint8_t*)0x7fff001fed9c = t538;
    *(uint8_t*)0x7fff001fed9b = t539;
    *(uint8_t*)0x7fff001fed9a = t540;
    *(uint8_t*)0x7fff001fed99 = t541;
    *(uint64_t*)0x7fff001fed98 = v3676;

    // 0x141782a02: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t542;
    *(uint8_t*)0x7fff001fed8e = t543;
    *(uint8_t*)0x7fff001fed8d = t544;
    *(uint8_t*)0x7fff001fed8c = t545;
    *(uint8_t*)0x7fff001fed8b = t546;
    *(uint8_t*)0x7fff001fed8a = t547;
    *(uint8_t*)0x7fff001fed89 = t548;
    *(uint64_t*)0x7fff001fed88 = v3689;

    // 0x141782a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v3702;

    // 0x141782a22: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v3717;

    // 0x141782a37: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t563;
    *(uint8_t*)0x7fff001fed76 = t564;
    *(uint8_t*)0x7fff001fed75 = t565;
    *(uint8_t*)0x7fff001fed74 = t566;
    *(uint8_t*)0x7fff001fed73 = t567;
    *(uint8_t*)0x7fff001fed72 = t568;
    *(uint8_t*)0x7fff001fed71 = t569;
    *(uint64_t*)0x7fff001fed70 = v3732;

    // 0x141782a42: mov qword ptr [r12 + rcx], rsi
    *(uint64_t*)0x7fff001ff008 = v3655;

    // 0x141782a89: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3821;

    // 0x141782ac8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3885;

    // 0x141782b07: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3949;

    // 0x141782b46: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4013;

    // 0x141782c3c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4194;

    // 0x141782cb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90fb438c92bae3ae;

    // 0x141782d71: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4635;

    // 0x141782d82: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4446;

    // 0x141782dce: cmp r10, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x141782dd7: movzx edx, r12b
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x141782dfd: and r9d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x141782e00: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t574;
    *(uint8_t*)0x7fff001fee1e = t575;
    *(uint8_t*)0x7fff001fee1d = t576;
    *(uint8_t*)0x7fff001fee1c = t577;
    *(uint8_t*)0x7fff001fee1b = t578;
    *(uint8_t*)0x7fff001fee1a = t579;
    *(uint8_t*)0x7fff001fee19 = t580;
    *(uint64_t*)0x7fff001fee18 = v4816;

    // 0x141782e0e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t581;
    *(uint8_t*)0x7fff001fedc6 = t582;
    *(uint8_t*)0x7fff001fedc5 = t583;
    *(uint8_t*)0x7fff001fedc4 = t584;
    *(uint8_t*)0x7fff001fedc3 = t585;
    *(uint8_t*)0x7fff001fedc2 = t586;
    *(uint8_t*)0x7fff001fedc1 = t587;
    *(uint64_t*)0x7fff001fedc0 = v4845;

    // 0x141782eea: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5107;

    // 0x141782f05: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t592;
    *(uint8_t*)0x7fff001fedfa = t593;
    *(uint8_t*)0x7fff001fedf9 = t594;
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x141782f3a: cmp r10, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x141782f66: movzx ecx, dl
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x141782f69: and r11d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x141782f6f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x1417830b1: and r11d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x14178311d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t607;
    *(uint8_t*)0x7fff001fee0e = t608;
    *(uint8_t*)0x7fff001fee0d = t609;
    *(uint8_t*)0x7fff001fee0c = t610;
    *(uint8_t*)0x7fff001fee0b = t611;
    *(uint8_t*)0x7fff001fee0a = t612;
    *(uint8_t*)0x7fff001fee09 = t613;
    *(uint64_t*)0x7fff001fee08 = v5792;

    // 0x141783158: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5845;

    // 0x1417831a4: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v5653;

    // 0x1417831b6: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t621;
    *(uint8_t*)0x7fff001fee46 = t622;
    *(uint8_t*)0x7fff001fee45 = t623;
    *(uint8_t*)0x7fff001fee44 = t624;
    *(uint8_t*)0x7fff001fee43 = t625;
    *(uint8_t*)0x7fff001fee42 = t626;
    *(uint8_t*)0x7fff001fee41 = t627;
    *(uint64_t*)0x7fff001fee40 = v5800;

    // 0x1417831b9: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t628;
    *(uint8_t*)0x7fff001fee4e = t629;
    *(uint8_t*)0x7fff001fee4d = t630;
    *(uint8_t*)0x7fff001fee4c = t631;
    *(uint8_t*)0x7fff001fee4b = t632;
    *(uint8_t*)0x7fff001fee4a = t633;
    *(uint8_t*)0x7fff001fee49 = t634;
    *(uint64_t*)0x7fff001fee48 = v5994;

    // 0x141783215: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t635;
    *(uint8_t*)0x7fff001fee06 = t636;
    *(uint8_t*)0x7fff001fee05 = t637;
    *(uint8_t*)0x7fff001fee04 = t638;
    *(uint8_t*)0x7fff001fee03 = t639;
    *(uint8_t*)0x7fff001fee02 = t640;
    *(uint8_t*)0x7fff001fee01 = t641;
    *(uint64_t*)0x7fff001fee00 = v6034;

    // 0x14178322a: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t642;
    *(uint8_t*)0x7fff001fee96 = t643;
    *(uint8_t*)0x7fff001fee95 = t644;
    *(uint8_t*)0x7fff001fee94 = t645;
    *(uint8_t*)0x7fff001fee93 = t646;
    *(uint8_t*)0x7fff001fee92 = t647;
    *(uint8_t*)0x7fff001fee91 = t648;
    *(uint64_t*)0x7fff001fee90 = v6143;

    // 0x141783261: mov qword ptr [r10 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t649;
    *(uint8_t*)0x7fff001feece = t650;
    *(uint8_t*)0x7fff001feecd = t651;
    *(uint8_t*)0x7fff001feecc = t652;
    *(uint8_t*)0x7fff001feecb = t653;
    *(uint8_t*)0x7fff001feeca = t654;
    *(uint8_t*)0x7fff001feec9 = t655;
    *(uint64_t*)0x7fff001feec8 = v6216;

    // 0x141783283: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t656;
    *(uint8_t*)0x7fff001fef36 = t657;
    *(uint8_t*)0x7fff001fef35 = t658;
    *(uint8_t*)0x7fff001fef34 = t659;
    *(uint8_t*)0x7fff001fef33 = t660;
    *(uint8_t*)0x7fff001fef32 = t661;
    *(uint8_t*)0x7fff001fef31 = t662;
    *(uint64_t*)0x7fff001fef30 = v6258;

    // 0x1417832a2: mov qword ptr [r10 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t663;
    *(uint8_t*)0x7fff001fef96 = t664;
    *(uint8_t*)0x7fff001fef95 = t665;
    *(uint8_t*)0x7fff001fef94 = t666;
    *(uint8_t*)0x7fff001fef93 = t667;
    *(uint8_t*)0x7fff001fef92 = t668;
    *(uint8_t*)0x7fff001fef91 = t669;
    *(uint64_t*)0x7fff001fef90 = v6293;

    // 0x1417832be: mov qword ptr [r10 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t670;
    *(uint8_t*)0x7fff001fef9e = t671;
    *(uint8_t*)0x7fff001fef9d = t672;
    *(uint8_t*)0x7fff001fef9c = t673;
    *(uint8_t*)0x7fff001fef9b = t674;
    *(uint8_t*)0x7fff001fef9a = t675;
    *(uint8_t*)0x7fff001fef99 = t676;
    *(uint64_t*)0x7fff001fef98 = v6328;

    // 0x1417832c5: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v6192;

    // 0x1417832ea: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t684;
    *(uint8_t*)0x7fff001fefde = t685;
    *(uint8_t*)0x7fff001fefdd = t686;
    *(uint8_t*)0x7fff001fefdc = t687;
    *(uint8_t*)0x7fff001fefdb = t688;
    *(uint8_t*)0x7fff001fefda = t689;
    *(uint8_t*)0x7fff001fefd9 = t690;
    *(uint64_t*)0x7fff001fefd8 = v6382;

    // 0x14178331e: mov qword ptr [r10 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v6449;

    // 0x141783329: mov qword ptr [r10 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v6468;

    // 0x1403d22ab: call qword ptr [rsp + 8]
    *(uint64_t*)0x7fff001feff8 = 0x1403d22af;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t698;
    *(uint8_t*)0x7fff001feff6 = t699;
    *(uint8_t*)0x7fff001feff5 = t700;
    *(uint8_t*)0x7fff001feff4 = t701;
    *(uint8_t*)0x7fff001feff3 = t702;
    *(uint8_t*)0x7fff001feff2 = t703;
    *(uint8_t*)0x7fff001feff1 = t704;
    *(uint64_t*)0x7fff001feff0 = v6658;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t705;
    *(uint8_t*)0x7fff001fefee = t706;
    *(uint8_t*)0x7fff001fefed = t707;
    *(uint8_t*)0x7fff001fefec = t708;
    *(uint8_t*)0x7fff001fefeb = t709;
    *(uint8_t*)0x7fff001fefea = t710;
    *(uint8_t*)0x7fff001fefe9 = t711;
    *(uint64_t*)0x7fff001fefe8 = v6634;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t712;
    *(uint8_t*)0x7fff001fefe6 = t713;
    *(uint8_t*)0x7fff001fefe5 = t714;
    *(uint8_t*)0x7fff001fefe4 = t715;
    *(uint8_t*)0x7fff001fefe3 = t716;
    *(uint8_t*)0x7fff001fefe2 = t717;
    *(uint8_t*)0x7fff001fefe1 = t718;
    *(uint64_t*)0x7fff001fefe0 = v6642;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t719;
    *(uint8_t*)0x7fff001fefde = t720;
    *(uint8_t*)0x7fff001fefdd = t721;
    *(uint8_t*)0x7fff001fefdc = t722;
    *(uint8_t*)0x7fff001fefdb = t723;
    *(uint8_t*)0x7fff001fefda = t724;
    *(uint8_t*)0x7fff001fefd9 = t725;
    *(uint64_t*)0x7fff001fefd8 = v6674;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t726;
    *(uint8_t*)0x7fff001fefd6 = t727;
    *(uint8_t*)0x7fff001fefd5 = t728;
    *(uint8_t*)0x7fff001fefd4 = t729;
    *(uint8_t*)0x7fff001fefd3 = t730;
    *(uint8_t*)0x7fff001fefd2 = t731;
    *(uint8_t*)0x7fff001fefd1 = t732;
    *(uint64_t*)0x7fff001fefd0 = v6672;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v6678;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v6789;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t740;
    *(uint8_t*)0x7fff001fee76 = t741;
    *(uint8_t*)0x7fff001fee75 = t742;
    *(uint8_t*)0x7fff001fee74 = t743;
    *(uint8_t*)0x7fff001fee73 = t744;
    *(uint8_t*)0x7fff001fee72 = t745;
    *(uint8_t*)0x7fff001fee71 = t746;
    *(uint64_t*)0x7fff001fee70 = v6774;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v6632;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t747;
    *(uint8_t*)0x7fff001fee96 = t748;
    *(uint8_t*)0x7fff001fee95 = t749;
    *(uint8_t*)0x7fff001fee94 = t750;
    *(uint8_t*)0x7fff001fee93 = t751;
    *(uint8_t*)0x7fff001fee92 = t752;
    *(uint8_t*)0x7fff001fee91 = t753;
    *(uint64_t*)0x7fff001fee90 = v6831;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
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
    *(uint8_t*)0x7fff001feecf = t754;
    *(uint8_t*)0x7fff001feece = t755;
    *(uint8_t*)0x7fff001feecd = t756;
    *(uint8_t*)0x7fff001feecc = t757;
    *(uint8_t*)0x7fff001feecb = t758;
    *(uint8_t*)0x7fff001feeca = t759;
    *(uint8_t*)0x7fff001feec9 = t760;
    *(uint64_t*)0x7fff001feec8 = v6828;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6770;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v7046;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v7060;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7094;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v7107;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t761;
    *(uint8_t*)0x7fff001fee26 = t762;
    *(uint8_t*)0x7fff001fee25 = t763;
    *(uint8_t*)0x7fff001fee24 = t764;
    *(uint8_t*)0x7fff001fee23 = t765;
    *(uint8_t*)0x7fff001fee22 = t766;
    *(uint8_t*)0x7fff001fee21 = t767;
    *(uint64_t*)0x7fff001fee20 = v6822;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v7169;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t768;
    *(uint8_t*)0x7fff001fef2e = t769;
    *(uint8_t*)0x7fff001fef2d = t770;
    *(uint8_t*)0x7fff001fef2c = t771;
    *(uint8_t*)0x7fff001fef2b = t772;
    *(uint8_t*)0x7fff001fef2a = t773;
    *(uint8_t*)0x7fff001fef29 = t774;
    *(uint64_t*)0x7fff001fef28 = v6652;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7185;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t775;
    *(uint8_t*)0x7fff001fef3e = t776;
    *(uint8_t*)0x7fff001fef3d = t777;
    *(uint8_t*)0x7fff001fef3c = t778;
    *(uint8_t*)0x7fff001fef3b = t779;
    *(uint8_t*)0x7fff001fef3a = t780;
    *(uint8_t*)0x7fff001fef39 = t781;
    *(uint64_t*)0x7fff001fef38 = v6656;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t782;
    *(uint8_t*)0x7fff001fef46 = t783;
    *(uint8_t*)0x7fff001fef45 = t784;
    *(uint8_t*)0x7fff001fef44 = t785;
    *(uint8_t*)0x7fff001fef43 = t786;
    *(uint8_t*)0x7fff001fef42 = t787;
    *(uint8_t*)0x7fff001fef41 = t788;
    *(uint64_t*)0x7fff001fef40 = v6834;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v6660;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t789;
    *(uint8_t*)0x7fff001fef66 = t790;
    *(uint8_t*)0x7fff001fef65 = t791;
    *(uint8_t*)0x7fff001fef64 = t792;
    *(uint8_t*)0x7fff001fef63 = t793;
    *(uint8_t*)0x7fff001fef62 = t794;
    *(uint8_t*)0x7fff001fef61 = t795;
    *(uint64_t*)0x7fff001fef60 = v6664;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v6666;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t796;
    *(uint8_t*)0x7fff001fef96 = t797;
    *(uint8_t*)0x7fff001fef95 = t798;
    *(uint8_t*)0x7fff001fef94 = t799;
    *(uint8_t*)0x7fff001fef93 = t800;
    *(uint8_t*)0x7fff001fef92 = t801;
    *(uint8_t*)0x7fff001fef91 = t802;
    *(uint64_t*)0x7fff001fef90 = v7182;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t803;
    *(uint8_t*)0x7fff001fef9e = t804;
    *(uint8_t*)0x7fff001fef9d = t805;
    *(uint8_t*)0x7fff001fef9c = t806;
    *(uint8_t*)0x7fff001fef9b = t807;
    *(uint8_t*)0x7fff001fef9a = t808;
    *(uint8_t*)0x7fff001fef99 = t809;
    *(uint64_t*)0x7fff001fef98 = v6825;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t810;
    *(uint8_t*)0x7fff001fefb6 = t811;
    *(uint8_t*)0x7fff001fefb5 = t812;
    *(uint8_t*)0x7fff001fefb4 = t813;
    *(uint8_t*)0x7fff001fefb3 = t814;
    *(uint8_t*)0x7fff001fefb2 = t815;
    *(uint8_t*)0x7fff001fefb1 = t816;
    *(uint64_t*)0x7fff001fefb0 = v6678;

    // 0x1403d22c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7456;

    // 0x14171c42b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7489;

    // 0x14171c43c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7510;

    // 0x141782734: push rbp
    *(uint8_t*)0x7fff001fee37 = t789;
    *(uint8_t*)0x7fff001fee36 = t790;
    *(uint8_t*)0x7fff001fee35 = t791;
    *(uint8_t*)0x7fff001fee34 = t792;
    *(uint8_t*)0x7fff001fee33 = t793;
    *(uint8_t*)0x7fff001fee32 = t794;
    *(uint8_t*)0x7fff001fee31 = t795;
    *(uint64_t*)0x7fff001fee30 = v6664;

    // 0x141782747: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7571;

    // 0x141782767: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf06f9dedba67e8d0;

    // 0x14178276d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7605;

    // 0x141782792: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8952c60c3b826287;

    // 0x141782799: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7653;

    // 0x1417827a9: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x8952c60c3b826288;

    // 0x1417827b3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7683;

    // 0x1417827e4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t817;
    *(uint8_t*)0x7fff001fee26 = t818;
    *(uint8_t*)0x7fff001fee25 = t819;
    *(uint8_t*)0x7fff001fee24 = t820;
    *(uint8_t*)0x7fff001fee23 = t821;
    *(uint8_t*)0x7fff001fee22 = t822;
    *(uint8_t*)0x7fff001fee21 = t823;
    *(uint64_t*)0x7fff001fee20 = v7747;

    // 0x1417827f4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4bef6fd0c62353e3;

    // 0x1417827fb: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v7783;

    // 0x14178280e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4bef6fd0c62353e4;

    // 0x141782815: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7813;

    // 0x141782829: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v7586;

    // 0x14178283e: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v7452;

    // 0x141782852: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7864;

    // 0x1417828d9: cmp edx, 0xcb11ac
    *(bytes<0>*)<sym> = 0xff358edf;

    // 0x1417828e6: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfdfee8;

    // 0x141782924: cmp edx, 0xa353f1
    *(bytes<0>*)<sym> = 0xff6a85db;

    // 0x14178292f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x6a85db;

    // 0x141782944: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0xbbfc5f;

    // 0x141782953: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xbbfc5f;

    // 0x14178297c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8308;

    // 0x1417829ba: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8365;

    // 0x1417829ef: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8442;

    // 0x1417829f7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t824;
    *(uint8_t*)0x7fff001fed9e = t825;
    *(uint8_t*)0x7fff001fed9d = t826;
    *(uint8_t*)0x7fff001fed9c = t827;
    *(uint8_t*)0x7fff001fed9b = t828;
    *(uint8_t*)0x7fff001fed9a = t829;
    *(uint8_t*)0x7fff001fed99 = t830;
    *(uint64_t*)0x7fff001fed98 = v8455;

    // 0x141782a02: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t831;
    *(uint8_t*)0x7fff001fed8e = t832;
    *(uint8_t*)0x7fff001fed8d = t833;
    *(uint8_t*)0x7fff001fed8c = t834;
    *(uint8_t*)0x7fff001fed8b = t835;
    *(uint8_t*)0x7fff001fed8a = t836;
    *(uint8_t*)0x7fff001fed89 = t837;
    *(uint64_t*)0x7fff001fed88 = v8468;

    // 0x141782a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t838;
    *(uint8_t*)0x7fff001fedf6 = t839;
    *(uint8_t*)0x7fff001fedf5 = t840;
    *(uint8_t*)0x7fff001fedf4 = t841;
    *(uint8_t*)0x7fff001fedf3 = t842;
    *(uint8_t*)0x7fff001fedf2 = t843;
    *(uint8_t*)0x7fff001fedf1 = t844;
    *(uint64_t*)0x7fff001fedf0 = v8481;

    // 0x141782a22: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t845;
    *(uint8_t*)0x7fff001fed6e = t846;
    *(uint8_t*)0x7fff001fed6d = t847;
    *(uint8_t*)0x7fff001fed6c = t848;
    *(uint8_t*)0x7fff001fed6b = t849;
    *(uint8_t*)0x7fff001fed6a = t850;
    *(uint8_t*)0x7fff001fed69 = t851;
    *(uint64_t*)0x7fff001fed68 = v8496;

    // 0x141782a37: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t852;
    *(uint8_t*)0x7fff001fed76 = t853;
    *(uint8_t*)0x7fff001fed75 = t854;
    *(uint8_t*)0x7fff001fed74 = t855;
    *(uint8_t*)0x7fff001fed73 = t856;
    *(uint8_t*)0x7fff001fed72 = t857;
    *(uint8_t*)0x7fff001fed71 = t858;
    *(uint64_t*)0x7fff001fed70 = v8511;

    // 0x141782a42: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v8434;

    // 0x141782a89: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8600;

    // 0x141782ac8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8664;

    // 0x141782b07: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8728;

    // 0x141782b46: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8792;

    // 0x141782c3c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v8973;

    // 0x141782cb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90fb438c92bae3ae;

    // 0x141782d71: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9414;

    // 0x141782d82: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v9225;

    // 0x141782dce: cmp r10, rcx
    *(bytes<0>*)<sym> = t859;

    // 0x141782e00: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9592;

    // 0x141782e0e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t860;
    *(uint8_t*)0x7fff001fedc6 = t861;
    *(uint8_t*)0x7fff001fedc5 = t862;
    *(uint8_t*)0x7fff001fedc4 = t863;
    *(uint8_t*)0x7fff001fedc3 = t864;
    *(uint8_t*)0x7fff001fedc2 = t865;
    *(uint8_t*)0x7fff001fedc1 = t866;
    *(uint64_t*)0x7fff001fedc0 = v9621;

    // 0x141782eea: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9883;

    // 0x141782f05: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t867;
    *(uint8_t*)0x7fff001fedfe = t868;
    *(uint8_t*)0x7fff001fedfd = t869;
    *(uint8_t*)0x7fff001fedfc = t870;
    *(uint8_t*)0x7fff001fedfb = t871;
    *(uint8_t*)0x7fff001fedfa = t872;
    *(uint8_t*)0x7fff001fedf9 = t873;
    *(uint64_t*)0x7fff001fedf8 = v8509;

    // 0x141782f3a: cmp r10, rcx
    *(bytes<0>*)<sym> = t874;

    // 0x141782f6f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10046;

    // 0x14178311d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10564;

    // 0x141783158: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10617;

    // 0x1417831a4: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v10425;

    // 0x1417831b6: mov qword ptr [rdx], r10
    *(uint64_t*)0x7fff001fee40 = v10572;

    // 0x1417831b9: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t875;
    *(uint8_t*)0x7fff001fee4e = t876;
    *(uint8_t*)0x7fff001fee4d = t877;
    *(uint8_t*)0x7fff001fee4c = t878;
    *(uint8_t*)0x7fff001fee4b = t879;
    *(uint8_t*)0x7fff001fee4a = t880;
    *(uint8_t*)0x7fff001fee49 = t881;
    *(uint64_t*)0x7fff001fee48 = v10766;

    // 0x141783215: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v10806;

    // 0x14178322a: mov qword ptr [r10 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v10915;

    // 0x141783261: mov qword ptr [r10 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v10988;

    // 0x141783283: mov qword ptr [r10 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v11030;

    // 0x1417832a2: mov qword ptr [r10 + 0x150], r11
    *(uint64_t*)0x7fff001fef90 = v11065;

    // 0x1417832be: mov qword ptr [r10 + 0x158], r11
    *(uint64_t*)0x7fff001fef98 = v11100;

    // 0x1417832c5: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t882;
    *(uint8_t*)0x7fff001fefb6 = t883;
    *(uint8_t*)0x7fff001fefb5 = t884;
    *(uint8_t*)0x7fff001fefb4 = t885;
    *(uint8_t*)0x7fff001fefb3 = t886;
    *(uint8_t*)0x7fff001fefb2 = t887;
    *(uint8_t*)0x7fff001fefb1 = t888;
    *(uint64_t*)0x7fff001fefb0 = v10964;

    // 0x1417832ea: mov qword ptr [r10 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v11154;

    // 0x14178331e: mov qword ptr [r10 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11221;

    // 0x141783329: mov qword ptr [r10 + 0x1a8], rbx
    *(uint64_t*)0x7fff001fefe8 = v11240;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11380;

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
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t889;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v7423;
    *(uint8_t*)0x7fff001ff036 = v7424;
    *(uint8_t*)0x7fff001ff035 = v7425;
    *(uint8_t*)0x7fff001ff034 = v7426;
    *(uint8_t*)0x7fff001ff033 = v7427;
    *(uint8_t*)0x7fff001ff032 = v7428;
    *(uint8_t*)0x7fff001ff031 = v7429;
    *(uint8_t*)0x7fff001ff030 = v7430;
    *(uint8_t*)0x7fff001ff02f = v11120;
    *(uint8_t*)0x7fff001ff02e = v11121;
    *(uint8_t*)0x7fff001ff02d = v11122;
    *(uint8_t*)0x7fff001ff02c = v11123;
    *(uint8_t*)0x7fff001ff02b = v11124;
    *(uint8_t*)0x7fff001ff02a = v11125;
    *(uint8_t*)0x7fff001ff029 = v11126;
    *(uint128_t*)0x7fff001ff028 = v11466;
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
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t890;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v7314;
    *(uint8_t*)0x7fff001fefe6 = v7315;
    *(uint8_t*)0x7fff001fefe5 = v7316;
    *(uint8_t*)0x7fff001fefe4 = v7317;
    *(uint8_t*)0x7fff001fefe3 = v7318;
    *(uint8_t*)0x7fff001fefe2 = v7319;
    *(uint8_t*)0x7fff001fefe1 = v7320;
    *(uint8_t*)0x7fff001fefdf = v7303;
    *(uint8_t*)0x7fff001fefde = v7304;
    *(uint8_t*)0x7fff001fefdd = v7305;
    *(uint8_t*)0x7fff001fefdc = v7306;
    *(uint8_t*)0x7fff001fefdb = v7307;
    *(uint8_t*)0x7fff001fefda = v7308;
    *(uint8_t*)0x7fff001fefd9 = v7309;
    *(uint128_t*)0x7fff001fefd8 = v11617;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t891;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v7273;
    *(uint8_t*)0x7fff001fefc6 = v7274;
    *(uint8_t*)0x7fff001fefc5 = v7275;
    *(uint8_t*)0x7fff001fefc4 = v7276;
    *(uint8_t*)0x7fff001fefc3 = v7277;
    *(uint8_t*)0x7fff001fefc2 = v7278;
    *(uint8_t*)0x7fff001fefc1 = v7279;
    *(uint8_t*)0x7fff001fefc0 = v7280;
    *(uint8_t*)0x7fff001fefbf = v7262;
    *(uint8_t*)0x7fff001fefbe = v7263;
    *(uint8_t*)0x7fff001fefbd = v7264;
    *(uint8_t*)0x7fff001fefbc = v7265;
    *(uint8_t*)0x7fff001fefbb = v7266;
    *(uint8_t*)0x7fff001fefba = v7267;
    *(uint8_t*)0x7fff001fefb9 = v7268;
    *(uint128_t*)0x7fff001fefb8 = v11678;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t892;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v7251;
    *(uint8_t*)0x7fff001fefb6 = v7252;
    *(uint8_t*)0x7fff001fefb5 = v7253;
    *(uint8_t*)0x7fff001fefb4 = v7254;
    *(uint8_t*)0x7fff001fefb3 = v7255;
    *(uint8_t*)0x7fff001fefb2 = v7256;
    *(uint8_t*)0x7fff001fefb1 = v7257;
    *(uint8_t*)0x7fff001fefaf = v11039;
    *(uint8_t*)0x7fff001fefae = v11040;
    *(uint8_t*)0x7fff001fefad = v11041;
    *(uint8_t*)0x7fff001fefac = v11042;
    *(uint8_t*)0x7fff001fefab = v11043;
    *(uint8_t*)0x7fff001fefaa = v11044;
    *(uint8_t*)0x7fff001fefa9 = v11045;
    *(uint128_t*)0x7fff001fefa8 = v11709;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t893;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v7229;
    *(uint8_t*)0x7fff001fefa6 = v7230;
    *(uint8_t*)0x7fff001fefa5 = v7231;
    *(uint8_t*)0x7fff001fefa4 = v7232;
    *(uint8_t*)0x7fff001fefa3 = v7233;
    *(uint8_t*)0x7fff001fefa2 = v7234;
    *(uint8_t*)0x7fff001fefa1 = v7235;
    *(uint8_t*)0x7fff001fef9f = v7210;
    *(uint8_t*)0x7fff001fef9e = v7211;
    *(uint8_t*)0x7fff001fef9d = v7212;
    *(uint8_t*)0x7fff001fef9c = v7213;
    *(uint8_t*)0x7fff001fef9b = v7214;
    *(uint8_t*)0x7fff001fef9a = v7215;
    *(uint8_t*)0x7fff001fef99 = v7216;
    *(uint128_t*)0x7fff001fef98 = v11740;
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
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t894;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v6922;
    *(uint8_t*)0x7fff001feef6 = v6923;
    *(uint8_t*)0x7fff001feef5 = v6924;
    *(uint8_t*)0x7fff001feef4 = v6925;
    *(uint8_t*)0x7fff001feef3 = v6926;
    *(uint8_t*)0x7fff001feef2 = v6927;
    *(uint8_t*)0x7fff001feef1 = v6928;
    *(uint8_t*)0x7fff001feeef = v6903;
    *(uint8_t*)0x7fff001feeee = v6904;
    *(uint8_t*)0x7fff001feeed = v6905;
    *(uint8_t*)0x7fff001feeec = v6906;
    *(uint8_t*)0x7fff001feeeb = v6907;
    *(uint8_t*)0x7fff001feeea = v6908;
    *(uint8_t*)0x7fff001feee9 = v6909;
    *(uint128_t*)0x7fff001feee8 = v12071;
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
    *(bytes<0>*)<sym> = t895;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10782;
    *(uint8_t*)0x7fff001feec6 = v10783;
    *(uint8_t*)0x7fff001feec5 = v10784;
    *(uint8_t*)0x7fff001feec4 = v10785;
    *(uint8_t*)0x7fff001feec3 = v10786;
    *(uint8_t*)0x7fff001feec2 = v10787;
    *(uint8_t*)0x7fff001feec1 = v10788;
    *(uint8_t*)0x7fff001feebf = v10771;
    *(uint8_t*)0x7fff001feebe = v10772;
    *(uint8_t*)0x7fff001feebd = v10773;
    *(uint8_t*)0x7fff001feebc = v10774;
    *(uint8_t*)0x7fff001feebb = v10775;
    *(uint8_t*)0x7fff001feeba = v10776;
    *(uint8_t*)0x7fff001feeb9 = v10777;
    *(uint128_t*)0x7fff001feeb8 = v12162;

    // 0x141e3b3d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v12217;

    // 0x141e3b3e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = 0x56;
    *(uint8_t*)0x7fff001ff05e = 0x28;
    *(uint8_t*)0x7fff001ff05d = 0x46;
    *(uint8_t*)0x7fff001ff05c = 0xad;
    *(uint8_t*)0x7fff001ff05b = 0x7c;
    *(uint8_t*)0x7fff001ff05a = 0x6;
    *(uint8_t*)0x7fff001ff059 = 0x98;
    *(uint64_t*)0x7fff001ff058 = v12238;

    // 0x141ccb8dc: push rbp
    *(uint8_t*)0x7fff001feea7 = t896;
    *(uint8_t*)0x7fff001feea6 = t897;
    *(uint8_t*)0x7fff001feea5 = t898;
    *(uint8_t*)0x7fff001feea4 = t899;
    *(uint8_t*)0x7fff001feea3 = t900;
    *(uint8_t*)0x7fff001feea2 = t901;
    *(uint8_t*)0x7fff001feea1 = t902;
    *(uint64_t*)0x7fff001feea0 = v11376;

    // 0x141ccb8eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fedb7 = 0x98;
    *(uint8_t*)0x7fff001fedb6 = 0x7f;
    *(uint8_t*)0x7fff001fedb5 = 0xae;
    *(uint8_t*)0x7fff001fedb4 = 0x43;
    *(uint8_t*)0x7fff001fedb3 = 0x5e;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0x6a;
    *(uint64_t*)0x7fff001fedb0 = v12299;

    // 0x141ccb8f7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fedd7 = t903;
    *(uint8_t*)0x7fff001fedd6 = t904;
    *(uint8_t*)0x7fff001fedd5 = t905;
    *(uint8_t*)0x7fff001fedd4 = t906;
    *(uint8_t*)0x7fff001fedd3 = t907;
    *(uint8_t*)0x7fff001fedd2 = t908;
    *(uint8_t*)0x7fff001fedd1 = t909;
    *(uint64_t*)0x7fff001fedd0 = v12312;

    // 0x141ccb91d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xddba1754a304f57d;

    // 0x141ccb920: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee9e = 0x1;

    // 0x141ccb931: cmp r9, rax
    *(bytes<0>*)<sym> = 0xddba1754a304f57e;

    // 0x141ccb94c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea3391a459e4350a;

    // 0x141ccb953: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee88 = v12388;

    // 0x141ccb961: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea3391a459e43509;

    // 0x141ccb967: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee9f = 0x1;

    // 0x141ccb9a2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fedcf = t910;
    *(uint8_t*)0x7fff001fedce = t911;
    *(uint8_t*)0x7fff001fedcd = t912;
    *(uint8_t*)0x7fff001fedcc = t913;
    *(uint8_t*)0x7fff001fedcb = t914;
    *(uint8_t*)0x7fff001fedca = t915;
    *(uint8_t*)0x7fff001fedc9 = t916;
    *(uint64_t*)0x7fff001fedc8 = v12480;

    // 0x141ccb9ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12493;

    // 0x141ccb9bd: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fee50 = v12506;

    // 0x141ccb9d1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fed57 = t917;
    *(uint8_t*)0x7fff001fed56 = t918;
    *(uint8_t*)0x7fff001fed55 = t919;
    *(uint8_t*)0x7fff001fed54 = t920;
    *(uint8_t*)0x7fff001fed53 = t921;
    *(uint8_t*)0x7fff001fed52 = t922;
    *(uint8_t*)0x7fff001fed51 = t923;
    *(uint64_t*)0x7fff001fed50 = v12521;

    // 0x141ccb9e0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0x51;
    *(uint8_t*)0x7fff001fee0d = 0xaf;
    *(uint8_t*)0x7fff001fee0c = 0xd7;
    *(uint8_t*)0x7fff001fee0b = 0xed;
    *(uint8_t*)0x7fff001fee0a = 0x55;
    *(uint8_t*)0x7fff001fee09 = 0x8c;
    *(uint64_t*)0x7fff001fee08 = v12534;

    // 0x141ccb9ef: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fed47 = t924;
    *(uint8_t*)0x7fff001fed46 = t925;
    *(uint8_t*)0x7fff001fed45 = t926;
    *(uint8_t*)0x7fff001fed44 = t927;
    *(uint8_t*)0x7fff001fed43 = t928;
    *(uint8_t*)0x7fff001fed42 = t929;
    *(uint8_t*)0x7fff001fed41 = t930;
    *(uint64_t*)0x7fff001fed40 = v12547;

    // 0x141ccb9fe: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12560;

    // 0x141ccba0d: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12573;

    // 0x141ccba1c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fedc7 = t931;
    *(uint8_t*)0x7fff001fedc6 = t932;
    *(uint8_t*)0x7fff001fedc5 = t933;
    *(uint8_t*)0x7fff001fedc4 = t934;
    *(uint8_t*)0x7fff001fedc3 = t935;
    *(uint8_t*)0x7fff001fedc2 = t936;
    *(uint8_t*)0x7fff001fedc1 = t937;
    *(uint64_t*)0x7fff001fedc0 = v12586;

    // 0x141ccba2b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12599;

    // 0x141ccba3c: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fedff = t924;
    *(uint8_t*)0x7fff001fedfe = t925;
    *(uint8_t*)0x7fff001fedfd = t926;
    *(uint8_t*)0x7fff001fedfc = t927;
    *(uint8_t*)0x7fff001fedfb = t928;
    *(uint8_t*)0x7fff001fedfa = t929;
    *(uint8_t*)0x7fff001fedf9 = t930;
    *(uint64_t*)0x7fff001fedf8 = v12547;

    // 0x141ccba74: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fedf8 = v12493;

    // 0x141ccbaac: mov qword ptr [rsi + rcx], r8
    *(uint64_t*)0x7fff001fedf8 = v12506;

    // 0x141ccbb04: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee78 = v12839;

    // 0x141ccbb32: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v12470;

    // 0x141ccbb3c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feddf = 0x1f;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x38;
    *(uint8_t*)0x7fff001feddc = 0x39;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0xa9;
    *(uint8_t*)0x7fff001fedd9 = 0xa9;
    *(uint64_t*)0x7fff001fedd8 = v12906;

    // 0x141ccbb5d: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001fee10 = v12936;

    // 0x141ccbb92: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fee20 = v12994;

    // 0x141ccbb9d: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v12519;

    // 0x141ccbba7: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fee68 = v13032;

    // 0x141ccbc10: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x8b6245d135dc3514;

    // 0x141ccbc21: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fedf8 = v12573;

    // 0x141ccbccd: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee70 = v13131;

    // 0x141ccbcd8: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v13381;

    // 0x141ccbcfc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fedf7 = 0x56;
    *(uint8_t*)0x7fff001fedf6 = 0x28;
    *(uint8_t*)0x7fff001fedf5 = 0x46;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0x6;
    *(uint8_t*)0x7fff001fedf1 = 0x98;
    *(uint64_t*)0x7fff001fedf0 = v12325;

    // 0x141ccbd06: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fee28 = v13433;

    // 0x141ccbd51: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xed;
    *(uint64_t*)0x7fff001fee58 = v13511;

    // 0x141ccbd58: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee90 = v13162;

    // 0x141ccbd60: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fee60 = v13549;

    // 0x141ccbd6e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee80 = v13566;

    // 0x141ccbd79: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001fee18 = v13593;

    // 0x141ccbd84: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13608;

    // 0x141ccbd8f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fee30 = v13623;

    // 0x141ccbda8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fee40 = v13651;

    // 0x141ccbdcd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fee48 = v13697;

    // 0x141ccbdd4: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v12194;

    // 0x141ccbe12: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fee38 = 0x54bfd;

    // 0x141ccbe21: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x3cfeee;

    // 0x141ccbe3c: mov qword ptr [r15 + r12], r13
    *(uint64_t*)0x7fff001fedf8 = v13861;

    // 0x141ccbe40: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffbde19b;

    // 0x141ccbe5a: mov qword ptr [rdx + r13], rax
    *(uint64_t*)0x7fff001fedf8 = v13894;

    // 0x141ccbeba: cmp qword ptr [rbp - 0x60], rax
    *(bytes<0>*)<sym> = 0x27e610340000000;

    // 0x141ccbec2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x11a265300000000;

    // 0x141ccbed6: mov qword ptr [rax + r8], r13
    *(uint64_t*)0x7fff001fedf8 = v13892;

    // 0x141ccbef2: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xfff768bf;

    // 0x141ccbf00: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7768bf;

    // 0x141ccbf15: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x766ba1;

    // 0x141ccbf38: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee17 = 0x97;
    *(uint8_t*)0x7fff001fee16 = 0x42;
    *(uint8_t*)0x7fff001fee15 = 0xf9;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0x2e;
    *(uint8_t*)0x7fff001fee12 = 0xdc;
    *(uint8_t*)0x7fff001fee11 = 0x7d;
    *(uint64_t*)0x7fff001fee10 = v14262;

    // 0x141ccbf76: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee27 = 0xe1;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x38;
    *(uint8_t*)0x7fff001fee24 = 0xb8;
    *(uint8_t*)0x7fff001fee23 = 0xa2;
    *(uint8_t*)0x7fff001fee22 = 0x9c;
    *(uint8_t*)0x7fff001fee21 = 0x39;
    *(uint64_t*)0x7fff001fee20 = v14332;

    // 0x141ccc0a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x98b71ad68e56757c;

    // 0x141ccc12c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee2f = 0xe4;
    *(uint8_t*)0x7fff001fee2e = 0xce;
    *(uint8_t*)0x7fff001fee2d = 0x39;
    *(uint8_t*)0x7fff001fee2c = 0x14;
    *(uint8_t*)0x7fff001fee2b = 0x18;
    *(uint8_t*)0x7fff001fee2a = 0x39;
    *(uint8_t*)0x7fff001fee29 = 0xe9;
    *(uint64_t*)0x7fff001fee28 = v14829;

    // 0x141ccc16f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee37 = 0x80;
    *(uint8_t*)0x7fff001fee36 = 0xc0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xb9;
    *(uint8_t*)0x7fff001fee33 = 0xca;
    *(uint8_t*)0x7fff001fee32 = 0xa1;
    *(uint8_t*)0x7fff001fee31 = 0x9b;
    *(uint64_t*)0x7fff001fee30 = v14909;

    // 0x141ccc18d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v14948;

    // 0x141ccc1bb: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x39;
    *(uint8_t*)0x7fff001fed9b = 0x7b;
    *(uint8_t*)0x7fff001fed9a = 0xa9;
    *(uint8_t*)0x7fff001fed99 = 0xa9;
    *(uint64_t*)0x7fff001fed98 = v14771;

    // 0x141ccc1f6: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee4f = 0x34;
    *(uint8_t*)0x7fff001fee4e = 0x9e;
    *(uint8_t*)0x7fff001fee4d = 0x97;
    *(uint8_t*)0x7fff001fee4c = 0x58;
    *(uint8_t*)0x7fff001fee4b = 0xc3;
    *(uint8_t*)0x7fff001fee4a = 0xa4;
    *(uint8_t*)0x7fff001fee49 = 0x7a;
    *(uint64_t*)0x7fff001fee48 = v15073;

    // 0x141ccc20a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v15097;

    // 0x141ccc2c2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee3f = 0x1c;
    *(uint8_t*)0x7fff001fee3e = 0xb1;
    *(uint8_t*)0x7fff001fee3d = 0xa5;
    *(uint8_t*)0x7fff001fee3c = 0xd3;
    *(uint8_t*)0x7fff001fee3b = 0xed;
    *(uint8_t*)0x7fff001fee3a = 0xad;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = v15324;

    // 0x141ccc302: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0xae;
    *(uint8_t*)0x7fff001fee43 = 0x28;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0x45;
    *(uint64_t*)0x7fff001fee40 = v15404;

    // 0x141ccc320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v15443;

    // 0x141ccc371: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0xa6;
    *(uint8_t*)0x7fff001fed85 = 0x41;
    *(uint8_t*)0x7fff001fed84 = 0x1f;
    *(uint8_t*)0x7fff001fed83 = 0xd5;
    *(uint8_t*)0x7fff001fed82 = 0x3a;
    *(uint8_t*)0x7fff001fed81 = 0x17;
    *(uint64_t*)0x7fff001fed80 = v15538;

    // 0x141ccc386: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v15562;

    // 0x141ccc3b9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed7f = 0xb2;
    *(uint8_t*)0x7fff001fed7e = 0xc9;
    *(uint8_t*)0x7fff001fed7d = 0x6a;
    *(uint8_t*)0x7fff001fed7c = 0x21;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0x82;
    *(uint8_t*)0x7fff001fed79 = 0x9;
    *(uint64_t*)0x7fff001fed78 = v15631;

    // 0x141ccc4a7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15899;

    // 0x141ccc4f4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd3abd9ef486fb4a7;

    // 0x141ccc506: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0x39;
    *(uint8_t*)0x7fff001fed8b = 0x7b;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0xa9;
    *(uint64_t*)0x7fff001fed88 = v16011;

    // 0x141ccc548: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee1f = 0xd2;
    *(uint8_t*)0x7fff001fee1e = 0xdd;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0xf7;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0xfc;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v16088;

    // 0x141ccc59d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16075;

    // 0x141ccc5ab: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee87 = 0xaa;
    *(uint8_t*)0x7fff001fee86 = 0xc4;
    *(uint8_t*)0x7fff001fee85 = 0x33;
    *(uint8_t*)0x7fff001fee84 = 0x7a;
    *(uint8_t*)0x7fff001fee83 = 0x97;
    *(uint8_t*)0x7fff001fee82 = 0xe4;
    *(uint8_t*)0x7fff001fee81 = 0xc9;
    *(uint64_t*)0x7fff001fee80 = v16223;

    // 0x141ccc600: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001feda7 = t938;
    *(uint8_t*)0x7fff001feda6 = t939;
    *(uint8_t*)0x7fff001feda5 = t940;
    *(uint8_t*)0x7fff001feda4 = t941;
    *(uint8_t*)0x7fff001feda3 = t942;
    *(uint8_t*)0x7fff001feda2 = t943;
    *(uint8_t*)0x7fff001feda1 = t944;
    *(uint64_t*)0x7fff001feda0 = v16359;

    // 0x141ccc646: and ecx, 0x2370f3
    *(bytes<0>*)<sym> = t945;

    // 0x141ccc64c: cmp rsi, rdx
    *(bytes<0>*)<sym> = t946;

    // 0x141ccc64f: adc r14d, 0
    *(bytes<0>*)<sym> = t947;

    // 0x141ccc656: cmp rsi, rax
    *(bytes<0>*)<sym> = t948;

    // 0x141ccc659: sbb r14d, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x141ccc66e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x38;
    *(uint8_t*)0x7fff001fedfc = 0xb8;
    *(uint8_t*)0x7fff001fedfb = 0xa2;
    *(uint8_t*)0x7fff001fedfa = 0x9c;
    *(uint8_t*)0x7fff001fedf9 = 0x39;
    *(uint64_t*)0x7fff001fedf8 = v16489;

    // 0x141ccc672: add r14d, 0x11b879
    *(bytes<0>*)<sym> = t950;

    // 0x141ccc68d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16265;

    // 0x141ccc6ba: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16348;

    // 0x141ccc71e: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccc726: cmp r9, rax
    *(bytes<0>*)<sym> = v16682;

    // 0x141ccc76a: mov esi, r10d
    *(bytes<0>*)<sym> = t951;

    // 0x141ccc76d: and esi, 0xfff80
    *(bytes<0>*)<sym> = t952;

    // 0x141ccc773: shr esi, 7
    *(bytes<0>*)<sym> = t953;

    // 0x141ccc780: and r10d, 0x7f
    *(bytes<0>*)<sym> = t954;

    // 0x141ccc7c6: mov ebx, eax
    *(bytes<0>*)<sym> = t955;

    // 0x141ccc7c8: and ebx, esi
    *(bytes<0>*)<sym> = t956;

    // 0x141ccc7ca: cmp r10, rdx
    *(bytes<0>*)<sym> = t957;

    // 0x141ccc7cd: adc eax, esi
    *(bytes<0>*)<sym> = t958;

    // 0x141ccc7d2: cmp r10, r9
    *(bytes<0>*)<sym> = t959;

    // 0x141ccc7d5: sbb eax, ebx
    *(bytes<0>*)<sym> = t960;

    // 0x141ccc818: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee57 = t961;
    *(uint8_t*)0x7fff001fee56 = t962;
    *(uint8_t*)0x7fff001fee55 = t963;
    *(uint8_t*)0x7fff001fee54 = t964;
    *(uint8_t*)0x7fff001fee53 = t965;
    *(uint8_t*)0x7fff001fee52 = t966;
    *(uint8_t*)0x7fff001fee51 = t967;
    *(uint64_t*)0x7fff001fee50 = v17104;

    // 0x141ccc83b: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xfffffe397ba9a9fe;

    // 0x141ccc846: cmp rbx, r15
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ccc96f: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001feebf = 0xaa;
    *(uint8_t*)0x7fff001feebe = 0xc4;
    *(uint8_t*)0x7fff001feebd = 0x33;
    *(uint8_t*)0x7fff001feebc = 0x7a;
    *(uint8_t*)0x7fff001feebb = 0x97;
    *(uint8_t*)0x7fff001feeba = 0xe4;
    *(uint8_t*)0x7fff001feeb9 = 0xc9;
    *(uint64_t*)0x7fff001feeb8 = v17536;

    // 0x141ccc979: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001feec7 = t968;
    *(uint8_t*)0x7fff001feec6 = t969;
    *(uint8_t*)0x7fff001feec5 = t970;
    *(uint8_t*)0x7fff001feec4 = t971;
    *(uint8_t*)0x7fff001feec3 = t972;
    *(uint8_t*)0x7fff001feec2 = t973;
    *(uint8_t*)0x7fff001feec1 = t974;
    *(uint64_t*)0x7fff001feec0 = v17549;

    // 0x141ccc97d: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001feeef = t975;
    *(uint8_t*)0x7fff001feeee = t976;
    *(uint8_t*)0x7fff001feeed = t977;
    *(uint8_t*)0x7fff001feeec = t978;
    *(uint8_t*)0x7fff001feeeb = t979;
    *(uint8_t*)0x7fff001feeea = t980;
    *(uint8_t*)0x7fff001feee9 = t981;
    *(uint64_t*)0x7fff001feee8 = v16609;

    // 0x141ccc981: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16819;

    // 0x141ccc989: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001fef47 = t982;
    *(uint8_t*)0x7fff001fef46 = t983;
    *(uint8_t*)0x7fff001fef45 = t984;
    *(uint8_t*)0x7fff001fef44 = t985;
    *(uint8_t*)0x7fff001fef43 = t986;
    *(uint8_t*)0x7fff001fef42 = t987;
    *(uint8_t*)0x7fff001fef41 = t988;
    *(uint64_t*)0x7fff001fef40 = v17584;

    // 0x141ccc990: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fefa7 = t989;
    *(uint8_t*)0x7fff001fefa6 = t990;
    *(uint8_t*)0x7fff001fefa5 = t991;
    *(uint8_t*)0x7fff001fefa4 = t992;
    *(uint8_t*)0x7fff001fefa3 = t993;
    *(uint8_t*)0x7fff001fefa2 = t994;
    *(uint8_t*)0x7fff001fefa1 = t995;
    *(uint64_t*)0x7fff001fefa0 = v17289;

    // 0x141ccc997: mov qword ptr [rsi + 0xf0], rbx
    *(uint8_t*)0x7fff001fefaf = 0xff;
    *(uint8_t*)0x7fff001fefae = 0x51;
    *(uint8_t*)0x7fff001fefad = 0xaf;
    *(uint8_t*)0x7fff001fefac = 0xd7;
    *(uint8_t*)0x7fff001fefab = 0xed;
    *(uint8_t*)0x7fff001fefaa = 0x55;
    *(uint8_t*)0x7fff001fefa9 = 0x8c;
    *(uint64_t*)0x7fff001fefa8 = v17383;

    // 0x141ccc99e: mov qword ptr [rsi + 0x100], r15
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v17437;

    // 0x141ccc9a5: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001ff00f = t996;
    *(uint8_t*)0x7fff001ff00e = t997;
    *(uint8_t*)0x7fff001ff00d = t998;
    *(uint8_t*)0x7fff001ff00c = t999;
    *(uint8_t*)0x7fff001ff00b = t1000;
    *(uint8_t*)0x7fff001ff00a = t1001;
    *(uint8_t*)0x7fff001ff009 = t1002;
    *(uint64_t*)0x7fff001ff008 = v17467;

    // 0x141ccc9ac: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001ff017 = t1003;
    *(uint8_t*)0x7fff001ff016 = t1004;
    *(uint8_t*)0x7fff001ff015 = t1005;
    *(uint8_t*)0x7fff001ff014 = t1006;
    *(uint8_t*)0x7fff001ff013 = t1007;
    *(uint8_t*)0x7fff001ff012 = t1008;
    *(uint8_t*)0x7fff001ff011 = t1009;
    *(uint64_t*)0x7fff001ff010 = v17493;

    // 0x141ccc9d2: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t1010;
    *(uint8_t*)0x7fff001ff02e = t1011;
    *(uint8_t*)0x7fff001ff02d = t1012;
    *(uint8_t*)0x7fff001ff02c = t1013;
    *(uint8_t*)0x7fff001ff02b = t1014;
    *(uint8_t*)0x7fff001ff02a = t1015;
    *(uint8_t*)0x7fff001ff029 = t1016;
    *(uint64_t*)0x7fff001ff028 = v17692;

    // 0x141ccca1c: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001ff057 = 0xde;
    *(uint8_t*)0x7fff001ff056 = 0x24;
    *(uint8_t*)0x7fff001ff055 = 0x28;
    *(uint8_t*)0x7fff001ff054 = 0x44;
    *(uint8_t*)0x7fff001ff053 = 0x98;
    *(uint8_t*)0x7fff001ff052 = 0x1b;
    *(uint8_t*)0x7fff001ff051 = 0x4;
    *(uint64_t*)0x7fff001ff050 = v17759;

    // 0x1403aa5b3: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3a;
    *(uint8_t*)0x7fff001feeb1 = 0xa5;
    *(uint64_t*)0x7fff001feeb0 = 0x1403aa5b8;
```
