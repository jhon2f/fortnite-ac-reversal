# Devirtualized pseudocode — chain bdll_1803c1e53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1e53` |
| seed | `0x95c2d53df8648afa` |
| insns_emulated | `2879` |
| expected_insns | `1054` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2525 |
| raw mem_writes | 3300 |
| stmts after lifting | 5825 |
| constant-only writes before fold | 3267 |
| constant-only writes after fold  | 3267 |
| byte-stores coalesced | 340 |
| stmts killed by DCE | 2664 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4352 ^ v4350)
    t2 = (v4354 * v4350)
    t3 = (v4365 >> 0x3c)
    t4 = (v4374 >> 0x20)
    t5 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
    t6 = (v4392 ^ v4390)
    t7 = (v4394 * v4390)
    t8 = (v4405 >> 0x3c)
    t9 = (v4414 >> 0x20)
   t10 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t11 = (v4383 ^ v4361)
   t12 = (v4430 * v4350)
   t13 = (v4423 ^ v4401)
   t14 = (v4441 * v4390)
   t15 = (v4448 ^ v4437)
   t16 = (v4459 ^ v4452)
   t17 = (v4470 ^ v4468)
   t18 = (v4472 * v4468)
   t19 = (v4483 >> 0x3c)
   t20 = (v4492 >> 0x20)
   t21 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t22 = (v4501 ^ v4479)
   t23 = (v4508 * v4468)
   t24 = (v4515 ^ v4437)
   t25 = (v4526 ^ v4519)
   t26 = (v4537 ^ v4535)
   t27 = (v4539 * v4535)
   t28 = (v4550 >> 0x3c)
   t29 = (v4559 >> 0x20)
   t30 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t31 = (v4528 | v4461)
   t32 = (v4568 ^ v4546)
   t33 = (v4582 * v4535)
   t34 = (v4589 ^ v4437)
   t35 = (v4600 ^ v4593)
   t36 = (v4602 | v4575)
   t37 = concat(0x0, ((v4678 == 1) ? 0x1 : 0x0))
   t38 = (v2805 ^ v4744)
   t39 = (v4746 * v4744)
   t40 = (v4757 >> 0x3c)
   t41 = (v4766 >> 0x20)
   t42 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t43 = (v4775 ^ v4753)
   t44 = (v4815 * v4744)
   t45 = (v4822 ^ v4437)
   t46 = (v4862 + v4854)
   t47 = (v5406 ^ v5402)
   t48 = (v5408 * v5402)
   t49 = (v5419 >> 0x3c)
   t50 = (v5428 >> 0x20)
   t51 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t52 = (v5437 ^ v5415)
   t53 = (v5453 ^ v5451)
   t54 = (v5457 * v5451)
   t55 = (v5468 >> 0x3c)
   t56 = (v5477 >> 0x20)
   t57 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t58 = (v5444 * v5402)
   t59 = (v5486 ^ v5464)
   t60 = (v5497 * v5451)
   t61 = (v5493 ^ v5504)
   t62 = (v5583 ^ v5581)
   t63 = (v5587 * v5581)
   t64 = (v5598 >> 0x3c)
   t65 = (v5607 >> 0x20)
   t66 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
   t67 = (v5616 ^ v5594)
   t68 = (v5640 * v5581)
   t69 = (v5647 ^ v5504)
   t70 = concat(extract<63:8>(v5455), ((v5666 == 1) ? 0x1 : 0x0))
   t71 = (v5676 ^ v5674)
   t72 = (v5678 * v5674)
   t73 = (v5689 >> 0x3c)
   t74 = (v5698 >> 0x20)
   t75 = (v5700 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
   t76 = (v5707 ^ v5685)
   t77 = (v5714 * v5674)
   t78 = (v5721 ^ v5504)
   t79 = concat(0x7fff001fed, ((v5740 == 1) ? 0x1 : 0x0))
   t80 = (v5790 ^ v5788)
   t81 = (v5792 * v5788)
   t82 = (v5803 >> 0x3c)
   t83 = (v5812 >> 0x20)
   t84 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
   t85 = (v5821 ^ v5799)
   t86 = (v5843 * v5788)
   t87 = (v5850 ^ v5504)
   t88 = (v5906 + v5898)
   t89 = concat(extract<63:8>(v5455), (((v5666 == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)))
   t90 = concat(extract<63:8>(v5455), ((((v5666 == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)) & ((v5740 == 1) ? 0x1 : 0x0)))
   t91 = zext<?>(v5947)
   t92 = zext<?>(v6036)
   t93 = -(v6016)
   t94 = (v6049 * v6037)
   t95 = (v6037 + v6041)
   t96 = (v6056 + v6074)
   t97 = (v6104 + v6096)
   t98 = (v6248 - v6250)
   t99 = (v6260 + v6250)
  t100 = (v6250 - v6203)
  t101 = (v6291 + v6283)
  t102 = (v6540 - v6542)
  t103 = (v6552 + v6542)
  t104 = (v6575 - v6577)
  t105 = (v6673 - v6577)
  t106 = (v6731 - v6733)
  t107 = (v6743 + v6733)
  t108 = concat(0xdb7ae, ((v5740 == 1) ? 0x1 : 0x0))
  t109 = concat(0xdb7ae, (((v5740 == 1) ? 0x1 : 0x0) & ((v5666 == 1) ? 0x1 : 0x0)))
  t110 = concat(0xdb7ae, ((((v5740 == 1) ? 0x1 : 0x0) & ((v5666 == 1) ? 0x1 : 0x0)) & ((v5575 == 1) ? 0x1 : 0x0)))
  t111 = zext<?>(v7733)
  t112 = (v7855 - v7847)
  t113 = (v7865 + v7857)
  t114 = (v8012 + v5854)
  t115 = (v9686 ^ v8279)
  t116 = (v10091 - v10093)
  t117 = (v10105 - v9811)
  t118 = (v9889 + v10162)
  t119 = (v9891 + v10162)
  t120 = (v10319 - v10221)
  t121 = (v10221 + v10305)
  t122 = -(v10498)
  t123 = (v10508 + v10498)
  t124 = (v10940 ^ v10936)
  t125 = (v10942 * v10936)
  t126 = (v10953 >> 0x3c)
  t127 = (v10962 >> 0x20)
  t128 = (v10964 >> (zext<64>(extract<7:0>(v10955)) & 0x3f))
  t129 = (v10802 ^ v10978)
  t130 = (v10980 * v10978)
  t131 = (v10991 >> 0x3c)
  t132 = (v11000 >> 0x20)
  t133 = (v11002 >> (zext<64>(extract<7:0>(v10993)) & 0x3f))
  t134 = (v10971 ^ v10949)
  t135 = (v11016 * v10936)
  t136 = (v11009 ^ v10987)
  t137 = (v11027 * v10978)
  t138 = (v11034 ^ v11023)
  t139 = (v11045 + v11038)
  t140 = (v11057 ^ v11055)
  t141 = (v11059 * v11055)
  t142 = (v11070 >> 0x3c)
  t143 = (v11079 >> 0x20)
  t144 = (v11081 >> (zext<64>(extract<7:0>(v11072)) & 0x3f))
  t145 = (v11088 ^ v11066)
  t146 = (v11095 * v11055)
  t147 = (v11102 ^ v11023)
  t148 = (v11113 ^ v11106)
  t149 = (v11124 ^ v11122)
  t150 = (v11137 * v11122)
  t151 = (v11148 >> 0x3c)
  t152 = (v11157 >> 0x20)
  t153 = (v11159 >> (zext<64>(extract<7:0>(v11150)) & 0x3f))
  t154 = (v11166 ^ v11144)
  t155 = (v11173 * v11122)
  t156 = (v11180 ^ v11023)
  t157 = (v11191 ^ v11184)
  t158 = (v11193 | v11115)
  t159 = concat(0x0, ((v11212 == 1) ? 0x1 : 0x0))
  t160 = (v11218 ^ v11216)
  t161 = (v11220 * v11216)
  t162 = (v11231 >> 0x3c)
  t163 = (v11240 >> 0x20)
  t164 = (v11242 >> (zext<64>(extract<7:0>(v11233)) & 0x3f))
  t165 = (v11249 ^ v11227)
  t166 = (v11256 * v11216)
  t167 = (v11263 ^ v11023)
  t168 = concat(0x0, ((v11289 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v11335)
  t170 = (v11336 * v11047)
  t171 = (v11455 - v11343)
  t172 = (v11457 + 0x4db11)
  t173 = (v11757 - v11343)
  t174 = (v11772 + v11764)
  t175 = (v11782 - v11473)
  t176 = (v11846 - v11343)
  t177 = (v11912 - v11885)
  t178 = (v11922 + v11914)
  t179 = (v11998 + v11343)
  t180 = (v11343 + v11885)
  t181 = (v12027 - v12019)
  t182 = (v12407 - v12019)
  t183 = (v12417 - v12323)
  t184 = (v12433 + v12425)
  t185 = (v11885 + v12000)
  t186 = (v12458 + v12323)
  t187 = (v12474 + v12466)
  t188 = (v12519 + v9702)
  t189 = (v12535 - v12531)
  t190 = (v12531 + v12511)
  t191 = (v12611 + v12607)
  t192 = (v12651 - v12653)
  t193 = (v12733 + v12653)
  t194 = (v12756 - v12758)
  t195 = -(v12758)
  t196 = (v12774 - v12768)
  t197 = (v12768 + v12758)
  t198 = (v12798 + v12790)
  t199 = (v12837 - v12387)
  t200 = (v12387 + v12858)
  t201 = -(v12862)
  t202 = (v12833 - v12862)
  t203 = (v12862 + v12878)
  t204 = (v12882 - v12878)
  t205 = (v12878 + v12858)
  t206 = (v12839 - v12906)
  t207 = (v12829 - v12967)
  t208 = (v12981 - v12967)
  t209 = (v12983 - v12977)
  t210 = (v12977 + v12967)
  t211 = (v13007 + v12999)
  t212 = concat(extract<63:8>(v12948), 0x0)
  t213 = concat(extract<63:8>(v12948), 0xa)
  t214 = zext<?>(v13059)
  t215 = (v13122 + v12511)
  t216 = (v12967 + v13166)
  t217 = (v13166 + v9811)
  t218 = (v13186 - v13182)
  t219 = (v13182 + v13156)
  t220 = (v13214 + v13206)
  t221 = (v13216 + v13202)
  t222 = (v13245 - v13243)
  t223 = (v13255 + v13243)
  t224 = (v13243 - v13278)
  t225 = (v13288 + v13278)
  t226 = zext<?>(v13338)
  t227 = (v13339 ^ v13311)
  t228 = (v13352 - v13343)
  t229 = (v13362 + v13343)
  t230 = -(v13592)
  t231 = (v13604 + v13592)
  t232 = (v13903 + v13893)
  t233 = (v13915 + v13913)
  t234 = (v13933 + v13925)
  t235 = (v14057 + v12488)
  t236 = (v14284 * v14185)
  t237 = zext<?>(v14301)
  t238 = (v14313 * v14302)
  t239 = (v14391 - v14321)
  t240 = (v14321 + v14277)
  t241 = (v14668 * v14325)
  t242 = (v14687 + v14659)
  t243 = (v14695 - v14687)
  t244 = (v14732 * v14325)
  t245 = (v14746 - v14740)
  t246 = (v15177 ^ v15173)
  t247 = (v15179 * v15173)
  t248 = (v15190 >> 0x3c)
  t249 = (v15199 >> 0x20)
  t250 = (v15201 >> (zext<64>(extract<7:0>(v15192)) & 0x3f))
  t251 = (v15208 ^ v15186)
  t252 = (v15222 * v15173)
  t253 = (v15235 ^ v15233)
  t254 = (v15237 * v15233)
  t255 = (v15248 >> 0x3c)
  t256 = (v15257 >> 0x20)
  t257 = (v15259 >> (zext<64>(extract<7:0>(v15250)) & 0x3f))
  t258 = (v15266 ^ v15244)
  t259 = (v15284 ^ v15282)
  t260 = (v15286 * v15282)
  t261 = (v15297 >> 0x3c)
  t262 = (v15306 >> 0x20)
  t263 = (v15308 >> (zext<64>(extract<7:0>(v15299)) & 0x3f))
  t264 = (v15280 * v15233)
  t265 = (v15315 ^ v15293)
  t266 = (v15326 * v15282)
  t267 = (v15333 ^ v15229)
  t268 = (v15346 ^ v15344)
  t269 = (v15348 * v15344)
  t270 = (v15359 >> 0x3c)
  t271 = (v15368 >> 0x20)
  t272 = (v15370 >> (zext<64>(extract<7:0>(v15361)) & 0x3f))
  t273 = (v15384 ^ v15337)
  t274 = (v15377 ^ v15355)
  t275 = (v15393 * v15344)
  t276 = (v15400 ^ v15229)
  t277 = (v15411 ^ v15404)
  t278 = (v15322 ^ v15229)
  t279 = (v15463 + v15445)
  t280 = (v15413 | v15386)
  t281 = concat(0x0, ((v15485 == 1) ? 0x1 : 0x0))
  t282 = (v15491 ^ v15489)
  t283 = (v15493 * v15489)
  t284 = (v15504 >> 0x3c)
  t285 = (v15513 >> 0x20)
  t286 = (v15515 >> (zext<64>(extract<7:0>(v15506)) & 0x3f))
  t287 = (v15522 ^ v15500)
  t288 = (v15529 * v15489)
  t289 = (v15536 ^ v15229)
  t290 = concat(0x0, ((v15555 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v15561)
  t292 = (v15586 ^ v15582)
  t293 = (v15588 * v15582)
  t294 = (v15599 >> 0x3c)
  t295 = (v15608 >> 0x20)
  t296 = (v15610 >> (zext<64>(extract<7:0>(v15601)) & 0x3f))
  t297 = (v15617 ^ v15595)
  t298 = (v15633 ^ v15631)
  t299 = (v15635 * v15631)
  t300 = (v15646 >> 0x3c)
  t301 = (v15655 >> 0x20)
  t302 = (v15657 >> (zext<64>(extract<7:0>(v15648)) & 0x3f))
  t303 = (v15624 * v15582)
  t304 = (v15664 ^ v15642)
  t305 = (v15675 * v15631)
  t306 = (v15682 ^ v15671)
  t307 = (v15695 ^ v15693)
  t308 = (v15697 * v15693)
  t309 = (v15708 >> 0x3c)
  t310 = (v15717 >> 0x20)
  t311 = (v15719 >> (zext<64>(extract<7:0>(v15710)) & 0x3f))
  t312 = (v15733 ^ v15686)
  t313 = (v15726 ^ v15704)
  t314 = (v15742 * v15693)
  t315 = (v15749 ^ v15671)
  t316 = (v15760 ^ v15753)
  t317 = (v15762 | v15735)
  t318 = (v15778 ^ v15776)
  t319 = (v15780 * v15776)
  t320 = (v15791 >> 0x3c)
  t321 = (v15800 >> 0x20)
  t322 = (v15802 >> (zext<64>(extract<7:0>(v15793)) & 0x3f))
  t323 = (v15809 ^ v15787)
  t324 = (v15816 * v15776)
  t325 = (v15823 ^ v15671)
  t326 = (v15834 ^ v15827)
  t327 = (v15465 * v15569)
  t328 = (v15869 - v15843)
  t329 = (v15836 | v15769)
  t330 = concat(0x0, ((v15888 == 1) ? 0x1 : 0x0))
  t331 = (v15916 ^ v15914)
  t332 = (v15918 * v15914)
  t333 = (v15929 >> 0x3c)
  t334 = (v15938 >> 0x20)
  t335 = (v15940 >> (zext<64>(extract<7:0>(v15931)) & 0x3f))
  t336 = (v15947 ^ v15925)
  t337 = (v15954 * v15914)
  t338 = (v15961 ^ v15671)
  t339 = (v15965 - v15972)
  t340 = (v15988 + v15980)
  t341 = concat(extract<63:8>(v15175), 0x0)
  t342 = (v16048 ^ v16044)
  t343 = (v16050 * v16044)
  t344 = (v16061 >> 0x3c)
  t345 = (v16070 >> 0x20)
  t346 = (v16072 >> (zext<64>(extract<7:0>(v16063)) & 0x3f))
  t347 = (v16086 - v15972)
  t348 = (v16079 ^ v16057)
  t349 = (v16104 * v16044)
  t350 = (v16117 ^ v16115)
  t351 = (v16119 * v16115)
  t352 = (v16130 >> 0x3c)
  t353 = (v16139 >> 0x20)
  t354 = (v16141 >> (zext<64>(extract<7:0>(v16132)) & 0x3f))
  t355 = (v16148 ^ v16126)
  t356 = (v16155 * v16115)
  t357 = (v16111 ^ v16162)
  t358 = (v16175 ^ v16173)
  t359 = (v16177 * v16173)
  t360 = (v16188 >> 0x3c)
  t361 = (v16197 >> 0x20)
  t362 = (v16199 >> (zext<64>(extract<7:0>(v16190)) & 0x3f))
  t363 = (v16213 ^ v16166)
  t364 = (v16206 ^ v16184)
  t365 = (v16222 * v16173)
  t366 = (v16229 ^ v16162)
  t367 = (v16240 ^ v16233)
  t368 = (v16242 | v16215)
  t369 = concat(extract<63:8>(v16233), ((v16273 == 1) ? 0x1 : 0x0))
  t370 = (v16281 ^ v16277)
  t371 = (v16283 * v16277)
  t372 = (v16294 >> 0x3c)
  t373 = (v16303 >> 0x20)
  t374 = (v16305 >> (zext<64>(extract<7:0>(v16296)) & 0x3f))
  t375 = (v16312 ^ v16290)
  t376 = (v16319 * v16277)
  t377 = concat(extract<63:8>(v16233), 0x0)
  t378 = (v16326 ^ v16162)
  t379 = concat(0x0, ((v16359 == 1) ? 0x1 : 0x0))
  t380 = (v16414 ^ v16412)
  t381 = (v16416 * v16412)
  t382 = (v16427 >> 0x3c)
  t383 = (v16436 >> 0x20)
  t384 = (v16438 >> (zext<64>(extract<7:0>(v16429)) & 0x3f))
  t385 = (v16445 ^ v16423)
  t386 = (v16461 * v16412)
  t387 = (v16468 ^ v16162)
  t388 = (v16490 - v15972)
  t389 = (v16516 + v16508)
  t390 = (v15972 + v14483)
  t391 = (v16550 + v16542)
  t392 = (v16600 - v16598)
  t393 = (v16661 | v16645)
  t394 = (v16686 * v16602)
  t395 = (v16693 + v16598)
  t396 = (v16733 * v16729)
  t397 = (v16741 * v16643)
  t398 = (v16814 ^ v16816)
  t399 = (v16812 - v16818)
  t400 = (v16833 + v16818)
  t401 = (v16856 - v16755)
  t402 = (v16731 - v16755)
  t403 = (v16729 * v16816)
  t404 = (v16884 * v16816)
  t405 = (v16816 - v16755)
  t406 = (v16880 - v16755)
  t407 = (v17023 * v16749)
  t408 = (v17050 - v17031)
  t409 = (v17015 - v17075)
  t410 = (v17102 * v17104)
  t411 = (v17120 * v17025)
  t412 = (v17137 - v17122)
  t413 = (v17177 - v15445)
  t414 = (v17187 + v17179)
  t415 = (v17210 * v17126)
  t416 = (v17216 + v17212)
  t417 = (v17112 - v17122)
  t418 = (v17271 + v17263)
  t419 = (v17287 + v17295)
  t420 = (v17316 - v17318)
  t421 = zext<?>(v17472)
  t422 = (v17475 - v17473)
  t423 = (v17485 + v17473)
  t424 = (v17531 * v17523)
  t425 = (v17556 + v14483)
  t426 = (v17566 + v17558)
  t427 = (v17597 * v17599)
  t428 = (v17601 + v14766)
  t429 = (v17637 + v17629)
  t430 = (v17639 + v16577)
  t431 = (v17801 * v17799)
  t432 = (v17807 >> 0x20)
  t433 = (v17816 >> 0x3c)
  t434 = (v17809 >> (zext<64>(extract<7:0>(v17818)) & 0x3f))
  t435 = (v17825 ^ v17803)
  t436 = (v17832 * v17799)
  t437 = (v17839 ^ v17687)
  t438 = (v17850 * v17843)
  t439 = (v17856 ^ v17852)
  t440 = (v17865 * v17843)
  t441 = (v17871 ^ v17867)
  t442 = (v17880 * v17843)
  t443 = (v17886 ^ v17882)
  t444 = (v17905 * v17797)
  t445 = extract<127:64>((zext<?>(v17905) * zext<?>(v17797)))
  t446 = extract<63:0>(bvudiv(concat(v17908, v17907), zext<?>(v17795)))
  t447 = extract<63:0>(bvurem(concat(v17908, v17907), zext<?>(v17795)))
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2048)
  t470 = extract<55:48>(v2048)
  t471 = extract<47:40>(v2048)
  t472 = extract<39:32>(v2048)
  t473 = extract<31:24>(v2048)
  t474 = extract<23:16>(v2048)
  t475 = extract<15:8>(v2048)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2054)
  t491 = extract<55:48>(v2054)
  t492 = extract<47:40>(v2054)
  t493 = extract<39:32>(v2054)
  t494 = extract<31:24>(v2054)
  t495 = extract<23:16>(v2054)
  t496 = extract<15:8>(v2054)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2247)
  t505 = extract<55:48>(v2247)
  t506 = extract<47:40>(v2247)
  t507 = extract<39:32>(v2247)
  t508 = extract<31:24>(v2247)
  t509 = extract<23:16>(v2247)
  t510 = extract<15:8>(v2247)
  t511 = extract<63:56>(v2058)
  t512 = extract<55:48>(v2058)
  t513 = extract<47:40>(v2058)
  t514 = extract<39:32>(v2058)
  t515 = extract<31:24>(v2058)
  t516 = extract<23:16>(v2058)
  t517 = extract<15:8>(v2058)
  t518 = extract<63:56>(v2053)
  t519 = extract<55:48>(v2053)
  t520 = extract<47:40>(v2053)
  t521 = extract<39:32>(v2053)
  t522 = extract<31:24>(v2053)
  t523 = extract<23:16>(v2053)
  t524 = extract<15:8>(v2053)
  t525 = extract<63:56>(v2057)
  t526 = extract<55:48>(v2057)
  t527 = extract<47:40>(v2057)
  t528 = extract<39:32>(v2057)
  t529 = extract<31:24>(v2057)
  t530 = extract<23:16>(v2057)
  t531 = extract<15:8>(v2057)
  t532 = extract<63:56>(v2807)
  t533 = extract<55:48>(v2807)
  t534 = extract<47:40>(v2807)
  t535 = extract<39:32>(v2807)
  t536 = extract<31:24>(v2807)
  t537 = extract<23:16>(v2807)
  t538 = extract<15:8>(v2807)
  t539 = extract<63:56>(v2833)
  t540 = extract<55:48>(v2833)
  t541 = extract<47:40>(v2833)
  t542 = extract<39:32>(v2833)
  t543 = extract<31:24>(v2833)
  t544 = extract<23:16>(v2833)
  t545 = extract<15:8>(v2833)
  t546 = extract<63:56>(v2932)
  t547 = extract<55:48>(v2932)
  t548 = extract<47:40>(v2932)
  t549 = extract<39:32>(v2932)
  t550 = extract<31:24>(v2932)
  t551 = extract<23:16>(v2932)
  t552 = extract<15:8>(v2932)
  t553 = extract<63:56>(v2957)
  t554 = extract<55:48>(v2957)
  t555 = extract<47:40>(v2957)
  t556 = extract<39:32>(v2957)
  t557 = extract<31:24>(v2957)
  t558 = extract<23:16>(v2957)
  t559 = extract<15:8>(v2957)
  t560 = extract<63:56>(v2972)
  t561 = extract<55:48>(v2972)
  t562 = extract<47:40>(v2972)
  t563 = extract<39:32>(v2972)
  t564 = extract<31:24>(v2972)
  t565 = extract<23:16>(v2972)
  t566 = extract<15:8>(v2972)
  t567 = extract<63:56>(v2985)
  t568 = extract<55:48>(v2985)
  t569 = extract<47:40>(v2985)
  t570 = extract<39:32>(v2985)
  t571 = extract<31:24>(v2985)
  t572 = extract<23:16>(v2985)
  t573 = extract<15:8>(v2985)
  t574 = extract<63:56>(v3011)
  t575 = extract<55:48>(v3011)
  t576 = extract<47:40>(v3011)
  t577 = extract<39:32>(v3011)
  t578 = extract<31:24>(v3011)
  t579 = extract<23:16>(v3011)
  t580 = extract<15:8>(v3011)
  t581 = extract<63:56>(v3024)
  t582 = extract<55:48>(v3024)
  t583 = extract<47:40>(v3024)
  t584 = extract<39:32>(v3024)
  t585 = extract<31:24>(v3024)
  t586 = extract<23:16>(v3024)
  t587 = extract<15:8>(v3024)
  t588 = extract<63:56>(v3050)
  t589 = extract<55:48>(v3050)
  t590 = extract<47:40>(v3050)
  t591 = extract<39:32>(v3050)
  t592 = extract<31:24>(v3050)
  t593 = extract<23:16>(v3050)
  t594 = extract<15:8>(v3050)
  t595 = extract<63:56>(v2970)
  t596 = extract<55:48>(v2970)
  t597 = extract<47:40>(v2970)
  t598 = extract<39:32>(v2970)
  t599 = extract<31:24>(v2970)
  t600 = extract<23:16>(v2970)
  t601 = extract<15:8>(v2970)
  t602 = extract<63:56>(v4680)
  t603 = extract<55:48>(v4680)
  t604 = extract<47:40>(v4680)
  t605 = extract<39:32>(v4680)
  t606 = extract<31:24>(v4680)
  t607 = extract<23:16>(v4680)
  t608 = extract<15:8>(v4680)
  t609 = extract<63:56>(v4712)
  t610 = extract<55:48>(v4712)
  t611 = extract<47:40>(v4712)
  t612 = extract<39:32>(v4712)
  t613 = extract<31:24>(v4712)
  t614 = extract<23:16>(v4712)
  t615 = extract<15:8>(v4712)
  t616 = extract<63:56>(v2805)
  t617 = extract<55:48>(v2805)
  t618 = extract<47:40>(v2805)
  t619 = extract<39:32>(v2805)
  t620 = extract<31:24>(v2805)
  t621 = extract<23:16>(v2805)
  t622 = extract<15:8>(v2805)
  t623 = extract<63:56>(v4782)
  t624 = extract<55:48>(v4782)
  t625 = extract<47:40>(v4782)
  t626 = extract<39:32>(v4782)
  t627 = extract<31:24>(v4782)
  t628 = extract<23:16>(v4782)
  t629 = extract<15:8>(v4782)
  t630 = extract<63:56>(v4826)
  t631 = extract<55:48>(v4826)
  t632 = extract<47:40>(v4826)
  t633 = extract<39:32>(v4826)
  t634 = extract<31:24>(v4826)
  t635 = extract<23:16>(v4826)
  t636 = extract<15:8>(v4826)
  t637 = extract<63:56>(v5157)
  t638 = extract<55:48>(v5157)
  t639 = extract<47:40>(v5157)
  t640 = extract<39:32>(v5157)
  t641 = extract<31:24>(v5157)
  t642 = extract<23:16>(v5157)
  t643 = extract<15:8>(v5157)
  t644 = (v5560 - v5567)
  t645 = (v5651 - v5658)
  t646 = (v5725 - v5732)
  t647 = extract<63:56>(v5854)
  t648 = extract<55:48>(v5854)
  t649 = extract<47:40>(v5854)
  t650 = extract<39:32>(v5854)
  t651 = extract<31:24>(v5854)
  t652 = extract<23:16>(v5854)
  t653 = extract<15:8>(v5854)
  t654 = ((((v5666 == 1) ? 0x1 : 0x0) & ((v5575 == 1) ? 0x1 : 0x0)) & ((v5740 == 1) ? 0x1 : 0x0))
  t655 = zext<?>(v5946)
  t656 = extract<31:0>(v2957)
  t657 = extract<63:56>(v6180)
  t658 = extract<55:48>(v6180)
  t659 = extract<47:40>(v6180)
  t660 = extract<39:32>(v6180)
  t661 = extract<31:24>(v6180)
  t662 = extract<23:16>(v6180)
  t663 = extract<15:8>(v6180)
  t664 = extract<63:56>(v6264)
  t665 = extract<55:48>(v6264)
  t666 = extract<47:40>(v6264)
  t667 = extract<39:32>(v6264)
  t668 = extract<31:24>(v6264)
  t669 = extract<23:16>(v6264)
  t670 = extract<15:8>(v6264)
  t671 = extract<63:56>(v6556)
  t672 = extract<55:48>(v6556)
  t673 = extract<47:40>(v6556)
  t674 = extract<39:32>(v6556)
  t675 = extract<31:24>(v6556)
  t676 = extract<23:16>(v6556)
  t677 = extract<15:8>(v6556)
  t678 = extract<63:56>(v6611)
  t679 = extract<55:48>(v6611)
  t680 = extract<47:40>(v6611)
  t681 = extract<39:32>(v6611)
  t682 = extract<31:24>(v6611)
  t683 = extract<23:16>(v6611)
  t684 = extract<15:8>(v6611)
  t685 = extract<63:56>(v6747)
  t686 = extract<55:48>(v6747)
  t687 = extract<47:40>(v6747)
  t688 = extract<39:32>(v6747)
  t689 = extract<31:24>(v6747)
  t690 = extract<23:16>(v6747)
  t691 = extract<15:8>(v6747)
  t692 = extract<63:56>(v7400)
  t693 = extract<55:48>(v7400)
  t694 = extract<47:40>(v7400)
  t695 = extract<39:32>(v7400)
  t696 = extract<31:24>(v7400)
  t697 = extract<23:16>(v7400)
  t698 = extract<15:8>(v7400)
  t699 = extract<63:56>(v7413)
  t700 = extract<55:48>(v7413)
  t701 = extract<47:40>(v7413)
  t702 = extract<39:32>(v7413)
  t703 = extract<31:24>(v7413)
  t704 = extract<23:16>(v7413)
  t705 = extract<15:8>(v7413)
  t706 = extract<63:56>(v6721)
  t707 = extract<55:48>(v6721)
  t708 = extract<47:40>(v6721)
  t709 = extract<39:32>(v6721)
  t710 = extract<31:24>(v6721)
  t711 = extract<23:16>(v6721)
  t712 = extract<15:8>(v6721)
  t713 = extract<63:56>(v7463)
  t714 = extract<55:48>(v7463)
  t715 = extract<47:40>(v7463)
  t716 = extract<39:32>(v7463)
  t717 = extract<31:24>(v7463)
  t718 = extract<23:16>(v7463)
  t719 = extract<15:8>(v7463)
  t720 = extract<63:56>(v7476)
  t721 = extract<55:48>(v7476)
  t722 = extract<47:40>(v7476)
  t723 = extract<39:32>(v7476)
  t724 = extract<31:24>(v7476)
  t725 = extract<23:16>(v7476)
  t726 = extract<15:8>(v7476)
  t727 = extract<63:56>(v7497)
  t728 = extract<55:48>(v7497)
  t729 = extract<47:40>(v7497)
  t730 = extract<39:32>(v7497)
  t731 = extract<31:24>(v7497)
  t732 = extract<23:16>(v7497)
  t733 = extract<15:8>(v7497)
  t734 = ((((v5740 == 1) ? 0x1 : 0x0) & ((v5666 == 1) ? 0x1 : 0x0)) & ((v5575 == 1) ? 0x1 : 0x0))
  t735 = zext<?>(v7732)
  t736 = extract<63:56>(v8237)
  t737 = extract<55:48>(v8237)
  t738 = extract<47:40>(v8237)
  t739 = extract<39:32>(v8237)
  t740 = extract<31:24>(v8237)
  t741 = extract<23:16>(v8237)
  t742 = extract<15:8>(v8237)
  t743 = extract<63:56>(v8243)
  t744 = extract<55:48>(v8243)
  t745 = extract<47:40>(v8243)
  t746 = extract<39:32>(v8243)
  t747 = extract<31:24>(v8243)
  t748 = extract<23:16>(v8243)
  t749 = extract<15:8>(v8243)
  t750 = extract<63:56>(v8271)
  t751 = extract<55:48>(v8271)
  t752 = extract<47:40>(v8271)
  t753 = extract<39:32>(v8271)
  t754 = extract<31:24>(v8271)
  t755 = extract<23:16>(v8271)
  t756 = extract<15:8>(v8271)
  t757 = extract<63:56>(v8259)
  t758 = extract<55:48>(v8259)
  t759 = extract<47:40>(v8259)
  t760 = extract<39:32>(v8259)
  t761 = extract<31:24>(v8259)
  t762 = extract<23:16>(v8259)
  t763 = extract<15:8>(v8259)
  t764 = extract<63:56>(v8263)
  t765 = extract<55:48>(v8263)
  t766 = extract<47:40>(v8263)
  t767 = extract<39:32>(v8263)
  t768 = extract<31:24>(v8263)
  t769 = extract<23:16>(v8263)
  t770 = extract<15:8>(v8263)
  t771 = extract<63:56>(v8265)
  t772 = extract<55:48>(v8265)
  t773 = extract<47:40>(v8265)
  t774 = extract<39:32>(v8265)
  t775 = extract<31:24>(v8265)
  t776 = extract<23:16>(v8265)
  t777 = extract<15:8>(v8265)
  t778 = extract<63:56>(v8493)
  t779 = extract<55:48>(v8493)
  t780 = extract<47:40>(v8493)
  t781 = extract<39:32>(v8493)
  t782 = extract<31:24>(v8493)
  t783 = extract<23:16>(v8493)
  t784 = extract<15:8>(v8493)
  t785 = extract<63:56>(v8273)
  t786 = extract<55:48>(v8273)
  t787 = extract<47:40>(v8273)
  t788 = extract<39:32>(v8273)
  t789 = extract<31:24>(v8273)
  t790 = extract<23:16>(v8273)
  t791 = extract<15:8>(v8273)
  t792 = extract<63:56>(v8279)
  t793 = extract<55:48>(v8279)
  t794 = extract<47:40>(v8279)
  t795 = extract<39:32>(v8279)
  t796 = extract<31:24>(v8279)
  t797 = extract<23:16>(v8279)
  t798 = extract<15:8>(v8279)
  t799 = extract<63:56>(v8283)
  t800 = extract<55:48>(v8283)
  t801 = extract<47:40>(v8283)
  t802 = extract<39:32>(v8283)
  t803 = extract<31:24>(v8283)
  t804 = extract<23:16>(v8283)
  t805 = extract<15:8>(v8283)
  t806 = extract<63:56>(v8293)
  t807 = extract<55:48>(v8293)
  t808 = extract<47:40>(v8293)
  t809 = extract<39:32>(v8293)
  t810 = extract<31:24>(v8293)
  t811 = extract<23:16>(v8293)
  t812 = extract<15:8>(v8293)
  t813 = extract<63:56>(v9702)
  t814 = extract<55:48>(v9702)
  t815 = extract<47:40>(v9702)
  t816 = extract<39:32>(v9702)
  t817 = extract<31:24>(v9702)
  t818 = extract<23:16>(v9702)
  t819 = extract<15:8>(v9702)
  t820 = extract<63:56>(v9733)
  t821 = extract<55:48>(v9733)
  t822 = extract<47:40>(v9733)
  t823 = extract<39:32>(v9733)
  t824 = extract<31:24>(v9733)
  t825 = extract<23:16>(v9733)
  t826 = extract<15:8>(v9733)
  t827 = extract<63:56>(v9785)
  t828 = extract<55:48>(v9785)
  t829 = extract<47:40>(v9785)
  t830 = extract<39:32>(v9785)
  t831 = extract<31:24>(v9785)
  t832 = extract<23:16>(v9785)
  t833 = extract<15:8>(v9785)
  t834 = extract<63:56>(v9798)
  t835 = extract<55:48>(v9798)
  t836 = extract<47:40>(v9798)
  t837 = extract<39:32>(v9798)
  t838 = extract<31:24>(v9798)
  t839 = extract<23:16>(v9798)
  t840 = extract<15:8>(v9798)
  t841 = extract<63:56>(v9811)
  t842 = extract<55:48>(v9811)
  t843 = extract<47:40>(v9811)
  t844 = extract<39:32>(v9811)
  t845 = extract<31:24>(v9811)
  t846 = extract<23:16>(v9811)
  t847 = extract<15:8>(v9811)
  t848 = extract<63:56>(v9824)
  t849 = extract<55:48>(v9824)
  t850 = extract<47:40>(v9824)
  t851 = extract<39:32>(v9824)
  t852 = extract<31:24>(v9824)
  t853 = extract<23:16>(v9824)
  t854 = extract<15:8>(v9824)
  t855 = extract<63:56>(v9837)
  t856 = extract<55:48>(v9837)
  t857 = extract<47:40>(v9837)
  t858 = extract<39:32>(v9837)
  t859 = extract<31:24>(v9837)
  t860 = extract<23:16>(v9837)
  t861 = extract<15:8>(v9837)
  t862 = extract<63:56>(v10181)
  t863 = extract<55:48>(v10181)
  t864 = extract<47:40>(v10181)
  t865 = extract<39:32>(v10181)
  t866 = extract<31:24>(v10181)
  t867 = extract<23:16>(v10181)
  t868 = extract<15:8>(v10181)
  t869 = extract<63:56>(v10200)
  t870 = extract<55:48>(v10200)
  t871 = extract<47:40>(v10200)
  t872 = extract<39:32>(v10200)
  t873 = extract<31:24>(v10200)
  t874 = extract<23:16>(v10200)
  t875 = extract<15:8>(v10200)
  t876 = extract<63:56>(v10512)
  t877 = extract<55:48>(v10512)
  t878 = extract<47:40>(v10512)
  t879 = extract<39:32>(v10512)
  t880 = extract<31:24>(v10512)
  t881 = extract<23:16>(v10512)
  t882 = extract<15:8>(v10512)
  t883 = extract<63:56>(v10626)
  t884 = extract<55:48>(v10626)
  t885 = extract<47:40>(v10626)
  t886 = extract<39:32>(v10626)
  t887 = extract<31:24>(v10626)
  t888 = extract<23:16>(v10626)
  t889 = extract<15:8>(v10626)
  t890 = extract<63:56>(v10938)
  t891 = extract<55:48>(v10938)
  t892 = extract<47:40>(v10938)
  t893 = extract<39:32>(v10938)
  t894 = extract<31:24>(v10938)
  t895 = extract<23:16>(v10938)
  t896 = extract<15:8>(v10938)
  t897 = (v11267 - v11274)
  t898 = (extract<31:0>(v11291) & extract<31:0>(v11214))
  t899 = extract<63:56>(v11774)
  t900 = extract<55:48>(v11774)
  t901 = extract<47:40>(v11774)
  t902 = extract<39:32>(v11774)
  t903 = extract<31:24>(v11774)
  t904 = extract<23:16>(v11774)
  t905 = extract<15:8>(v11774)
  t906 = extract<63:56>(v11893)
  t907 = extract<55:48>(v11893)
  t908 = extract<47:40>(v11893)
  t909 = extract<39:32>(v11893)
  t910 = extract<31:24>(v11893)
  t911 = extract<23:16>(v11893)
  t912 = extract<15:8>(v11893)
  t913 = extract<63:56>(v12000)
  t914 = extract<55:48>(v12000)
  t915 = extract<47:40>(v12000)
  t916 = extract<39:32>(v12000)
  t917 = extract<31:24>(v12000)
  t918 = extract<23:16>(v12000)
  t919 = extract<15:8>(v12000)
  t920 = extract<63:56>(v12488)
  t921 = extract<55:48>(v12488)
  t922 = extract<47:40>(v12488)
  t923 = extract<39:32>(v12488)
  t924 = extract<31:24>(v12488)
  t925 = extract<23:16>(v12488)
  t926 = extract<15:8>(v12488)
  t927 = extract<63:56>(v12496)
  t928 = extract<55:48>(v12496)
  t929 = extract<47:40>(v12496)
  t930 = extract<39:32>(v12496)
  t931 = extract<31:24>(v12496)
  t932 = extract<23:16>(v12496)
  t933 = extract<15:8>(v12496)
  t934 = extract<63:56>(v12619)
  t935 = extract<55:48>(v12619)
  t936 = extract<47:40>(v12619)
  t937 = extract<39:32>(v12619)
  t938 = extract<31:24>(v12619)
  t939 = extract<23:16>(v12619)
  t940 = extract<15:8>(v12619)
  t941 = extract<63:56>(v12737)
  t942 = extract<55:48>(v12737)
  t943 = extract<47:40>(v12737)
  t944 = extract<39:32>(v12737)
  t945 = extract<31:24>(v12737)
  t946 = extract<23:16>(v12737)
  t947 = extract<15:8>(v12737)
  t948 = extract<63:56>(v12802)
  t949 = extract<55:48>(v12802)
  t950 = extract<47:40>(v12802)
  t951 = extract<39:32>(v12802)
  t952 = extract<31:24>(v12802)
  t953 = extract<23:16>(v12802)
  t954 = extract<15:8>(v12802)
  t955 = extract<63:56>(v12948)
  t956 = extract<55:48>(v12948)
  t957 = extract<47:40>(v12948)
  t958 = extract<39:32>(v12948)
  t959 = extract<31:24>(v12948)
  t960 = extract<23:16>(v12948)
  t961 = extract<15:8>(v12948)
  t962 = extract<63:56>(v13011)
  t963 = extract<55:48>(v13011)
  t964 = extract<47:40>(v13011)
  t965 = extract<39:32>(v13011)
  t966 = extract<31:24>(v13011)
  t967 = extract<23:16>(v13011)
  t968 = extract<15:8>(v13011)
  t969 = extract<31:0>(v13052)
  t970 = extract<63:56>(v13126)
  t971 = extract<55:48>(v13126)
  t972 = extract<47:40>(v13126)
  t973 = extract<39:32>(v13126)
  t974 = extract<31:24>(v13126)
  t975 = extract<23:16>(v13126)
  t976 = extract<15:8>(v13126)
  t977 = extract<63:56>(v13224)
  t978 = extract<55:48>(v13224)
  t979 = extract<47:40>(v13224)
  t980 = extract<39:32>(v13224)
  t981 = extract<31:24>(v13224)
  t982 = extract<23:16>(v13224)
  t983 = extract<15:8>(v13224)
  t984 = extract<63:56>(v13259)
  t985 = extract<55:48>(v13259)
  t986 = extract<47:40>(v13259)
  t987 = extract<39:32>(v13259)
  t988 = extract<31:24>(v13259)
  t989 = extract<23:16>(v13259)
  t990 = extract<15:8>(v13259)
  t991 = (extract<31:0>(v13336) * 0x17365d5d)
  t992 = extract<63:56>(v13292)
  t993 = extract<55:48>(v13292)
  t994 = extract<47:40>(v13292)
  t995 = extract<39:32>(v13292)
  t996 = extract<31:24>(v13292)
  t997 = extract<23:16>(v13292)
  t998 = extract<15:8>(v13292)
  t999 = extract<63:56>(v13366)
  t1000 = extract<55:48>(v13366)
  t1001 = extract<47:40>(v13366)
  t1002 = extract<39:32>(v13366)
  t1003 = extract<31:24>(v13366)
  t1004 = extract<23:16>(v13366)
  t1005 = extract<15:8>(v13366)
  t1006 = extract<63:56>(v13608)
  t1007 = extract<55:48>(v13608)
  t1008 = extract<47:40>(v13608)
  t1009 = extract<39:32>(v13608)
  t1010 = extract<31:24>(v13608)
  t1011 = extract<23:16>(v13608)
  t1012 = extract<15:8>(v13608)
  t1013 = extract<63:56>(v13949)
  t1014 = extract<55:48>(v13949)
  t1015 = extract<47:40>(v13949)
  t1016 = extract<39:32>(v13949)
  t1017 = extract<31:24>(v13949)
  t1018 = extract<23:16>(v13949)
  t1019 = extract<15:8>(v13949)
  t1020 = extract<63:56>(v14081)
  t1021 = extract<55:48>(v14081)
  t1022 = extract<47:40>(v14081)
  t1023 = extract<39:32>(v14081)
  t1024 = extract<31:24>(v14081)
  t1025 = extract<23:16>(v14081)
  t1026 = extract<15:8>(v14081)
  t1027 = extract<63:56>(v14185)
  t1028 = extract<55:48>(v14185)
  t1029 = extract<47:40>(v14185)
  t1030 = extract<39:32>(v14185)
  t1031 = extract<31:24>(v14185)
  t1032 = extract<23:16>(v14185)
  t1033 = extract<15:8>(v14185)
  t1034 = extract<63:56>(v14286)
  t1035 = extract<55:48>(v14286)
  t1036 = extract<47:40>(v14286)
  t1037 = extract<39:32>(v14286)
  t1038 = extract<31:24>(v14286)
  t1039 = extract<23:16>(v14286)
  t1040 = extract<15:8>(v14286)
  t1041 = (extract<31:0>(v14286) >> 0x1f)
  t1042 = extract<63:56>(v14483)
  t1043 = extract<55:48>(v14483)
  t1044 = extract<47:40>(v14483)
  t1045 = extract<39:32>(v14483)
  t1046 = extract<31:24>(v14483)
  t1047 = extract<23:16>(v14483)
  t1048 = extract<15:8>(v14483)
  t1049 = extract<63:56>(v14496)
  t1050 = extract<55:48>(v14496)
  t1051 = extract<47:40>(v14496)
  t1052 = extract<39:32>(v14496)
  t1053 = extract<31:24>(v14496)
  t1054 = extract<23:16>(v14496)
  t1055 = extract<15:8>(v14496)
  t1056 = extract<63:56>(v14509)
  t1057 = extract<55:48>(v14509)
  t1058 = extract<47:40>(v14509)
  t1059 = extract<39:32>(v14509)
  t1060 = extract<31:24>(v14509)
  t1061 = extract<23:16>(v14509)
  t1062 = extract<15:8>(v14509)
  t1063 = extract<63:56>(v14524)
  t1064 = extract<55:48>(v14524)
  t1065 = extract<47:40>(v14524)
  t1066 = extract<39:32>(v14524)
  t1067 = extract<31:24>(v14524)
  t1068 = extract<23:16>(v14524)
  t1069 = extract<15:8>(v14524)
  t1070 = extract<63:56>(v14537)
  t1071 = extract<55:48>(v14537)
  t1072 = extract<47:40>(v14537)
  t1073 = extract<39:32>(v14537)
  t1074 = extract<31:24>(v14537)
  t1075 = extract<23:16>(v14537)
  t1076 = extract<15:8>(v14537)
  t1077 = extract<63:56>(v14550)
  t1078 = extract<55:48>(v14550)
  t1079 = extract<47:40>(v14550)
  t1080 = extract<39:32>(v14550)
  t1081 = extract<31:24>(v14550)
  t1082 = extract<23:16>(v14550)
  t1083 = extract<15:8>(v14550)
  t1084 = extract<63:56>(v14563)
  t1085 = extract<55:48>(v14563)
  t1086 = extract<47:40>(v14563)
  t1087 = extract<39:32>(v14563)
  t1088 = extract<31:24>(v14563)
  t1089 = extract<23:16>(v14563)
  t1090 = extract<15:8>(v14563)
  t1091 = extract<63:56>(v14576)
  t1092 = extract<55:48>(v14576)
  t1093 = extract<47:40>(v14576)
  t1094 = extract<39:32>(v14576)
  t1095 = extract<31:24>(v14576)
  t1096 = extract<23:16>(v14576)
  t1097 = extract<15:8>(v14576)
  t1098 = extract<63:56>(v14589)
  t1099 = extract<55:48>(v14589)
  t1100 = extract<47:40>(v14589)
  t1101 = extract<39:32>(v14589)
  t1102 = extract<31:24>(v14589)
  t1103 = extract<23:16>(v14589)
  t1104 = extract<15:8>(v14589)
  t1105 = extract<63:56>(v14602)
  t1106 = extract<55:48>(v14602)
  t1107 = extract<47:40>(v14602)
  t1108 = extract<39:32>(v14602)
  t1109 = extract<31:24>(v14602)
  t1110 = extract<23:16>(v14602)
  t1111 = extract<15:8>(v14602)
  t1112 = extract<63:56>(v14615)
  t1113 = extract<55:48>(v14615)
  t1114 = extract<47:40>(v14615)
  t1115 = extract<39:32>(v14615)
  t1116 = extract<31:24>(v14615)
  t1117 = extract<23:16>(v14615)
  t1118 = extract<15:8>(v14615)
  t1119 = extract<63:56>(v14325)
  t1120 = extract<55:48>(v14325)
  t1121 = extract<47:40>(v14325)
  t1122 = extract<39:32>(v14325)
  t1123 = extract<31:24>(v14301)
  t1124 = extract<23:16>(v14301)
  t1125 = extract<15:8>(v14301)
  t1126 = extract<63:56>(v15445)
  t1127 = extract<55:48>(v15445)
  t1128 = extract<47:40>(v15445)
  t1129 = extract<39:32>(v15445)
  t1130 = extract<31:24>(v15445)
  t1131 = extract<23:16>(v15445)
  t1132 = extract<15:8>(v15445)
  t1133 = (v15540 - v15547)
  t1134 = (extract<31:0>(v15559) & extract<31:0>(v15487))
  t1135 = extract<63:56>(v15562)
  t1136 = extract<55:48>(v15562)
  t1137 = extract<47:40>(v15562)
  t1138 = extract<39:32>(v15562)
  t1139 = extract<31:24>(v15561)
  t1140 = extract<23:16>(v15561)
  t1141 = extract<15:8>(v15561)
  t1142 = (v16337 - v16344)
  t1143 = extract<63:56>(v16472)
  t1144 = extract<55:48>(v16472)
  t1145 = extract<47:40>(v16472)
  t1146 = extract<39:32>(v16472)
  t1147 = extract<31:24>(v16472)
  t1148 = extract<23:16>(v16472)
  t1149 = extract<15:8>(v16472)
  t1150 = extract<63:56>(v16577)
  t1151 = extract<55:48>(v16577)
  t1152 = extract<47:40>(v16577)
  t1153 = extract<39:32>(v16577)
  t1154 = extract<31:24>(v16577)
  t1155 = extract<23:16>(v16577)
  t1156 = extract<15:8>(v16577)
  t1157 = extract<63:56>(v16668)
  t1158 = extract<55:48>(v16668)
  t1159 = extract<47:40>(v16668)
  t1160 = extract<39:32>(v16668)
  t1161 = extract<31:24>(v16668)
  t1162 = extract<23:16>(v16668)
  t1163 = extract<15:8>(v16668)
  t1164 = extract<63:56>(v16585)
  t1165 = extract<55:48>(v16585)
  t1166 = extract<47:40>(v16585)
  t1167 = extract<39:32>(v16585)
  t1168 = extract<31:24>(v16585)
  t1169 = extract<23:16>(v16585)
  t1170 = extract<15:8>(v16585)
  t1171 = extract<63:56>(v16697)
  t1172 = extract<55:48>(v16697)
  t1173 = extract<47:40>(v16697)
  t1174 = extract<39:32>(v16697)
  t1175 = extract<31:24>(v16697)
  t1176 = extract<23:16>(v16697)
  t1177 = extract<15:8>(v16697)
  t1178 = extract<63:56>(v16837)
  t1179 = extract<55:48>(v16837)
  t1180 = extract<47:40>(v16837)
  t1181 = extract<39:32>(v16837)
  t1182 = extract<31:24>(v16837)
  t1183 = extract<23:16>(v16837)
  t1184 = extract<15:8>(v16837)
  t1185 = extract<63:56>(v16992)
  t1186 = extract<55:48>(v16992)
  t1187 = extract<47:40>(v16992)
  t1188 = extract<39:32>(v16992)
  t1189 = extract<31:24>(v16992)
  t1190 = extract<23:16>(v16992)
  t1191 = extract<15:8>(v16992)
  t1192 = extract<63:56>(v17031)
  t1193 = extract<55:48>(v17031)
  t1194 = extract<47:40>(v17031)
  t1195 = extract<39:32>(v17031)
  t1196 = extract<31:24>(v17031)
  t1197 = extract<23:16>(v17031)
  t1198 = extract<15:8>(v17031)
  t1199 = extract<63:56>(v17366)
  t1200 = extract<55:48>(v17366)
  t1201 = extract<47:40>(v17366)
  t1202 = extract<39:32>(v17366)
  t1203 = extract<31:24>(v17366)
  t1204 = extract<23:16>(v17366)
  t1205 = extract<15:8>(v17366)
  t1206 = extract<63:56>(v17391)
  t1207 = extract<55:48>(v17391)
  t1208 = extract<47:40>(v17391)
  t1209 = extract<39:32>(v17391)
  t1210 = extract<31:24>(v17391)
  t1211 = extract<23:16>(v17391)
  t1212 = extract<15:8>(v17391)
  t1213 = extract<63:56>(v17451)
  t1214 = extract<55:48>(v17451)
  t1215 = extract<47:40>(v17451)
  t1216 = extract<39:32>(v17451)
  t1217 = extract<31:24>(v17451)
  t1218 = extract<23:16>(v17451)
  t1219 = extract<15:8>(v17451)
  t1220 = extract<31:0>(v17470)
  t1221 = extract<63:56>(v17489)
  t1222 = extract<55:48>(v17489)
  t1223 = extract<47:40>(v17489)
  t1224 = extract<39:32>(v17489)
  t1225 = extract<31:24>(v17489)
  t1226 = extract<23:16>(v17489)
  t1227 = extract<15:8>(v17489)
  t1228 = extract<63:56>(v17508)
  t1229 = extract<55:48>(v17508)
  t1230 = extract<47:40>(v17508)
  t1231 = extract<39:32>(v17508)
  t1232 = extract<31:24>(v17508)
  t1233 = extract<23:16>(v17508)
  t1234 = extract<15:8>(v17508)
  t1235 = extract<63:56>(v17537)
  t1236 = extract<55:48>(v17537)
  t1237 = extract<47:40>(v17537)
  t1238 = extract<39:32>(v17537)
  t1239 = extract<31:24>(v17537)
  t1240 = extract<23:16>(v17537)
  t1241 = extract<15:8>(v17537)
  t1242 = extract<63:56>(v17576)
  t1243 = extract<55:48>(v17576)
  t1244 = extract<47:40>(v17576)
  t1245 = extract<39:32>(v17576)
  t1246 = extract<31:24>(v17576)
  t1247 = extract<23:16>(v17576)
  t1248 = extract<15:8>(v17576)
  t1249 = extract<63:56>(v17723)
  t1250 = extract<55:48>(v17723)
  t1251 = extract<47:40>(v17723)
  t1252 = extract<39:32>(v17723)
  t1253 = extract<31:24>(v17723)
  t1254 = extract<23:16>(v17723)
  t1255 = extract<15:8>(v17723)
  t1256 = extract<63:56>(v17681)
  t1257 = extract<55:48>(v17681)
  t1258 = extract<47:40>(v17681)
  t1259 = extract<39:32>(v17681)
  t1260 = extract<31:24>(v17681)
  t1261 = extract<23:16>(v17681)
  t1262 = extract<15:8>(v17681)
  t1263 = extract<63:56>(v17715)
  t1264 = extract<55:48>(v17715)
  t1265 = extract<47:40>(v17715)
  t1266 = extract<39:32>(v17715)
  t1267 = extract<31:24>(v17715)
  t1268 = extract<23:16>(v17715)
  t1269 = extract<15:8>(v17715)
  t1270 = (v17873 & v17858)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181266f15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18113848d: mov rbp, rsp
    rbp = v2770;

    // 0x181138497: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811384a2: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1811384a7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811384b0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1811384bc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1811384c8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1811384f3: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18113850c: mov rcx, rsi
    rcx = v2908;

    // 0x18113850f: mov r8, rsi
    r8 = v2908;

    // 0x181138522: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181138535: add rsi, rax
    rsi = v2889;

    // 0x181138538: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x181138547: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18113854f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18113855e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181138576: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181138585: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181138594: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1811385a3: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181138612: mov rdx, rbx
    rdx = v2887;

    // 0x181138615: mov rax, r8
    rax = v2912;

    // 0x181138665: mov rsi, rax
    rsi = v3141;

    // 0x181138769: mov rcx, r9
    rcx = v2820;

    // 0x18113881e: mov rdi, r14
    rdi = v3104;

    // 0x181138821: mov r13, r14
    r13 = v3104;

    // 0x181138824: xor r13, r12
    r13 = v3706;

    // 0x18113882b: mov rcx, r13
    rcx = v3719;

    // 0x181138832: mov r14, r13
    r14 = v3719;

    // 0x181138846: mov rax, rdi
    rax = v3708;

    // 0x181138849: xor rax, rsi
    rax = v3748;

    // 0x181138850: mov rcx, rax
    rcx = v3759;

    // 0x181138857: mov r9, rax
    r9 = v3759;

    // 0x181138879: mov rsi, rdi
    rsi = v3708;

    // 0x18113887c: xor rsi, rax
    rsi = v3810;

    // 0x181138883: mov rcx, rsi
    rcx = v3821;

    // 0x18113888a: mov r12, rsi
    r12 = v3821;

    // 0x1811388a8: mov rsi, rdi
    rsi = v3708;

    // 0x1811388b2: xor rsi, rax
    rsi = v3868;

    // 0x1811388b9: mov rcx, rsi
    rcx = v3890;

    // 0x1811388c0: mov r13, rsi
    r13 = v3890;

    // 0x1811388f5: mov rax, qword ptr [rbp - 0x28]
    rax = v3256;

    // 0x181138901: mov rax, qword ptr [rbp - 0x20]
    rax = v3294;

    // 0x18113890d: mov rax, qword ptr [rbp - 0x18]
    rax = v3332;

    // 0x181138919: mov rax, qword ptr [rbp - 0x50]
    rax = v3370;

    // 0x181138925: mov rax, qword ptr [rbp - 0x10]
    rax = v3408;

    // 0x181138931: mov rax, qword ptr [rbp - 0x30]
    rax = v3446;

    // 0x18113894c: mov rax, qword ptr [rbp - 0x60]
    rax = v3543;

    // 0x181138958: mov rax, qword ptr [rbp - 0xd0]
    rax = v2887;

    // 0x181138969: mov r8, qword ptr [rbp - 0x38]
    r8 = v3581;

    // 0x181138983: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3638;

    // 0x181138999: mov rax, qword ptr [rbp - 0x68]
    rax = v3676;

    // 0x1811389d0: xor rdi, rdx
    rdi = v4260;

    // 0x1811389d7: mov rcx, rdi
    rcx = v4269;

    // 0x1811389de: mov r13, rdi
    r13 = v4269;

    // 0x181138a0a: mov rdi, rcx
    rdi = v4330;

    // 0x181138a1e: mov r13, r10
    r13 = v2805;

    // 0x181138a21: xor r13, r12
    r13 = t1;

    // 0x181138a24: imul r13, r12
    r13 = t2;

    // 0x181138a28: mov rcx, r13
    rcx = v4361;

    // 0x181138a2b: shr rcx, 0x3c
    rcx = t3;

    // 0x181138a2f: mov r14, r13
    r14 = v4361;

    // 0x181138a32: shr r14, 0x20
    r14 = t4;

    // 0x181138a36: shr r14, cl
    r14 = t5;

    // 0x181138a43: mov r9, r10
    r9 = v2805;

    // 0x181138a46: xor r9, rdx
    r9 = t6;

    // 0x181138a49: imul r9, rdx
    r9 = t7;

    // 0x181138a4d: mov rcx, r9
    rcx = v4401;

    // 0x181138a50: shr rcx, 0x3c
    rcx = t8;

    // 0x181138a54: mov rsi, r9
    rsi = v4401;

    // 0x181138a57: shr rsi, 0x20
    rsi = t9;

    // 0x181138a5b: shr rsi, cl
    rsi = t10;

    // 0x181138a5e: xor r14, r13
    r14 = t11;

    // 0x181138a61: imul r14, r12
    r14 = t12;

    // 0x181138a65: xor rsi, r9
    rsi = t13;

    // 0x181138a68: imul rsi, rdx
    rsi = t14;

    // 0x181138a6c: xor rsi, r14
    rsi = t15;

    // 0x181138a79: xor r12, rsi
    r12 = t16;

    // 0x181138a86: mov rsi, r10
    rsi = v2805;

    // 0x181138a89: xor rsi, rdx
    rsi = t17;

    // 0x181138a8c: imul rsi, rdx
    rsi = t18;

    // 0x181138a90: mov rcx, rsi
    rcx = v4479;

    // 0x181138a93: shr rcx, 0x3c
    rcx = t19;

    // 0x181138a97: mov r9, rsi
    r9 = v4479;

    // 0x181138a9a: shr r9, 0x20
    r9 = t20;

    // 0x181138a9e: shr r9, cl
    r9 = t21;

    // 0x181138aa1: xor r9, rsi
    r9 = t22;

    // 0x181138aa4: imul r9, rdx
    r9 = t23;

    // 0x181138aa8: xor r9, r14
    r9 = t24;

    // 0x181138ab5: xor r13, r9
    r13 = t25;

    // 0x181138ac2: mov rsi, r10
    rsi = v2805;

    // 0x181138ac5: xor rsi, rdx
    rsi = t26;

    // 0x181138ac8: imul rsi, rdx
    rsi = t27;

    // 0x181138acc: mov rcx, rsi
    rcx = v4546;

    // 0x181138acf: shr rcx, 0x3c
    rcx = t28;

    // 0x181138ad3: mov r9, rsi
    r9 = v4546;

    // 0x181138ad6: shr r9, 0x20
    r9 = t29;

    // 0x181138ada: shr r9, cl
    r9 = t30;

    // 0x181138add: or r13, r12
    r13 = t31;

    // 0x181138ae0: xor r9, rsi
    r9 = t32;

    // 0x181138ae3: imul r9, rdx
    r9 = t33;

    // 0x181138ae7: xor r9, r14
    r9 = t34;

    // 0x181138af4: xor rcx, r9
    rcx = t35;

    // 0x181138afb: mov rsi, r15
    rsi = v2846;

    // 0x181138b08: mov r9, r15
    r9 = v2846;

    // 0x181138b0b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2874;

    // 0x181138b23: sub r12, rax
    r12 = v4652;

    // 0x181138b2c: or rcx, r13
    rcx = t36;

    // 0x181138b2f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3024;

    // 0x181138b3d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3968;

    // 0x181138b45: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2998;

    // 0x181138b49: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3985;

    // 0x181138b51: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3011;

    // 0x181138b58: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4002;

    // 0x181138b60: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4019;

    // 0x181138b68: sete dl
    rdx = t37;

    // 0x181138b6b: mov rsi, rdx
    rsi = v4740;

    // 0x181138b78: xor r10, rdx
    r10 = t38;

    // 0x181138b7b: imul r10, rdx
    r10 = t39;

    // 0x181138b7f: mov rcx, r10
    rcx = v4753;

    // 0x181138b82: shr rcx, 0x3c
    rcx = t40;

    // 0x181138b86: mov rdi, r10
    rdi = v4753;

    // 0x181138b89: shr rdi, 0x20
    rdi = t41;

    // 0x181138b8d: shr rdi, cl
    rdi = t42;

    // 0x181138b90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3050;

    // 0x181138b94: mov r11, qword ptr [rbp - 0x10]
    r11 = v4036;

    // 0x181138ba3: xor rdi, r10
    rdi = t43;

    // 0x181138ba6: imul rdi, rdx
    rdi = t44;

    // 0x181138baa: xor rdi, r14
    rdi = t45;

    // 0x181138bb1: add r12, rax
    r12 = v4609;

    // 0x181138bb4: mov rcx, rdi
    rcx = v4826;

    // 0x181138bb7: sub rcx, r12
    rcx = v4852;

    // 0x181138bc4: add r13, rcx
    r13 = t46;

    // 0x181138be9: mov rbx, r9
    rbx = v4630;

    // 0x181138bf0: add r13, r12
    r13 = v4844;

    // 0x181138bfd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3037;

    // 0x181138c04: mov r8, rdi
    r8 = v4914;

    // 0x181138c07: xor r8, r9
    r8 = v4912;

    // 0x181138c0e: mov rcx, r8
    rcx = v4925;

    // 0x181138c15: mov rdx, r8
    rdx = v4925;

    // 0x181138c2c: mov r11, rdi
    r11 = v4914;

    // 0x181138c2f: mov r14, rdi
    r14 = v4914;

    // 0x181138c32: xor r11, r10
    r11 = v4961;

    // 0x181138c39: mov rcx, r11
    rcx = v4974;

    // 0x181138c40: mov r8, r11
    r8 = v4974;

    // 0x181138c62: mov r10, rdi
    r10 = v4914;

    // 0x181138c65: xor r10, r9
    r10 = v5025;

    // 0x181138c6c: mov rcx, r10
    rcx = v5036;

    // 0x181138c73: mov r11, r10
    r11 = v5036;

    // 0x181138cb8: sub rdx, r13
    rdx = v5121;

    // 0x181138cc7: mov rdi, rdx
    rdi = v5144;

    // 0x181138ccd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2985;

    // 0x181138cd1: mov rax, qword ptr [rbp - 0x30]
    rax = v4053;

    // 0x181138ce7: mov rdx, r14
    rdx = v4965;

    // 0x181138cea: mov r11, r14
    r11 = v4965;

    // 0x181138ced: xor r11, r10
    r11 = v5174;

    // 0x181138cf4: mov rcx, r11
    rcx = v5187;

    // 0x181138cfb: mov r14, r11
    r14 = v5187;

    // 0x181138d05: mov rax, qword ptr [rbp - 0xb0]
    rax = v3495;

    // 0x181138d0c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4070;

    // 0x181138d40: mov rax, rsi
    rax = v5272;

    // 0x181138d51: mov r9, rdx
    r9 = v5176;

    // 0x181138d54: xor r9, rsi
    r9 = v5292;

    // 0x181138d5b: mov rcx, r9
    rcx = v5303;

    // 0x181138d62: mov rdx, r9
    rdx = v5303;

    // 0x181138d7d: mov rcx, rdx
    rcx = v5343;

    // 0x181138d80: sub rcx, r13
    rcx = v5361;

    // 0x181138d83: mov rsi, rdi
    rsi = v5148;

    // 0x181138d8a: sub rcx, rdi
    rcx = v5363;

    // 0x181138da4: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x181138da8: mov r9, r12
    r9 = v5404;

    // 0x181138dab: xor r9, r8
    r9 = t47;

    // 0x181138dae: imul r9, r8
    r9 = t48;

    // 0x181138db2: mov rcx, r9
    rcx = v5415;

    // 0x181138db5: shr rcx, 0x3c
    rcx = t49;

    // 0x181138db9: mov r10, r9
    r10 = v5415;

    // 0x181138dbc: shr r10, 0x20
    r10 = t50;

    // 0x181138dc0: shr r10, cl
    r10 = t51;

    // 0x181138dc3: xor r10, r9
    r10 = t52;

    // 0x181138dd0: mov r14, r12
    r14 = v5404;

    // 0x181138dd3: mov rdi, r12
    rdi = v5404;

    // 0x181138dd6: xor r14, r11
    r14 = t53;

    // 0x181138dd9: imul r14, r11
    r14 = t54;

    // 0x181138ddd: mov rcx, r14
    rcx = v5464;

    // 0x181138de0: shr rcx, 0x3c
    rcx = t55;

    // 0x181138de4: mov r9, r14
    r9 = v5464;

    // 0x181138de7: shr r9, 0x20
    r9 = t56;

    // 0x181138deb: shr r9, cl
    r9 = t57;

    // 0x181138dee: imul r10, r8
    r10 = t58;

    // 0x181138df2: xor r9, r14
    r9 = t59;

    // 0x181138df5: imul r9, r11
    r9 = t60;

    // 0x181138dfd: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3137;

    // 0x181138e0d: add r15, r13
    r15 = v4904;

    // 0x181138e1a: sub r8, r15
    r8 = v5533;

    // 0x181138e28: xor r10, r9
    r10 = t61;

    // 0x181138e46: mov r11, rdi
    r11 = v5455;

    // 0x181138e49: mov rbx, rdi
    rbx = v5455;

    // 0x181138e4c: xor r11, r10
    r11 = t62;

    // 0x181138e4f: imul r11, r10
    r11 = t63;

    // 0x181138e53: mov rcx, r11
    rcx = v5594;

    // 0x181138e56: shr rcx, 0x3c
    rcx = t64;

    // 0x181138e5a: mov r14, r11
    r14 = v5594;

    // 0x181138e5d: shr r14, 0x20
    r14 = t65;

    // 0x181138e61: shr r14, cl
    r14 = t66;

    // 0x181138e64: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4087;

    // 0x181138e68: mov rax, qword ptr [rbp - 0x98]
    rax = v4104;

    // 0x181138e7a: xor r14, r11
    r14 = t67;

    // 0x181138e7d: imul r14, r10
    r14 = t68;

    // 0x181138e81: xor r14, r9
    r14 = t69;

    // 0x181138e91: sete dil
    rdi = t70;

    // 0x181138ea3: mov r11, rbx
    r11 = v5585;

    // 0x181138ea6: xor r11, r10
    r11 = t71;

    // 0x181138ea9: imul r11, r10
    r11 = t72;

    // 0x181138ead: mov rcx, r11
    rcx = v5685;

    // 0x181138eb0: shr rcx, 0x3c
    rcx = t73;

    // 0x181138eb4: mov r14, r11
    r14 = v5685;

    // 0x181138eb7: shr r14, 0x20
    r14 = t74;

    // 0x181138ebb: shr r14, cl
    r14 = t75;

    // 0x181138ebe: xor r14, r11
    r14 = t76;

    // 0x181138ec1: imul r14, r10
    r14 = t77;

    // 0x181138ec5: xor r14, r9
    r14 = t78;

    // 0x181138ed5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4125;

    // 0x181138ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v4148;

    // 0x181138eea: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4165;

    // 0x181138eee: mov rax, qword ptr [rbp - 0xa0]
    rax = v4180;

    // 0x181138ef9: sete sil
    rsi = t79;

    // 0x181138f0b: mov r11, rbx
    r11 = v5585;

    // 0x181138f0e: xor r11, r10
    r11 = t80;

    // 0x181138f11: imul r11, r10
    r11 = t81;

    // 0x181138f15: mov rcx, r11
    rcx = v5799;

    // 0x181138f18: shr rcx, 0x3c
    rcx = t82;

    // 0x181138f1c: mov r14, r11
    r14 = v5799;

    // 0x181138f1f: shr r14, 0x20
    r14 = t83;

    // 0x181138f23: shr r14, cl
    r14 = t84;

    // 0x181138f26: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4201;

    // 0x181138f35: xor r14, r11
    r14 = t85;

    // 0x181138f38: imul r14, r10
    r14 = t86;

    // 0x181138f3c: xor r14, r9
    r14 = t87;

    // 0x181138f43: mov rcx, r14
    rcx = v5854;

    // 0x181138f46: sub rcx, r13
    rcx = v5872;

    // 0x181138f49: sub rcx, qword ptr [rbp - 0x40]
    rcx = v5874;

    // 0x181138f4d: sub rcx, rdx
    rcx = v5882;

    // 0x181138f50: sub rcx, r8
    rcx = v5890;

    // 0x181138f5d: add rax, rcx
    rax = t88;

    // 0x181138f60: add r15, qword ptr [rbp - 0xf8]
    r15 = v2792;

    // 0x181138f67: add r15, r8
    r15 = v5916;

    // 0x181138f6a: and dil, byte ptr [rbp - 0x30]
    rdi = t89;

    // 0x181138f6e: and dil, sil
    rdi = t90;

    // 0x181138f71: movzx ecx, dil
    rcx = t91;

    // 0x181138f7c: mov rbx, rcx
    rbx = v5950;

    // 0x181138f8c: add r15, rax
    r15 = v5965;

    // 0x181138f96: mov r14, qword ptr [rbp - 0x28]
    r14 = v4797;

    // 0x181138f9a: mov rcx, r14
    rcx = v5992;

    // 0x181138f9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4634;

    // 0x181138fa4: or rcx, rdi
    rcx = v5996;

    // 0x181138fab: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2833;

    // 0x181138fc4: mov r15, rcx
    r15 = v6018;

    // 0x181138fd5: mov edx, dword ptr [rbp - 0xb8]
    rdx = t92;

    // 0x181138fdb: mov rsi, rax
    rsi = v6024;

    // 0x181138fde: sub rsi, r10
    rsi = t93;

    // 0x181138fe4: imul rcx, rdx
    rcx = t94;

    // 0x181138fe8: add rdx, rsi
    rdx = t95;

    // 0x181138feb: mov r11, qword ptr [rbp - 0x20]
    r11 = v5131;

    // 0x181138ff3: sub rsi, rdx
    rsi = v6041;

    // 0x181138ff6: add rcx, rsi
    rcx = t96;

    // 0x181138ff9: mov r13, qword ptr [rbp - 0x10]
    r13 = v5272;

    // 0x181139001: sub rsi, rcx
    rsi = v6074;

    // 0x18113900e: add r8, rsi
    r8 = t97;

    // 0x181139011: sub rax, rdx
    rax = v6024;

    // 0x181139014: add r15, r10
    r15 = v6016;

    // 0x181139017: add r15, rdx
    r15 = v6122;

    // 0x18113901a: sub rax, rcx
    rax = v6114;

    // 0x18113901d: add r15, rcx
    r15 = v6130;

    // 0x181139020: mov r9, qword ptr [rbp - 0x18]
    r9 = v5543;

    // 0x181139028: sub rax, r8
    rax = v6138;

    // 0x18113902b: add r15, r8
    r15 = v6146;

    // 0x181139032: add r15, rax
    r15 = v6168;

    // 0x181139046: mov r15, qword ptr [rbp - 0x118]
    r15 = v4900;

    // 0x18113906c: or r10, rbx
    r10 = v6223;

    // 0x18113906f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3024;

    // 0x181139076: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2932;

    // 0x18113907d: sub rcx, rdx
    rcx = t98;

    // 0x181139080: imul rcx, r10
    rcx = v6252;

    // 0x181139084: add rcx, rdx
    rcx = t99;

    // 0x18113908e: sub rdx, rax
    rdx = t100;

    // 0x18113909b: add rsi, rdx
    rsi = t101;

    // 0x18113909e: mov rdx, rdi
    rdx = v5996;

    // 0x1811390a1: or rdx, r11
    rdx = v6068;

    // 0x1811390a4: mov rcx, rbx
    rcx = v5961;

    // 0x1811390a7: mov rdi, r9
    rdi = v6154;

    // 0x1811390aa: or rcx, r9
    rcx = v6154;

    // 0x1811390b4: or rdx, r14
    rdx = v5992;

    // 0x1811390b7: or rcx, rdx
    rcx = v6332;

    // 0x1811390ba: or rdx, r13
    rdx = v6090;

    // 0x1811390d1: sub r8, rdx
    r8 = v6366;

    // 0x1811390e1: sub rsi, rdx
    rsi = v6293;

    // 0x1811390e4: add rdx, rax
    rdx = v6203;

    // 0x1811390eb: mov r14, rdi
    r14 = v6312;

    // 0x1811390ee: sub rsi, r9
    rsi = v6392;

    // 0x1811390f1: add rdx, r9
    rdx = v6400;

    // 0x18113910c: add rax, rsi
    rax = v6451;

    // 0x18113911d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2887;

    // 0x181139150: imul rdx, r10
    rdx = v6484;

    // 0x181139165: mov rax, qword ptr [rbp - 0x90]
    rax = v3011;

    // 0x18113916c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2807;

    // 0x181139170: sub rax, rdx
    rax = t102;

    // 0x181139173: imul rax, r10
    rax = v6544;

    // 0x181139177: add rax, rdx
    rax = t103;

    // 0x181139181: mov rax, rdx
    rax = v6542;

    // 0x181139184: mov r8, qword ptr [rbp - 0x78]
    r8 = v2985;

    // 0x181139188: sub rax, r8
    rax = t104;

    // 0x18113918b: mov rdx, r13
    rdx = v6090;

    // 0x18113918e: or rcx, r13
    rcx = v6090;

    // 0x181139199: add rax, r8
    rax = v6577;

    // 0x1811391a4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5998;

    // 0x1811391c1: add rdx, r8
    rdx = v6577;

    // 0x1811391c4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2833;

    // 0x1811391cb: sub rsi, r8
    rsi = t105;

    // 0x1811391dc: add rsi, r11
    rsi = v6675;

    // 0x1811391e3: add rdx, rsi
    rdx = v6665;

    // 0x1811391e6: sub r11, rsi
    r11 = v6685;

    // 0x1811391ed: add r11, rdx
    r11 = v6701;

    // 0x1811391f0: mov r8, qword ptr [rbp - 0x80]
    r8 = v2998;

    // 0x1811391f4: mov rcx, r8
    rcx = v6729;

    // 0x1811391f7: mov rax, qword ptr [rbp - 0x138]
    rax = v2972;

    // 0x1811391fe: sub rcx, rax
    rcx = t106;

    // 0x181139201: imul rcx, r10
    rcx = v6735;

    // 0x181139205: add rcx, rax
    rcx = t107;

    // 0x181139216: mov rdx, r15
    rdx = v6201;

    // 0x18113923f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3037;

    // 0x181139246: mov rax, rdx
    rax = v6815;

    // 0x18113926a: or rcx, rax
    rcx = v6835;

    // 0x18113926d: or rsi, rcx
    rsi = v6858;

    // 0x181139274: mov rax, rdx
    rax = v6815;

    // 0x181139277: mov r15, rdx
    r15 = v6815;

    // 0x181139281: or rax, rcx
    rax = v6872;

    // 0x181139284: mov rdx, rax
    rdx = v6897;

    // 0x181139287: add rax, r8
    rax = v6729;

    // 0x18113928d: mov rcx, rax
    rcx = v6906;

    // 0x181139290: sub rax, rdx
    rax = v6906;

    // 0x181139296: mov r12, r15
    r12 = v6931;

    // 0x18113929d: add r14, r12
    r14 = v6808;

    // 0x1811392aa: mov rdx, r8
    rdx = v6729;

    // 0x1811392cd: mov rdx, rsi
    rdx = v7025;

    // 0x1811392dc: mov r9, rdx
    r9 = v7042;

    // 0x1811392f0: mov r10, rdi
    r10 = v7074;

    // 0x18113930c: mov rax, r8
    rax = v7110;

    // 0x181139330: mov rbx, rax
    rbx = v7123;

    // 0x18113933c: mov r13, rax
    r13 = v7166;

    // 0x181139385: mov rdx, rcx
    rdx = v7140;

    // 0x1811393bf: mov r9, qword ptr [rbp - 0x148]
    r9 = v2673;

    // 0x1811393c6: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5973;

    // 0x1811393d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6611;

    // 0x1811393d8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6180;

    // 0x1811393e3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6455;

    // 0x1811393ee: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6512;

    // 0x181139403: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6747;

    // 0x18113940e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6556;

    // 0x18113941e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6264;

    // 0x18113943e: mov r11, qword ptr [rbp - 0x20]
    r11 = v5131;

    // 0x181139446: add r12, rax
    r12 = v7551;

    // 0x181139449: sub r15, r12
    r15 = v6931;

    // 0x18113945e: mov rdx, r15
    rdx = v7563;

    // 0x181139461: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5272;

    // 0x18113946c: sub rcx, rdx
    rcx = v7585;

    // 0x18113946f: sub rcx, rax
    rcx = v7593;

    // 0x18113947f: add rax, r14
    rax = v6945;

    // 0x181139482: sub r15, rdx
    r15 = v7563;

    // 0x181139485: add rax, rdx
    rax = v7619;

    // 0x181139488: mov r12, qword ptr [rbp - 0x18]
    r12 = v5543;

    // 0x181139490: sub r15, rsi
    r15 = v7627;

    // 0x181139493: add rax, rsi
    rax = v7635;

    // 0x181139496: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5961;

    // 0x1811394a1: add rax, r15
    rax = v7657;

    // 0x1811394ae: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3076;

    // 0x1811394bd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3063;

    // 0x1811394ce: mov al, byte ptr [rbp - 0x58]
    rax = t108;

    // 0x1811394d1: and al, byte ptr [rbp - 0x60]
    rax = t109;

    // 0x1811394d4: and al, byte ptr [rbp - 0x30]
    rax = t110;

    // 0x1811394d7: movzx eax, al
    rax = t111;

    // 0x1811394e0: or rax, qword ptr [rbp - 0xc0]
    rax = v6223;

    // 0x1811394e7: imul rsi, rax
    rsi = v7697;

    // 0x1811394eb: imul rax, rdi
    rax = v7685;

    // 0x181139503: mov rax, qword ptr [rbp - 0x168]
    rax = v3089;

    // 0x18113950a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3708;

    // 0x181139511: sub rax, rcx
    rax = v7796;

    // 0x181139519: add rax, rcx
    rax = v7798;

    // 0x18113952d: mov rax, qword ptr [rbp - 0x140]
    rax = v4216;

    // 0x18113953f: add rcx, rax
    rcx = v7833;

    // 0x181139542: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4826;

    // 0x181139546: sub rdx, rcx
    rdx = t112;

    // 0x181139553: add rax, rdx
    rax = t113;

    // 0x18113955b: add rax, rcx
    rax = v7847;

    // 0x18113955e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5343;

    // 0x181139579: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2792;

    // 0x181139580: lea rdx, [rcx + r8]
    rdx = v7911;

    // 0x181139598: add rdx, rsi
    rdx = v7915;

    // 0x1811395ab: add rax, rcx
    rax = v7955;

    // 0x1811395ae: add rax, rsi
    rax = v7963;

    // 0x1811395c2: add rcx, rdi
    rcx = v7981;

    // 0x1811395d6: add rax, qword ptr [rbp - 0x68]
    rax = t114;

    // 0x1811395eb: add rcx, rax
    rcx = v8028;

    // 0x181139606: mov rax, qword ptr [rbp - 0x128]
    rax = v4330;

    // 0x181139629: lea rdx, [rcx + rax]
    rdx = v8077;

    // 0x181139632: sub rcx, rdx
    rcx = v8073;

    // 0x18113963f: add rsi, rcx
    rsi = v8093;

    // 0x181139646: sub rcx, rsi
    rcx = v8085;

    // 0x181139649: add rax, rcx
    rax = v8077;

    // 0x181139650: sub rcx, rax
    rcx = v8107;

    // 0x18113965d: add rdi, rcx
    rdi = v8135;

    // 0x181139668: mov rcx, r8
    rcx = v8067;

    // 0x18113966b: add rcx, qword ptr [rbp - 0x160]
    rcx = v2820;

    // 0x181139672: add rcx, rdx
    rcx = v8151;

    // 0x181139675: add rcx, rsi
    rcx = v8159;

    // 0x181139678: add rcx, rax
    rcx = v8167;

    // 0x18113967b: add rcx, rdi
    rcx = v8175;

    // 0x18113968e: mov r12, r9
    r12 = v7385;

    // 0x181139698: pop rbp
    rbp = v2057;

    // 0x1803b8a77: mov rsp, r12
    rsp = v8209;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7400;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7413;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7426;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6721;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7463;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7476;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7497;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7671;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7812;

    // 0x180390143: pop rax
    rax = v8291;

    // 0x18039025e: pop rbx
    rbx = v8271;

    // 0x18039025f: pop rax
    rax = v8369;

    // 0x1803901b4: pop rax
    rax = v8496;

    // 0x18006cb72: mov rax, qword ptr [r12]
    rax = v8923;

    // 0x1806d33de: mov rbp, rsp
    rbp = v9016;

    // 0x1806d33e8: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8657;

    // 0x1806d33f0: mov r15, qword ptr [r12 + 0x198]
    r15 = v8977;

    // 0x1806d3469: mov rdx, rsi
    rdx = v9038;

    // 0x1806d3473: mov rcx, rdx
    rcx = v9170;

    // 0x1806d347a: mov rdi, rdx
    rdi = v9170;

    // 0x1806d348e: mov r8, rdi
    r8 = v9213;

    // 0x1806d349b: mov rax, rsi
    rax = v9038;

    // 0x1806d349e: mov r11, rsi
    r11 = v9038;

    // 0x1806d34a8: mov rcx, rax
    rcx = v9232;

    // 0x1806d34af: mov rdi, rax
    rdi = v9232;

    // 0x1806d34b6: mov r14, qword ptr [r12 + 0xc0]
    r14 = v8644;

    // 0x1806d34cf: mov rdx, rax
    rdx = v9270;

    // 0x1806d34e5: mov r13, r8
    r13 = v9217;

    // 0x1806d3505: mov r8, r11
    r8 = v9223;

    // 0x1806d3508: mov rax, r11
    rax = v9223;

    // 0x1806d3516: mov rcx, r8
    rcx = v9348;

    // 0x1806d351d: mov r11, r8
    r11 = v9348;

    // 0x1806d3552: mov r11, rax
    r11 = v9328;

    // 0x1806d355c: mov rcx, r11
    rcx = v9436;

    // 0x1806d3563: mov rbx, r11
    rbx = v9436;

    // 0x1806d35a4: mov rsi, rax
    rsi = v9524;

    // 0x1806d35b4: sub r10, r8
    r10 = v9549;

    // 0x1806d35ba: mov rcx, r14
    rcx = v9254;

    // 0x1806d35bd: add r9, r8
    r9 = v9565;

    // 0x1806d35c0: mov rax, qword ptr [rbp - 0x58]
    rax = v9103;

    // 0x1806d35c4: or rax, qword ptr [rbp - 0x10]
    rax = v9144;

    // 0x1806d35c8: imul r10, rax
    r10 = v9557;

    // 0x1806d35cc: mov r8, rax
    r8 = v9585;

    // 0x1806d3601: mov rbx, r10
    rbx = v9654;

    // 0x1806d3633: mov r11, qword ptr [rbp - 0x98]
    r11 = v8919;

    // 0x1806d363a: xor r14, qword ptr [r11 + 0x120]
    r14 = t115;

    // 0x1806d3648: mov r10, qword ptr [r11]
    r10 = v8956;

    // 0x1806d3652: mov r10, qword ptr [r11 + 8]
    r10 = v8237;

    // 0x1806d365d: mov rax, qword ptr [r11 + 0x50]
    rax = v8480;

    // 0x1806d3668: mov rdi, qword ptr [r11 + 0x78]
    rdi = v8303;

    // 0x1806d3670: mov rax, qword ptr [r11 + 0x80]
    rax = v8253;

    // 0x1806d367e: mov r10, qword ptr [r11 + 0xa0]
    r10 = v8259;

    // 0x1806d368c: mov rax, qword ptr [r11 + 0xb8]
    rax = v8263;

    // 0x1806d3697: mov rbx, qword ptr [r11 + 0xf0]
    rbx = v8493;

    // 0x1806d36a5: mov rdi, qword ptr [r11 + 0xf8]
    rdi = v8273;

    // 0x1806d36b3: mov r10, qword ptr [r11 + 0x138]
    r10 = v8283;

    // 0x1806d36dd: mov r10, qword ptr [r11 + 0x190]
    r10 = v8297;

    // 0x1806d36eb: mov r13, qword ptr [r11 + 0x38]
    r13 = v8243;

    // 0x1806d36ef: mov r14, qword ptr [r11 + 0xc8]
    r14 = v8265;

    // 0x1806d372b: sub r10, r11
    r10 = v9939;

    // 0x1806d372e: mov rax, rcx
    rax = v9573;

    // 0x1806d3734: add r9, r11
    r9 = v9957;

    // 0x1806d373b: imul r10, r8
    r10 = v9947;

    // 0x1806d3772: mov rcx, rsi
    rcx = v9537;

    // 0x1806d377c: sub r10, r11
    r10 = v10047;

    // 0x1806d3782: add r9, r11
    r9 = v10063;

    // 0x1806d3785: imul r10, r8
    r10 = v10055;

    // 0x1806d378c: mov r11, rbx
    r11 = v9811;

    // 0x1806d3796: sub r11, rsi
    r11 = t116;

    // 0x1806d37a0: mov r10, r8
    r10 = v10103;

    // 0x1806d37a3: sub r10, rbx
    r10 = t117;

    // 0x1806d37aa: add r10, r11
    r10 = v10095;

    // 0x1806d37ad: mov rcx, rax
    rcx = v9955;

    // 0x1806d37e6: add r13, rax
    r13 = t118;

    // 0x1806d37ed: add r14, rax
    r14 = t119;

    // 0x1806d37f7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9073;

    // 0x1806d37fe: imul r10, rsi
    r10 = v10119;

    // 0x1806d3802: mov r11, rcx
    r11 = v10127;

    // 0x1806d3826: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9223;

    // 0x1806d3845: add r8, r11
    r8 = v10307;

    // 0x1806d3848: sub r8, r10
    r8 = t120;

    // 0x1806d384b: add r10, r13
    r10 = t121;

    // 0x1806d384e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9144;

    // 0x1806d3852: imul r8, rdi
    r8 = v10327;

    // 0x1806d3888: mov r14, r15
    r14 = v9040;

    // 0x1806d389b: mov r8, qword ptr [rbp - 0x18]
    r8 = v9537;

    // 0x1806d38a3: add r11, r10
    r11 = v10410;

    // 0x1806d38a6: mov rbx, rsi
    rbx = v10219;

    // 0x1806d38a9: imul r11, rsi
    r11 = v10424;

    // 0x1806d38ad: mov r9, r12
    r9 = v9541;

    // 0x1806d38c3: mov rsi, rcx
    rsi = v10127;

    // 0x1806d38cc: imul r10, rdi
    r10 = v10458;

    // 0x1806d38d0: mov r11, rdi
    r11 = v10343;

    // 0x1806d38d6: mov r15, qword ptr [rbp - 0x50]
    r15 = v9798;

    // 0x1806d38da: sub rax, r15
    rax = t122;

    // 0x1806d38dd: imul rax, rbx
    rax = v10500;

    // 0x1806d38e1: add rax, r15
    rax = t123;

    // 0x1806d38ff: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9746;

    // 0x1806d3924: mov rax, r8
    rax = v10418;

    // 0x1806d392e: sub r9, r10
    r9 = v10580;

    // 0x1806d3931: imul r9, qword ptr [rbp - 0x20]
    r9 = v10588;

    // 0x1806d3939: add rdx, r10
    rdx = v10600;

    // 0x1806d3949: mov rdx, qword ptr [rdi + rdx]
    rdx = v10512;

    // 0x1806d3961: mov rdx, rcx
    rdx = v10546;

    // 0x1806d3981: mov rdx, r15
    rdx = v10542;

    // 0x1806d399e: mov r15, rax
    r15 = v10574;

    // 0x1806d39a1: add r10, r9
    r10 = v10705;

    // 0x1806d39a4: imul r10, rbx
    r10 = v10719;

    // 0x1806d39a8: mov r8, r12
    r8 = v9541;

    // 0x1806d39cb: mov r10, r11
    r10 = v10488;

    // 0x1806d39ce: imul r9, r11
    r9 = v10751;

    // 0x1806d39df: mov r9, qword ptr [r8 + rdi]
    r9 = v10512;

    // 0x1806d3a24: add rax, r8
    rax = v10858;

    // 0x1806d3a27: imul rax, rbx
    rax = v10870;

    // 0x1806d3a44: imul rdx, r10
    rdx = v10900;

    // 0x1806d3a55: mov rsi, r9
    rsi = v10802;

    // 0x1806d3a58: mov rdi, r9
    rdi = v10802;

    // 0x1806d3a5b: xor rdi, rax
    rdi = t124;

    // 0x1806d3a5e: imul rdi, rax
    rdi = t125;

    // 0x1806d3a62: mov rcx, rdi
    rcx = v10949;

    // 0x1806d3a65: shr rcx, 0x3c
    rcx = t126;

    // 0x1806d3a69: mov rdx, rdi
    rdx = v10949;

    // 0x1806d3a6c: shr rdx, 0x20
    rdx = t127;

    // 0x1806d3a70: shr rdx, cl
    rdx = t128;

    // 0x1806d3a7d: xor r9, r8
    r9 = t129;

    // 0x1806d3a80: imul r9, r8
    r9 = t130;

    // 0x1806d3a84: mov rcx, r9
    rcx = v10987;

    // 0x1806d3a87: shr rcx, 0x3c
    rcx = t131;

    // 0x1806d3a8b: mov r10, r9
    r10 = v10987;

    // 0x1806d3a8e: shr r10, 0x20
    r10 = t132;

    // 0x1806d3a92: shr r10, cl
    r10 = t133;

    // 0x1806d3a95: xor rdx, rdi
    rdx = t134;

    // 0x1806d3a98: imul rdx, rax
    rdx = t135;

    // 0x1806d3a9c: xor r10, r9
    r10 = t136;

    // 0x1806d3a9f: imul r10, r8
    r10 = t137;

    // 0x1806d3aa3: xor r10, rdx
    r10 = t138;

    // 0x1806d3ab0: add rdi, r10
    rdi = t139;

    // 0x1806d3abd: mov r8, rsi
    r8 = v10938;

    // 0x1806d3ac0: xor r8, rax
    r8 = t140;

    // 0x1806d3ac3: imul r8, rax
    r8 = t141;

    // 0x1806d3ac7: mov rcx, r8
    rcx = v11066;

    // 0x1806d3aca: shr rcx, 0x3c
    rcx = t142;

    // 0x1806d3ace: mov r9, r8
    r9 = v11066;

    // 0x1806d3ad1: shr r9, 0x20
    r9 = t143;

    // 0x1806d3ad5: shr r9, cl
    r9 = t144;

    // 0x1806d3ad8: xor r9, r8
    r9 = t145;

    // 0x1806d3adb: imul r9, rax
    r9 = t146;

    // 0x1806d3adf: xor r9, rdx
    r9 = t147;

    // 0x1806d3aec: xor r8, r9
    r8 = t148;

    // 0x1806d3af9: mov r9, rsi
    r9 = v10938;

    // 0x1806d3b03: xor r9, rax
    r9 = t149;

    // 0x1806d3b06: imul r9, rax
    r9 = t150;

    // 0x1806d3b0a: mov rcx, r9
    rcx = v11144;

    // 0x1806d3b0d: shr rcx, 0x3c
    rcx = t151;

    // 0x1806d3b11: mov r10, r9
    r10 = v11144;

    // 0x1806d3b14: shr r10, 0x20
    r10 = t152;

    // 0x1806d3b18: shr r10, cl
    r10 = t153;

    // 0x1806d3b1b: xor r10, r9
    r10 = t154;

    // 0x1806d3b1e: imul r10, rax
    r10 = t155;

    // 0x1806d3b22: xor r10, rdx
    r10 = t156;

    // 0x1806d3b2f: xor rcx, r10
    rcx = t157;

    // 0x1806d3b34: or rcx, r8
    rcx = t158;

    // 0x1806d3b37: sete al
    rax = t159;

    // 0x1806d3b44: mov r9, rsi
    r9 = v10938;

    // 0x1806d3b47: xor r9, r8
    r9 = t160;

    // 0x1806d3b4a: imul r9, r8
    r9 = t161;

    // 0x1806d3b4e: mov rcx, r9
    rcx = v11227;

    // 0x1806d3b51: shr rcx, 0x3c
    rcx = t162;

    // 0x1806d3b55: mov r10, r9
    r10 = v11227;

    // 0x1806d3b58: shr r10, 0x20
    r10 = t163;

    // 0x1806d3b5c: shr r10, cl
    r10 = t164;

    // 0x1806d3b5f: xor r10, r9
    r10 = t165;

    // 0x1806d3b62: imul r10, r8
    r10 = t166;

    // 0x1806d3b66: xor r10, rdx
    r10 = t167;

    // 0x1806d3b79: sete r15b
    r15 = t168;

    // 0x1806d3b87: mov r13, qword ptr [rbp - 0x80]
    r13 = v10349;

    // 0x1806d3b8b: mov r10, r13
    r10 = v11295;

    // 0x1806d3b8e: xor r10, r9
    r10 = v11293;

    // 0x1806d3b95: mov rcx, r10
    rcx = v11306;

    // 0x1806d3b9c: mov r8, r10
    r8 = v11306;

    // 0x1806d3ba6: and r15d, eax
    r15 = t169;

    // 0x1806d3ba9: imul r15, rdi
    r15 = t170;

    // 0x1806d3bbe: mov rdi, r13
    rdi = v11295;

    // 0x1806d3bc1: xor rdi, rax
    rdi = v11358;

    // 0x1806d3bc8: mov rcx, rdi
    rcx = v11369;

    // 0x1806d3bcf: mov r9, rdi
    r9 = v11369;

    // 0x1806d3beb: mov r12, r14
    r12 = v10398;

    // 0x1806d3c08: sub rdi, r15
    rdi = t171;

    // 0x1806d3c0b: add rdi, 0x4db11
    rdi = t172;

    // 0x1806d3c12: imul rdi, rax
    rdi = v11465;

    // 0x1806d3c2b: mov rdx, rcx
    rdx = v11501;

    // 0x1806d3c3f: mov r9, r13
    r9 = v11295;

    // 0x1806d3c42: xor r9, rax
    r9 = v11516;

    // 0x1806d3c49: mov rcx, r9
    rcx = v11527;

    // 0x1806d3c50: mov r10, r9
    r10 = v11527;

    // 0x1806d3c85: mov r9, r13
    r9 = v11295;

    // 0x1806d3c88: xor r9, rax
    r9 = v11602;

    // 0x1806d3c8f: mov rcx, r9
    rcx = v11613;

    // 0x1806d3c96: mov r10, r9
    r10 = v11613;

    // 0x1806d3cae: mov rsi, rbx
    rsi = v10432;

    // 0x1806d3cd5: mov r10, r13
    r10 = v11295;

    // 0x1806d3cd8: xor r10, r9
    r10 = v11706;

    // 0x1806d3cdf: mov rcx, r10
    rcx = v11717;

    // 0x1806d3ce6: mov rbx, r10
    rbx = v11717;

    // 0x1806d3cfa: sub rbx, r15
    rbx = t173;

    // 0x1806d3d07: add rcx, rbx
    rcx = t174;

    // 0x1806d3d0a: mov rbx, rcx
    rbx = v11774;

    // 0x1806d3d1e: mov r10, qword ptr [rbp - 0x30]
    r10 = v9223;

    // 0x1806d3d29: mov rcx, r10
    rcx = v11806;

    // 0x1806d3d30: mov r8, r10
    r8 = v11806;

    // 0x1806d3d4e: sub rbx, rdi
    rbx = t175;

    // 0x1806d3d55: add rbx, rdi
    rbx = v11473;

    // 0x1806d3d58: sub r8, r15
    r8 = t176;

    // 0x1806d3d62: mov rax, r8
    rax = v11893;

    // 0x1806d3d65: sub rax, rbx
    rax = t177;

    // 0x1806d3d72: add r14, rax
    r14 = t178;

    // 0x1806d3d75: mov rax, qword ptr [rbp - 0x18]
    rax = v9537;

    // 0x1806d3d8d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9772;

    // 0x1806d3d94: mov rsi, rdx
    rsi = v11958;

    // 0x1806d3d97: xor rsi, rax
    rsi = v11956;

    // 0x1806d3d9e: mov rcx, rsi
    rcx = v11969;

    // 0x1806d3da5: mov r10, rsi
    r10 = v11969;

    // 0x1806d3daf: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9720;

    // 0x1806d3db6: add rcx, r15
    rcx = t179;

    // 0x1806d3dbd: add r15, rbx
    r15 = t180;

    // 0x1806d3dca: sub r9, r15
    r9 = t181;

    // 0x1806d3dcd: sub r9, r14
    r9 = v12029;

    // 0x1806d3de1: mov rax, rdx
    rax = v11958;

    // 0x1806d3de4: mov r8, rdx
    r8 = v11958;

    // 0x1806d3de7: xor rax, rsi
    rax = v12056;

    // 0x1806d3dee: mov rcx, rax
    rcx = v12069;

    // 0x1806d3df5: mov rdx, rax
    rdx = v12069;

    // 0x1806d3e20: mov rax, r8
    rax = v12060;

    // 0x1806d3e23: mov r13, r8
    r13 = v12060;

    // 0x1806d3e26: xor rax, rdi
    rax = v12125;

    // 0x1806d3e2d: mov rcx, rax
    rcx = v12138;

    // 0x1806d3e34: mov r10, rax
    r10 = v12138;

    // 0x1806d3e52: mov rax, r13
    rax = v12129;

    // 0x1806d3e55: xor rax, r8
    rax = v12185;

    // 0x1806d3e5c: mov rcx, rax
    rcx = v12196;

    // 0x1806d3e63: mov rdi, rax
    rdi = v12196;

    // 0x1806d3e94: mov r8, qword ptr [rbp - 0x10]
    r8 = v9144;

    // 0x1806d3ea8: mov r12, r8
    r12 = v12268;

    // 0x1806d3ebb: or rsi, r8
    rsi = v12303;

    // 0x1806d3ebe: imul r9, rsi
    r9 = v12037;

    // 0x1806d3ec2: mov r8, rsi
    r8 = v12316;

    // 0x1806d3ed8: mov rdi, r13
    rdi = v12129;

    // 0x1806d3edb: xor rdi, rax
    rdi = v12345;

    // 0x1806d3ee2: mov rcx, rdi
    rcx = v12356;

    // 0x1806d3ee9: mov r13, rdi
    r13 = v12356;

    // 0x1806d3efd: mov r11, qword ptr [rcx + r11]
    r11 = v10512;

    // 0x1806d3f0b: mov rax, r13
    rax = v12400;

    // 0x1806d3f0e: sub rax, r15
    rax = t182;

    // 0x1806d3f11: sub rax, r14
    rax = v12409;

    // 0x1806d3f14: sub rax, r9
    rax = t183;

    // 0x1806d3f21: add rcx, rax
    rcx = t184;

    // 0x1806d3f27: add rbx, qword ptr [rbp - 0x20]
    rbx = t185;

    // 0x1806d3f2b: add rbx, r14
    rbx = v12450;

    // 0x1806d3f2e: add rbx, r9
    rbx = t186;

    // 0x1806d3f3b: add rax, rbx
    rax = t187;

    // 0x1806d3f42: add rax, rcx
    rax = v12476;

    // 0x1806d3f45: mov rdx, rax
    rdx = v12488;

    // 0x1806d3f5d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10162;

    // 0x1806d3f64: add rcx, qword ptr [rbp - 0xb0]
    rcx = t188;

    // 0x1806d3f6b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11437;

    // 0x1806d3f72: imul rcx, r10
    rcx = v12521;

    // 0x1806d3f76: mov rax, qword ptr [rbp - 0x40]
    rax = v10181;

    // 0x1806d3f7a: sub rax, rcx
    rax = t189;

    // 0x1806d3f7d: mov r15, qword ptr [rbp - 0x28]
    r15 = v11855;

    // 0x1806d3f81: or r15, qword ptr [rbp - 0x18]
    r15 = v11934;

    // 0x1806d3f85: mov rbx, r8
    rbx = v12327;

    // 0x1806d3f8f: mov r9, r8
    r9 = v12327;

    // 0x1806d3f92: or r9, rsi
    r9 = v12567;

    // 0x1806d3fa0: mov r8, r15
    r8 = v12547;

    // 0x1806d3fa3: or r8, r9
    r8 = v12569;

    // 0x1806d3fa6: imul rax, r8
    rax = v12537;

    // 0x1806d3faa: add rcx, rdi
    rcx = t190;

    // 0x1806d3fad: add rcx, rax
    rcx = t191;

    // 0x1806d3fb0: mov r12, qword ptr [rbp - 0x98]
    r12 = v8919;

    // 0x1806d3fc0: mov rax, qword ptr [rbp - 0x48]
    rax = v9759;

    // 0x1806d3fc4: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10626;

    // 0x1806d3fcb: sub rax, rcx
    rax = t192;

    // 0x1806d3fdb: or r9, qword ptr [rbp - 0x58]
    r9 = v9103;

    // 0x1806d3fe3: or r9, rbx
    r9 = v12554;

    // 0x1806d3fe6: or r9, rsi
    r9 = v12701;

    // 0x1806d3fe9: or r9, r15
    r9 = v12708;

    // 0x1806d3ff0: imul rax, r9
    rax = v12655;

    // 0x1806d3ff4: add rax, rcx
    rax = t193;

    // 0x1806d3ffc: mov rax, r11
    rax = v12387;

    // 0x1806d3fff: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9798;

    // 0x1806d4003: sub rax, rcx
    rax = t194;

    // 0x1806d4006: imul rax, r10
    rax = v12760;

    // 0x1806d400a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9772;

    // 0x1806d4011: sub rbx, rcx
    rbx = t195;

    // 0x1806d4014: sub rbx, rax
    rbx = t196;

    // 0x1806d4017: add rax, rcx
    rax = t197;

    // 0x1806d401a: imul rbx, r8
    rbx = v12782;

    // 0x1806d401e: add rbx, rax
    rbx = t198;

    // 0x1806d4033: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10349;

    // 0x1806d403b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9223;

    // 0x1806d4045: mov rax, qword ptr [rbp - 0xb8]
    rax = v9785;

    // 0x1806d404c: sub rax, r11
    rax = t199;

    // 0x1806d404f: mov rbx, r15
    rbx = v12547;

    // 0x1806d4052: or rbx, r10
    rbx = v12529;

    // 0x1806d4055: mov r14, rbx
    r14 = v12849;

    // 0x1806d4058: imul r14, rax
    r14 = v12839;

    // 0x1806d405c: add r11, r14
    r11 = t200;

    // 0x1806d405f: sub rcx, r11
    rcx = t201;

    // 0x1806d4062: imul rcx, qword ptr [rbp - 0x78]
    rcx = v12870;

    // 0x1806d4067: sub rdx, r11
    rdx = t202;

    // 0x1806d406a: add r11, rcx
    r11 = t203;

    // 0x1806d406d: sub rdx, rcx
    rdx = t204;

    // 0x1806d4070: add rcx, r14
    rcx = t205;

    // 0x1806d4073: sub rax, rcx
    rax = t206;

    // 0x1806d407b: add r11, rdx
    r11 = v12890;

    // 0x1806d407e: sub rax, rdx
    rax = v12914;

    // 0x1806d4081: mov r15, qword ptr [rbp - 0xc8]
    r15 = v12443;

    // 0x1806d408c: add rax, r11
    rax = v12926;

    // 0x1806d4097: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10938;

    // 0x1806d409e: sub rsi, rdx
    rsi = t207;

    // 0x1806d40a1: imul rsi, r10
    rsi = v12969;

    // 0x1806d40a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9798;

    // 0x1806d40a9: sub rcx, rdx
    rcx = t208;

    // 0x1806d40ac: sub rcx, rsi
    rcx = t209;

    // 0x1806d40af: add rsi, rdx
    rsi = t210;

    // 0x1806d40b2: imul rcx, r8
    rcx = v12991;

    // 0x1806d40b6: add rcx, rsi
    rcx = t211;

    // 0x1806d40c1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10279;

    // 0x1806d40cb: mov al, byte ptr [rbp - 2]
    rax = t212;

    // 0x1806d40d0: mov r11, rcx
    r11 = v13041;

    // 0x1806d40d3: mov r14, qword ptr [rbp - 0x38]
    r14 = v12663;

    // 0x1806d40d7: or al, r14b
    rax = t213;

    // 0x1806d40da: mov ecx, eax
    rcx = t214;

    // 0x1806d4100: add rax, rcx
    rax = v13086;

    // 0x1806d4103: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10466;

    // 0x1806d411a: mov rax, qword ptr [rbp - 0x128]
    rax = v10200;

    // 0x1806d4121: imul rax, rbx
    rax = v13120;

    // 0x1806d4125: add rax, rdi
    rax = t215;

    // 0x1806d413a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10398;

    // 0x1806d4154: add rdx, rcx
    rdx = t216;

    // 0x1806d4157: imul rdx, r10
    rdx = v13174;

    // 0x1806d415b: add rcx, qword ptr [rbp - 0x138]
    rcx = t217;

    // 0x1806d4162: sub rcx, rdx
    rcx = t218;

    // 0x1806d4165: imul rcx, r8
    rcx = v13194;

    // 0x1806d4169: add rdx, rax
    rdx = t219;

    // 0x1806d4176: add rax, rdx
    rax = t220;

    // 0x1806d4179: add rax, rcx
    rax = t221;

    // 0x1806d4184: mov r11, qword ptr [rbp - 0x140]
    r11 = v9837;

    // 0x1806d418b: mov rax, qword ptr [rbp - 0x130]
    rax = v9824;

    // 0x1806d4192: sub rax, r11
    rax = t222;

    // 0x1806d4195: imul rax, r9
    rax = v13247;

    // 0x1806d4199: add rax, r11
    rax = t223;

    // 0x1806d41a4: mov rax, qword ptr [rbp - 0xb0]
    rax = v9702;

    // 0x1806d41ab: sub r11, rax
    r11 = t224;

    // 0x1806d41ae: imul r11, r9
    r11 = v13280;

    // 0x1806d41b2: add r11, rax
    r11 = t225;

    // 0x1806d41db: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9785;

    // 0x1806d41e2: imul edx, eax
    rdx = t226;

    // 0x1806d41e5: xor rdx, rcx
    rdx = t227;

    // 0x1806d41e8: mov r10, qword ptr [rbp - 0x30]
    r10 = v9223;

    // 0x1806d41ec: mov rdi, r10
    rdi = v13350;

    // 0x1806d41ef: sub rdi, rdx
    rdi = t228;

    // 0x1806d41f2: imul rdi, rbx
    rdi = v13354;

    // 0x1806d41f6: add rdi, rdx
    rdi = t229;

    // 0x1806d41f9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9863;

    // 0x1806d4211: mov r9, qword ptr [rbp - 0x150]
    r9 = v9850;

    // 0x1806d4233: mov rax, qword ptr [rbp - 0x88]
    rax = v9073;

    // 0x1806d423a: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9509;

    // 0x1806d424d: mov rax, qword ptr [rbp - 0xf8]
    rax = v11501;

    // 0x1806d425a: mov r11, rax
    r11 = v13461;

    // 0x1806d425d: mov rax, qword ptr [rbp - 0x58]
    rax = v9103;

    // 0x1806d4264: mov r8, qword ptr [rbp - 0x78]
    r8 = v12303;

    // 0x1806d426b: mov rax, qword ptr [rbp - 0x70]
    rax = v12290;

    // 0x1806d4278: or rax, rcx
    rax = v13499;

    // 0x1806d427b: or rax, r15
    rax = v13506;

    // 0x1806d427e: or rax, r11
    rax = v13513;

    // 0x1806d4285: mul rdx
    rax = v13398;

    // 0x1806d4288: or rdx, r9
    rdx = v13527;

    // 0x1806d42b1: mov rax, qword ptr [rbp - 0x170]
    rax = v9733;

    // 0x1806d42b8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9876;

    // 0x1806d42bf: sub rcx, rax
    rcx = t230;

    // 0x1806d42c2: imul rcx, rbx
    rcx = v13596;

    // 0x1806d42c6: add rcx, rax
    rcx = t231;

    // 0x1806d42db: mov r14, r10
    r14 = v13350;

    // 0x1806d42de: mov r9, r10
    r9 = v13350;

    // 0x1806d42e8: mov rcx, r9
    rcx = v13640;

    // 0x1806d42ef: mov rdi, r9
    rdi = v13640;

    // 0x1806d4317: mov rcx, r14
    rcx = v13687;

    // 0x1806d431e: mov rbx, r14
    rbx = v13687;

    // 0x1806d435b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9720;

    // 0x1806d4365: sub rdi, rcx
    rdi = v13778;

    // 0x1806d4375: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v13796;

    // 0x1806d4394: add rcx, rax
    rcx = v13671;

    // 0x1806d43a7: add rax, rsi
    rax = v13856;

    // 0x1806d43b2: mov rax, qword ptr [rbp - 0x108]
    rax = v11774;

    // 0x1806d43b9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11855;

    // 0x1806d43c1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11893;

    // 0x1806d43c8: sub rsi, rax
    rsi = v13891;

    // 0x1806d43cb: mov rcx, rax
    rcx = v13887;

    // 0x1806d43d8: add rax, rsi
    rax = t232;

    // 0x1806d43db: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9746;

    // 0x1806d43e2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12000;

    // 0x1806d43e6: add rdi, rsi
    rdi = t233;

    // 0x1806d43e9: add rdi, rcx
    rdi = v13917;

    // 0x1806d43f6: add rcx, rdi
    rcx = t234;

    // 0x1806d43f9: mov r8, qword ptr [rbp - 0x18]
    r8 = v11934;

    // 0x1806d4401: add rcx, rax
    rcx = v13935;

    // 0x1806d440c: mov rax, qword ptr [rbp - 0x48]
    rax = v12683;

    // 0x1806d4410: or rax, rdx
    rax = v13885;

    // 0x1806d4421: mov rcx, rax
    rcx = v13970;

    // 0x1806d443c: add rcx, rax
    rcx = v13991;

    // 0x1806d4443: sub rax, rcx
    rax = v13987;

    // 0x1806d4450: add rdx, rax
    rdx = v14013;

    // 0x1806d4453: imul rdx, qword ptr [rbp - 0x10]
    rdx = v14015;

    // 0x1806d4458: mov rax, rdi
    rax = v13979;

    // 0x1806d445b: add rax, rsi
    rax = v13913;

    // 0x1806d445e: add rax, rcx
    rax = v14029;

    // 0x1806d4464: mov rcx, rax
    rcx = v14045;

    // 0x1806d4474: add rax, qword ptr [rbp - 0xf0]
    rax = t235;

    // 0x1806d4482: pop rbp
    rbp = v8293;

    // 0x180a18d7b: mov rbp, rsp
    rbp = v14086;

    // 0x180a18d85: mov rbx, r12
    rbx = v12627;

    // 0x180a18d88: mov rax, qword ptr [r12 + 0xc0]
    rax = v13098;

    // 0x180a18db6: mov r8, r9
    r8 = v14125;

    // 0x180a18dcc: mov r11, qword ptr [rbx + 0xa0]
    r11 = v12948;

    // 0x180a18de5: mov rdi, r9
    rdi = v14125;

    // 0x180a18e0e: or rsi, rax
    rsi = v14270;

    // 0x180a18e1b: imul rax, r11
    rax = t236;

    // 0x180a18e26: shr eax, 0x1f
    rax = t237;

    // 0x180a18e30: mov r11, r14
    r11 = v14309;

    // 0x180a18e36: imul r11, rax
    r11 = t238;

    // 0x180a18e3a: mov r13, rax
    r13 = v14302;

    // 0x180a18e3d: mov r15, qword ptr [rbx + 0x198]
    r15 = v13864;

    // 0x180a18e77: sub r15, r11
    r15 = t239;

    // 0x180a18e9c: lea rsi, [r11 + rsi]
    rsi = t240;

    // 0x180a18ea4: mov r8, qword ptr [rbx]
    r8 = v12496;

    // 0x180a18eae: mov rax, qword ptr [rbx + 8]
    rax = v8237;

    // 0x180a18eb6: mov rax, qword ptr [rbx + 0x38]
    rax = v12619;

    // 0x180a18ebe: mov r10, qword ptr [rbx + 0x50]
    r10 = v8480;

    // 0x180a18ec2: mov rax, qword ptr [rbx + 0x78]
    rax = v12737;

    // 0x180a18ecd: mov rax, qword ptr [rbx + 0x80]
    rax = v12802;

    // 0x180a18edb: mov rax, qword ptr [rbx + 0xf0]
    rax = v13224;

    // 0x180a18ee6: mov r8, qword ptr [rbx + 0xf8]
    r8 = v13259;

    // 0x180a18ef4: mov rax, qword ptr [rbx + 0x120]
    rax = v8279;

    // 0x180a18f02: mov rax, qword ptr [rbx + 0x138]
    rax = v13292;

    // 0x180a18f10: mov rax, qword ptr [rbx + 0x170]
    rax = v13366;

    // 0x180a18f1e: mov r8, qword ptr [rbx + 0x178]
    r8 = v8293;

    // 0x180a18f4c: or r9, rsi
    r9 = v14652;

    // 0x180a18f4f: mov rsi, r14
    rsi = v14309;

    // 0x180a18f59: imul rsi, r13
    rsi = t241;

    // 0x180a18f61: mov rdi, rax
    rdi = v14691;

    // 0x180a18f67: lea r8, [rsi + r9]
    r8 = t242;

    // 0x180a18f6b: sub rdi, rsi
    rdi = t243;

    // 0x180a18f6e: mov r11, rdx
    r11 = v14387;

    // 0x180a18f7d: sub r14, rsi
    r14 = v14309;

    // 0x180a18f80: imul r14, r13
    r14 = t244;

    // 0x180a18f84: mov rdi, rax
    rdi = v14691;

    // 0x180a18f87: sub rdi, rsi
    rdi = v14744;

    // 0x180a18f8a: sub rdi, r14
    rdi = t245;

    // 0x180a18f91: mov rax, r10
    rax = v14522;

    // 0x180a18fc4: mov r13, rax
    r13 = v14766;

    // 0x180a18fea: or r12, r8
    r12 = v14881;

    // 0x180a18ff5: mov r8, rsi
    r8 = v14906;

    // 0x180a1904a: or r12, r8
    r12 = v15023;

    // 0x180a19080: mov rax, qword ptr [rbp - 0x30]
    rax = v14719;

    // 0x180a19084: lea rax, [r14 + rax]
    rax = v14740;

    // 0x180a1908c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14628;

    // 0x180a190ab: mov r14, qword ptr [rbp - 0x28]
    r14 = v14509;

    // 0x180a190af: mov rdi, r14
    rdi = v15175;

    // 0x180a190b2: xor rdi, rsi
    rdi = t246;

    // 0x180a190b5: imul rdi, rsi
    rdi = t247;

    // 0x180a190b9: mov rcx, rdi
    rcx = v15186;

    // 0x180a190bc: shr rcx, 0x3c
    rcx = t248;

    // 0x180a190c0: mov rax, rdi
    rax = v15186;

    // 0x180a190c3: shr rax, 0x20
    rax = t249;

    // 0x180a190c7: shr rax, cl
    rax = t250;

    // 0x180a190ca: or r12, rdx
    r12 = v15157;

    // 0x180a190cd: xor rax, rdi
    rax = t251;

    // 0x180a190d0: imul rax, rsi
    rax = t252;

    // 0x180a190de: mov rsi, r14
    rsi = v15175;

    // 0x180a190e1: xor rsi, rdx
    rsi = t253;

    // 0x180a190e4: imul rsi, rdx
    rsi = t254;

    // 0x180a190e8: mov rcx, rsi
    rcx = v15244;

    // 0x180a190eb: shr rcx, 0x3c
    rcx = t255;

    // 0x180a190ef: mov rdi, rsi
    rdi = v15244;

    // 0x180a190f2: shr rdi, 0x20
    rdi = t256;

    // 0x180a190f6: shr rdi, cl
    rdi = t257;

    // 0x180a190f9: xor rdi, rsi
    rdi = t258;

    // 0x180a190fc: mov r8, rdi
    r8 = v15273;

    // 0x180a19109: mov r9, r14
    r9 = v15175;

    // 0x180a1910c: xor r9, rdi
    r9 = t259;

    // 0x180a1910f: imul r9, rdi
    r9 = t260;

    // 0x180a19113: mov rcx, r9
    rcx = v15293;

    // 0x180a19116: shr rcx, 0x3c
    rcx = t261;

    // 0x180a1911a: mov rsi, r9
    rsi = v15293;

    // 0x180a1911d: shr rsi, 0x20
    rsi = t262;

    // 0x180a19121: shr rsi, cl
    rsi = t263;

    // 0x180a19124: imul r8, rdx
    r8 = t264;

    // 0x180a19128: xor rsi, r9
    rsi = t265;

    // 0x180a1912b: imul rsi, rdi
    rsi = t266;

    // 0x180a1912f: xor rsi, rax
    rsi = t267;

    // 0x180a1913c: mov rdi, r14
    rdi = v15175;

    // 0x180a1913f: xor rdi, rdx
    rdi = t268;

    // 0x180a19142: imul rdi, rdx
    rdi = t269;

    // 0x180a19146: mov rcx, rdi
    rcx = v15355;

    // 0x180a19149: shr rcx, 0x3c
    rcx = t270;

    // 0x180a1914d: mov r9, rdi
    r9 = v15355;

    // 0x180a19150: shr r9, 0x20
    r9 = t271;

    // 0x180a19154: shr r9, cl
    r9 = t272;

    // 0x180a19161: xor rcx, rsi
    rcx = t273;

    // 0x180a19164: xor r9, rdi
    r9 = t274;

    // 0x180a19167: imul r9, rdx
    r9 = t275;

    // 0x180a1916b: xor r9, rax
    r9 = t276;

    // 0x180a19178: xor rsi, r9
    rsi = t277;

    // 0x180a1918a: xor r8, rax
    r8 = t278;

    // 0x180a1919b: add r13, r8
    r13 = t279;

    // 0x180a191a0: or rsi, rcx
    rsi = t280;

    // 0x180a191a3: sete dl
    rdx = t281;

    // 0x180a191b0: mov r9, r14
    r9 = v15175;

    // 0x180a191b3: xor r9, rsi
    r9 = t282;

    // 0x180a191b6: imul r9, rsi
    r9 = t283;

    // 0x180a191ba: mov rcx, r9
    rcx = v15500;

    // 0x180a191bd: shr rcx, 0x3c
    rcx = t284;

    // 0x180a191c1: mov r10, r9
    r10 = v15500;

    // 0x180a191c4: shr r10, 0x20
    r10 = t285;

    // 0x180a191c8: shr r10, cl
    r10 = t286;

    // 0x180a191cb: xor r10, r9
    r10 = t287;

    // 0x180a191ce: imul r10, rsi
    r10 = t288;

    // 0x180a191d2: xor r10, rax
    r10 = t289;

    // 0x180a191e7: sete al
    rax = t290;

    // 0x180a191ea: and eax, edx
    rax = t291;

    // 0x180a191ec: mov rdi, rax
    rdi = v15562;

    // 0x180a191fd: mov r15, qword ptr [rbp - 0x38]
    r15 = v14496;

    // 0x180a19201: mov rdx, r15
    rdx = v15584;

    // 0x180a19204: xor rdx, rax
    rdx = t292;

    // 0x180a19207: imul rdx, rax
    rdx = t293;

    // 0x180a1920b: mov rcx, rdx
    rcx = v15595;

    // 0x180a1920e: shr rcx, 0x3c
    rcx = t294;

    // 0x180a19212: mov rsi, rdx
    rsi = v15595;

    // 0x180a19215: shr rsi, 0x20
    rsi = t295;

    // 0x180a19219: shr rsi, cl
    rsi = t296;

    // 0x180a1921c: xor rsi, rdx
    rsi = t297;

    // 0x180a19229: mov r10, r15
    r10 = v15584;

    // 0x180a1922c: xor r10, r9
    r10 = t298;

    // 0x180a1922f: imul r10, r9
    r10 = t299;

    // 0x180a19233: mov rcx, r10
    rcx = v15642;

    // 0x180a19236: shr rcx, 0x3c
    rcx = t300;

    // 0x180a1923a: mov rdx, r10
    rdx = v15642;

    // 0x180a1923d: shr rdx, 0x20
    rdx = t301;

    // 0x180a19241: shr rdx, cl
    rdx = t302;

    // 0x180a19244: imul rsi, rax
    rsi = t303;

    // 0x180a19248: xor rdx, r10
    rdx = t304;

    // 0x180a1924b: imul rdx, r9
    rdx = t305;

    // 0x180a1924f: xor rdx, rsi
    rdx = t306;

    // 0x180a1925c: mov r9, r15
    r9 = v15584;

    // 0x180a1925f: xor r9, rax
    r9 = t307;

    // 0x180a19262: imul r9, rax
    r9 = t308;

    // 0x180a19266: mov rcx, r9
    rcx = v15704;

    // 0x180a19269: shr rcx, 0x3c
    rcx = t309;

    // 0x180a1926d: mov r10, r9
    r10 = v15704;

    // 0x180a19270: shr r10, 0x20
    r10 = t310;

    // 0x180a19274: shr r10, cl
    r10 = t311;

    // 0x180a19281: xor rcx, rdx
    rcx = t312;

    // 0x180a19284: xor r10, r9
    r10 = t313;

    // 0x180a19287: imul r10, rax
    r10 = t314;

    // 0x180a1928b: xor r10, rsi
    r10 = t315;

    // 0x180a19298: xor rax, r10
    rax = t316;

    // 0x180a1929b: or rax, rcx
    rax = t317;

    // 0x180a192a8: mov r9, r15
    r9 = v15584;

    // 0x180a192ab: xor r9, rdx
    r9 = t318;

    // 0x180a192ae: imul r9, rdx
    r9 = t319;

    // 0x180a192b2: mov rcx, r9
    rcx = v15787;

    // 0x180a192b5: shr rcx, 0x3c
    rcx = t320;

    // 0x180a192b9: mov r10, r9
    r10 = v15787;

    // 0x180a192bc: shr r10, 0x20
    r10 = t321;

    // 0x180a192c0: shr r10, cl
    r10 = t322;

    // 0x180a192c3: xor r10, r9
    r10 = t323;

    // 0x180a192c6: imul r10, rdx
    r10 = t324;

    // 0x180a192ca: xor r10, rsi
    r10 = t325;

    // 0x180a192d7: xor rcx, r10
    rcx = t326;

    // 0x180a192da: imul r13, rdi
    r13 = t327;

    // 0x180a192de: mov r8, qword ptr [rbp - 0x48]
    r8 = v14327;

    // 0x180a192f6: sub rdi, r13
    rdi = t328;

    // 0x180a192fd: or rcx, rax
    rcx = t329;

    // 0x180a19305: sete al
    rax = t330;

    // 0x180a1930b: mov rdx, rax
    rdx = v15894;

    // 0x180a1931f: mov r9, r15
    r9 = v15584;

    // 0x180a19322: xor r9, rax
    r9 = t331;

    // 0x180a19325: imul r9, rax
    r9 = t332;

    // 0x180a19329: mov rcx, r9
    rcx = v15925;

    // 0x180a1932c: shr rcx, 0x3c
    rcx = t333;

    // 0x180a19330: mov rbx, r9
    rbx = v15925;

    // 0x180a19333: shr rbx, 0x20
    rbx = t334;

    // 0x180a19337: shr rbx, cl
    rbx = t335;

    // 0x180a1933a: xor rbx, r9
    rbx = t336;

    // 0x180a1933d: imul rbx, rax
    rbx = t337;

    // 0x180a19341: xor rbx, rsi
    rbx = t338;

    // 0x180a19344: add rdi, r13
    rdi = v15843;

    // 0x180a19347: sub rbx, rdi
    rbx = t339;

    // 0x180a19354: add r10, rbx
    r10 = t340;

    // 0x180a19381: seta r14b
    r14 = t341;

    // 0x180a1938f: mov r11, qword ptr [rbp - 0x90]
    r11 = v14602;

    // 0x180a19396: mov rbx, r11
    rbx = v16046;

    // 0x180a19399: xor rbx, rax
    rbx = t342;

    // 0x180a1939c: imul rbx, rax
    rbx = t343;

    // 0x180a193a0: mov rcx, rbx
    rcx = v16057;

    // 0x180a193a3: shr rcx, 0x3c
    rcx = t344;

    // 0x180a193a7: mov r13, rbx
    r13 = v16057;

    // 0x180a193aa: shr r13, 0x20
    r13 = t345;

    // 0x180a193ae: shr r13, cl
    r13 = t346;

    // 0x180a193bb: sub r9, rdi
    r9 = t347;

    // 0x180a193be: sub r9, r10
    r9 = v16088;

    // 0x180a193c1: xor r13, rbx
    r13 = t348;

    // 0x180a193c4: imul r13, rax
    r13 = t349;

    // 0x180a193d2: mov rax, r11
    rax = v16046;

    // 0x180a193d5: xor rax, rbx
    rax = t350;

    // 0x180a193d8: imul rax, rbx
    rax = t351;

    // 0x180a193dc: mov rcx, rax
    rcx = v16126;

    // 0x180a193df: shr rcx, 0x3c
    rcx = t352;

    // 0x180a193e3: mov rdx, rax
    rdx = v16126;

    // 0x180a193e6: shr rdx, 0x20
    rdx = t353;

    // 0x180a193ea: shr rdx, cl
    rdx = t354;

    // 0x180a193ed: xor rdx, rax
    rdx = t355;

    // 0x180a193f0: imul rdx, rbx
    rdx = t356;

    // 0x180a193f4: xor r13, rdx
    r13 = t357;

    // 0x180a19401: mov rax, r11
    rax = v16046;

    // 0x180a19404: xor rax, rsi
    rax = t358;

    // 0x180a19407: imul rax, rsi
    rax = t359;

    // 0x180a1940b: mov rcx, rax
    rcx = v16184;

    // 0x180a1940e: shr rcx, 0x3c
    rcx = t360;

    // 0x180a19412: mov rbx, rax
    rbx = v16184;

    // 0x180a19415: shr rbx, 0x20
    rbx = t361;

    // 0x180a19419: shr rbx, cl
    rbx = t362;

    // 0x180a19426: xor rcx, r13
    rcx = t363;

    // 0x180a19429: xor rbx, rax
    rbx = t364;

    // 0x180a1942c: imul rbx, rsi
    rbx = t365;

    // 0x180a19430: xor rbx, rdx
    rbx = t366;

    // 0x180a1943d: xor rax, rbx
    rax = t367;

    // 0x180a19440: mov rsi, r8
    rsi = v15847;

    // 0x180a19452: or rax, rcx
    rax = t368;

    // 0x180a19455: sete bl
    rbx = t369;

    // 0x180a19462: mov r15, r11
    r15 = v16046;

    // 0x180a19465: mov rax, r11
    rax = v16046;

    // 0x180a19468: xor rax, r8
    rax = t370;

    // 0x180a1946b: imul rax, r8
    rax = t371;

    // 0x180a1946f: mov rcx, rax
    rcx = v16290;

    // 0x180a19472: shr rcx, 0x3c
    rcx = t372;

    // 0x180a19476: mov rsi, rax
    rsi = v16290;

    // 0x180a19479: shr rsi, 0x20
    rsi = t373;

    // 0x180a1947d: shr rsi, cl
    rsi = t374;

    // 0x180a19480: xor rsi, rax
    rsi = t375;

    // 0x180a19483: imul rsi, r8
    rsi = t376;

    // 0x180a19487: and bl, r14b
    rbx = t377;

    // 0x180a1948a: xor rsi, rdx
    rsi = t378;

    // 0x180a1949d: mov rax, qword ptr [rbp - 0x10]
    rax = v14888;

    // 0x180a194a1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14918;

    // 0x180a194ad: mov rax, qword ptr [rbp - 0x18]
    rax = v15030;

    // 0x180a194b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15056;

    // 0x180a194bd: mov rax, qword ptr [rbp - 0x40]
    rax = v15430;

    // 0x180a194c9: sete r11b
    r11 = t379;

    // 0x180a194d7: mov rsi, r15
    rsi = v16279;

    // 0x180a194da: xor rsi, rax
    rsi = t380;

    // 0x180a194dd: imul rsi, rax
    rsi = t381;

    // 0x180a194e1: mov rcx, rsi
    rcx = v16423;

    // 0x180a194e4: shr rcx, 0x3c
    rcx = t382;

    // 0x180a194e8: mov r8, rsi
    r8 = v16423;

    // 0x180a194eb: shr r8, 0x20
    r8 = t383;

    // 0x180a194ef: shr r8, cl
    r8 = t384;

    // 0x180a194f8: xor r8, rsi
    r8 = t385;

    // 0x180a194fb: imul r8, rax
    r8 = t386;

    // 0x180a194ff: xor r8, rdx
    r8 = t387;

    // 0x180a19506: mov rax, r8
    rax = v16472;

    // 0x180a19509: sub rax, rdi
    rax = t388;

    // 0x180a1950c: sub rax, r10
    rax = v16492;

    // 0x180a1950f: sub rax, r9
    rax = v16500;

    // 0x180a1951c: add rcx, rax
    rcx = t389;

    // 0x180a1951f: add rdi, qword ptr [rbp - 0xa8]
    rdi = t390;

    // 0x180a19526: add rdi, r10
    rdi = v16526;

    // 0x180a19529: add rdi, r9
    rdi = v16534;

    // 0x180a19536: add rax, rdi
    rax = t391;

    // 0x180a19539: mov r12, r11
    r12 = v16454;

    // 0x180a19544: add rax, rcx
    rax = v16552;

    // 0x180a19547: mov r9, rax
    r9 = v16577;

    // 0x180a1954e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14589;

    // 0x180a19555: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14509;

    // 0x180a19559: sub rdi, rsi
    rdi = t392;

    // 0x180a1955c: mov rax, qword ptr [rbp - 0x78]
    rax = v15851;

    // 0x180a19560: mov rcx, rax
    rcx = v16610;

    // 0x180a19563: or rcx, r13
    rcx = v16262;

    // 0x180a19566: mov r10, rcx
    r10 = v16614;

    // 0x180a1956d: or r12, qword ptr [rbp - 0x88]
    r12 = v15894;

    // 0x180a19574: mov rdx, r12
    rdx = v16634;

    // 0x180a19577: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15562;

    // 0x180a1957b: or rdx, rcx
    rdx = v16643;

    // 0x180a1957e: mov r8, qword ptr [rbp - 0x58]
    r8 = v14325;

    // 0x180a19582: or r8, r13
    r8 = v16652;

    // 0x180a19585: or r8, rax
    r8 = v16654;

    // 0x180a19588: or r8, rdx
    r8 = t393;

    // 0x180a1958f: or rdx, r10
    rdx = v16645;

    // 0x180a19592: imul rdx, rdi
    rdx = t394;

    // 0x180a19596: add rdx, rsi
    rdx = t395;

    // 0x180a19599: mov r11, qword ptr [rbp - 0x98]
    r11 = v14108;

    // 0x180a195b1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v14524;

    // 0x180a195b8: mov r9, r14
    r9 = v16731;

    // 0x180a195bb: imul r9, rdi
    r9 = t396;

    // 0x180a195bf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16365;

    // 0x180a195c3: sub r9, rdx
    r9 = v16735;

    // 0x180a195c6: mov r8, rcx
    r8 = v16643;

    // 0x180a195c9: imul r9, rcx
    r9 = t397;

    // 0x180a195cd: add r9, rdx
    r9 = v16751;

    // 0x180a195db: mov r10, qword ptr [rbp - 0x68]
    r10 = v14357;

    // 0x180a195df: or r10, rsi
    r10 = v16776;

    // 0x180a195e2: or r10, r13
    r10 = v16778;

    // 0x180a195e5: mov rcx, r13
    rcx = v16262;

    // 0x180a195ef: or r10, r12
    r10 = v16785;

    // 0x180a195f2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v14576;

    // 0x180a195f9: mov rdx, r13
    rdx = v16812;

    // 0x180a195fc: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v14185;

    // 0x180a19603: xor rdx, rbx
    rdx = t398;

    // 0x180a19606: sub r13, rdx
    r13 = t399;

    // 0x180a19609: imul r10, r13
    r10 = v16825;

    // 0x180a1960d: add r10, rdx
    r10 = t400;

    // 0x180a19614: mov r10, rdx
    r10 = v16818;

    // 0x180a19617: sub r10, r9
    r10 = t401;

    // 0x180a1961a: mov r13, rax
    r13 = v16610;

    // 0x180a19621: sub r14, r9
    r14 = t402;

    // 0x180a19624: imul rdi, rbx
    rdi = t403;

    // 0x180a19632: imul r15, rbx
    r15 = t404;

    // 0x180a19636: sub rbx, r9
    rbx = t405;

    // 0x180a19639: sub rdi, r9
    rdi = t406;

    // 0x180a1963c: add r9, r10
    r9 = v16755;

    // 0x180a1963f: sub r14, r10
    r14 = v16872;

    // 0x180a19642: sub rbx, r10
    rbx = v16890;

    // 0x180a19645: sub rdi, r10
    rdi = v16898;

    // 0x180a19648: mov rax, qword ptr [rbp - 0x88]
    rax = v15894;

    // 0x180a19653: add r9, r14
    r9 = v16906;

    // 0x180a19656: sub rbx, r14
    rbx = v16922;

    // 0x180a19659: sub rdi, r14
    rdi = v16930;

    // 0x180a19660: add r9, rbx
    r9 = v16944;

    // 0x180a19663: sub rdi, rbx
    rdi = v16960;

    // 0x180a1966b: add rdi, r9
    rdi = v16972;

    // 0x180a19672: mov r9, qword ptr [rbp - 0xe0]
    r9 = v14537;

    // 0x180a19679: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16397;

    // 0x180a1967d: sub r9, rcx
    r9 = v17011;

    // 0x180a19680: mov rdi, r9
    rdi = v17015;

    // 0x180a19683: mov r10, r8
    r10 = v16749;

    // 0x180a19686: imul rdi, r8
    rdi = t407;

    // 0x180a1968a: add rcx, rdi
    rcx = v17027;

    // 0x180a19691: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14496;

    // 0x180a19695: sub rdx, rcx
    rdx = t408;

    // 0x180a196a0: add rdi, rdx
    rdi = v17027;

    // 0x180a196a3: sub r9, rdi
    r9 = t409;

    // 0x180a196a6: mov rdi, r9
    rdi = v17083;

    // 0x180a196a9: mov r13, qword ptr [rbp - 0x28]
    r13 = v16614;

    // 0x180a196ad: or r12, r13
    r12 = v17093;

    // 0x180a196ba: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14550;

    // 0x180a196be: imul rcx, rdx
    rcx = t410;

    // 0x180a196c2: mov r8, qword ptr [rbp - 0x20]
    r8 = v16382;

    // 0x180a196c6: sub rcx, r8
    rcx = v17106;

    // 0x180a196c9: mov rbx, rcx
    rbx = v17112;

    // 0x180a196cc: imul rbx, r10
    rbx = t411;

    // 0x180a196d0: mov r11, r10
    r11 = v17025;

    // 0x180a196d3: mov r10, rax
    r10 = v16938;

    // 0x180a196d6: or r13, rax
    r13 = v16938;

    // 0x180a196d9: sub rdx, r8
    rdx = v17104;

    // 0x180a196dc: sub rdx, rbx
    rdx = t412;

    // 0x180a196e7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v16019;

    // 0x180a196ee: or r13, rsi
    r13 = v17168;

    // 0x180a196f1: mov rax, qword ptr [rbp - 0x40]
    rax = v16472;

    // 0x180a196f5: sub rax, qword ptr [rbp - 0x30]
    rax = t413;

    // 0x180a19703: add r14, rax
    r14 = t414;

    // 0x180a1970a: mov r9, r10
    r9 = v17128;

    // 0x180a1970d: or r9, qword ptr [rbp - 0x78]
    r9 = v15851;

    // 0x180a1971b: imul r8, r11
    r8 = t415;

    // 0x180a19729: add rax, r8
    rax = t416;

    // 0x180a19730: sub rcx, rbx
    rcx = t417;

    // 0x180a19733: sub rcx, rdx
    rcx = v17230;

    // 0x180a19736: mov r11, qword ptr [rbp - 0x18]
    r11 = v16454;

    // 0x180a1973e: or r13, r11
    r13 = v17170;

    // 0x180a19745: sub r8, r9
    r8 = v17212;

    // 0x180a19752: add rsi, r8
    rsi = t418;

    // 0x180a19755: mov rax, qword ptr [rbp - 0xb0]
    rax = v16262;

    // 0x180a19760: sub r8, rsi
    r8 = v17263;

    // 0x180a1976d: add r8, rdx
    r8 = t419;

    // 0x180a19774: or r11, rax
    r11 = v17281;

    // 0x180a19777: mov rax, qword ptr [rbp - 0xf0]
    rax = v14615;

    // 0x180a1977e: mov r10, qword ptr [rbp - 0x10]
    r10 = v17031;

    // 0x180a19782: sub rax, r10
    rax = t420;

    // 0x180a19785: mov rdx, qword ptr [rbp - 0x38]
    rdx = v17060;

    // 0x180a19789: add r10, rdx
    r10 = v17318;

    // 0x180a1978c: sub rax, rdx
    rax = v17320;

    // 0x180a1978f: add r10, rdi
    r10 = v17330;

    // 0x180a19792: sub rax, rdi
    rax = v17338;

    // 0x180a19799: add rax, r10
    rax = v17346;

    // 0x180a1979c: mov r10, qword ptr [rbp - 0x98]
    r10 = v14108;

    // 0x180a197ae: add r15, qword ptr [rbp - 0x108]
    r15 = v14286;

    // 0x180a197d2: add rdx, qword ptr [rbp - 0x100]
    rdx = v14125;

    // 0x180a197e0: mov rax, qword ptr [rbp - 0x20]
    rax = v16382;

    // 0x180a197e4: lea rdx, [rbx + rax]
    rdx = v17122;

    // 0x180a197e8: add rdx, qword ptr [rbp - 0x60]
    rdx = v17441;

    // 0x180a197ec: add rcx, rdx
    rcx = v17443;

    // 0x180a197f6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14602;

    // 0x180a197fd: mov ecx, edx
    rcx = t421;

    // 0x180a197ff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v14563;

    // 0x180a19806: sub rdi, rcx
    rdi = t422;

    // 0x180a19809: imul r13, rdi
    r13 = v17477;

    // 0x180a1980d: add r13, rcx
    r13 = t423;

    // 0x180a19817: mov rax, qword ptr [rbp - 0x68]
    rax = v16837;

    // 0x180a19822: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14628;

    // 0x180a19829: sub rdx, rcx
    rdx = v17470;

    // 0x180a1982c: mov rax, qword ptr [rbp - 0x58]
    rax = v16668;

    // 0x180a19830: imul rax, rdx
    rax = t424;

    // 0x180a19834: add rax, rcx
    rax = v17533;

    // 0x180a1983e: mov rax, qword ptr [rbp - 0x30]
    rax = v15445;

    // 0x180a19842: add rax, qword ptr [rbp - 0xa8]
    rax = t425;

    // 0x180a19853: add rcx, rax
    rcx = t426;

    // 0x180a19856: add rcx, r14
    rcx = v17568;

    // 0x180a19860: mov r12, r10
    r12 = v17374;

    // 0x180a19863: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15562;

    // 0x180a19871: imul rcx, rax
    rcx = t427;

    // 0x180a19875: add rcx, qword ptr [rbp - 0xd8]
    rcx = t428;

    // 0x180a1987c: add rcx, r9
    rcx = v17605;

    // 0x180a1987f: add rcx, rsi
    rcx = v17613;

    // 0x180a19882: add rcx, r8
    rcx = v17621;

    // 0x180a1988f: add rax, rcx
    rax = t429;

    // 0x180a19892: add rax, qword ptr [rbp - 0x50]
    rax = t430;

    // 0x180a1989d: pop rbp
    rbp = v14081;

    // 0x1803e470b: mov rsp, r12
    rsp = v17595;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8237;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16697;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16992;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17366;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8304;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v17391;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13011;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13126;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17451;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v17489;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v17508;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13292;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17537;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8293;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13608;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v17697;

    // 0x18000fb7c: mov r9, rcx
    r9 = v17695;

    // 0x18000fb89: mov rdx, r8
    rdx = v17687;

    // 0x18000fb8c: imul rdx, rax
    rdx = t431;

    // 0x18000fb90: mov r10, rdx
    r10 = v17803;

    // 0x18000fb93: shr r10, 0x20
    r10 = t432;

    // 0x18000fb97: mov rcx, rdx
    rcx = v17803;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t433;

    // 0x18000fb9e: shr r10, cl
    r10 = t434;

    // 0x18000fba1: xor r10, rdx
    r10 = t435;

    // 0x18000fba4: imul r10, rax
    r10 = t436;

    // 0x18000fba8: xor r10, r8
    r10 = t437;

    // 0x18000fbb5: imul rax, r10
    rax = t438;

    // 0x18000fbc3: xor rcx, rax
    rcx = t439;

    // 0x18000fbd0: imul rax, r10
    rax = t440;

    // 0x18000fbde: xor r8, rax
    r8 = t441;

    // 0x18000fbeb: imul rax, r10
    rax = t442;

    // 0x18000fbf9: xor rsi, rax
    rsi = t443;

    // 0x18000fbfc: mov r10, rcx
    r10 = v17858;

    // 0x18000fc04: mov rax, r10
    rax = v17895;

    // 0x18000fc07: mul r9
    rax = t444;
    rdx = t445;

    // 0x18000fc0a: div r11
    rax = t446;
    rdx = t447;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t455;
    *(uint8_t*)0x7fff001fee7e = t456;
    *(uint8_t*)0x7fff001fee7d = t457;
    *(uint8_t*)0x7fff001fee7c = t458;
    *(uint8_t*)0x7fff001fee7b = t459;
    *(uint8_t*)0x7fff001fee7a = t460;
    *(uint8_t*)0x7fff001fee79 = t461;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t483;
    *(uint8_t*)0x7fff001feee6 = t484;
    *(uint8_t*)0x7fff001feee5 = t485;
    *(uint8_t*)0x7fff001feee4 = t486;
    *(uint8_t*)0x7fff001feee3 = t487;
    *(uint8_t*)0x7fff001feee2 = t488;
    *(uint8_t*)0x7fff001feee1 = t489;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t490;
    *(uint8_t*)0x7fff001feefe = t491;
    *(uint8_t*)0x7fff001feefd = t492;
    *(uint8_t*)0x7fff001feefc = t493;
    *(uint8_t*)0x7fff001feefb = t494;
    *(uint8_t*)0x7fff001feefa = t495;
    *(uint8_t*)0x7fff001feef9 = t496;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t497;
    *(uint8_t*)0x7fff001fef0e = t498;
    *(uint8_t*)0x7fff001fef0d = t499;
    *(uint8_t*)0x7fff001fef0c = t500;
    *(uint8_t*)0x7fff001fef0b = t501;
    *(uint8_t*)0x7fff001fef0a = t502;
    *(uint8_t*)0x7fff001fef09 = t503;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t518;
    *(uint8_t*)0x7fff001fef7e = t519;
    *(uint8_t*)0x7fff001fef7d = t520;
    *(uint8_t*)0x7fff001fef7c = t521;
    *(uint8_t*)0x7fff001fef7b = t522;
    *(uint8_t*)0x7fff001fef7a = t523;
    *(uint8_t*)0x7fff001fef79 = t524;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbe = t526;
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbc = t528;
    *(uint8_t*)0x7fff001fefbb = t529;
    *(uint8_t*)0x7fff001fefba = t530;
    *(uint8_t*)0x7fff001fefb9 = t531;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c1e6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181266f26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181266f37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18113848c: push rbp
    *(uint8_t*)0x7fff001fee37 = t525;
    *(uint8_t*)0x7fff001fee36 = t526;
    *(uint8_t*)0x7fff001fee35 = t527;
    *(uint8_t*)0x7fff001fee34 = t528;
    *(uint8_t*)0x7fff001fee33 = t529;
    *(uint8_t*)0x7fff001fee32 = t530;
    *(uint8_t*)0x7fff001fee31 = t531;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18113849b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1811384ac: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t532;
    *(uint8_t*)0x7fff001fedc6 = t533;
    *(uint8_t*)0x7fff001fedc5 = t534;
    *(uint8_t*)0x7fff001fedc4 = t535;
    *(uint8_t*)0x7fff001fedc3 = t536;
    *(uint8_t*)0x7fff001fedc2 = t537;
    *(uint8_t*)0x7fff001fedc1 = t538;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1811384b5: mov qword ptr [rbp - 0x160], r9
    *(uint64_t*)0x7fff001fecd0 = v2820;

    // 0x1811384c1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x1811384e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xed660e8df9c7c7b0;

    // 0x1811384ef: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2874;

    // 0x1811384fe: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v2887;

    // 0x18113852a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t546;
    *(uint8_t*)0x7fff001fed6e = t547;
    *(uint8_t*)0x7fff001fed6d = t548;
    *(uint8_t*)0x7fff001fed6c = t549;
    *(uint8_t*)0x7fff001fed6b = t550;
    *(uint8_t*)0x7fff001fed6a = t551;
    *(uint8_t*)0x7fff001fed69 = t552;
    *(uint64_t*)0x7fff001fed68 = v2932;

    // 0x181138540: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t553;
    *(uint8_t*)0x7fff001fed7e = t554;
    *(uint8_t*)0x7fff001fed7d = t555;
    *(uint8_t*)0x7fff001fed7c = t556;
    *(uint8_t*)0x7fff001fed7b = t557;
    *(uint8_t*)0x7fff001fed7a = t558;
    *(uint8_t*)0x7fff001fed79 = t559;
    *(uint64_t*)0x7fff001fed78 = v2957;

    // 0x181138557: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t560;
    *(uint8_t*)0x7fff001fecfe = t561;
    *(uint8_t*)0x7fff001fecfd = t562;
    *(uint8_t*)0x7fff001fecfc = t563;
    *(uint8_t*)0x7fff001fecfb = t564;
    *(uint8_t*)0x7fff001fecfa = t565;
    *(uint8_t*)0x7fff001fecf9 = t566;
    *(uint64_t*)0x7fff001fecf8 = v2972;

    // 0x181138566: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t567;
    *(uint8_t*)0x7fff001fedbe = t568;
    *(uint8_t*)0x7fff001fedbd = t569;
    *(uint8_t*)0x7fff001fedbc = t570;
    *(uint8_t*)0x7fff001fedbb = t571;
    *(uint8_t*)0x7fff001fedba = t572;
    *(uint8_t*)0x7fff001fedb9 = t573;
    *(uint64_t*)0x7fff001fedb8 = v2985;

    // 0x181138572: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2998;

    // 0x18113857e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t574;
    *(uint8_t*)0x7fff001feda6 = t575;
    *(uint8_t*)0x7fff001feda5 = t576;
    *(uint8_t*)0x7fff001feda4 = t577;
    *(uint8_t*)0x7fff001feda3 = t578;
    *(uint8_t*)0x7fff001feda2 = t579;
    *(uint8_t*)0x7fff001feda1 = t580;
    *(uint64_t*)0x7fff001feda0 = v3011;

    // 0x18113858d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t581;
    *(uint8_t*)0x7fff001fedae = t582;
    *(uint8_t*)0x7fff001fedad = t583;
    *(uint8_t*)0x7fff001fedac = t584;
    *(uint8_t*)0x7fff001fedab = t585;
    *(uint8_t*)0x7fff001fedaa = t586;
    *(uint8_t*)0x7fff001feda9 = t587;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x18113859c: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3037;

    // 0x1811385ab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t588;
    *(uint8_t*)0x7fff001fedee = t589;
    *(uint8_t*)0x7fff001feded = t590;
    *(uint8_t*)0x7fff001fedec = t591;
    *(uint8_t*)0x7fff001fedeb = t592;
    *(uint8_t*)0x7fff001fedea = t593;
    *(uint8_t*)0x7fff001fede9 = t594;
    *(uint64_t*)0x7fff001fede8 = v3050;

    // 0x1811385b7: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3063;

    // 0x1811385c6: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3076;

    // 0x1811385d5: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3089;

    // 0x1811385f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7a0a6abaa2718bf9;

    // 0x18113860b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7a0a6abaa2718bfa;

    // 0x18113863c: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fed27 = t553;
    *(uint8_t*)0x7fff001fed26 = t554;
    *(uint8_t*)0x7fff001fed25 = t555;
    *(uint8_t*)0x7fff001fed24 = t556;
    *(uint8_t*)0x7fff001fed23 = t557;
    *(uint8_t*)0x7fff001fed22 = t558;
    *(uint8_t*)0x7fff001fed21 = t559;
    *(uint64_t*)0x7fff001fed20 = v2957;

    // 0x181138661: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t595;
    *(uint8_t*)0x7fff001fed26 = t596;
    *(uint8_t*)0x7fff001fed25 = t597;
    *(uint8_t*)0x7fff001fed24 = t598;
    *(uint8_t*)0x7fff001fed23 = t599;
    *(uint8_t*)0x7fff001fed22 = t600;
    *(uint8_t*)0x7fff001fed21 = t601;
    *(uint64_t*)0x7fff001fed20 = v2970;

    // 0x181138685: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3256;

    // 0x1811386a6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x1811386c7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3332;

    // 0x1811386e8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3370;

    // 0x181138709: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3408;

    // 0x18113872a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3446;

    // 0x181138762: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3495;

    // 0x18113878c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3543;

    // 0x1811387ad: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3581;

    // 0x1811387e8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3638;

    // 0x181138809: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3676;

    // 0x18113880d: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1811388ab: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3708;

    // 0x1811388ee: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3137;

    // 0x1811388fd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3968;

    // 0x181138909: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3985;

    // 0x181138915: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4002;

    // 0x181138921: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4019;

    // 0x18113892d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4036;

    // 0x181138939: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4053;

    // 0x181138945: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4070;

    // 0x181138954: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4087;

    // 0x181138962: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4104;

    // 0x181138971: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4125;

    // 0x18113897c: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4148;

    // 0x18113898b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4165;

    // 0x181138992: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4180;

    // 0x1811389a1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4201;

    // 0x1811389a8: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v4216;

    // 0x1811389fc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaeb7401c54d903e4;

    // 0x181138a0d: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4330;

    // 0x181138b12: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4634;

    // 0x181138b41: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t602;
    *(uint8_t*)0x7fff001fed26 = t603;
    *(uint8_t*)0x7fff001fed25 = t604;
    *(uint8_t*)0x7fff001fed24 = t605;
    *(uint8_t*)0x7fff001fed23 = t606;
    *(uint8_t*)0x7fff001fed22 = t607;
    *(uint8_t*)0x7fff001fed21 = t608;
    *(uint64_t*)0x7fff001fed20 = v4680;

    // 0x181138b4d: mov qword ptr [rsi + r15], rcx
    *(uint64_t*)0x7fff001fed20 = v4697;

    // 0x181138b5c: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t609;
    *(uint8_t*)0x7fff001fed26 = t610;
    *(uint8_t*)0x7fff001fed25 = t611;
    *(uint8_t*)0x7fff001fed24 = t612;
    *(uint8_t*)0x7fff001fed23 = t613;
    *(uint8_t*)0x7fff001fed22 = t614;
    *(uint8_t*)0x7fff001fed21 = t615;
    *(uint64_t*)0x7fff001fed20 = v4712;

    // 0x181138b64: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed27 = t616;
    *(uint8_t*)0x7fff001fed26 = t617;
    *(uint8_t*)0x7fff001fed25 = t618;
    *(uint8_t*)0x7fff001fed24 = t619;
    *(uint8_t*)0x7fff001fed23 = t620;
    *(uint8_t*)0x7fff001fed22 = t621;
    *(uint8_t*)0x7fff001fed21 = t622;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x181138b98: mov qword ptr [r11 + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t623;
    *(uint8_t*)0x7fff001fed26 = t624;
    *(uint8_t*)0x7fff001fed25 = t625;
    *(uint8_t*)0x7fff001fed24 = t626;
    *(uint8_t*)0x7fff001fed23 = t627;
    *(uint8_t*)0x7fff001fed22 = t628;
    *(uint8_t*)0x7fff001fed21 = t629;
    *(uint64_t*)0x7fff001fed20 = v4782;

    // 0x181138b9f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4797;

    // 0x181138bad: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t630;
    *(uint8_t*)0x7fff001fede6 = t631;
    *(uint8_t*)0x7fff001fede5 = t632;
    *(uint8_t*)0x7fff001fede4 = t633;
    *(uint8_t*)0x7fff001fede3 = t634;
    *(uint8_t*)0x7fff001fede2 = t635;
    *(uint8_t*)0x7fff001fede1 = t636;
    *(uint64_t*)0x7fff001fede0 = v4826;

    // 0x181138bd5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd725f98c5a180305;

    // 0x181138be6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd725f98c5a180306;

    // 0x181138ca4: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v4900;

    // 0x181138cbf: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5131;

    // 0x181138cd5: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t637;
    *(uint8_t*)0x7fff001fed26 = t638;
    *(uint8_t*)0x7fff001fed25 = t639;
    *(uint8_t*)0x7fff001fed24 = t640;
    *(uint8_t*)0x7fff001fed23 = t641;
    *(uint8_t*)0x7fff001fed22 = t642;
    *(uint8_t*)0x7fff001fed21 = t643;
    *(uint64_t*)0x7fff001fed20 = v5157;

    // 0x181138d13: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed20 = v5216;

    // 0x181138d2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80d4d947ed26c520;

    // 0x181138d43: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5272;

    // 0x181138d76: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5343;

    // 0x181138d86: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5148;

    // 0x181138e20: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x181138e35: cmp r10, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x181138e76: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v5625;

    // 0x181138e8e: cmp r14, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x181138ed2: cmp r14, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x181138ee5: movdqu xmmword ptr [rax + rsi], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x9333593e2bbd0142;

    // 0x181138ef5: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v5769;

    // 0x181138f31: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fed20 = v5769;

    // 0x181138f3f: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t647;
    *(uint8_t*)0x7fff001fedce = t648;
    *(uint8_t*)0x7fff001fedcd = t649;
    *(uint8_t*)0x7fff001fedcc = t650;
    *(uint8_t*)0x7fff001fedcb = t651;
    *(uint8_t*)0x7fff001fedca = t652;
    *(uint8_t*)0x7fff001fedc9 = t653;
    *(uint64_t*)0x7fff001fedc8 = v5854;

    // 0x181138f71: movzx ecx, dil
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x181138f8f: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v5973;

    // 0x181138fa7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5998;

    // 0x181138fd5: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t656;

    // 0x181139035: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t657;
    *(uint8_t*)0x7fff001fed7e = t658;
    *(uint8_t*)0x7fff001fed7d = t659;
    *(uint8_t*)0x7fff001fed7c = t660;
    *(uint8_t*)0x7fff001fed7b = t661;
    *(uint8_t*)0x7fff001fed7a = t662;
    *(uint8_t*)0x7fff001fed79 = t663;
    *(uint64_t*)0x7fff001fed78 = v6180;

    // 0x181139065: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v6223;

    // 0x181139087: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t664;
    *(uint8_t*)0x7fff001fedae = t665;
    *(uint8_t*)0x7fff001fedad = t666;
    *(uint8_t*)0x7fff001fedac = t667;
    *(uint8_t*)0x7fff001fedab = t668;
    *(uint8_t*)0x7fff001fedaa = t669;
    *(uint8_t*)0x7fff001feda9 = t670;
    *(uint64_t*)0x7fff001feda8 = v6264;

    // 0x1811390ad: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6314;

    // 0x181139101: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5961;

    // 0x18113910f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6455;

    // 0x181139157: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6512;

    // 0x18113917a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t671;
    *(uint8_t*)0x7fff001feda6 = t672;
    *(uint8_t*)0x7fff001feda5 = t673;
    *(uint8_t*)0x7fff001feda4 = t674;
    *(uint8_t*)0x7fff001feda3 = t675;
    *(uint8_t*)0x7fff001feda2 = t676;
    *(uint8_t*)0x7fff001feda1 = t677;
    *(uint64_t*)0x7fff001feda0 = v6556;

    // 0x181139191: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6589;

    // 0x18113919c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t678;
    *(uint8_t*)0x7fff001fedee = t679;
    *(uint8_t*)0x7fff001feded = t680;
    *(uint8_t*)0x7fff001fedec = t681;
    *(uint8_t*)0x7fff001fedeb = t682;
    *(uint8_t*)0x7fff001fedea = t683;
    *(uint8_t*)0x7fff001fede9 = t684;
    *(uint64_t*)0x7fff001fede8 = v6611;

    // 0x181139208: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t685;
    *(uint8_t*)0x7fff001fedbe = t686;
    *(uint8_t*)0x7fff001fedbd = t687;
    *(uint8_t*)0x7fff001fedbc = t688;
    *(uint8_t*)0x7fff001fedbb = t689;
    *(uint8_t*)0x7fff001fedba = t690;
    *(uint8_t*)0x7fff001fedb9 = t691;
    *(uint64_t*)0x7fff001fedb8 = v6747;

    // 0x1811392bf: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811392c8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811392fe: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7087;

    // 0x181139354: cmp rax, r13
    *(bytes<0>*)<sym> = 0xffffffffbff7e800;

    // 0x18113938e: cmp qword ptr [rbp - 0x80], r10
    *(bytes<0>*)<sym> = 0xff7a4b0000000000;

    // 0x181139396: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x53f200000000000;

    // 0x1811393bc: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x638d4c00;

    // 0x1811393cd: mov qword ptr [r9], r10
    *(uint64_t*)0x7fff001fee40 = v7387;

    // 0x1811393d4: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t692;
    *(uint8_t*)0x7fff001fee7e = t693;
    *(uint8_t*)0x7fff001fee7d = t694;
    *(uint8_t*)0x7fff001fee7c = t695;
    *(uint8_t*)0x7fff001fee7b = t696;
    *(uint8_t*)0x7fff001fee7a = t697;
    *(uint8_t*)0x7fff001fee79 = t698;
    *(uint64_t*)0x7fff001fee78 = v7400;

    // 0x1811393df: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t699;
    *(uint8_t*)0x7fff001feebe = t700;
    *(uint8_t*)0x7fff001feebd = t701;
    *(uint8_t*)0x7fff001feebc = t702;
    *(uint8_t*)0x7fff001feebb = t703;
    *(uint8_t*)0x7fff001feeba = t704;
    *(uint8_t*)0x7fff001feeb9 = t705;
    *(uint64_t*)0x7fff001feeb8 = v7413;

    // 0x1811393e7: mov qword ptr [r9 + 0x80], rsi
    *(uint64_t*)0x7fff001feec0 = v7426;

    // 0x1811393f5: mov qword ptr [r9 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v7439;

    // 0x1811393fc: mov qword ptr [r9 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t706;
    *(uint8_t*)0x7fff001fef36 = t707;
    *(uint8_t*)0x7fff001fef35 = t708;
    *(uint8_t*)0x7fff001fef34 = t709;
    *(uint8_t*)0x7fff001fef33 = t710;
    *(uint8_t*)0x7fff001fef32 = t711;
    *(uint8_t*)0x7fff001fef31 = t712;
    *(uint64_t*)0x7fff001fef30 = v6721;

    // 0x181139407: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t713;
    *(uint8_t*)0x7fff001fef3e = t714;
    *(uint8_t*)0x7fff001fef3d = t715;
    *(uint8_t*)0x7fff001fef3c = t716;
    *(uint8_t*)0x7fff001fef3b = t717;
    *(uint8_t*)0x7fff001fef3a = t718;
    *(uint8_t*)0x7fff001fef39 = t719;
    *(uint64_t*)0x7fff001fef38 = v7463;

    // 0x181139415: mov qword ptr [r9 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v7476;

    // 0x181139425: mov qword ptr [r9 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t727;
    *(uint8_t*)0x7fff001fef7e = t728;
    *(uint8_t*)0x7fff001fef7d = t729;
    *(uint8_t*)0x7fff001fef7c = t730;
    *(uint8_t*)0x7fff001fef7b = t731;
    *(uint8_t*)0x7fff001fef7a = t732;
    *(uint8_t*)0x7fff001fef79 = t733;
    *(uint64_t*)0x7fff001fef78 = v7497;

    // 0x1811394c7: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7671;

    // 0x1811394d7: movzx eax, al
    *(bytes<0>*)<sym> = t734;
    *(bytes<0>*)<sym> = t735;

    // 0x1811394f5: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7758;

    // 0x1811394fc: mov qword ptr [r9 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v7766;

    // 0x18113951c: mov qword ptr [r9 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7812;

    // 0x1811395c5: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7993;

    // 0x1811395ee: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8036;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t736;
    *(uint8_t*)0x7fff001fee4e = t737;
    *(uint8_t*)0x7fff001fee4d = t738;
    *(uint8_t*)0x7fff001fee4c = t739;
    *(uint8_t*)0x7fff001fee4b = t740;
    *(uint8_t*)0x7fff001fee4a = t741;
    *(uint8_t*)0x7fff001fee49 = t742;
    *(uint64_t*)0x7fff001fee48 = v8237;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8291;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8355;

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
    *(uint8_t*)0x7fff001fee7f = t743;
    *(uint8_t*)0x7fff001fee7e = t744;
    *(uint8_t*)0x7fff001fee7d = t745;
    *(uint8_t*)0x7fff001fee7c = t746;
    *(uint8_t*)0x7fff001fee7b = t747;
    *(uint8_t*)0x7fff001fee7a = t748;
    *(uint8_t*)0x7fff001fee79 = t749;
    *(uint64_t*)0x7fff001fee78 = v8243;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0xd;
    *(uint8_t*)0x7fff001fee2a = 0xb7;
    *(uint8_t*)0x7fff001fee29 = 0xae;
    *(uint64_t*)0x7fff001fee28 = v8369;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t750;
    *(uint8_t*)0x7fff001fee26 = t751;
    *(uint8_t*)0x7fff001fee25 = t752;
    *(uint8_t*)0x7fff001fee24 = t753;
    *(uint8_t*)0x7fff001fee23 = t754;
    *(uint8_t*)0x7fff001fee22 = t755;
    *(uint8_t*)0x7fff001fee21 = t756;
    *(uint64_t*)0x7fff001fee20 = v8271;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8480;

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
    *(uint64_t*)0x7fff001feeb8 = v8303;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8253;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8304;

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
    *(uint8_t*)0x7fff001feee7 = t757;
    *(uint8_t*)0x7fff001feee6 = t758;
    *(uint8_t*)0x7fff001feee5 = t759;
    *(uint8_t*)0x7fff001feee4 = t760;
    *(uint8_t*)0x7fff001feee3 = t761;
    *(uint8_t*)0x7fff001feee2 = t762;
    *(uint8_t*)0x7fff001feee1 = t763;
    *(uint64_t*)0x7fff001feee0 = v8259;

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
    *(uint8_t*)0x7fff001feeff = t764;
    *(uint8_t*)0x7fff001feefe = t765;
    *(uint8_t*)0x7fff001feefd = t766;
    *(uint8_t*)0x7fff001feefc = t767;
    *(uint8_t*)0x7fff001feefb = t768;
    *(uint8_t*)0x7fff001feefa = t769;
    *(uint8_t*)0x7fff001feef9 = t770;
    *(uint64_t*)0x7fff001feef8 = v8263;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8496;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8644;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t771;
    *(uint8_t*)0x7fff001fef0e = t772;
    *(uint8_t*)0x7fff001fef0d = t773;
    *(uint8_t*)0x7fff001fef0c = t774;
    *(uint8_t*)0x7fff001fef0b = t775;
    *(uint8_t*)0x7fff001fef0a = t776;
    *(uint8_t*)0x7fff001fef09 = t777;
    *(uint64_t*)0x7fff001fef08 = v8265;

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
    *(uint8_t*)0x7fff001fef37 = t778;
    *(uint8_t*)0x7fff001fef36 = t779;
    *(uint8_t*)0x7fff001fef35 = t780;
    *(uint8_t*)0x7fff001fef34 = t781;
    *(uint8_t*)0x7fff001fef33 = t782;
    *(uint8_t*)0x7fff001fef32 = t783;
    *(uint8_t*)0x7fff001fef31 = t784;
    *(uint64_t*)0x7fff001fef30 = v8493;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t785;
    *(uint8_t*)0x7fff001fef3e = t786;
    *(uint8_t*)0x7fff001fef3d = t787;
    *(uint8_t*)0x7fff001fef3c = t788;
    *(uint8_t*)0x7fff001fef3b = t789;
    *(uint8_t*)0x7fff001fef3a = t790;
    *(uint8_t*)0x7fff001fef39 = t791;
    *(uint64_t*)0x7fff001fef38 = v8273;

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
    *(uint8_t*)0x7fff001fef67 = t792;
    *(uint8_t*)0x7fff001fef66 = t793;
    *(uint8_t*)0x7fff001fef65 = t794;
    *(uint8_t*)0x7fff001fef64 = t795;
    *(uint8_t*)0x7fff001fef63 = t796;
    *(uint8_t*)0x7fff001fef62 = t797;
    *(uint8_t*)0x7fff001fef61 = t798;
    *(uint64_t*)0x7fff001fef60 = v8279;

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
    *(uint8_t*)0x7fff001fef7f = t799;
    *(uint8_t*)0x7fff001fef7e = t800;
    *(uint8_t*)0x7fff001fef7d = t801;
    *(uint8_t*)0x7fff001fef7c = t802;
    *(uint8_t*)0x7fff001fef7b = t803;
    *(uint8_t*)0x7fff001fef7a = t804;
    *(uint8_t*)0x7fff001fef79 = t805;
    *(uint64_t*)0x7fff001fef78 = v8283;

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
    *(uint64_t*)0x7fff001fefb0 = v8657;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t806;
    *(uint8_t*)0x7fff001fefbe = t807;
    *(uint8_t*)0x7fff001fefbd = t808;
    *(uint8_t*)0x7fff001fefbc = t809;
    *(uint8_t*)0x7fff001fefbb = t810;
    *(uint8_t*)0x7fff001fefba = t811;
    *(uint8_t*)0x7fff001fefb9 = t812;
    *(uint64_t*)0x7fff001fefb8 = v8293;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8297;

    // 0x1803b8aa0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8923;

    // 0x18006cb83: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8956;

    // 0x18006cb94: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8977;

    // 0x1806d33dd: push rbp
    *(uint8_t*)0x7fff001fee37 = t806;
    *(uint8_t*)0x7fff001fee36 = t807;
    *(uint8_t*)0x7fff001fee35 = t808;
    *(uint8_t*)0x7fff001fee34 = t809;
    *(uint8_t*)0x7fff001fee33 = t810;
    *(uint8_t*)0x7fff001fee32 = t811;
    *(uint8_t*)0x7fff001fee31 = t812;
    *(uint64_t*)0x7fff001fee30 = v8293;

    // 0x1806d3402: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe5c30539424c857;

    // 0x1806d3405: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806d3415: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4422047f46fa3d56;

    // 0x1806d341b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9073;

    // 0x1806d342e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4422047f46fa3d55;

    // 0x1806d3434: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9103;

    // 0x1806d3444: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe5c30539424c858;

    // 0x1806d3447: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v8919;

    // 0x1806d3451: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9144;

    // 0x1806d34f4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x64bdb47b81bb15d3;

    // 0x1806d350b: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v9223;

    // 0x1806d3531: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v9303;

    // 0x1806d3541: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6afeee151b5dd188;

    // 0x1806d356f: mov dword ptr [rbp - 0x64], esi
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1806d3586: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3f38676525b7d77f;

    // 0x1806d3591: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9509;

    // 0x1806d35df: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x27;
    *(uint8_t*)0x7fff001fecde = 0xea;
    *(uint8_t*)0x7fff001fecdd = 0x86;
    *(uint8_t*)0x7fff001fecdc = 0x55;
    *(uint8_t*)0x7fff001fecdb = 0x6b;
    *(uint8_t*)0x7fff001fecda = 0x31;
    *(uint8_t*)0x7fff001fecd9 = 0xbb;
    *(uint64_t*)0x7fff001fecd8 = v9608;

    // 0x1806d35f6: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0xe5;
    *(uint8_t*)0x7fff001fecce = 0xbc;
    *(uint8_t*)0x7fff001feccd = 0xd2;
    *(uint8_t*)0x7fff001feccc = 0x3b;
    *(uint8_t*)0x7fff001feccb = 0xb8;
    *(uint8_t*)0x7fff001fecca = 0x95;
    *(uint8_t*)0x7fff001fecc9 = 0xd6;
    *(uint64_t*)0x7fff001fecc8 = v9635;

    // 0x1806d3604: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v9654;

    // 0x1806d3641: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t813;
    *(uint8_t*)0x7fff001fed86 = t814;
    *(uint8_t*)0x7fff001fed85 = t815;
    *(uint8_t*)0x7fff001fed84 = t816;
    *(uint8_t*)0x7fff001fed83 = t817;
    *(uint8_t*)0x7fff001fed82 = t818;
    *(uint8_t*)0x7fff001fed81 = t819;
    *(uint64_t*)0x7fff001fed80 = v9702;

    // 0x1806d364b: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v9720;

    // 0x1806d3656: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t820;
    *(uint8_t*)0x7fff001fecc6 = t821;
    *(uint8_t*)0x7fff001fecc5 = t822;
    *(uint8_t*)0x7fff001fecc4 = t823;
    *(uint8_t*)0x7fff001fecc3 = t824;
    *(uint8_t*)0x7fff001fecc2 = t825;
    *(uint8_t*)0x7fff001fecc1 = t826;
    *(uint64_t*)0x7fff001fecc0 = v9733;

    // 0x1806d3661: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v9746;

    // 0x1806d366c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v9759;

    // 0x1806d3677: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9772;

    // 0x1806d3685: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t827;
    *(uint8_t*)0x7fff001fed7e = t828;
    *(uint8_t*)0x7fff001fed7d = t829;
    *(uint8_t*)0x7fff001fed7c = t830;
    *(uint8_t*)0x7fff001fed7b = t831;
    *(uint8_t*)0x7fff001fed7a = t832;
    *(uint8_t*)0x7fff001fed79 = t833;
    *(uint64_t*)0x7fff001fed78 = v9785;

    // 0x1806d3693: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t834;
    *(uint8_t*)0x7fff001fede6 = t835;
    *(uint8_t*)0x7fff001fede5 = t836;
    *(uint8_t*)0x7fff001fede4 = t837;
    *(uint8_t*)0x7fff001fede3 = t838;
    *(uint8_t*)0x7fff001fede2 = t839;
    *(uint8_t*)0x7fff001fede1 = t840;
    *(uint64_t*)0x7fff001fede0 = v9798;

    // 0x1806d369e: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t841;
    *(uint8_t*)0x7fff001fecfe = t842;
    *(uint8_t*)0x7fff001fecfd = t843;
    *(uint8_t*)0x7fff001fecfc = t844;
    *(uint8_t*)0x7fff001fecfb = t845;
    *(uint8_t*)0x7fff001fecfa = t846;
    *(uint8_t*)0x7fff001fecf9 = t847;
    *(uint64_t*)0x7fff001fecf8 = v9811;

    // 0x1806d36ac: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t848;
    *(uint8_t*)0x7fff001fed06 = t849;
    *(uint8_t*)0x7fff001fed05 = t850;
    *(uint8_t*)0x7fff001fed04 = t851;
    *(uint8_t*)0x7fff001fed03 = t852;
    *(uint8_t*)0x7fff001fed02 = t853;
    *(uint8_t*)0x7fff001fed01 = t854;
    *(uint64_t*)0x7fff001fed00 = v9824;

    // 0x1806d36ba: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t855;
    *(uint8_t*)0x7fff001fecf6 = t856;
    *(uint8_t*)0x7fff001fecf5 = t857;
    *(uint8_t*)0x7fff001fecf4 = t858;
    *(uint8_t*)0x7fff001fecf3 = t859;
    *(uint8_t*)0x7fff001fecf2 = t860;
    *(uint8_t*)0x7fff001fecf1 = t861;
    *(uint64_t*)0x7fff001fecf0 = v9837;

    // 0x1806d36c8: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9850;

    // 0x1806d36d6: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9863;

    // 0x1806d36e4: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9876;

    // 0x1806d3700: movdqu xmmword ptr [r10 + r9], xmm0
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint128_t*)0x7fff001fec90 = 0xffffffffffffffffe5bcd23bb895d6ee;

    // 0x1806d3737: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9596;

    // 0x1806d374c: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x7fff001fec97 = t841;
    *(uint8_t*)0x7fff001fec96 = t842;
    *(uint8_t*)0x7fff001fec95 = t843;
    *(uint8_t*)0x7fff001fec94 = t844;
    *(uint8_t*)0x7fff001fec93 = t845;
    *(uint8_t*)0x7fff001fec92 = t846;
    *(uint8_t*)0x7fff001fec91 = t847;
    *(uint64_t*)0x7fff001fec90 = v9811;

    // 0x1806d3775: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9537;

    // 0x1806d37ce: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v10142;

    // 0x1806d37df: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x6b;
    *(uint8_t*)0x7fff001fed16 = 0xf3;
    *(uint8_t*)0x7fff001fed15 = 0x99;
    *(uint8_t*)0x7fff001fed14 = 0x78;
    *(uint8_t*)0x7fff001fed13 = 0x21;
    *(uint8_t*)0x7fff001fed12 = 0xbb;
    *(uint8_t*)0x7fff001fed11 = 0xc4;
    *(uint64_t*)0x7fff001fed10 = v10162;

    // 0x1806d37e9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t862;
    *(uint8_t*)0x7fff001fedf6 = t863;
    *(uint8_t*)0x7fff001fedf5 = t864;
    *(uint8_t*)0x7fff001fedf4 = t865;
    *(uint8_t*)0x7fff001fedf3 = t866;
    *(uint8_t*)0x7fff001fedf2 = t867;
    *(uint8_t*)0x7fff001fedf1 = t868;
    *(uint64_t*)0x7fff001fedf0 = v10181;

    // 0x1806d37f0: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t869;
    *(uint8_t*)0x7fff001fed0e = t870;
    *(uint8_t*)0x7fff001fed0d = t871;
    *(uint8_t*)0x7fff001fed0c = t872;
    *(uint8_t*)0x7fff001fed0b = t873;
    *(uint8_t*)0x7fff001fed0a = t874;
    *(uint8_t*)0x7fff001fed09 = t875;
    *(uint64_t*)0x7fff001fed08 = v10200;

    // 0x1806d3809: cmp rbx, 0x30
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1806d381b: mov qword ptr [r14 + r9], rdi
    *(uint8_t*)0x7fff001fec97 = t848;
    *(uint8_t*)0x7fff001fec96 = t849;
    *(uint8_t*)0x7fff001fec95 = t850;
    *(uint8_t*)0x7fff001fec94 = t851;
    *(uint8_t*)0x7fff001fec93 = t852;
    *(uint8_t*)0x7fff001fec92 = t853;
    *(uint8_t*)0x7fff001fec91 = t854;
    *(uint64_t*)0x7fff001fec90 = v9824;

    // 0x1806d382d: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v10279;

    // 0x1806d385a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10349;

    // 0x1806d38ee: mov qword ptr [r10 + rdx], rax
    *(uint8_t*)0x7fff001fec97 = t876;
    *(uint8_t*)0x7fff001fec96 = t877;
    *(uint8_t*)0x7fff001fec95 = t878;
    *(uint8_t*)0x7fff001fec94 = t879;
    *(uint8_t*)0x7fff001fec93 = t880;
    *(uint8_t*)0x7fff001fec92 = t881;
    *(uint8_t*)0x7fff001fec91 = t882;
    *(uint64_t*)0x7fff001fec90 = v10512;

    // 0x1806d394d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t883;
    *(uint8_t*)0x7fff001fed26 = t884;
    *(uint8_t*)0x7fff001fed25 = t885;
    *(uint8_t*)0x7fff001fed24 = t886;
    *(uint8_t*)0x7fff001fed23 = t887;
    *(uint8_t*)0x7fff001fed22 = t888;
    *(uint8_t*)0x7fff001fed21 = t889;
    *(uint64_t*)0x7fff001fed20 = v10626;

    // 0x1806d39c1: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v10466;

    // 0x1806d3afc: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t890;
    *(uint8_t*)0x7fff001fed36 = t891;
    *(uint8_t*)0x7fff001fed35 = t892;
    *(uint8_t*)0x7fff001fed34 = t893;
    *(uint8_t*)0x7fff001fed33 = t894;
    *(uint8_t*)0x7fff001fed32 = t895;
    *(uint8_t*)0x7fff001fed31 = t896;
    *(uint64_t*)0x7fff001fed30 = v10938;

    // 0x1806d3b76: cmp r10, rcx
    *(bytes<0>*)<sym> = t897;

    // 0x1806d3ba6: and r15d, eax
    *(bytes<0>*)<sym> = t898;

    // 0x1806d3bee: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v10398;

    // 0x1806d3bf7: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11437;

    // 0x1806d3c25: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb1329a61ba38c44;

    // 0x1806d3c2e: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v11501;

    // 0x1806d3c70: cmp r10, rax
    *(bytes<0>*)<sym> = 0x54ae84e85a9a192b;

    // 0x1806d3c78: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1806d3cc2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc57f047439d03ca;

    // 0x1806d3cc8: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1806d3d0d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t899;
    *(uint8_t*)0x7fff001fed2e = t900;
    *(uint8_t*)0x7fff001fed2d = t901;
    *(uint8_t*)0x7fff001fed2c = t902;
    *(uint8_t*)0x7fff001fed2b = t903;
    *(uint8_t*)0x7fff001fed2a = t904;
    *(uint8_t*)0x7fff001fed29 = t905;
    *(uint64_t*)0x7fff001fed28 = v11774;

    // 0x1806d3d4a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11855;

    // 0x1806d3d5b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t906;
    *(uint8_t*)0x7fff001fed56 = t907;
    *(uint8_t*)0x7fff001fed55 = t908;
    *(uint8_t*)0x7fff001fed54 = t909;
    *(uint8_t*)0x7fff001fed53 = t910;
    *(uint8_t*)0x7fff001fed52 = t911;
    *(uint8_t*)0x7fff001fed51 = t912;
    *(uint64_t*)0x7fff001fed50 = v11893;

    // 0x1806d3d7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11934;

    // 0x1806d3db9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t913;
    *(uint8_t*)0x7fff001fee16 = t914;
    *(uint8_t*)0x7fff001fee15 = t915;
    *(uint8_t*)0x7fff001fee14 = t916;
    *(uint8_t*)0x7fff001fee13 = t917;
    *(uint8_t*)0x7fff001fee12 = t918;
    *(uint8_t*)0x7fff001fee11 = t919;
    *(uint64_t*)0x7fff001fee10 = v12000;

    // 0x1806d3eaf: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12290;

    // 0x1806d3eb7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12303;

    // 0x1806d3f48: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t920;
    *(uint8_t*)0x7fff001fed46 = t921;
    *(uint8_t*)0x7fff001fed45 = t922;
    *(uint8_t*)0x7fff001fed44 = t923;
    *(uint8_t*)0x7fff001fed43 = t924;
    *(uint8_t*)0x7fff001fed42 = t925;
    *(uint8_t*)0x7fff001fed41 = t926;
    *(uint64_t*)0x7fff001fed40 = v12488;

    // 0x1806d3f88: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v12327;

    // 0x1806d3f95: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12569;

    // 0x1806d3f99: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v12443;

    // 0x1806d3fb7: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t927;
    *(uint8_t*)0x7fff001fee46 = t928;
    *(uint8_t*)0x7fff001fee45 = t929;
    *(uint8_t*)0x7fff001fee44 = t930;
    *(uint8_t*)0x7fff001fee43 = t931;
    *(uint8_t*)0x7fff001fee42 = t932;
    *(uint8_t*)0x7fff001fee41 = t933;
    *(uint64_t*)0x7fff001fee40 = v12496;

    // 0x1806d3fbb: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t934;
    *(uint8_t*)0x7fff001fee7e = t935;
    *(uint8_t*)0x7fff001fee7d = t936;
    *(uint8_t*)0x7fff001fee7c = t937;
    *(uint8_t*)0x7fff001fee7b = t938;
    *(uint8_t*)0x7fff001fee7a = t939;
    *(uint8_t*)0x7fff001fee79 = t940;
    *(uint64_t*)0x7fff001fee78 = v12619;

    // 0x1806d3fd3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v12663;

    // 0x1806d3fdf: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v12683;

    // 0x1806d3fec: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v12547;

    // 0x1806d3ff7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t941;
    *(uint8_t*)0x7fff001feebe = t942;
    *(uint8_t*)0x7fff001feebd = t943;
    *(uint8_t*)0x7fff001feebc = t944;
    *(uint8_t*)0x7fff001feebb = t945;
    *(uint8_t*)0x7fff001feeba = t946;
    *(uint8_t*)0x7fff001feeb9 = t947;
    *(uint64_t*)0x7fff001feeb8 = v12737;

    // 0x1806d4021: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t948;
    *(uint8_t*)0x7fff001feec6 = t949;
    *(uint8_t*)0x7fff001feec5 = t950;
    *(uint8_t*)0x7fff001feec4 = t951;
    *(uint8_t*)0x7fff001feec3 = t952;
    *(uint8_t*)0x7fff001feec2 = t953;
    *(uint8_t*)0x7fff001feec1 = t954;
    *(uint64_t*)0x7fff001feec0 = v12802;

    // 0x1806d408f: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t955;
    *(uint8_t*)0x7fff001feee6 = t956;
    *(uint8_t*)0x7fff001feee5 = t957;
    *(uint8_t*)0x7fff001feee4 = t958;
    *(uint8_t*)0x7fff001feee3 = t959;
    *(uint8_t*)0x7fff001feee2 = t960;
    *(uint8_t*)0x7fff001feee1 = t961;
    *(uint64_t*)0x7fff001feee0 = v12948;

    // 0x1806d40b9: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t962;
    *(uint8_t*)0x7fff001feefe = t963;
    *(uint8_t*)0x7fff001feefd = t964;
    *(uint8_t*)0x7fff001feefc = t965;
    *(uint8_t*)0x7fff001feefb = t966;
    *(uint8_t*)0x7fff001feefa = t967;
    *(uint8_t*)0x7fff001feef9 = t968;
    *(uint64_t*)0x7fff001feef8 = v13011;

    // 0x1806d40da: mov ecx, eax
    *(bytes<0>*)<sym> = t969;

    // 0x1806d410e: mov qword ptr [r12 + 0xc0], rax
    *(uint64_t*)0x7fff001fef00 = v13098;

    // 0x1806d4128: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t970;
    *(uint8_t*)0x7fff001fef0e = t971;
    *(uint8_t*)0x7fff001fef0d = t972;
    *(uint8_t*)0x7fff001fef0c = t973;
    *(uint8_t*)0x7fff001fef0b = t974;
    *(uint8_t*)0x7fff001fef0a = t975;
    *(uint8_t*)0x7fff001fef09 = t976;
    *(uint64_t*)0x7fff001fef08 = v13126;

    // 0x1806d417c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t977;
    *(uint8_t*)0x7fff001fef36 = t978;
    *(uint8_t*)0x7fff001fef35 = t979;
    *(uint8_t*)0x7fff001fef34 = t980;
    *(uint8_t*)0x7fff001fef33 = t981;
    *(uint8_t*)0x7fff001fef32 = t982;
    *(uint8_t*)0x7fff001fef31 = t983;
    *(uint64_t*)0x7fff001fef30 = v13224;

    // 0x1806d419c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t984;
    *(uint8_t*)0x7fff001fef3e = t985;
    *(uint8_t*)0x7fff001fef3d = t986;
    *(uint8_t*)0x7fff001fef3c = t987;
    *(uint8_t*)0x7fff001fef3b = t988;
    *(uint8_t*)0x7fff001fef3a = t989;
    *(uint8_t*)0x7fff001fef39 = t990;
    *(uint64_t*)0x7fff001fef38 = v13259;

    // 0x1806d41e2: imul edx, eax
    *(bytes<0>*)<sym> = t991;

    // 0x1806d422b: mov qword ptr [r12 + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t992;
    *(uint8_t*)0x7fff001fef7e = t993;
    *(uint8_t*)0x7fff001fef7d = t994;
    *(uint8_t*)0x7fff001fef7c = t995;
    *(uint8_t*)0x7fff001fef7b = t996;
    *(uint8_t*)0x7fff001fef7a = t997;
    *(uint8_t*)0x7fff001fef79 = t998;
    *(uint64_t*)0x7fff001fef78 = v13292;

    // 0x1806d4299: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t999;
    *(uint8_t*)0x7fff001fefb6 = t1000;
    *(uint8_t*)0x7fff001fefb5 = t1001;
    *(uint8_t*)0x7fff001fefb4 = t1002;
    *(uint8_t*)0x7fff001fefb3 = t1003;
    *(uint8_t*)0x7fff001fefb2 = t1004;
    *(uint8_t*)0x7fff001fefb1 = t1005;
    *(uint64_t*)0x7fff001fefb0 = v13366;

    // 0x1806d42a1: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13543;

    // 0x1806d42a9: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v13551;

    // 0x1806d42c9: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t1006;
    *(uint8_t*)0x7fff001fefd6 = t1007;
    *(uint8_t*)0x7fff001fefd5 = t1008;
    *(uint8_t*)0x7fff001fefd4 = t1009;
    *(uint8_t*)0x7fff001fefd3 = t1010;
    *(uint8_t*)0x7fff001fefd2 = t1011;
    *(uint8_t*)0x7fff001fefd1 = t1012;
    *(uint64_t*)0x7fff001fefd0 = v13608;

    // 0x1806d43aa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13864;

    // 0x1806d4404: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1013;
    *(uint8_t*)0x7fff001fefe6 = t1014;
    *(uint8_t*)0x7fff001fefe5 = t1015;
    *(uint8_t*)0x7fff001fefe4 = t1016;
    *(uint8_t*)0x7fff001fefe3 = t1017;
    *(uint8_t*)0x7fff001fefe2 = t1018;
    *(uint8_t*)0x7fff001fefe1 = t1019;
    *(uint64_t*)0x7fff001fefe0 = v13949;

    // 0x180a18d7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t1020;
    *(uint8_t*)0x7fff001fee36 = t1021;
    *(uint8_t*)0x7fff001fee35 = t1022;
    *(uint8_t*)0x7fff001fee34 = t1023;
    *(uint8_t*)0x7fff001fee33 = t1024;
    *(uint8_t*)0x7fff001fee32 = t1025;
    *(uint8_t*)0x7fff001fee31 = t1026;
    *(uint64_t*)0x7fff001fee30 = v14081;

    // 0x180a18d90: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb9;
    *(uint8_t*)0x7fff001fed26 = 0x17;
    *(uint8_t*)0x7fff001fed25 = 0x47;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0x85;
    *(uint8_t*)0x7fff001fed22 = 0x68;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint64_t*)0x7fff001fed20 = v14110;

    // 0x180a18dc3: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x38;

    // 0x180a18dd3: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t1027;
    *(uint8_t*)0x7fff001fed4e = t1028;
    *(uint8_t*)0x7fff001fed4d = t1029;
    *(uint8_t*)0x7fff001fed4c = t1030;
    *(uint8_t*)0x7fff001fed4b = t1031;
    *(uint8_t*)0x7fff001fed4a = t1032;
    *(uint8_t*)0x7fff001fed49 = t1033;
    *(uint64_t*)0x7fff001fed48 = v14185;

    // 0x180a18de8: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v14125;

    // 0x180a18df3: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a18e1f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1034;
    *(uint8_t*)0x7fff001fed2e = t1035;
    *(uint8_t*)0x7fff001fed2d = t1036;
    *(uint8_t*)0x7fff001fed2c = t1037;
    *(uint8_t*)0x7fff001fed2b = t1038;
    *(uint8_t*)0x7fff001fed2a = t1039;
    *(uint8_t*)0x7fff001fed29 = t1040;
    *(uint64_t*)0x7fff001fed28 = v14286;

    // 0x180a18e26: shr eax, 0x1f
    *(bytes<0>*)<sym> = t1041;

    // 0x180a18e44: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v14327;

    // 0x180a18e54: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdb9b8d84e53cde67;

    // 0x180a18e5a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v14357;

    // 0x180a18e6a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdb9b8d84e53cde68;

    // 0x180a18e85: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x58;

    // 0x180a18e99: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a18ea7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t1042;
    *(uint8_t*)0x7fff001fed8e = t1043;
    *(uint8_t*)0x7fff001fed8d = t1044;
    *(uint8_t*)0x7fff001fed8c = t1045;
    *(uint8_t*)0x7fff001fed8b = t1046;
    *(uint8_t*)0x7fff001fed8a = t1047;
    *(uint8_t*)0x7fff001fed89 = t1048;
    *(uint64_t*)0x7fff001fed88 = v14483;

    // 0x180a18eb2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1049;
    *(uint8_t*)0x7fff001fedfe = t1050;
    *(uint8_t*)0x7fff001fedfd = t1051;
    *(uint8_t*)0x7fff001fedfc = t1052;
    *(uint8_t*)0x7fff001fedfb = t1053;
    *(uint8_t*)0x7fff001fedfa = t1054;
    *(uint8_t*)0x7fff001fedf9 = t1055;
    *(uint64_t*)0x7fff001fedf8 = v14496;

    // 0x180a18eba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1056;
    *(uint8_t*)0x7fff001fee0e = t1057;
    *(uint8_t*)0x7fff001fee0d = t1058;
    *(uint8_t*)0x7fff001fee0c = t1059;
    *(uint8_t*)0x7fff001fee0b = t1060;
    *(uint8_t*)0x7fff001fee0a = t1061;
    *(uint8_t*)0x7fff001fee09 = t1062;
    *(uint64_t*)0x7fff001fee08 = v14509;

    // 0x180a18ec6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1063;
    *(uint8_t*)0x7fff001fed6e = t1064;
    *(uint8_t*)0x7fff001fed6d = t1065;
    *(uint8_t*)0x7fff001fed6c = t1066;
    *(uint8_t*)0x7fff001fed6b = t1067;
    *(uint8_t*)0x7fff001fed6a = t1068;
    *(uint8_t*)0x7fff001fed69 = t1069;
    *(uint64_t*)0x7fff001fed68 = v14524;

    // 0x180a18ed4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1070;
    *(uint8_t*)0x7fff001fed56 = t1071;
    *(uint8_t*)0x7fff001fed55 = t1072;
    *(uint8_t*)0x7fff001fed54 = t1073;
    *(uint8_t*)0x7fff001fed53 = t1074;
    *(uint8_t*)0x7fff001fed52 = t1075;
    *(uint8_t*)0x7fff001fed51 = t1076;
    *(uint64_t*)0x7fff001fed50 = v14537;

    // 0x180a18ee2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1077;
    *(uint8_t*)0x7fff001fedd6 = t1078;
    *(uint8_t*)0x7fff001fedd5 = t1079;
    *(uint8_t*)0x7fff001fedd4 = t1080;
    *(uint8_t*)0x7fff001fedd3 = t1081;
    *(uint8_t*)0x7fff001fedd2 = t1082;
    *(uint8_t*)0x7fff001fedd1 = t1083;
    *(uint64_t*)0x7fff001fedd0 = v14550;

    // 0x180a18eed: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t1084;
    *(uint8_t*)0x7fff001fed3e = t1085;
    *(uint8_t*)0x7fff001fed3d = t1086;
    *(uint8_t*)0x7fff001fed3c = t1087;
    *(uint8_t*)0x7fff001fed3b = t1088;
    *(uint8_t*)0x7fff001fed3a = t1089;
    *(uint8_t*)0x7fff001fed39 = t1090;
    *(uint64_t*)0x7fff001fed38 = v14563;

    // 0x180a18efb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1091;
    *(uint8_t*)0x7fff001fed66 = t1092;
    *(uint8_t*)0x7fff001fed65 = t1093;
    *(uint8_t*)0x7fff001fed64 = t1094;
    *(uint8_t*)0x7fff001fed63 = t1095;
    *(uint8_t*)0x7fff001fed62 = t1096;
    *(uint8_t*)0x7fff001fed61 = t1097;
    *(uint64_t*)0x7fff001fed60 = v14576;

    // 0x180a18f09: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1098;
    *(uint8_t*)0x7fff001fed76 = t1099;
    *(uint8_t*)0x7fff001fed75 = t1100;
    *(uint8_t*)0x7fff001fed74 = t1101;
    *(uint8_t*)0x7fff001fed73 = t1102;
    *(uint8_t*)0x7fff001fed72 = t1103;
    *(uint8_t*)0x7fff001fed71 = t1104;
    *(uint64_t*)0x7fff001fed70 = v14589;

    // 0x180a18f17: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1105;
    *(uint8_t*)0x7fff001feda6 = t1106;
    *(uint8_t*)0x7fff001feda5 = t1107;
    *(uint8_t*)0x7fff001feda4 = t1108;
    *(uint8_t*)0x7fff001feda3 = t1109;
    *(uint8_t*)0x7fff001feda2 = t1110;
    *(uint8_t*)0x7fff001feda1 = t1111;
    *(uint64_t*)0x7fff001feda0 = v14602;

    // 0x180a18f25: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t1112;
    *(uint8_t*)0x7fff001fed46 = t1113;
    *(uint8_t*)0x7fff001fed45 = t1114;
    *(uint8_t*)0x7fff001fed44 = t1115;
    *(uint8_t*)0x7fff001fed43 = t1116;
    *(uint8_t*)0x7fff001fed42 = t1117;
    *(uint8_t*)0x7fff001fed41 = t1118;
    *(uint64_t*)0x7fff001fed40 = v14615;

    // 0x180a18f30: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14628;

    // 0x180a18f55: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t1119;
    *(uint8_t*)0x7fff001fedde = t1120;
    *(uint8_t*)0x7fff001feddd = t1121;
    *(uint8_t*)0x7fff001feddc = t1122;
    *(uint8_t*)0x7fff001feddb = t1123;
    *(uint8_t*)0x7fff001fedda = t1124;
    *(uint8_t*)0x7fff001fedd9 = t1125;
    *(uint64_t*)0x7fff001fedd8 = v14325;

    // 0x180a18f79: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v14719;

    // 0x180a18fad: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x8033571f;

    // 0x180a18fcb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a18fed: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v14888;

    // 0x180a18fff: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v14918;

    // 0x180a1900a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v14766;

    // 0x180a19014: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x80335727;

    // 0x180a1902b: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a1904d: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v15030;

    // 0x180a19058: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v15056;

    // 0x180a1905c: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v14108;

    // 0x180a1906d: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x803458ef;

    // 0x180a1907e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a19093: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x180a19186: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v15430;

    // 0x180a1918d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t1126;
    *(uint8_t*)0x7fff001fee06 = t1127;
    *(uint8_t*)0x7fff001fee05 = t1128;
    *(uint8_t*)0x7fff001fee04 = t1129;
    *(uint8_t*)0x7fff001fee03 = t1130;
    *(uint8_t*)0x7fff001fee02 = t1131;
    *(uint8_t*)0x7fff001fee01 = t1132;
    *(uint64_t*)0x7fff001fee00 = v15445;

    // 0x180a191df: cmp r10, rax
    *(bytes<0>*)<sym> = t1133;

    // 0x180a191ea: and eax, edx
    *(bytes<0>*)<sym> = t1134;

    // 0x180a191ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1135;
    *(uint8_t*)0x7fff001fedb6 = t1136;
    *(uint8_t*)0x7fff001fedb5 = t1137;
    *(uint8_t*)0x7fff001fedb4 = t1138;
    *(uint8_t*)0x7fff001fedb3 = t1139;
    *(uint8_t*)0x7fff001fedb2 = t1140;
    *(uint8_t*)0x7fff001fedb1 = t1141;
    *(uint64_t*)0x7fff001fedb0 = v15562;

    // 0x180a192e8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15851;

    // 0x180a1930e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15894;

    // 0x180a19367: cmp r8, rax
    *(bytes<0>*)<sym> = 0x98edf70a8244ce07;

    // 0x180a1936d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16019;

    // 0x180a1937e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x98edf70a8244ce08;

    // 0x180a19443: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x97;

    // 0x180a1949a: cmp rsi, rax
    *(bytes<0>*)<sym> = t1142;

    // 0x180a194a9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16365;

    // 0x180a194b9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16382;

    // 0x180a194c5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16397;

    // 0x180a19502: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t1143;
    *(uint8_t*)0x7fff001fedf6 = t1144;
    *(uint8_t*)0x7fff001fedf5 = t1145;
    *(uint8_t*)0x7fff001fedf4 = t1146;
    *(uint8_t*)0x7fff001fedf3 = t1147;
    *(uint8_t*)0x7fff001fedf2 = t1148;
    *(uint8_t*)0x7fff001fedf1 = t1149;
    *(uint64_t*)0x7fff001fedf0 = v16472;

    // 0x180a1953c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16454;

    // 0x180a1954a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1150;
    *(uint8_t*)0x7fff001fede6 = t1151;
    *(uint8_t*)0x7fff001fede5 = t1152;
    *(uint8_t*)0x7fff001fede4 = t1153;
    *(uint8_t*)0x7fff001fede3 = t1154;
    *(uint8_t*)0x7fff001fede2 = t1155;
    *(uint8_t*)0x7fff001fede1 = t1156;
    *(uint64_t*)0x7fff001fede0 = v16577;

    // 0x180a19569: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16614;

    // 0x180a1958b: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t1157;
    *(uint8_t*)0x7fff001fedde = t1158;
    *(uint8_t*)0x7fff001feddd = t1159;
    *(uint8_t*)0x7fff001feddc = t1160;
    *(uint8_t*)0x7fff001feddb = t1161;
    *(uint8_t*)0x7fff001fedda = t1162;
    *(uint8_t*)0x7fff001fedd9 = t1163;
    *(uint64_t*)0x7fff001fedd8 = v16668;

    // 0x180a195a0: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t1164;
    *(uint8_t*)0x7fff001fee46 = t1165;
    *(uint8_t*)0x7fff001fee45 = t1166;
    *(uint8_t*)0x7fff001fee44 = t1167;
    *(uint8_t*)0x7fff001fee43 = t1168;
    *(uint8_t*)0x7fff001fee42 = t1169;
    *(uint8_t*)0x7fff001fee41 = t1170;
    *(uint64_t*)0x7fff001fee40 = v16585;

    // 0x180a195a3: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t1171;
    *(uint8_t*)0x7fff001fee7e = t1172;
    *(uint8_t*)0x7fff001fee7d = t1173;
    *(uint8_t*)0x7fff001fee7c = t1174;
    *(uint8_t*)0x7fff001fee7b = t1175;
    *(uint8_t*)0x7fff001fee7a = t1176;
    *(uint8_t*)0x7fff001fee79 = t1177;
    *(uint64_t*)0x7fff001fee78 = v16697;

    // 0x180a195e8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16262;

    // 0x180a19610: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t1178;
    *(uint8_t*)0x7fff001fedce = t1179;
    *(uint8_t*)0x7fff001fedcd = t1180;
    *(uint8_t*)0x7fff001fedcc = t1181;
    *(uint8_t*)0x7fff001fedcb = t1182;
    *(uint8_t*)0x7fff001fedca = t1183;
    *(uint8_t*)0x7fff001fedc9 = t1184;
    *(uint64_t*)0x7fff001fedc8 = v16837;

    // 0x180a1966e: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1185;
    *(uint8_t*)0x7fff001feebe = t1186;
    *(uint8_t*)0x7fff001feebd = t1187;
    *(uint8_t*)0x7fff001feebc = t1188;
    *(uint8_t*)0x7fff001feebb = t1189;
    *(uint8_t*)0x7fff001feeba = t1190;
    *(uint8_t*)0x7fff001feeb9 = t1191;
    *(uint64_t*)0x7fff001feeb8 = v16992;

    // 0x180a1968d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1192;
    *(uint8_t*)0x7fff001fee26 = t1193;
    *(uint8_t*)0x7fff001fee25 = t1194;
    *(uint8_t*)0x7fff001fee24 = t1195;
    *(uint8_t*)0x7fff001fee23 = t1196;
    *(uint8_t*)0x7fff001fee22 = t1197;
    *(uint8_t*)0x7fff001fee21 = t1198;
    *(uint64_t*)0x7fff001fee20 = v17031;

    // 0x180a1969c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17060;

    // 0x180a196e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17153;

    // 0x180a197a3: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1199;
    *(uint8_t*)0x7fff001feec6 = t1200;
    *(uint8_t*)0x7fff001feec5 = t1201;
    *(uint8_t*)0x7fff001feec4 = t1202;
    *(uint8_t*)0x7fff001feec3 = t1203;
    *(uint8_t*)0x7fff001feec2 = t1204;
    *(uint8_t*)0x7fff001feec1 = t1205;
    *(uint64_t*)0x7fff001feec0 = v17366;

    // 0x180a197b5: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t1206;
    *(uint8_t*)0x7fff001feee6 = t1207;
    *(uint8_t*)0x7fff001feee5 = t1208;
    *(uint8_t*)0x7fff001feee4 = t1209;
    *(uint8_t*)0x7fff001feee3 = t1210;
    *(uint8_t*)0x7fff001feee2 = t1211;
    *(uint8_t*)0x7fff001feee1 = t1212;
    *(uint64_t*)0x7fff001feee0 = v17391;

    // 0x180a197d9: mov qword ptr [r10 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v17420;

    // 0x180a197ef: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1213;
    *(uint8_t*)0x7fff001fef36 = t1214;
    *(uint8_t*)0x7fff001fef35 = t1215;
    *(uint8_t*)0x7fff001fef34 = t1216;
    *(uint8_t*)0x7fff001fef33 = t1217;
    *(uint8_t*)0x7fff001fef32 = t1218;
    *(uint8_t*)0x7fff001fef31 = t1219;
    *(uint64_t*)0x7fff001fef30 = v17451;

    // 0x180a197fd: mov ecx, edx
    *(bytes<0>*)<sym> = t1220;

    // 0x180a19810: mov qword ptr [r10 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t1221;
    *(uint8_t*)0x7fff001fef3e = t1222;
    *(uint8_t*)0x7fff001fef3d = t1223;
    *(uint8_t*)0x7fff001fef3c = t1224;
    *(uint8_t*)0x7fff001fef3b = t1225;
    *(uint8_t*)0x7fff001fef3a = t1226;
    *(uint8_t*)0x7fff001fef39 = t1227;
    *(uint64_t*)0x7fff001fef38 = v17489;

    // 0x180a1981b: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1228;
    *(uint8_t*)0x7fff001fef66 = t1229;
    *(uint8_t*)0x7fff001fef65 = t1230;
    *(uint8_t*)0x7fff001fef64 = t1231;
    *(uint8_t*)0x7fff001fef63 = t1232;
    *(uint8_t*)0x7fff001fef62 = t1233;
    *(uint8_t*)0x7fff001fef61 = t1234;
    *(uint64_t*)0x7fff001fef60 = v17508;

    // 0x180a19837: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1235;
    *(uint8_t*)0x7fff001fefb6 = t1236;
    *(uint8_t*)0x7fff001fefb5 = t1237;
    *(uint8_t*)0x7fff001fefb4 = t1238;
    *(uint8_t*)0x7fff001fefb3 = t1239;
    *(uint8_t*)0x7fff001fefb2 = t1240;
    *(uint8_t*)0x7fff001fefb1 = t1241;
    *(uint64_t*)0x7fff001fefb0 = v17537;

    // 0x180a19859: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1242;
    *(uint8_t*)0x7fff001fefde = t1243;
    *(uint8_t*)0x7fff001fefdd = t1244;
    *(uint8_t*)0x7fff001fefdc = t1245;
    *(uint8_t*)0x7fff001fefdb = t1246;
    *(uint8_t*)0x7fff001fefda = t1247;
    *(uint8_t*)0x7fff001fefd9 = t1248;
    *(uint64_t*)0x7fff001fefd8 = v17576;

    // 0x1803e470e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4713;

    // 0x1803e471b: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4720;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t1249;
    *(uint8_t*)0x7fff001feff6 = t1250;
    *(uint8_t*)0x7fff001feff5 = t1251;
    *(uint8_t*)0x7fff001feff4 = t1252;
    *(uint8_t*)0x7fff001feff3 = t1253;
    *(uint8_t*)0x7fff001feff2 = t1254;
    *(uint8_t*)0x7fff001feff1 = t1255;
    *(uint64_t*)0x7fff001feff0 = v17723;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t1256;
    *(uint8_t*)0x7fff001fefee = t1257;
    *(uint8_t*)0x7fff001fefed = t1258;
    *(uint8_t*)0x7fff001fefec = t1259;
    *(uint8_t*)0x7fff001fefeb = t1260;
    *(uint8_t*)0x7fff001fefea = t1261;
    *(uint8_t*)0x7fff001fefe9 = t1262;
    *(uint64_t*)0x7fff001fefe8 = v17681;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1263;
    *(uint8_t*)0x7fff001fefe6 = t1264;
    *(uint8_t*)0x7fff001fefe5 = t1265;
    *(uint8_t*)0x7fff001fefe4 = t1266;
    *(uint8_t*)0x7fff001fefe3 = t1267;
    *(uint8_t*)0x7fff001fefe2 = t1268;
    *(uint8_t*)0x7fff001fefe1 = t1269;
    *(uint64_t*)0x7fff001fefe0 = v17715;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1270;
```
