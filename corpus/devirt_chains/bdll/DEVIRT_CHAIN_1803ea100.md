# Devirtualized pseudocode — chain bdll_1803ea100

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea100` |
| seed | `0x32444a56c7001fa9` |
| insns_emulated | `4000` |
| expected_insns | `3095` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dc90c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2745 |
| raw mem_writes | 4745 |
| stmts after lifting | 5984 |
| constant-only writes before fold | 3646 |
| constant-only writes after fold  | 3646 |
| byte-stores coalesced | 324 |
| stmts killed by DCE | 2551 |
| CSE duplicate RHS avoided | 150 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dc90e
```

## CSE common sub-expressions

```
    t1 = (v3448 * v3035)
    t2 = (v3035 * v3465)
    t3 = (v3467 + v2962)
    t4 = zext<?>(v3496)
    t5 = zext<?>(v3499)
    t6 = zext<?>(v3516)
    t7 = zext<?>(v3519)
    t8 = (v3527 >> 0x18)
    t9 = zext<?>(v3538)
   t10 = zext<?>(v3541)
   t11 = zext<?>(v3568)
   t12 = zext<?>(v3584)
   t13 = (v3585 << 0x18)
   t14 = (v3520 | v3595)
   t15 = zext<?>(v3609)
   t16 = (v3617 >> 0x30)
   t17 = zext<?>(v3647)
   t18 = concat(extract<63:16>(v3648), (extract<15:0>(v3632) + zext<?>(v3641)))
   t19 = zext<?>(v3672)
   t20 = (v3673 << 0x30)
   t21 = (v3684 & v3682)
   t22 = (v3686 | v3675)
   t23 = (v3713 - v3695)
   t24 = zext<?>(v3777)
   t25 = zext<?>(v3780)
   t26 = concat(0x0, ((v3797 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3805)
   t28 = (v3808 << 0x18)
   t29 = (v3781 | v3810)
   t30 = concat(0x0, ((v3836 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3840)
   t32 = zext<?>(v3848)
   t33 = (v3849 << 0x30)
   t34 = (v3817 & v3693)
   t35 = (v3864 | v3857)
   t36 = (v3715 - v3878)
   t37 = zext<?>(v4581)
   t38 = zext<?>(v4586)
   t39 = zext<?>(v4606)
   t40 = (v4607 << 0x18)
   t41 = (v4602 | v4617)
   t42 = zext<?>(v4631)
   t43 = concat(extract<63:16>(v4647), (extract<15:0>(v4647) + zext<?>(v4641)))
   t44 = zext<?>(v4664)
   t45 = (v4665 << 0x30)
   t46 = (v4624 & v4674)
   t47 = (v4676 | v4667)
   t48 = zext<?>(v4705)
   t49 = zext<?>(v4708)
   t50 = zext<?>(v4718)
   t51 = zext<?>(v4726)
   t52 = zext<?>(v4742)
   t53 = zext<?>(v4759)
   t54 = zext<?>(v4762)
   t55 = zext<?>(v4770)
   t56 = zext<?>(v4785)
   t57 = zext<?>(v4792)
   t58 = zext<?>(v4811)
   t59 = zext<?>(v4827)
   t60 = zext<?>(v4832)
   t61 = (v4894 - v4690)
   t62 = zext<?>(v4921)
   t63 = zext<?>(v4931)
   t64 = zext<?>(v4943)
   t65 = zext<?>(v4951)
   t66 = zext<?>(v4961)
   t67 = zext<?>(v4969)
   t68 = zext<?>(v4978)
   t69 = zext<?>(v4987)
   t70 = zext<?>(v4996)
   t71 = zext<?>(v5009)
   t72 = zext<?>(v5016)
   t73 = zext<?>(v5026)
   t74 = zext<?>(v5034)
   t75 = zext<?>(v5042)
   t76 = concat(0x0, ((v5124 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5143)
   t78 = zext<?>(v5148)
   t79 = zext<?>(v5153)
   t80 = (v5162 >> 0x1a)
   t81 = zext<?>(v5173)
   t82 = zext<?>(v5192)
   t83 = zext<?>(v5197)
   t84 = zext<?>(v5206)
   t85 = zext<?>(v5214)
   t86 = zext<?>(v5222)
   t87 = zext<?>(v5231)
   t88 = zext<?>(v5255)
   t89 = concat(0x0, (((~(v5272) & ~(v5276)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5288)
   t91 = zext<?>(v5312)
   t92 = zext<?>(v5320)
   t93 = zext<?>(v5330)
   t94 = zext<?>(v5338)
   t95 = zext<?>(v5346)
   t96 = zext<?>(v5374)
   t97 = zext<?>(v5402)
   t98 = concat(0x0, (((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5429)
  t100 = zext<?>(v5439)
  t101 = zext<?>(v5453)
  t102 = zext<?>(v5462)
  t103 = zext<?>(v5470)
  t104 = zext<?>(v5480)
  t105 = zext<?>(v5491)
  t106 = zext<?>(v5500)
  t107 = zext<?>(v5511)
  t108 = zext<?>(v5519)
  t109 = zext<?>(v5549)
  t110 = concat(extract<63:8>(v5550), extract<7:0>(v5549))
  t111 = zext<?>(v5576)
  t112 = zext<?>(v5601)
  t113 = zext<?>(v5609)
  t114 = zext<?>(v5642)
  t115 = concat(0x0, extract<7:0>(v5549))
  t116 = concat(extract<63:8>(v5610), ((v5681 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v5694 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)) | ((v5681 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v5610), 0x0)
  t121 = zext<?>(v5763)
  t122 = zext<?>(v5771)
  t123 = concat(extract<63:8>(v5764), (extract<7:0>(v5763) | extract<7:0>((v5755 + v5755))))
  t124 = zext<?>(v5781)
  t125 = zext<?>(v5790)
  t126 = concat(extract<63:8>(v5791), ((v5804 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x473eed67a38517, (((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x473eed67a38517, ((((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0) | ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0))))
  t130 = concat(0x473eed67a38517, (((((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0) | ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5763) | extract<7:0>((v5755 + v5755)))))
  t131 = concat(0x0, (extract<7:0>(v5549) + ((((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)) | ((v5681 == 1) ? 0x1 : 0x0))))
  t132 = concat(0x0, ((extract<7:0>(v5549) + ((((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)) | ((v5681 == 1) ? 0x1 : 0x0))) - (((((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0) | ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5763) | extract<7:0>((v5755 + v5755))))))
  t133 = concat(0x0, (((extract<7:0>(v5549) + ((((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)) | ((v5681 == 1) ? 0x1 : 0x0))) - (((((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0) | ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5763) | extract<7:0>((v5755 + v5755))))) + 0x1))
  t134 = zext<?>(v5876)
  t135 = zext<?>(v5879)
  t136 = zext<?>(v5891)
  t137 = zext<?>(v5899)
  t138 = zext<?>(v5916)
  t139 = zext<?>(v5921)
  t140 = zext<?>(v5941)
  t141 = (v5942 << 0x18)
  t142 = (v5937 | v5952)
  t143 = zext<?>(v5966)
  t144 = concat(extract<63:16>(v5982), (extract<15:0>(v5982) + zext<?>(v5976)))
  t145 = zext<?>(v6010)
  t146 = (v6011 << 0x30)
  t147 = (v5959 & v6020)
  t148 = (v6022 | v6013)
  t149 = (v6104 - v6029)
  t150 = zext<?>(v6815)
  t151 = zext<?>(v6820)
  t152 = zext<?>(v6838)
  t153 = (v6839 << 0x18)
  t154 = (v6821 | v6849)
  t155 = zext<?>(v6863)
  t156 = concat(extract<63:16>(v6879), (extract<15:0>(v6879) + zext<?>(v6873)))
  t157 = zext<?>(v6890)
  t158 = (v6891 << 0x30)
  t159 = (v6856 & v6900)
  t160 = (v6902 | v6893)
  t161 = (v6927 - v6909)
  t162 = (v6956 + v6935)
  t163 = (v7168 - v6943)
  t164 = (v7170 - v6970)
  t165 = concat(extract<63:8>(v7929), 0x1)
  t166 = (v8013 + v8011)
  t167 = zext<?>(v8118)
  t168 = zext<?>(v8129)
  t169 = concat(0x0, ((v8146 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v8156)
  t171 = (v8165 << 0x18)
  t172 = (v8130 | v8167)
  t173 = concat(0x0, ((v8193 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v8197)
  t175 = zext<?>(v8205)
  t176 = (v8206 << 0x30)
  t177 = (v8174 & v8221)
  t178 = (v8223 | v8214)
  t179 = (v8239 - v8230)
  t180 = (v8278 - v8280)
  t181 = (v8290 + v8280)
  t182 = (v8305 - v8230)
  t183 = (v8230 + v8249)
  t184 = (v8313 - v8249)
  t185 = (v10129 ^ v10125)
  t186 = (v10131 * v10125)
  t187 = (v10142 >> 0x3c)
  t188 = (v10170 >> 0x6)
  t189 = zext<?>(v10181)
  t190 = (v10174 >> (zext<64>(extract<7:0>(v10144)) & 0x3f))
  t191 = (v10184 ^ v10138)
  t192 = (v10200 ^ v10198)
  t193 = (v10202 * v10198)
  t194 = (v10213 >> 0x3c)
  t195 = (v10222 >> 0x6)
  t196 = zext<?>(v10233)
  t197 = (v10226 >> (zext<64>(extract<7:0>(v10215)) & 0x3f))
  t198 = (v10191 * v10125)
  t199 = (v10236 ^ v10209)
  t200 = (v10247 * v10198)
  t201 = (v10243 ^ v10254)
  t202 = (v10267 ^ v10265)
  t203 = (v10269 * v10265)
  t204 = (v10280 >> 0x3c)
  t205 = (v10289 >> 0x6)
  t206 = zext<?>(v10300)
  t207 = (v10293 >> (zext<64>(extract<7:0>(v10282)) & 0x3f))
  t208 = (v10310 ^ v10258)
  t209 = (v10303 ^ v10276)
  t210 = (v10319 * v10265)
  t211 = (v10326 ^ v10254)
  t212 = (v10337 ^ v10330)
  t213 = (v10339 | v10312)
  t214 = concat(extract<63:8>(v10276), ((v10403 == 1) ? 0x1 : 0x0))
  t215 = (v10409 ^ v10407)
  t216 = (v10413 * v10407)
  t217 = (v10424 >> 0x3c)
  t218 = (v10433 >> 0x6)
  t219 = zext<?>(v10444)
  t220 = (v10437 >> (zext<64>(extract<7:0>(v10426)) & 0x3f))
  t221 = (v10447 ^ v10420)
  t222 = (v10454 * v10407)
  t223 = concat(extract<63:8>(v10276), 0x0)
  t224 = (v10461 ^ v10254)
  t225 = concat(0x0, ((v10496 == 1) ? 0x1 : 0x0))
  t226 = (v10502 ^ v10500)
  t227 = (v10504 * v10500)
  t228 = (v10515 >> 0x3c)
  t229 = (v10524 >> 0x6)
  t230 = zext<?>(v10535)
  t231 = (v10528 >> (zext<64>(extract<7:0>(v10517)) & 0x3f))
  t232 = (v10538 ^ v10511)
  t233 = (v10554 * v10500)
  t234 = (v10561 ^ v10254)
  t235 = (v10572 - v10580)
  t236 = (v10606 + v10598)
  t237 = (v10885 * v10887)
  t238 = (v10921 * v10919)
  t239 = (v10923 + v10889)
  t240 = (v10915 * v10883)
  t241 = (v10939 * v10887)
  t242 = (v10887 * v10919)
  t243 = (v10951 - v10953)
  t244 = (v10965 + v10953)
  t245 = zext<?>(v10971)
  t246 = (v10941 + v10972)
  t247 = (v10974 + v10935)
  t248 = (v10945 + v10935)
  t249 = (v10969 + v11059)
  t250 = (v10969 | v11059)
  t251 = (v11061 - v11063)
  t252 = (v10972 + v11072)
  t253 = zext<?>(v11084)
  t254 = (v11082 - v11085)
  t255 = (v11111 >> 0x22)
  t256 = zext<?>(v11120)
  t257 = -(v11133)
  t258 = (v11151 & v11149)
  t259 = (v11070 & v11149)
  t260 = (v11080 & v11149)
  t261 = (v11092 & v11149)
  t262 = (v11059 >> 0x22)
  t263 = concat(0x0, (((~(v11197) & ~(v11201)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v11205)
  t265 = zext<?>(v11216)
  t266 = concat(0x0, (((~(v11233) & ~(v11237)) == 1) ? 0x1 : 0x0))
  t267 = (v11094 & v11149)
  t268 = zext<?>(v11256)
  t269 = zext<?>(v11265)
  t270 = zext<?>(v11282)
  t271 = zext<?>(v11291)
  t272 = (v11292 << 0x22)
  t273 = (v11309 - v11133)
  t274 = (v11311 + v11300)
  t275 = (v11319 - v11145)
  t276 = (v11307 + v11341)
  t277 = -(v11341)
  t278 = concat(extract<63:8>(v11167), 0x74)
  t279 = zext<?>(v11403)
  t280 = zext<?>(v11467)
  t281 = (v11550 + v11558)
  t282 = (v11609 + v10965)
  t283 = (v11625 - v11633)
  t284 = (v11637 + v11558)
  t285 = (v11653 - v11633)
  t286 = (v11730 * v11732)
  t287 = zext<?>(v11738)
  t288 = zext<?>(v11743)
  t289 = zext<?>(v11751)
  t290 = zext<?>(v11759)
  t291 = zext<?>(v11762)
  t292 = zext<?>(v11770)
  t293 = (v11773 >> 0x18)
  t294 = zext<?>(v11782)
  t295 = zext<?>(v11785)
  t296 = zext<?>(v11793)
  t297 = zext<?>(v11801)
  t298 = zext<?>(v11804)
  t299 = zext<?>(v11812)
  t300 = zext<?>(v11820)
  t301 = zext<?>(v11823)
  t302 = zext<?>(v11831)
  t303 = zext<?>(v11834)
  t304 = zext<?>(v11842)
  t305 = zext<?>(v11858)
  t306 = (v11859 << 0x18)
  t307 = (v11771 | v11869)
  t308 = zext<?>(v11885)
  t309 = (v11893 >> 0x30)
  t310 = zext<?>(v11902)
  t311 = zext<?>(v11905)
  t312 = zext<?>(v11913)
  t313 = zext<?>(v11921)
  t314 = zext<?>(v11929)
  t315 = concat(0x0, (((~(v11946) & ~(v11950)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v11962)
  t317 = zext<?>(v11965)
  t318 = zext<?>(v11968)
  t319 = (v11977 & v11876)
  t320 = (v11969 << 0x30)
  t321 = (v11979 | v11986)
  t322 = (v12000 * v11993)
  t323 = (v12006 * v11993)
  t324 = (v12068 + v12043)
  t325 = (v12124 * v3035)
  t326 = (v12135 + v3529)
  t327 = (v11734 + v12253)
  t328 = (v12253 + v11732)
  t329 = (v12305 - v12301)
  t330 = (v12301 + v12241)
  t331 = (v12333 + v12325)
  t332 = (v12335 + v12321)
  t333 = (v13512 - v13504)
  t334 = (v13522 + v13458)
  t335 = (v13464 + v3035)
  t336 = (v13556 - v13576)
  t337 = (v13566 + v13576)
  t338 = (v13624 + v13616)
  t339 = zext<?>(v13887)
  t340 = zext<?>(v13935)
  t341 = zext<?>(v14134)
  t342 = zext<?>(v14142)
  t343 = zext<?>(v14167)
  t344 = zext<?>(v14178)
  t345 = zext<?>(v14400)
  t346 = zext<?>(v14447)
  t347 = zext<?>(v14466)
  t348 = zext<?>(v14481)
  t349 = zext<?>(v15035)
  t350 = zext<?>(v15704)
  t351 = zext<?>(v15943)
  t352 = zext<?>(v15953)
  t353 = zext<?>(v16047)
  t354 = zext<?>(v16072)
  t355 = zext<?>(v16080)
  t356 = zext<?>(v16083)
  t357 = zext<?>(v16101)
  t358 = zext<?>(v16120)
  t359 = zext<?>(v16129)
  t360 = (v16130 << 0x18)
  t361 = (v16110 | v16138)
  t362 = (v16145 & v16161)
  t363 = (v16177 * v16170)
  t364 = (v16194 * v16170)
  t365 = zext<?>(v16280)
  t366 = zext<?>(v16287)
  t367 = zext<?>(v16294)
  t368 = zext<?>(v16302)
  t369 = zext<?>(v16318)
  t370 = zext<?>(v16327)
  t371 = zext<?>(v16334)
  t372 = zext<?>(v16356)
  t373 = zext<?>(v16459)
  t374 = zext<?>(v16470)
  t375 = zext<?>(v16570)
  t376 = zext<?>(v16578)
  t377 = zext<?>(v16589)
  t378 = zext<?>(v16693)
  t379 = zext<?>(v16700)
  t380 = zext<?>(v16707)
  t381 = zext<?>(v16712)
  t382 = zext<?>(v16721)
  t383 = zext<?>(v16730)
  t384 = zext<?>(v16738)
  t385 = zext<?>(v16747)
  t386 = zext<?>(v16755)
  t387 = zext<?>(v16795)
  t388 = zext<?>(v16810)
  t389 = zext<?>(v16845)
  t390 = zext<?>(v16853)
  t391 = concat(0x0, (((~(v16897) & ~(v16901)) == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v16913)
  t393 = zext<?>(v16924)
  t394 = zext<?>(v16977)
  t395 = concat(0x0, (((~(v17098) & ~(v17102)) == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v17113)
  t397 = zext<?>(v17274)
  t398 = concat(0x0, (((~(v17300) & ~(v17304)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v17315)
  t400 = zext<?>(v17323)
  t401 = zext<?>(v17374)
  t402 = zext<?>(v17416)
  t403 = zext<?>(v17460)
  t404 = zext<?>(v17476)
  t405 = zext<?>(v17485)
  t406 = (v17477 << 0x18)
  t407 = (v17296 | v17500)
  t408 = zext<?>(v18368)
  t409 = zext<?>(v18371)
  t410 = concat(0x0, ((v18378 == 1) ? 0x1 : 0x0))
  t411 = zext<?>(v18382)
  t412 = concat(0x0, (((~(v18403) & ~(v18407)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v18411)
  t414 = concat(0x0, (((~(v18476) & ~(v18480)) == 1) ? 0x1 : 0x0))
  t415 = concat(0x0, ((v18644 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v18648)
  t417 = zext<?>(v18656)
  t418 = zext<?>(v18784)
  t419 = zext<?>(v18793)
  t420 = (v18804 & v18802)
  t421 = (v18794 << 0x30)
  t422 = (v18806 | v18813)
  t423 = (v18827 * v18820)
  t424 = (v18835 * v18833)
  t425 = (v18829 + v18841)
  t426 = (v18837 + v18867)
  t427 = (v18937 - v18955)
  t428 = (v18945 - v18955)
  t429 = (v18997 + v18981)
  t430 = (v18929 - v18981)
  t431 = (v19765 * v19763)
  t432 = (v19771 >> 0x20)
  t433 = (v19780 >> 0x3c)
  t434 = (v19773 >> (zext<64>(extract<7:0>(v19782)) & 0x3f))
  t435 = (v19789 ^ v19767)
  t436 = (v19796 * v19763)
  t437 = (v19803 ^ v19761)
  t438 = (v19814 * v19807)
  t439 = -(v19816)
  t440 = (v19832 * v19807)
  t441 = -(v19834)
  t442 = (v19850 * v19807)
  t443 = -(v19852)
  t444 = (v19868 * v19807)
  t445 = -(v19870)
  t446 = (v19886 * v19807)
  t447 = (v19892 ^ v19761)
  t448 = (v19894 ^ v19888)
  t449 = (v19908 * v19807)
  t450 = (v19914 - v19910)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2050)
  t459 = extract<55:48>(v2050)
  t460 = extract<47:40>(v2050)
  t461 = extract<39:32>(v2050)
  t462 = extract<31:24>(v2050)
  t463 = extract<23:16>(v2050)
  t464 = extract<15:8>(v2050)
  t465 = extract<63:56>(v2056)
  t466 = extract<55:48>(v2056)
  t467 = extract<47:40>(v2056)
  t468 = extract<39:32>(v2056)
  t469 = extract<31:24>(v2056)
  t470 = extract<23:16>(v2056)
  t471 = extract<15:8>(v2056)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2049)
  t480 = extract<55:48>(v2049)
  t481 = extract<47:40>(v2049)
  t482 = extract<39:32>(v2049)
  t483 = extract<31:24>(v2049)
  t484 = extract<23:16>(v2049)
  t485 = extract<15:8>(v2049)
  t486 = extract<63:56>(v2055)
  t487 = extract<55:48>(v2055)
  t488 = extract<47:40>(v2055)
  t489 = extract<39:32>(v2055)
  t490 = extract<31:24>(v2055)
  t491 = extract<23:16>(v2055)
  t492 = extract<15:8>(v2055)
  t493 = extract<63:56>(v2054)
  t494 = extract<55:48>(v2054)
  t495 = extract<47:40>(v2054)
  t496 = extract<39:32>(v2054)
  t497 = extract<31:24>(v2054)
  t498 = extract<23:16>(v2054)
  t499 = extract<15:8>(v2054)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2247)
  t508 = extract<55:48>(v2247)
  t509 = extract<47:40>(v2247)
  t510 = extract<39:32>(v2247)
  t511 = extract<31:24>(v2247)
  t512 = extract<23:16>(v2247)
  t513 = extract<15:8>(v2247)
  t514 = extract<63:56>(v2058)
  t515 = extract<55:48>(v2058)
  t516 = extract<47:40>(v2058)
  t517 = extract<39:32>(v2058)
  t518 = extract<31:24>(v2058)
  t519 = extract<23:16>(v2058)
  t520 = extract<15:8>(v2058)
  t521 = extract<63:56>(v2053)
  t522 = extract<55:48>(v2053)
  t523 = extract<47:40>(v2053)
  t524 = extract<39:32>(v2053)
  t525 = extract<31:24>(v2053)
  t526 = extract<23:16>(v2053)
  t527 = extract<15:8>(v2053)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2844)
  t536 = extract<55:48>(v2844)
  t537 = extract<47:40>(v2844)
  t538 = extract<39:32>(v2844)
  t539 = extract<31:24>(v2844)
  t540 = extract<23:16>(v2844)
  t541 = extract<15:8>(v2844)
  t542 = extract<63:56>(v2857)
  t543 = extract<55:48>(v2857)
  t544 = extract<47:40>(v2857)
  t545 = extract<39:32>(v2857)
  t546 = extract<31:24>(v2857)
  t547 = extract<23:16>(v2857)
  t548 = extract<15:8>(v2857)
  t549 = extract<63:56>(v2883)
  t550 = extract<55:48>(v2883)
  t551 = extract<47:40>(v2883)
  t552 = extract<39:32>(v2883)
  t553 = extract<31:24>(v2883)
  t554 = extract<23:16>(v2883)
  t555 = extract<15:8>(v2883)
  t556 = extract<63:56>(v2982)
  t557 = extract<55:48>(v2982)
  t558 = extract<47:40>(v2982)
  t559 = extract<39:32>(v2982)
  t560 = extract<31:24>(v2982)
  t561 = extract<23:16>(v2982)
  t562 = extract<15:8>(v2982)
  t563 = extract<63:56>(v3022)
  t564 = extract<55:48>(v3022)
  t565 = extract<47:40>(v3022)
  t566 = extract<39:32>(v3022)
  t567 = extract<31:24>(v3022)
  t568 = extract<23:16>(v3022)
  t569 = extract<15:8>(v3022)
  t570 = extract<63:56>(v3050)
  t571 = extract<55:48>(v3050)
  t572 = extract<47:40>(v3050)
  t573 = extract<39:32>(v3050)
  t574 = extract<31:24>(v3050)
  t575 = extract<23:16>(v3050)
  t576 = extract<15:8>(v3050)
  t577 = extract<63:56>(v3063)
  t578 = extract<55:48>(v3063)
  t579 = extract<47:40>(v3063)
  t580 = extract<39:32>(v3063)
  t581 = extract<31:24>(v3063)
  t582 = extract<23:16>(v3063)
  t583 = extract<15:8>(v3063)
  t584 = extract<63:56>(v3035)
  t585 = extract<55:48>(v3035)
  t586 = extract<47:40>(v3035)
  t587 = extract<39:32>(v3035)
  t588 = extract<31:24>(v3035)
  t589 = extract<23:16>(v3035)
  t590 = extract<15:8>(v3035)
  t591 = extract<63:56>(v3479)
  t592 = extract<55:48>(v3479)
  t593 = extract<47:40>(v3479)
  t594 = extract<39:32>(v3479)
  t595 = extract<31:24>(v3479)
  t596 = extract<23:16>(v3479)
  t597 = extract<15:8>(v3479)
  t598 = extract<31:0>(v3461)
  t599 = (v3496 & 0xffffff)
  t600 = extract<31:24>(v3499)
  t601 = extract<23:16>(v3499)
  t602 = extract<15:8>(v3499)
  t603 = extract<31:0>((0x8 + v3461))
  t604 = (v3516 & 0xffffff)
  t605 = extract<31:0>(v3531)
  t606 = (v3538 & 0xffffff)
  t607 = extract<31:24>(v3541)
  t608 = extract<23:16>(v3541)
  t609 = extract<15:8>(v3541)
  t610 = (v3519 - v3499)
  t611 = extract<63:56>(v3531)
  t612 = extract<55:48>(v3531)
  t613 = extract<47:40>(v3531)
  t614 = extract<39:32>(v3531)
  t615 = extract<31:24>(v3531)
  t616 = extract<23:16>(v3531)
  t617 = extract<15:8>(v3531)
  t618 = (v3568 + zext<?>(v3562))
  t619 = (v3584 & 0xffffff)
  t620 = extract<63:56>(v3529)
  t621 = extract<55:48>(v3529)
  t622 = extract<47:40>(v3529)
  t623 = extract<39:32>(v3529)
  t624 = extract<31:24>(v3529)
  t625 = extract<23:16>(v3529)
  t626 = extract<15:8>(v3529)
  t627 = (v3609 - v3541)
  t628 = extract<31:0>(v3632)
  t629 = extract<63:56>(v3632)
  t630 = extract<55:48>(v3632)
  t631 = extract<47:40>(v3632)
  t632 = extract<39:32>(v3632)
  t633 = extract<31:24>(v3632)
  t634 = extract<23:16>(v3632)
  t635 = extract<15:8>(v3632)
  t636 = (extract<15:0>(v3632) + zext<?>(v3641))
  t637 = zext<?>(v3671)
  t638 = extract<63:56>(v3695)
  t639 = extract<55:48>(v3695)
  t640 = extract<47:40>(v3695)
  t641 = extract<39:32>(v3695)
  t642 = extract<31:24>(v3695)
  t643 = extract<23:16>(v3695)
  t644 = extract<15:8>(v3695)
  t645 = extract<63:56>(v3738)
  t646 = extract<55:48>(v3738)
  t647 = extract<47:40>(v3738)
  t648 = extract<39:32>(v3738)
  t649 = extract<31:24>(v3738)
  t650 = extract<23:16>(v3738)
  t651 = extract<15:8>(v3738)
  t652 = extract<31:0>((0xc + v3619))
  t653 = (v3777 & 0xffffff)
  t654 = (v3780 - 0xc)
  t655 = extract<31:0>((v3803 + v3571))
  t656 = (v3805 & 0xffffff)
  t657 = (extract<31:0>(v3838) & extract<31:0>(v3803))
  t658 = (v3840 + extract<31:0>(v3650))
  t659 = extract<63:56>(v3871)
  t660 = extract<55:48>(v3871)
  t661 = extract<47:40>(v3871)
  t662 = extract<39:32>(v3871)
  t663 = extract<31:24>(v3871)
  t664 = extract<23:16>(v3871)
  t665 = extract<15:8>(v3871)
  t666 = extract<63:56>(v3945)
  t667 = extract<55:48>(v3945)
  t668 = extract<47:40>(v3945)
  t669 = extract<39:32>(v3945)
  t670 = extract<31:24>(v3945)
  t671 = extract<23:16>(v3945)
  t672 = extract<15:8>(v3945)
  t673 = extract<31:0>((0x10 + v4579))
  t674 = (v4581 & 0xffffff)
  t675 = (v4586 - v3499)
  t676 = (extract<31:0>(v4604) + zext<?>(v4596))
  t677 = (v4606 & 0xffffff)
  t678 = (v4631 - v3541)
  t679 = (extract<15:0>(v4647) + zext<?>(v4641))
  t680 = zext<?>(v4663)
  t681 = extract<63:56>(v4683)
  t682 = extract<55:48>(v4683)
  t683 = extract<47:40>(v4683)
  t684 = extract<39:32>(v4683)
  t685 = extract<31:24>(v4683)
  t686 = extract<23:16>(v4683)
  t687 = extract<15:8>(v4683)
  t688 = extract<31:0>(v4703)
  t689 = (v4705 >> 0x2)
  t690 = (v4708 & 0xfff)
  t691 = (v4718 * 0xbca)
  t692 = extract<31:24>(v4718)
  t693 = extract<23:16>(v4718)
  t694 = extract<15:8>(v4718)
  t695 = (v4726 << 0xc)
  t696 = extract<31:24>(v4742)
  t697 = extract<23:16>(v4742)
  t698 = extract<15:8>(v4742)
  t699 = (v4759 >> 0xe)
  t700 = (v4762 & 0xfff)
  t701 = extract<31:24>(v4770)
  t702 = extract<23:16>(v4770)
  t703 = extract<15:8>(v4770)
  t704 = extract<7:0>(v4770)
  t705 = (v4770 * 0x8c5)
  t706 = (v4785 << 0xc)
  t707 = extract<63:56>(v4793)
  t708 = extract<55:48>(v4793)
  t709 = extract<47:40>(v4793)
  t710 = extract<39:32>(v4793)
  t711 = extract<31:24>(v4792)
  t712 = extract<23:16>(v4792)
  t713 = extract<15:8>(v4792)
  t714 = (v4718 * 0x8c5)
  t715 = extract<63:56>(v4812)
  t716 = extract<55:48>(v4812)
  t717 = extract<47:40>(v4812)
  t718 = extract<39:32>(v4812)
  t719 = extract<31:24>(v4811)
  t720 = extract<23:16>(v4811)
  t721 = extract<15:8>(v4811)
  t722 = extract<31:0>((v4793 + v4812))
  t723 = (v4827 + v4742)
  t724 = extract<63:56>(v4833)
  t725 = extract<55:48>(v4833)
  t726 = extract<47:40>(v4833)
  t727 = extract<39:32>(v4833)
  t728 = extract<31:24>(v4832)
  t729 = extract<23:16>(v4832)
  t730 = extract<15:8>(v4832)
  t731 = extract<63:56>(v4904)
  t732 = extract<55:48>(v4904)
  t733 = extract<47:40>(v4904)
  t734 = extract<39:32>(v4904)
  t735 = extract<31:24>(v4904)
  t736 = extract<23:16>(v4904)
  t737 = extract<15:8>(v4904)
  t738 = (v4827 & 0xffffff)
  t739 = (v4832 & 0xffffff)
  t740 = (v4832 & 0x7fff)
  t741 = (v4832 & 0xc89)
  t742 = (v4961 + v4961)
  t743 = -(v4969)
  t744 = (v4978 + v4832)
  t745 = (v4987 + 0x4c89)
  t746 = extract<31:0>((v4886 + v5007))
  t747 = (v4832 & 0xffff)
  t748 = (v5009 & 0x7fff)
  t749 = (v4996 & 0x7fff)
  t750 = extract<31:24>(v5042)
  t751 = extract<23:16>(v5042)
  t752 = extract<15:8>(v5042)
  t753 = (v5034 - 0x4c89)
  t754 = (v4718 * 0xf88)
  t755 = (v4770 * 0xbca)
  t756 = (v5148 + v5143)
  t757 = (extract<31:0>(v5164) & 0xff)
  t758 = extract<63:56>(v5174)
  t759 = extract<55:48>(v5174)
  t760 = extract<47:40>(v5174)
  t761 = extract<39:32>(v5174)
  t762 = extract<31:24>(v5173)
  t763 = extract<23:16>(v5173)
  t764 = extract<15:8>(v5173)
  t765 = (v5173 * 0x8c5)
  t766 = (v5192 + v5153)
  t767 = (v4785 >> 0xc)
  t768 = (v4726 >> 0xc)
  t769 = (v5214 + v5206)
  t770 = (v5222 + v5197)
  t771 = extract<63:56>(v4932)
  t772 = extract<55:48>(v4932)
  t773 = extract<47:40>(v4932)
  t774 = extract<39:32>(v4932)
  t775 = extract<31:24>(v4931)
  t776 = extract<23:16>(v4931)
  t777 = extract<15:8>(v4931)
  t778 = (v4931 >> 0xf)
  t779 = (v4811 - v4921)
  t780 = (v4931 - v4921)
  t781 = ((extract<31:0>(v5278) + v5231) + zext<?>(v5282))
  t782 = extract<63:56>(v5289)
  t783 = extract<55:48>(v5289)
  t784 = extract<47:40>(v5289)
  t785 = extract<39:32>(v5289)
  t786 = extract<31:24>(v5288)
  t787 = extract<23:16>(v5288)
  t788 = extract<15:8>(v5288)
  t789 = (v5288 << 0x9)
  t790 = (v5312 | v5255)
  t791 = (v4931 >> 0xe)
  t792 = (v5288 << 0xa)
  t793 = (v5338 | v5330)
  t794 = (v5320 & 0x7fff)
  t795 = (extract<15:0>(v5042) - extract<15:0>(v5034))
  t796 = (v5016 >> 0xe)
  t797 = extract<31:0>((v5392 + v5437))
  t798 = extract<63:56>(v5440)
  t799 = extract<55:48>(v5440)
  t800 = extract<47:40>(v5440)
  t801 = extract<39:32>(v5440)
  t802 = extract<31:24>((v5392 + v5437))
  t803 = extract<23:16>((v5392 + v5437))
  t804 = extract<15:8>((v5392 + v5437))
  t805 = (v5320 + v5320)
  t806 = (v5453 | v5429)
  t807 = (v5462 & 0x6875)
  t808 = (0x743a + v5439)
  t809 = (v5480 - extract<31:0>(v5427))
  t810 = (v5491 - v5470)
  t811 = (v5500 << 0xf)
  t812 = (v5511 | v5042)
  t813 = extract<31:24>(v5519)
  t814 = extract<23:16>(v5519)
  t815 = extract<15:8>(v5519)
  t816 = (v5288 >> 0x6)
  t817 = (v5288 >> 0x5)
  t818 = (v5480 & 0x7fff)
  t819 = (v5500 & 0x7fff)
  t820 = extract<31:24>(v5609)
  t821 = extract<23:16>(v5609)
  t822 = extract<15:8>(v5609)
  t823 = (v5601 - 0x743a)
  t824 = (extract<31:0>((v5392 + v5437)) & 0x7fff)
  t825 = (v5402 >> 0xe)
  t826 = extract<31:0>((v5755 + v5755))
  t827 = (v5470 + extract<31:0>(v5427))
  t828 = -(v5781)
  t829 = (v5790 & 0x7fff)
  t830 = (extract<15:0>(v5609) - extract<15:0>(v5601))
  t831 = (((extract<7:0>(v5549) + ((((v5124 == 1) ? 0x1 : 0x0) & ((v5694 == 1) ? 0x1 : 0x0)) | ((v5681 == 1) ? 0x1 : 0x0))) - (((((~(v5817) & ~(v5821)) == 1) ? 0x1 : 0x0) | ((((~(v5421) & ~(v5425)) == 1) ? 0x1 : 0x0) & ((v5804 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5763) | extract<7:0>((v5755 + v5755))))) + 0x1)
  t832 = zext<?>(v5875)
  t833 = (v5876 << 0x1e)
  t834 = (v5519 & 0x3fffffff)
  t835 = (v5891 | v5879)
  t836 = extract<31:24>(v5899)
  t837 = extract<23:16>(v5899)
  t838 = extract<15:8>(v5899)
  t839 = extract<31:0>((0x14 + v5914))
  t840 = (v5916 & 0xffffff)
  t841 = (v5921 - v3499)
  t842 = (extract<31:0>(v5939) + zext<?>(v5931))
  t843 = (v5941 & 0xffffff)
  t844 = (v5966 - v3541)
  t845 = (extract<15:0>(v5982) + zext<?>(v5976))
  t846 = zext<?>(v6009)
  t847 = extract<63:56>(v6029)
  t848 = extract<55:48>(v6029)
  t849 = extract<47:40>(v6029)
  t850 = extract<39:32>(v6029)
  t851 = extract<31:24>(v6029)
  t852 = extract<23:16>(v6029)
  t853 = extract<15:8>(v6029)
  t854 = extract<63:56>(v6114)
  t855 = extract<55:48>(v6114)
  t856 = extract<47:40>(v6114)
  t857 = extract<39:32>(v6114)
  t858 = extract<31:24>(v6114)
  t859 = extract<23:16>(v6114)
  t860 = extract<15:8>(v6114)
  t861 = extract<31:0>((0x18 + v6813))
  t862 = (v6815 & 0xffffff)
  t863 = (v6820 - v3499)
  t864 = (extract<31:0>(v6836) + zext<?>(v6830))
  t865 = (v6838 & 0xffffff)
  t866 = (v6863 - v3541)
  t867 = (extract<15:0>(v6879) + zext<?>(v6873))
  t868 = zext<?>(v6889)
  t869 = extract<63:56>(v6909)
  t870 = extract<55:48>(v6909)
  t871 = extract<47:40>(v6909)
  t872 = extract<39:32>(v6909)
  t873 = extract<31:24>(v6909)
  t874 = extract<23:16>(v6909)
  t875 = extract<15:8>(v6909)
  t876 = extract<63:56>(v6966)
  t877 = extract<55:48>(v6966)
  t878 = extract<47:40>(v6966)
  t879 = extract<39:32>(v6966)
  t880 = extract<31:24>(v6966)
  t881 = extract<23:16>(v6966)
  t882 = extract<15:8>(v6966)
  t883 = (extract<31:0>(v8116) + 0x1c)
  t884 = (v8118 & 0xffffff)
  t885 = (v8129 - 0x1c)
  t886 = (extract<31:0>(v8154) + extract<31:0>(v8152))
  t887 = (v8156 & 0xffffff)
  t888 = (extract<31:0>(v8195) & extract<31:0>(v8152))
  t889 = (v8197 + extract<31:0>(v3632))
  t890 = extract<63:56>(v8321)
  t891 = extract<55:48>(v8321)
  t892 = extract<47:40>(v8321)
  t893 = extract<39:32>(v8321)
  t894 = extract<31:24>(v8321)
  t895 = extract<23:16>(v8321)
  t896 = extract<15:8>(v8321)
  t897 = extract<31:0>(v10144)
  t898 = extract<31:0>(v10215)
  t899 = extract<31:0>(v10282)
  t900 = extract<31:0>(v10426)
  t901 = (v10474 - v10481)
  t902 = extract<31:0>(v10517)
  t903 = extract<63:56>(v10868)
  t904 = extract<55:48>(v10868)
  t905 = extract<47:40>(v10868)
  t906 = extract<39:32>(v10868)
  t907 = extract<31:24>(v10868)
  t908 = extract<23:16>(v10868)
  t909 = extract<15:8>(v10868)
  t910 = extract<31:0>((0x1 + v10969))
  t911 = extract<63:56>(v11040)
  t912 = extract<55:48>(v11040)
  t913 = extract<47:40>(v11040)
  t914 = extract<39:32>(v11040)
  t915 = extract<31:24>(v11040)
  t916 = extract<23:16>(v11040)
  t917 = extract<15:8>(v11040)
  t918 = (extract<31:0>(v11072) & v10971)
  t919 = (extract<31:0>(v11113) - 0xff49c3b)
  t920 = (v11153 - v11160)
  t921 = (v11120 + 0xff49c3b)
  t922 = (v11205 | extract<31:0>(v11181))
  t923 = (v11167 - v11160)
  t924 = (v11174 - v11241)
  t925 = ((extract<31:0>(v11239) + v11216) + zext<?>(v11250))
  t926 = (v11205 + extract<31:0>(v11181))
  t927 = (v11174 - v10972)
  t928 = ((v11265 + extract<31:0>(v11203)) + zext<?>(v11276))
  t929 = (v11282 - v11256)
  t930 = extract<31:0>(v11401)
  t931 = extract<63:56>(v11422)
  t932 = extract<55:48>(v11422)
  t933 = extract<47:40>(v11422)
  t934 = extract<39:32>(v11422)
  t935 = extract<31:24>(v11422)
  t936 = extract<23:16>(v11422)
  t937 = extract<15:8>(v11422)
  t938 = extract<31:0>(v11734)
  t939 = (v11738 & 0xfff)
  t940 = (v11743 << 0x3)
  t941 = (v11759 & 0x1ff000)
  t942 = extract<31:0>((v11752 + (v11763 * 0x8)))
  t943 = extract<31:0>(v11775)
  t944 = (v11782 & 0xfff)
  t945 = (v11785 << 0x3)
  t946 = (v11801 >> 0x15)
  t947 = (v11804 & 0x7)
  t948 = (v11820 & 0xfffff000)
  t949 = extract<31:0>((v11794 + (v11824 * 0x8)))
  t950 = (v11812 | v11831)
  t951 = (v11831 & 0xfffff8)
  t952 = (v11770 - v11751)
  t953 = (v11834 + zext<?>(v11852))
  t954 = (v11858 & 0xffffff)
  t955 = extract<31:0>(v11895)
  t956 = (v11902 & 0xfff)
  t957 = (extract<31:0>(v11775) >> 0x15)
  t958 = (v11913 & 0x7)
  t959 = (extract<31:0>(v11895) & 0x1000)
  t960 = (v11793 - v11842)
  t961 = (v11885 - v11842)
  t962 = extract<31:0>((v11922 + (v11906 * 0x8)))
  t963 = extract<31:0>((v11963 + (v11930 * 0x8)))
  t964 = ((extract<31:0>(v11952) + v11965) + zext<?>(v11956))
  t965 = extract<63:56>(v12072)
  t966 = extract<55:48>(v12072)
  t967 = extract<47:40>(v12072)
  t968 = extract<39:32>(v12072)
  t969 = extract<31:24>(v12072)
  t970 = extract<23:16>(v12072)
  t971 = extract<15:8>(v12072)
  t972 = extract<63:56>(v12107)
  t973 = extract<55:48>(v12107)
  t974 = extract<47:40>(v12107)
  t975 = extract<39:32>(v12107)
  t976 = extract<31:24>(v12107)
  t977 = extract<23:16>(v12107)
  t978 = extract<15:8>(v12107)
  t979 = extract<63:56>(v12139)
  t980 = extract<55:48>(v12139)
  t981 = extract<47:40>(v12139)
  t982 = extract<39:32>(v12139)
  t983 = extract<31:24>(v12139)
  t984 = extract<23:16>(v12139)
  t985 = extract<15:8>(v12139)
  t986 = extract<63:56>(v12343)
  t987 = extract<55:48>(v12343)
  t988 = extract<47:40>(v12343)
  t989 = extract<39:32>(v12343)
  t990 = extract<31:24>(v12343)
  t991 = extract<23:16>(v12343)
  t992 = extract<15:8>(v12343)
  t993 = extract<63:56>(v13638)
  t994 = extract<55:48>(v13638)
  t995 = extract<47:40>(v13638)
  t996 = extract<39:32>(v13638)
  t997 = extract<31:24>(v13638)
  t998 = extract<23:16>(v13638)
  t999 = extract<15:8>(v13638)
  t1000 = (v4792 + v4742)
  t1001 = (v13887 + v4811)
  t1002 = (v13935 & 0x4e4f78)
  t1003 = (v14134 + v14134)
  t1004 = (v13935 + 0xffce4f78)
  t1005 = (v14167 - v14142)
  t1006 = (v13935 & 0xffffff)
  t1007 = extract<31:24>(v14400)
  t1008 = extract<23:16>(v14400)
  t1009 = extract<15:8>(v14400)
  t1010 = extract<63:56>(v14448)
  t1011 = extract<55:48>(v14448)
  t1012 = extract<47:40>(v14448)
  t1013 = extract<39:32>(v14448)
  t1014 = extract<31:24>(v14447)
  t1015 = extract<23:16>(v14447)
  t1016 = extract<15:8>(v14447)
  t1017 = (v14167 & 0xffffff)
  t1018 = extract<31:24>(v14466)
  t1019 = extract<23:16>(v14466)
  t1020 = extract<15:8>(v14466)
  t1021 = extract<7:0>(v14466)
  t1022 = (v14178 & 0xffffff)
  t1023 = extract<63:56>(v14482)
  t1024 = extract<55:48>(v14482)
  t1025 = extract<47:40>(v14482)
  t1026 = extract<39:32>(v14482)
  t1027 = extract<31:24>(v14481)
  t1028 = extract<23:16>(v14481)
  t1029 = extract<15:8>(v14481)
  t1030 = (v5288 & 0xff)
  t1031 = (v14400 - v4931)
  t1032 = (v15035 + zext<?>(v15698))
  t1033 = (v4931 >> 0x17)
  t1034 = extract<31:0>((v15944 + (v15951 * 0x2)))
  t1035 = (v15953 & 0x1ff)
  t1036 = (v14447 >> 0x17)
  t1037 = extract<31:0>((v16073 + (v16062 * 0x2)))
  t1038 = (v16080 & 0xa3)
  t1039 = (v14466 - 0xce4f78)
  t1040 = (v15704 + zext<?>(v16095))
  t1041 = (v14466 - v14481)
  t1042 = (v16101 - (v16083 + zext<?>(v16114)))
  t1043 = (v16120 + 0x51)
  t1044 = extract<63:56>(v16179)
  t1045 = extract<55:48>(v16179)
  t1046 = extract<47:40>(v16179)
  t1047 = extract<39:32>(v16179)
  t1048 = extract<31:24>(v16179)
  t1049 = extract<23:16>(v16179)
  t1050 = extract<15:8>(v16179)
  t1051 = extract<63:56>(v16196)
  t1052 = extract<55:48>(v16196)
  t1053 = extract<47:40>(v16196)
  t1054 = extract<39:32>(v16196)
  t1055 = extract<31:24>(v16196)
  t1056 = extract<23:16>(v16196)
  t1057 = extract<15:8>(v16196)
  t1058 = (0x1e0 * v4718)
  t1059 = (0xd79 * v4718)
  t1060 = (v16287 << 0xc)
  t1061 = extract<31:0>((v16253 + v16281))
  t1062 = extract<63:56>(v16281)
  t1063 = extract<55:48>(v16281)
  t1064 = extract<47:40>(v16281)
  t1065 = extract<39:32>(v16281)
  t1066 = extract<31:24>(v16280)
  t1067 = extract<23:16>(v16280)
  t1068 = extract<15:8>(v16280)
  t1069 = (v16302 + v16294)
  t1070 = (0x1e0 * v4770)
  t1071 = (v16327 << 0xc)
  t1072 = (v16334 + v16318)
  t1073 = (v16294 + v16280)
  t1074 = (v16459 + v16334)
  t1075 = (0xf0b37495 & v16470)
  t1076 = (v16570 + v16570)
  t1077 = (v16356 - v16578)
  t1078 = (v4718 * 0x34aa8215)
  t1079 = (0xd79 * v4770)
  t1080 = (0x1e0 * v5173)
  t1081 = (v16707 + v16693)
  t1082 = (v16712 + v16700)
  t1083 = (v16287 >> 0xc)
  t1084 = (v16730 + v16721)
  t1085 = (v16327 >> 0xc)
  t1086 = (v16747 + v16738)
  t1087 = (v16356 & 0xffffff)
  t1088 = extract<31:24>(v16795)
  t1089 = extract<23:16>(v16795)
  t1090 = extract<15:8>(v16795)
  t1091 = (v16459 & 0xffffff)
  t1092 = (v16470 & 0xffffff)
  t1093 = (v16589 & 0xffffff)
  t1094 = extract<63:56>(v16854)
  t1095 = extract<55:48>(v16854)
  t1096 = extract<47:40>(v16854)
  t1097 = extract<39:32>(v16854)
  t1098 = extract<31:24>(v16853)
  t1099 = extract<23:16>(v16853)
  t1100 = extract<15:8>(v16853)
  t1101 = (v16280 - v16810)
  t1102 = (v16845 - v16810)
  t1103 = ((extract<31:0>(v16903) + v16755) + zext<?>(v16907))
  t1104 = (0xff & v16913)
  t1105 = extract<63:56>(v16925)
  t1106 = extract<55:48>(v16925)
  t1107 = extract<47:40>(v16925)
  t1108 = extract<39:32>(v16925)
  t1109 = extract<31:24>(v16924)
  t1110 = extract<23:16>(v16924)
  t1111 = extract<15:8>(v16924)
  t1112 = (v16924 + 0xf1547cf0)
  t1113 = (0xb37495 - v16795)
  t1114 = extract<31:0>(v17104)
  t1115 = (v16977 + extract<31:0>(v17104))
  t1116 = (v17113 & 0xffffff)
  t1117 = extract<31:24>(v17274)
  t1118 = extract<23:16>(v17274)
  t1119 = extract<15:8>(v17274)
  t1120 = (v16853 - v16795)
  t1121 = extract<31:0>(v17306)
  t1122 = (v16845 >> 0x17)
  t1123 = extract<31:0>((v17316 + (v16914 * 0x2)))
  t1124 = (v17323 & 0x1ff)
  t1125 = (v17374 & 0xe2a8f9e1)
  t1126 = (v17416 + extract<31:0>(v17306))
  t1127 = extract<31:24>(v17460)
  t1128 = extract<23:16>(v17460)
  t1129 = extract<15:8>(v17460)
  t1130 = (v17113 - v17460)
  t1131 = (0xffffff & v17476)
  t1132 = extract<31:24>(v17485)
  t1133 = extract<23:16>(v17485)
  t1134 = extract<15:8>(v17485)
  t1135 = extract<63:56>(v17507)
  t1136 = extract<55:48>(v17507)
  t1137 = extract<47:40>(v17507)
  t1138 = extract<39:32>(v17507)
  t1139 = extract<31:24>(v17507)
  t1140 = extract<23:16>(v17507)
  t1141 = extract<15:8>(v17507)
  t1142 = (v16924 + v18368)
  t1143 = (extract<31:0>(v18380) & v18368)
  t1144 = (0x547cf0 - v17274)
  t1145 = (extract<31:0>(v18409) | v18382)
  t1146 = (v17485 - v17274)
  t1147 = extract<63:56>(v18497)
  t1148 = extract<55:48>(v18497)
  t1149 = extract<47:40>(v18497)
  t1150 = extract<39:32>(v18497)
  t1151 = extract<31:24>(v18497)
  t1152 = extract<23:16>(v18497)
  t1153 = extract<15:8>(v18497)
  t1154 = extract<63:56>(v18510)
  t1155 = extract<55:48>(v18510)
  t1156 = extract<47:40>(v18510)
  t1157 = extract<39:32>(v18510)
  t1158 = extract<31:24>(v18510)
  t1159 = extract<23:16>(v18510)
  t1160 = extract<15:8>(v18510)
  t1161 = extract<63:56>(v18523)
  t1162 = extract<55:48>(v18523)
  t1163 = extract<47:40>(v18523)
  t1164 = extract<39:32>(v18523)
  t1165 = extract<31:24>(v18523)
  t1166 = extract<23:16>(v18523)
  t1167 = extract<15:8>(v18523)
  t1168 = extract<63:56>(v18549)
  t1169 = extract<55:48>(v18549)
  t1170 = extract<47:40>(v18549)
  t1171 = extract<39:32>(v18549)
  t1172 = extract<31:24>(v18549)
  t1173 = extract<23:16>(v18549)
  t1174 = extract<15:8>(v18549)
  t1175 = extract<63:56>(v18562)
  t1176 = extract<55:48>(v18562)
  t1177 = extract<47:40>(v18562)
  t1178 = extract<39:32>(v18562)
  t1179 = extract<31:24>(v18562)
  t1180 = extract<23:16>(v18562)
  t1181 = extract<15:8>(v18562)
  t1182 = extract<63:56>(v18575)
  t1183 = extract<55:48>(v18575)
  t1184 = extract<47:40>(v18575)
  t1185 = extract<39:32>(v18575)
  t1186 = extract<31:24>(v18575)
  t1187 = extract<23:16>(v18575)
  t1188 = extract<15:8>(v18575)
  t1189 = extract<63:56>(v18601)
  t1190 = extract<55:48>(v18601)
  t1191 = extract<47:40>(v18601)
  t1192 = extract<39:32>(v18601)
  t1193 = extract<31:24>(v18601)
  t1194 = extract<23:16>(v18601)
  t1195 = extract<15:8>(v18601)
  t1196 = extract<63:56>(v18614)
  t1197 = extract<55:48>(v18614)
  t1198 = extract<47:40>(v18614)
  t1199 = extract<39:32>(v18614)
  t1200 = extract<31:24>(v18614)
  t1201 = extract<23:16>(v18614)
  t1202 = extract<15:8>(v18614)
  t1203 = (extract<31:0>(v18646) & extract<31:0>(v17306))
  t1204 = (v18648 | extract<31:0>(v18629))
  t1205 = (0x73f1 + v18411)
  t1206 = (v18784 - v18656)
  t1207 = extract<63:56>(v19041)
  t1208 = extract<55:48>(v19041)
  t1209 = extract<47:40>(v19041)
  t1210 = extract<39:32>(v19041)
  t1211 = extract<31:24>(v19041)
  t1212 = extract<23:16>(v19041)
  t1213 = extract<15:8>(v19041)
  t1214 = extract<63:56>(v19623)
  t1215 = extract<55:48>(v19623)
  t1216 = extract<47:40>(v19623)
  t1217 = extract<39:32>(v19623)
  t1218 = extract<31:24>(v19623)
  t1219 = extract<23:16>(v19623)
  t1220 = extract<15:8>(v19623)
  t1221 = extract<63:56>(v19627)
  t1222 = extract<55:48>(v19627)
  t1223 = extract<47:40>(v19627)
  t1224 = extract<39:32>(v19627)
  t1225 = extract<31:24>(v19627)
  t1226 = extract<23:16>(v19627)
  t1227 = extract<15:8>(v19627)
  t1228 = extract<63:56>(v19643)
  t1229 = extract<55:48>(v19643)
  t1230 = extract<47:40>(v19643)
  t1231 = extract<39:32>(v19643)
  t1232 = extract<31:24>(v19643)
  t1233 = extract<23:16>(v19643)
  t1234 = extract<15:8>(v19643)
  t1235 = extract<63:56>(v19601)
  t1236 = extract<55:48>(v19601)
  t1237 = extract<47:40>(v19601)
  t1238 = extract<39:32>(v19601)
  t1239 = extract<31:24>(v19601)
  t1240 = extract<23:16>(v19601)
  t1241 = extract<15:8>(v19601)
  t1242 = extract<63:56>(v19635)
  t1243 = extract<55:48>(v19635)
  t1244 = extract<47:40>(v19635)
  t1245 = extract<39:32>(v19635)
  t1246 = extract<31:24>(v19635)
  t1247 = extract<23:16>(v19635)
  t1248 = extract<15:8>(v19635)
  t1249 = extract<7:0>(v19910)
  t1250 = (0x2 * extract<7:0>(v19910))
  t1251 = (0x3 * extract<7:0>(v19910))
  t1252 = (0x4 * extract<7:0>(v19910))
  t1253 = (0x5 * extract<7:0>(v19910))
  t1254 = (0x6 * extract<7:0>(v19910))
  t1255 = (0x7 * extract<7:0>(v19910))
  t1256 = (0x8 * extract<7:0>(v19910))
  t1257 = (0x9 * extract<7:0>(v19910))
  t1258 = (0xa * extract<7:0>(v19910))
  t1259 = (0xb * extract<7:0>(v19910))
  t1260 = (0xc * extract<7:0>(v19910))
  t1261 = (0xd * extract<7:0>(v19910))
  t1262 = (0xe * extract<7:0>(v19910))
  t1263 = (0xf * extract<7:0>(v19910))
  t1264 = (0x10 * extract<7:0>(v19910))
  t1265 = (0x11 * extract<7:0>(v19910))
  t1266 = (0x12 * extract<7:0>(v19910))
  t1267 = (0x13 * extract<7:0>(v19910))
  t1268 = (0x14 * extract<7:0>(v19910))
  t1269 = (0x15 * extract<7:0>(v19910))
  t1270 = (0x16 * extract<7:0>(v19910))
  t1271 = (0x17 * extract<7:0>(v19910))
  t1272 = (0x18 * extract<7:0>(v19910))
  t1273 = (0x19 * extract<7:0>(v19910))
  t1274 = (0x1a * extract<7:0>(v19910))
  t1275 = (0x1b * extract<7:0>(v19910))
  t1276 = (0x1c * extract<7:0>(v19910))
  t1277 = (0x1d * extract<7:0>(v19910))
  t1278 = (0x1e * extract<7:0>(v19910))
  t1279 = (0x1f * extract<7:0>(v19910))
  t1280 = (0x20 * extract<7:0>(v19910))
  t1281 = (0x21 * extract<7:0>(v19910))
  t1282 = (0x22 * extract<7:0>(v19910))
  t1283 = (0x23 * extract<7:0>(v19910))
  t1284 = (0x24 * extract<7:0>(v19910))
  t1285 = (0x25 * extract<7:0>(v19910))
  t1286 = (0x26 * extract<7:0>(v19910))
  t1287 = (0x27 * extract<7:0>(v19910))
  t1288 = (0x28 * extract<7:0>(v19910))
  t1289 = (0x29 * extract<7:0>(v19910))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809fb7e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18099f8d6: mov rbp, rsp
    rbp = v2809;

    // 0x18099f8e0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18099f8eb: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18099f8f7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18099f903: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18099f90f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18099f91b: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x18099f95d: mov r9, rsi
    r9 = v2954;

    // 0x18099f967: mov rcx, rdx
    rcx = v2958;

    // 0x18099f96a: mov r10, rdx
    r10 = v2958;

    // 0x18099f97d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18099f989: imul rdx, rsi
    rdx = v2974;

    // 0x18099f9a8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18099f9b7: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18099f9bf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18099f9ce: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18099f9da: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18099f9e6: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18099fa04: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18099fa13: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x18099fa4e: mov rcx, r10
    rcx = v2962;

    // 0x18099fa61: imul rdx, r9
    rdx = v3173;

    // 0x18099fa83: mov rcx, r10
    rcx = v2962;

    // 0x18099fa96: imul rdx, r9
    rdx = v3218;

    // 0x18099faae: mov rcx, r10
    rcx = v2962;

    // 0x18099fac1: imul rdx, r9
    rdx = v3270;

    // 0x18099fad9: mov rcx, r10
    rcx = v2962;

    // 0x18099faec: imul rdx, r9
    rdx = v3322;

    // 0x18099fb07: mov rcx, r10
    rcx = v2962;

    // 0x18099fb1a: imul rdx, r9
    rdx = v3374;

    // 0x18099fb32: mov r15, r11
    r15 = v2896;

    // 0x18099fb5e: imul rax, rsi
    rax = t1;

    // 0x18099fb6c: imul rsi, rcx
    rsi = t2;

    // 0x18099fb70: add rsi, r10
    rsi = t3;

    // 0x18099fb73: imul rsi, r9
    rsi = v3471;

    // 0x18099fb80: mov ecx, eax
    rcx = t4;

    // 0x18099fb82: and ecx, ebx
    rcx = t5;

    // 0x18099fb84: mov edx, ecx
    rdx = t5;

    // 0x18099fb89: lea esi, [rax + 8]
    rsi = t6;

    // 0x18099fb8c: and esi, ebx
    rsi = t7;

    // 0x18099fb8e: mov rcx, rax
    rcx = v3461;

    // 0x18099fb91: mov r14, rax
    r14 = v3461;

    // 0x18099fb94: shr rcx, 0x18
    rcx = t8;

    // 0x18099fb98: mov eax, ecx
    rax = t9;

    // 0x18099fb9a: and eax, ebx
    rax = t10;

    // 0x18099fba1: mov ebx, eax
    rbx = t10;

    // 0x18099fbab: mov eax, ecx
    rax = t11;

    // 0x18099fbad: mov r11, rcx
    r11 = v3531;

    // 0x18099fbb4: adc eax, 0
    rax = t12;

    // 0x18099fbb7: mov ecx, eax
    rcx = t12;

    // 0x18099fbb9: shl rax, 0x18
    rax = t13;

    // 0x18099fbbd: or rsi, rax
    rsi = t14;

    // 0x18099fbc0: and ecx, edi
    rcx = t15;

    // 0x18099fbc2: mov rdx, r14
    rdx = v3529;

    // 0x18099fbc5: mov r13, r14
    r13 = v3529;

    // 0x18099fbcc: shr rdx, 0x30
    rdx = t16;

    // 0x18099fbd2: mov eax, edx
    rax = t17;

    // 0x18099fbd4: mov rbx, rdx
    rbx = v3632;

    // 0x18099fbdb: adc ax, 0
    rax = t18;

    // 0x18099fbdf: movzx eax, ax
    rax = t19;

    // 0x18099fbe2: shl rax, 0x30
    rax = t20;

    // 0x18099fbf0: mov rdx, rsi
    rdx = v3602;

    // 0x18099fbf3: and rdx, rcx
    rdx = t21;

    // 0x18099fbf6: mov rsi, rcx
    rsi = v3682;

    // 0x18099fbf9: or rdx, rax
    rdx = t22;

    // 0x18099fc03: mov rax, r10
    rax = v2962;

    // 0x18099fc06: mov r14, r10
    r14 = v2962;

    // 0x18099fc09: sub rax, rdx
    rax = t23;

    // 0x18099fc0c: mov r10, r9
    r10 = v2956;

    // 0x18099fc16: imul rax, r9
    rax = v3717;

    // 0x18099fc2e: lea r9d, [r13 + 0xc]
    r9 = t24;

    // 0x18099fc32: and r9d, edi
    r9 = t25;

    // 0x18099fc3b: setb al
    rax = t26;

    // 0x18099fc3e: lea ecx, [rax + r11]
    rcx = t27;

    // 0x18099fc42: mov rdx, rcx
    rdx = v3806;

    // 0x18099fc45: shl rdx, 0x18
    rdx = t28;

    // 0x18099fc49: or r9, rdx
    r9 = t29;

    // 0x18099fc54: sete dl
    rdx = t30;

    // 0x18099fc57: and edx, eax
    rdx = t31;

    // 0x18099fc59: add edx, ebx
    rdx = t32;

    // 0x18099fc5b: shl rdx, 0x30
    rdx = t33;

    // 0x18099fc5f: and r9, rsi
    r9 = t34;

    // 0x18099fc62: or r9, rdx
    r9 = t35;

    // 0x18099fc65: mov rsi, r9
    rsi = v3871;

    // 0x18099fc6f: mov rdx, r8
    rdx = v3195;

    // 0x18099fc74: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3139;

    // 0x18099fc81: mov r9, r8
    r9 = v3195;

    // 0x18099fc91: sub r14, rsi
    r14 = t36;

    // 0x18099fc94: imul r14, r10
    r14 = v3937;

    // 0x18099fca4: mov r14, rdi
    r14 = v3895;

    // 0x18099fd82: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3139;

    // 0x18099fd90: mov r11, qword ptr [rbp - 0x130]
    r11 = v3195;

    // 0x18099fe32: mov r8, qword ptr [rbp - 0x38]
    r8 = v3529;

    // 0x18099fe36: lea eax, [r8 + 0x10]
    rax = t37;

    // 0x18099fe3f: and eax, esi
    rax = t38;

    // 0x18099fe44: mov rdx, rax
    rdx = v4587;

    // 0x18099fe47: mov rax, qword ptr [rbp - 8]
    rax = v3531;

    // 0x18099fe4b: adc eax, 0
    rax = t39;

    // 0x18099fe4e: mov ecx, eax
    rcx = t39;

    // 0x18099fe50: shl rax, 0x18
    rax = t40;

    // 0x18099fe54: or rdx, rax
    rdx = t41;

    // 0x18099fe57: and ecx, esi
    rcx = t42;

    // 0x18099fe5f: mov rax, qword ptr [rbp - 0x78]
    rax = v3632;

    // 0x18099fe63: adc ax, 0
    rax = t43;

    // 0x18099fe71: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3230;

    // 0x18099fe78: movzx eax, ax
    rax = t44;

    // 0x18099fe7b: shl rax, 0x30
    rax = t45;

    // 0x18099fe89: and rdx, rcx
    rdx = t46;

    // 0x18099fe8c: or rdx, rax
    rdx = t47;

    // 0x18099fe8f: mov r10, rdx
    r10 = v4683;

    // 0x18099fe99: mov rcx, r8
    rcx = v4579;

    // 0x18099fe9c: mov eax, ecx
    rax = t48;

    // 0x18099fe9e: shr eax, 2
    rax = t49;

    // 0x18099fea7: and eax, r8d
    rax = t50;

    // 0x18099feaa: imul esi, eax, 0xbca
    rsi = t51;

    // 0x18099feb0: mov edx, eax
    rdx = t50;

    // 0x18099feb8: mov eax, esi
    rax = t51;

    // 0x18099feba: shl eax, 0xc
    rax = t52;

    // 0x18099febd: mov ebx, eax
    rbx = t52;

    // 0x18099fec5: mov eax, ecx
    rax = t53;

    // 0x18099fec7: shr eax, 0xe
    rax = t54;

    // 0x18099feca: and eax, r8d
    rax = t55;

    // 0x18099fed0: imul ecx, eax, 0x8c5
    rcx = t56;

    // 0x18099fed6: mov r8d, ecx
    r8 = t56;

    // 0x18099fed9: shl r8d, 0xc
    r8 = t57;

    // 0x18099fee4: imul eax, edx, 0x8c5
    rax = t58;

    // 0x18099fef1: lea r9d, [r8 + rax]
    r9 = t59;

    // 0x18099fef5: mov r14d, r9d
    r14 = t59;

    // 0x18099fef8: add r9d, ebx
    r9 = t60;

    // 0x18099ff02: mov rax, rdi
    rax = v4661;

    // 0x18099ff0a: lea r8d, [rax + r9]
    r8 = t60;

    // 0x18099ff0e: mov r12, rax
    r12 = v4852;

    // 0x18099ff18: mov edx, r8d
    rdx = t60;

    // 0x18099ff1b: sub r8d, edi
    r8 = t60;

    // 0x18099ff25: sub rax, r10
    rax = t61;

    // 0x18099ff28: imul rax, qword ptr [rbp - 0xa0]
    rax = v4896;

    // 0x18099ff3c: and r14d, edi
    r14 = t62;

    // 0x18099ff3f: mov eax, r9d
    rax = t60;

    // 0x18099ff42: and eax, edi
    rax = t63;

    // 0x18099ff44: mov edi, r9d
    rdi = t60;

    // 0x18099ff4c: and edi, ebx
    rdi = t64;

    // 0x18099ff4e: and edx, ebx
    rdx = t65;

    // 0x18099ff50: mov r9d, r8d
    r9 = t60;

    // 0x18099ff53: and r9d, 0xc89
    r9 = t66;

    // 0x18099ff5a: add r9d, r9d
    r9 = t67;

    // 0x18099ff5d: neg r9d
    r9 = t68;

    // 0x18099ff60: add r9d, r8d
    r9 = t69;

    // 0x18099ff63: add r9d, 0x4c89
    r9 = t70;

    // 0x18099ff6a: mov ebx, r8d
    rbx = t60;

    // 0x18099ff73: lea r15d, [r8 + r11]
    r15 = t71;

    // 0x18099ff77: mov r10d, r8d
    r10 = t60;

    // 0x18099ff80: and r10d, r8d
    r10 = t72;

    // 0x18099ff89: and ebx, r8d
    rbx = t73;

    // 0x18099ff8c: and r15d, r8d
    r15 = t74;

    // 0x18099ff8f: and r9d, r8d
    r9 = t75;

    // 0x18099ffc3: setb dl
    rdx = t76;

    // 0x18099ffca: imul edx, dword ptr [rbp - 0x120], 0xf88
    rdx = t77;

    // 0x18099ffd4: imul edi, dword ptr [rbp - 0x1c], 0xbca
    rdi = t78;

    // 0x18099ffdb: add edi, edx
    rdi = t79;

    // 0x18099ffdd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3529;

    // 0x18099ffe1: shr rdx, 0x1a
    rdx = t80;

    // 0x18099ffeb: and edx, r8d
    rdx = t81;

    // 0x18099fff5: imul edx, edx, 0x8c5
    rdx = t82;

    // 0x18099fffb: add edx, edi
    rdx = t83;

    // 0x18099fffd: shr ecx, 0xc
    rcx = t84;

    // 0x1809a0000: shr esi, 0xc
    rsi = t85;

    // 0x1809a0003: add esi, ecx
    rsi = t86;

    // 0x1809a0005: add esi, edx
    rsi = t87;

    // 0x1809a0007: mov rcx, rax
    rcx = v4932;

    // 0x1809a0011: mov edx, ecx
    rdx = t63;

    // 0x1809a0013: shr edx, 0xf
    rdx = t88;

    // 0x1809a001f: seta al
    rax = t89;

    // 0x1809a0025: adc eax, esi
    rax = t90;

    // 0x1809a0027: mov r9d, eax
    r9 = t90;

    // 0x1809a002a: mov rsi, rax
    rsi = v5289;

    // 0x1809a0034: shl r9d, 9
    r9 = t91;

    // 0x1809a0038: or r9d, edx
    r9 = t92;

    // 0x1809a003b: mov eax, ecx
    rax = t63;

    // 0x1809a003d: shr eax, 0xe
    rax = t93;

    // 0x1809a0040: shl esi, 0xa
    rsi = t94;

    // 0x1809a0043: or esi, eax
    rsi = t95;

    // 0x1809a0045: mov rax, qword ptr [rbp - 0xa8]
    rax = v4852;

    // 0x1809a0051: lea r11d, [r9 + r13]
    r11 = t92;

    // 0x1809a005a: and r9d, ecx
    r9 = t96;

    // 0x1809a0060: mov eax, r11d
    rax = t92;

    // 0x1809a0063: sub eax, esi
    rax = t92;

    // 0x1809a0065: mov ebx, eax
    rbx = t92;

    // 0x1809a0067: and ebx, ecx
    rbx = t97;

    // 0x1809a006c: mov edx, dword ptr [rbp - 0xd0]
    rdx = t75;

    // 0x1809a0076: seta r8b
    r8 = t98;

    // 0x1809a007a: shr r10d, 0xe
    r10 = t99;

    // 0x1809a007e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5130;

    // 0x1809a0082: lea edi, [rax + rcx]
    rdi = t100;

    // 0x1809a008c: add eax, eax
    rax = t101;

    // 0x1809a008e: or eax, r10d
    rax = t102;

    // 0x1809a0091: and eax, 0x6875
    rax = t103;

    // 0x1809a009b: add ecx, edi
    rcx = t104;

    // 0x1809a009d: mov r14d, ecx
    r14 = t104;

    // 0x1809a00a0: sub ecx, r8d
    rcx = t105;

    // 0x1809a00a3: sub ecx, eax
    rcx = t106;

    // 0x1809a00a5: mov edi, ecx
    rdi = t106;

    // 0x1809a00a7: shl ecx, 0xf
    rcx = t107;

    // 0x1809a00aa: or ecx, edx
    rcx = t108;

    // 0x1809a00b2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4852;

    // 0x1809a00bf: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5289;

    // 0x1809a00c6: mov r15d, edx
    r15 = t90;

    // 0x1809a00c9: shr r15d, 6
    r15 = t109;

    // 0x1809a00cd: add r15b, cl
    r15 = t110;

    // 0x1809a00d6: mov r10d, edx
    r10 = t90;

    // 0x1809a00d9: shr r10d, 5
    r10 = t111;

    // 0x1809a00e0: sub r15b, r10b
    r15 = t110;

    // 0x1809a00e8: and r14d, edx
    r14 = t112;

    // 0x1809a00eb: and edi, edx
    rdi = t113;

    // 0x1809a0107: and r11d, edx
    r11 = t114;

    // 0x1809a011a: add cl, r15b
    rcx = t115;

    // 0x1809a0125: setb dil
    rdi = t116;

    // 0x1809a0133: sete r10b
    r10 = t117;

    // 0x1809a0137: mov r9, qword ptr [rbp - 0x28]
    r9 = v5130;

    // 0x1809a013b: and r9b, r10b
    r9 = t118;

    // 0x1809a013e: or r9b, dil
    r9 = t119;

    // 0x1809a0145: seta dil
    rdi = t120;

    // 0x1809a015b: sub cl, r12b
    rcx = t115;

    // 0x1809a015e: shr ebx, 0xe
    rbx = t121;

    // 0x1809a0161: lea esi, [rcx + rcx]
    rsi = t122;

    // 0x1809a0164: or bl, sil
    rbx = t123;

    // 0x1809a0167: add eax, r8d
    rax = t124;

    // 0x1809a016a: neg eax
    rax = t125;

    // 0x1809a0171: sete al
    rax = t126;

    // 0x1809a0174: and r8b, al
    r8 = t127;

    // 0x1809a0189: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3282;

    // 0x1809a019a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3334;

    // 0x1809a01a4: seta al
    rax = t128;

    // 0x1809a01a7: or al, r8b
    rax = t129;

    // 0x1809a01aa: add al, bl
    rax = t130;

    // 0x1809a01ac: add cl, r9b
    rcx = t131;

    // 0x1809a01af: sub cl, al
    rcx = t132;

    // 0x1809a01b1: inc cl
    rcx = t133;

    // 0x1809a01b3: movzx eax, cl
    rax = t134;

    // 0x1809a01b6: shl eax, 0x1e
    rax = t135;

    // 0x1809a01be: mov edi, dword ptr [rbp - 0xd0]
    rdi = t108;

    // 0x1809a01c4: and edi, ecx
    rdi = t136;

    // 0x1809a01c6: or edi, eax
    rdi = t137;

    // 0x1809a01ce: mov r11, qword ptr [rbp - 0x38]
    r11 = v3529;

    // 0x1809a01d2: lea eax, [r11 + 0x14]
    rax = t138;

    // 0x1809a01db: and eax, edi
    rax = t139;

    // 0x1809a01e0: mov r8, rax
    r8 = v5922;

    // 0x1809a01e3: mov rax, qword ptr [rbp - 8]
    rax = v3531;

    // 0x1809a01e7: adc eax, 0
    rax = t140;

    // 0x1809a01ea: mov ecx, eax
    rcx = t140;

    // 0x1809a01ec: shl rax, 0x18
    rax = t141;

    // 0x1809a01f0: or r8, rax
    r8 = t142;

    // 0x1809a01f3: and ecx, edi
    rcx = t143;

    // 0x1809a01fb: mov rax, qword ptr [rbp - 0x78]
    rax = v3632;

    // 0x1809a01ff: adc ax, 0
    rax = t144;

    // 0x1809a020d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3386;

    // 0x1809a0218: movzx eax, ax
    rax = t145;

    // 0x1809a021b: shl rax, 0x30
    rax = t146;

    // 0x1809a0229: and r8, rcx
    r8 = t147;

    // 0x1809a022c: or r8, rax
    r8 = t148;

    // 0x1809a023f: mov rdi, rdx
    rdi = v5827;

    // 0x1809a0242: mov r9, rsi
    r9 = v5833;

    // 0x1809a024b: mov r14, r10
    r14 = v6049;

    // 0x1809a0262: sub rdx, r8
    rdx = t149;

    // 0x1809a0265: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6106;

    // 0x1809a0276: mov r15, rdi
    r15 = v6058;

    // 0x1809a02ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3429;

    // 0x1809a02d2: mov r14, qword ptr [rbp - 0x40]
    r14 = v3479;

    // 0x1809a0353: mov rax, qword ptr [rbp - 0x70]
    rax = v6058;

    // 0x1809a035c: mov r12, qword ptr [rbp - 0x28]
    r12 = v5833;

    // 0x1809a0364: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6049;

    // 0x1809a0422: mov rax, qword ptr [rbp - 0x38]
    rax = v3529;

    // 0x1809a0426: lea edx, [rax + 0x18]
    rdx = t150;

    // 0x1809a042e: and edx, esi
    rdx = t151;

    // 0x1809a0433: mov rax, qword ptr [rbp - 8]
    rax = v3531;

    // 0x1809a0437: adc eax, 0
    rax = t152;

    // 0x1809a043a: mov ecx, eax
    rcx = t152;

    // 0x1809a043c: shl rax, 0x18
    rax = t153;

    // 0x1809a0440: or rdx, rax
    rdx = t154;

    // 0x1809a0443: and ecx, esi
    rcx = t155;

    // 0x1809a044b: mov rax, qword ptr [rbp - 0x78]
    rax = v3632;

    // 0x1809a044f: adc ax, 0
    rax = t156;

    // 0x1809a0453: movzx eax, ax
    rax = t157;

    // 0x1809a0456: shl rax, 0x30
    rax = t158;

    // 0x1809a0464: and rdx, rcx
    rdx = t159;

    // 0x1809a0467: or rdx, rax
    rdx = t160;

    // 0x1809a0474: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2896;

    // 0x1809a0485: sub rax, rdx
    rax = t161;

    // 0x1809a0488: mov rbx, rdx
    rbx = v6909;

    // 0x1809a049c: add rdx, rax
    rdx = t162;

    // 0x1809a049f: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6958;

    // 0x1809a04a7: mov r14, rdx
    r14 = v6966;

    // 0x1809a04c3: mov r10, rdx
    r10 = v7000;

    // 0x1809a04ca: mov rax, qword ptr [rbp - 0x98]
    rax = v3695;

    // 0x1809a04d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3738;

    // 0x1809a04db: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3089;

    // 0x1809a052c: mov r9, rdx
    r9 = v7125;

    // 0x1809a052f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5996;

    // 0x1809a053e: mov r12, rdx
    r12 = v7135;

    // 0x1809a054c: sub rdi, rbx
    rdi = t163;

    // 0x1809a054f: sub rdi, r14
    rdi = t164;

    // 0x1809a05dd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3089;

    // 0x1809a061a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3871;

    // 0x1809a0621: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3945;

    // 0x1809a0644: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4683;

    // 0x1809a064b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4904;

    // 0x1809a0652: mov r8d, dword ptr [rbp - 0xd0]
    r8 = t137;

    // 0x1809a0677: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5996;

    // 0x1809a06e4: mov r9, rcx
    r9 = v7596;

    // 0x1809a06ed: mov rax, qword ptr [rbp - 0x58]
    rax = v7523;

    // 0x1809a075f: mov rax, qword ptr [rbp - 0x188]
    rax = v6029;

    // 0x1809a0766: mov r8, qword ptr [rbp - 0x180]
    r8 = v6114;

    // 0x1809a0782: sete r8b
    r8 = t165;

    // 0x1809a0799: mov rax, qword ptr [rbp - 0x148]
    rax = v6909;

    // 0x1809a07a0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6966;

    // 0x1809a07a7: lea rax, [rcx + rax]
    rax = t166;

    // 0x1809a07c5: mov r10, qword ptr [rbp - 0x168]
    r10 = v2896;

    // 0x1809a07dd: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2956;

    // 0x1809a07e9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7186;

    // 0x1809a07f3: mov rax, qword ptr [rbp - 0x38]
    rax = v3529;

    // 0x1809a07f7: add eax, 0x1c
    rax = t167;

    // 0x1809a07ff: and eax, ecx
    rax = t168;

    // 0x1809a0806: setb cl
    rcx = t169;

    // 0x1809a0809: mov rsi, qword ptr [rbp - 8]
    rsi = v3531;

    // 0x1809a080d: add esi, ecx
    rsi = t170;

    // 0x1809a080f: mov rdx, rsi
    rdx = v8157;

    // 0x1809a0812: shl rdx, 0x18
    rdx = t171;

    // 0x1809a0816: or rax, rdx
    rax = t172;

    // 0x1809a0821: sete dl
    rdx = t173;

    // 0x1809a0824: and edx, ecx
    rdx = t174;

    // 0x1809a0826: add edx, dword ptr [rbp - 0x78]
    rdx = t175;

    // 0x1809a0829: shl rdx, 0x30
    rdx = t176;

    // 0x1809a0837: and rax, rcx
    rax = t177;

    // 0x1809a083a: or rax, rdx
    rax = t178;

    // 0x1809a0844: mov rcx, r8
    rcx = v8237;

    // 0x1809a0847: sub rcx, rax
    rcx = t179;

    // 0x1809a084a: imul rcx, rdi
    rcx = v8241;

    // 0x1809a0869: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3035;

    // 0x1809a0870: sub r9, rdx
    r9 = t180;

    // 0x1809a0873: imul r9, rsi
    r9 = v8282;

    // 0x1809a087e: add r9, rdx
    r9 = t181;

    // 0x1809a0881: sub r9, rax
    r9 = t182;

    // 0x1809a0884: add rax, rcx
    rax = t183;

    // 0x1809a088b: sub r9, rcx
    r9 = t184;

    // 0x1809a088e: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3076;

    // 0x1809a0895: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3102;

    // 0x1809a089f: imul rcx, rsi
    rcx = v8352;

    // 0x1809a08b7: mov rsi, r10
    rsi = v8066;

    // 0x1809a08da: mov r10, qword ptr [rbp - 0x40]
    r10 = v7000;

    // 0x1809a08e2: add r14, rdx
    r14 = v8414;

    // 0x1809a08f9: mov rdx, r8
    rdx = v8237;

    // 0x1809a08fc: mov rcx, r8
    rcx = v8237;

    // 0x1809a090f: mov r11, qword ptr [rbp - 0x118]
    r11 = v2924;

    // 0x1809a0916: or r11, r10
    r11 = v8422;

    // 0x1809a091d: add r8, rax
    r8 = v8445;

    // 0x1809a0938: mov rcx, rdx
    rcx = v8453;

    // 0x1809a0967: mov r12, r13
    r12 = v8546;

    // 0x1809a096a: xor r12, r15
    r12 = v8550;

    // 0x1809a0971: mov rdx, r12
    rdx = v8561;

    // 0x1809a0983: mov rax, r12
    rax = v8561;

    // 0x1809a0995: add rdi, rbx
    rdi = v8516;

    // 0x1809a09a9: mov r15, r13
    r15 = v8546;

    // 0x1809a09ac: xor r15, rbx
    r15 = v8634;

    // 0x1809a09b3: mov rdx, r15
    rdx = v8645;

    // 0x1809a09ba: mov r11, r15
    r11 = v8645;

    // 0x1809a09d9: mov r15, r13
    r15 = v8546;

    // 0x1809a09dc: xor r15, rbx
    r15 = v8689;

    // 0x1809a09e3: mov rdx, r15
    rdx = v8700;

    // 0x1809a09ea: mov r12, r15
    r12 = v8700;

    // 0x1809a09f8: xor r12, r15
    r12 = v8700;

    // 0x1809a0a20: mov r15, r13
    r15 = v8546;

    // 0x1809a0a27: xor r15, rbx
    r15 = v8771;

    // 0x1809a0a2e: mov rdx, r15
    rdx = v8793;

    // 0x1809a0a35: mov r12, r15
    r12 = v8793;

    // 0x1809a0a8e: mov rdx, r13
    rdx = v8546;

    // 0x1809a0a91: xor rdx, r15
    rdx = v8912;

    // 0x1809a0a98: mov rax, rdx
    rax = v8923;

    // 0x1809a0a9f: mov r13, rdx
    r13 = v8923;

    // 0x1809a0aad: mov rax, qword ptr [rbp - 8]
    rax = v8321;

    // 0x1809a0ab5: xor r13, rdx
    r13 = v8923;

    // 0x1809a0add: mov rbx, rax
    rbx = v9011;

    // 0x1809a0af1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4852;

    // 0x1809a0af8: mov rax, r11
    rax = v9033;

    // 0x1809a0afb: xor rax, r9
    rax = v9031;

    // 0x1809a0b02: mov rdx, rax
    rdx = v9044;

    // 0x1809a0b09: mov r15, rax
    r15 = v9044;

    // 0x1809a0b24: mov r10, r11
    r10 = v9033;

    // 0x1809a0b27: mov r14, r11
    r14 = v9033;

    // 0x1809a0b2a: xor r10, rax
    r10 = v9084;

    // 0x1809a0b31: mov rdx, r10
    rdx = v9097;

    // 0x1809a0b38: mov r11, r10
    r11 = v9097;

    // 0x1809a0b7e: mov r9, r14
    r9 = v9088;

    // 0x1809a0b81: xor r9, rax
    r9 = v9187;

    // 0x1809a0b88: mov rdx, r9
    rdx = v9198;

    // 0x1809a0b8f: mov r11, r9
    r11 = v9198;

    // 0x1809a0b9a: shr r11, cl
    r11 = v9215;

    // 0x1809a0ba7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8488;

    // 0x1809a0be1: mov r8, r14
    r8 = v9088;

    // 0x1809a0be4: xor r8, rax
    r8 = v9317;

    // 0x1809a0beb: mov rdx, r8
    rdx = v9328;

    // 0x1809a0bf2: mov r10, r8
    r10 = v9328;

    // 0x1809a0c2e: mov r9, rcx
    r9 = v9420;

    // 0x1809a0c3b: mov r8, r14
    r8 = v9088;

    // 0x1809a0c3e: xor r8, rax
    r8 = v9424;

    // 0x1809a0c45: mov rdx, r8
    rdx = v9435;

    // 0x1809a0c4c: mov r10, r8
    r10 = v9435;

    // 0x1809a0c56: shr r10, cl
    r10 = v9452;

    // 0x1809a0c82: mov rax, r10
    rax = v9501;

    // 0x1809a0c85: sub rax, r12
    rax = v9519;

    // 0x1809a0ca3: mov r8, rcx
    r8 = v9470;

    // 0x1809a0ca6: mov r14, rcx
    r14 = v9470;

    // 0x1809a0ca9: xor r14, rbx
    r14 = v9543;

    // 0x1809a0cb0: mov rsi, r14
    rsi = v9556;

    // 0x1809a0cb7: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2896;

    // 0x1809a0cc6: mov r10, r14
    r10 = v9556;

    // 0x1809a0cd3: add r13, r12
    r13 = v9147;

    // 0x1809a0ce0: mov r15, r8
    r15 = v9545;

    // 0x1809a0ce3: mov r9, r8
    r9 = v9545;

    // 0x1809a0ce6: xor r15, rax
    r15 = v9616;

    // 0x1809a0ced: mov rsi, r15
    rsi = v9629;

    // 0x1809a0cf4: mov r8, r15
    r8 = v9629;

    // 0x1809a0d11: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2956;

    // 0x1809a0d2b: sub rsi, r13
    rsi = v9706;

    // 0x1809a0d2e: imul rsi, rax
    rsi = v9708;

    // 0x1809a0d32: mov r11, rsi
    r11 = v9716;

    // 0x1809a0d63: mov r10, r9
    r10 = v9620;

    // 0x1809a0d66: xor r10, rax
    r10 = v9775;

    // 0x1809a0d6d: mov rsi, r10
    rsi = v9786;

    // 0x1809a0d74: mov r15, r10
    r15 = v9786;

    // 0x1809a0db5: mov r10, r9
    r10 = v9620;

    // 0x1809a0dbf: xor r10, rax
    r10 = v9876;

    // 0x1809a0dc6: mov rsi, r10
    rsi = v9898;

    // 0x1809a0dcd: mov r15, r10
    r15 = v9898;

    // 0x1809a0dd7: shr r15, cl
    r15 = v9915;

    // 0x1809a0e0d: mov r10, r9
    r10 = v9620;

    // 0x1809a0e10: xor r10, rax
    r10 = v9988;

    // 0x1809a0e17: mov rsi, r10
    rsi = v9999;

    // 0x1809a0e1e: mov r9, r10
    r9 = v9999;

    // 0x1809a0e48: mov rax, r9
    rax = v10068;

    // 0x1809a0e4b: sub rax, r13
    rax = v10086;

    // 0x1809a0e6f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3063;

    // 0x1809a0e73: mov rax, rdi
    rax = v10127;

    // 0x1809a0e76: xor rax, r10
    rax = t185;

    // 0x1809a0e79: imul rax, r10
    rax = t186;

    // 0x1809a0e7d: mov rsi, rax
    rsi = v10138;

    // 0x1809a0e80: shr rsi, 0x3c
    rsi = t187;

    // 0x1809a0e84: mov r8, qword ptr [rbp - 0x168]
    r8 = v2896;

    // 0x1809a0e94: mov rbx, rax
    rbx = v10138;

    // 0x1809a0e99: shr rbx, cl
    rbx = t188;

    // 0x1809a0e9c: mov ecx, esi
    rcx = t189;

    // 0x1809a0e9e: shr rbx, cl
    rbx = t190;

    // 0x1809a0ea1: xor rbx, rax
    rbx = t191;

    // 0x1809a0eae: mov r14, rdi
    r14 = v10127;

    // 0x1809a0eb1: xor r14, rax
    r14 = t192;

    // 0x1809a0eb4: imul r14, rax
    r14 = t193;

    // 0x1809a0eb8: mov rsi, r14
    rsi = v10209;

    // 0x1809a0ebb: shr rsi, 0x3c
    rsi = t194;

    // 0x1809a0ebf: mov r15, r14
    r15 = v10209;

    // 0x1809a0ec4: shr r15, cl
    r15 = t195;

    // 0x1809a0ec7: mov ecx, esi
    rcx = t196;

    // 0x1809a0ec9: shr r15, cl
    r15 = t197;

    // 0x1809a0ecc: imul rbx, r10
    rbx = t198;

    // 0x1809a0ed0: xor r15, r14
    r15 = t199;

    // 0x1809a0ed3: imul r15, rax
    r15 = t200;

    // 0x1809a0ed7: xor rbx, r15
    rbx = t201;

    // 0x1809a0ee4: mov r10, rdi
    r10 = v10127;

    // 0x1809a0ee7: xor r10, rax
    r10 = t202;

    // 0x1809a0eea: imul r10, rax
    r10 = t203;

    // 0x1809a0eee: mov rsi, r10
    rsi = v10276;

    // 0x1809a0ef1: shr rsi, 0x3c
    rsi = t204;

    // 0x1809a0ef5: mov r14, r10
    r14 = v10276;

    // 0x1809a0efa: shr r14, cl
    r14 = t205;

    // 0x1809a0efd: mov ecx, esi
    rcx = t206;

    // 0x1809a0eff: shr r14, cl
    r14 = t207;

    // 0x1809a0f0c: xor rcx, rbx
    rcx = t208;

    // 0x1809a0f0f: xor r14, r10
    r14 = t209;

    // 0x1809a0f12: imul r14, rax
    r14 = t210;

    // 0x1809a0f16: xor r14, r15
    r14 = t211;

    // 0x1809a0f23: xor rax, r14
    rax = t212;

    // 0x1809a0f31: mov r9, qword ptr [rbp - 0x40]
    r9 = v7000;

    // 0x1809a0f38: lea r14, [r11 + r13]
    r14 = v9720;

    // 0x1809a0f3c: add r14, r12
    r14 = v10361;

    // 0x1809a0f58: or rax, rcx
    rax = t213;

    // 0x1809a0f5b: sete r10b
    r10 = t214;

    // 0x1809a0f69: mov rax, rdi
    rax = v10127;

    // 0x1809a0f6c: mov r8, rdi
    r8 = v10127;

    // 0x1809a0f6f: xor rax, r11
    rax = t215;

    // 0x1809a0f72: imul rax, r11
    rax = t216;

    // 0x1809a0f76: mov rdi, rax
    rdi = v10420;

    // 0x1809a0f79: shr rdi, 0x3c
    rdi = t217;

    // 0x1809a0f7d: mov rsi, rax
    rsi = v10420;

    // 0x1809a0f82: shr rsi, cl
    rsi = t218;

    // 0x1809a0f85: mov ecx, edi
    rcx = t219;

    // 0x1809a0f87: shr rsi, cl
    rsi = t220;

    // 0x1809a0f8a: xor rsi, rax
    rsi = t221;

    // 0x1809a0f8d: imul rsi, r11
    rsi = t222;

    // 0x1809a0f91: and r10b, r9b
    r10 = t223;

    // 0x1809a0f94: mov r11, r9
    r11 = v10352;

    // 0x1809a0f97: xor rsi, r15
    rsi = t224;

    // 0x1809a0faa: sete r9b
    r9 = t225;

    // 0x1809a0fb8: mov rdi, r8
    rdi = v10411;

    // 0x1809a0fbb: xor rdi, rax
    rdi = t226;

    // 0x1809a0fbe: imul rdi, rax
    rdi = t227;

    // 0x1809a0fc2: mov rsi, rdi
    rsi = v10511;

    // 0x1809a0fc5: shr rsi, 0x3c
    rsi = t228;

    // 0x1809a0fc9: mov r8, rdi
    r8 = v10511;

    // 0x1809a0fce: shr r8, cl
    r8 = t229;

    // 0x1809a0fd1: mov ecx, esi
    rcx = t230;

    // 0x1809a0fd3: shr r8, cl
    r8 = t231;

    // 0x1809a0fdd: xor r8, rdi
    r8 = t232;

    // 0x1809a0fe0: imul r8, rax
    r8 = t233;

    // 0x1809a0fe4: xor r8, r15
    r8 = t234;

    // 0x1809a0fe7: sub r8, r13
    r8 = v10565;

    // 0x1809a0fea: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9720;

    // 0x1809a0ff1: sub r8, rdi
    r8 = t235;

    // 0x1809a0ff4: sub r8, rbx
    r8 = v10582;

    // 0x1809a0ff7: sub r8, r12
    r8 = v10590;

    // 0x1809a1004: add rax, r8
    rax = t236;

    // 0x1809a1014: mov rdx, r9
    rdx = v10547;

    // 0x1809a1017: add r14, rbx
    r14 = v10363;

    // 0x1809a101a: add r14, rax
    r14 = v10631;

    // 0x1809a102a: add r13, qword ptr [rbp - 0x278]
    r13 = v2831;

    // 0x1809a1034: add r13, r12
    r13 = v10665;

    // 0x1809a1037: add r13, rbx
    r13 = v10673;

    // 0x1809a103a: add r13, rax
    r13 = v10681;

    // 0x1809a1052: add rax, rcx
    rax = v10699;

    // 0x1809a105c: mov rax, qword ptr [rbp - 0x208]
    rax = v9174;

    // 0x1809a106a: mov r9, qword ptr [rbp - 0x78]
    r9 = v10381;

    // 0x1809a106e: mov rdi, r9
    rdi = v10741;

    // 0x1809a1071: or rdi, rsi
    rdi = v10707;

    // 0x1809a107b: mov r12, rsi
    r12 = v10707;

    // 0x1809a1085: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9688;

    // 0x1809a108c: or rdi, rcx
    rdi = v10776;

    // 0x1809a108f: mov r15, rdx
    r15 = v10629;

    // 0x1809a1099: or rdi, rdx
    rdi = v10778;

    // 0x1809a10a3: mov rsi, qword ptr [rbp - 8]
    rsi = v9288;

    // 0x1809a10aa: or rsi, rax
    rsi = v10818;

    // 0x1809a10ad: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10039;

    // 0x1809a10b4: or rsi, rdx
    rsi = v10825;

    // 0x1809a10c5: imul rax, rsi
    rax = v10852;

    // 0x1809a10d6: imul rsi, qword ptr [rbp - 0x88]
    rsi = v2844;

    // 0x1809a10f3: mov rsi, qword ptr [rbp - 0x220]
    rsi = v2857;

    // 0x1809a10fa: imul rdi, rsi
    rdi = t237;

    // 0x1809a10fe: or rdx, rcx
    rdx = v10776;

    // 0x1809a1101: mov r10, rdx
    r10 = v10893;

    // 0x1809a1104: mov r13, rdx
    r13 = v10893;

    // 0x1809a110b: imul r10, rsi
    r10 = v10887;

    // 0x1809a1119: mov rdx, r10
    rdx = v10915;

    // 0x1809a111c: imul rdx, rcx
    rdx = t238;

    // 0x1809a1120: add rdx, rdi
    rdx = t239;

    // 0x1809a1123: imul r10, rax
    r10 = t240;

    // 0x1809a112b: imul rax, rsi
    rax = t241;

    // 0x1809a112f: imul rsi, rcx
    rsi = t242;

    // 0x1809a1133: mov r11, qword ptr [rbp - 0x48]
    r11 = v2982;

    // 0x1809a1137: mov r14, r11
    r14 = v10949;

    // 0x1809a113a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3115;

    // 0x1809a113e: sub r14, r8
    r14 = t243;

    // 0x1809a1141: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8271;

    // 0x1809a1148: imul r14, rdi
    r14 = v10955;

    // 0x1809a114c: lea rbx, [r14 + r8]
    rbx = t244;

    // 0x1809a1150: lea ecx, [rbx + 1]
    rcx = t245;

    // 0x1809a1153: add rax, rcx
    rax = t246;

    // 0x1809a1156: add rax, r10
    rax = t247;

    // 0x1809a1159: add rsi, r10
    rsi = t248;

    // 0x1809a1160: add rdx, rax
    rdx = v10927;

    // 0x1809a1163: sub rsi, rax
    rsi = v10990;

    // 0x1809a1166: or r15, r12
    r15 = v10763;

    // 0x1809a1174: add rsi, rdx
    rsi = v11002;

    // 0x1809a117e: mov r9, qword ptr [rbp - 0x50]
    r9 = v3050;

    // 0x1809a1182: lea rax, [rbx + r9]
    rax = t249;

    // 0x1809a1186: or rbx, r9
    rbx = t250;

    // 0x1809a1189: mov r10, rax
    r10 = v11061;

    // 0x1809a118c: sub rax, rbx
    rax = t251;

    // 0x1809a118f: mov r15, rax
    r15 = v11072;

    // 0x1809a1192: lea rsi, [rcx + rax]
    rsi = t252;

    // 0x1809a1196: and eax, ecx
    rax = t253;

    // 0x1809a1198: mov rbx, rsi
    rbx = v11082;

    // 0x1809a119b: sub rsi, rax
    rsi = t254;

    // 0x1809a119e: mov r12, r8
    r12 = v10953;

    // 0x1809a11a5: mov rdx, r11
    rdx = v10949;

    // 0x1809a11a8: shr rdx, 0x22
    rdx = t255;

    // 0x1809a11ac: sub edx, r12d
    rdx = t256;

    // 0x1809a11af: imul edx, edi
    rdx = t256;

    // 0x1809a11b2: mov r11, qword ptr [rbp - 0x90]
    r11 = v2883;

    // 0x1809a11b9: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v9620;

    // 0x1809a11c0: sub r8, r11
    r8 = t257;

    // 0x1809a11c3: imul r8, r13
    r8 = v11137;

    // 0x1809a11d1: mov rdi, r9
    rdi = v11059;

    // 0x1809a11d4: and rdi, rax
    rdi = t258;

    // 0x1809a11d7: and r10, rax
    r10 = t259;

    // 0x1809a11da: and r15, rax
    r15 = t260;

    // 0x1809a11dd: and rbx, rax
    rbx = t261;

    // 0x1809a11e0: shr r9, 0x22
    r9 = t262;

    // 0x1809a11ea: seta r13b
    r13 = t263;

    // 0x1809a11ee: add edx, r12d
    rdx = t264;

    // 0x1809a11f1: mov edi, edx
    rdi = t264;

    // 0x1809a11f3: or edi, r9d
    rdi = t265;

    // 0x1809a11fc: seta r12b
    r12 = t266;

    // 0x1809a1200: and rsi, rax
    rsi = t267;

    // 0x1809a1206: adc r12d, edi
    r12 = t268;

    // 0x1809a1209: add edx, r9d
    rdx = t269;

    // 0x1809a120f: adc edx, r13d
    rdx = t270;

    // 0x1809a1212: sub edx, r12d
    rdx = t271;

    // 0x1809a1215: shl rdx, 0x22
    rdx = t272;

    // 0x1809a1219: mov rax, r11
    rax = v11133;

    // 0x1809a121c: mov rcx, rsi
    rcx = v11241;

    // 0x1809a121f: sub rcx, r11
    rcx = t273;

    // 0x1809a1222: add rcx, rdx
    rcx = t274;

    // 0x1809a1225: sub rcx, r8
    rcx = t275;

    // 0x1809a1228: mov r13, qword ptr [rbp - 0x78]
    r13 = v10381;

    // 0x1809a1230: add rcx, r8
    rcx = v11145;

    // 0x1809a1233: add rax, rcx
    rax = t276;

    // 0x1809a1236: neg rcx
    rcx = t277;

    // 0x1809a1239: mov rsi, qword ptr [rbp - 0x158]
    rsi = v11018;

    // 0x1809a1244: mov rdi, rcx
    rdi = v11367;

    // 0x1809a1251: mov r8, qword ptr [rbp - 0x10]
    r8 = v8546;

    // 0x1809a1255: mov r11, r8
    r11 = v11375;

    // 0x1809a1258: xor r11, r10
    r11 = v11373;

    // 0x1809a125f: mov rdx, r11
    rdx = v11386;

    // 0x1809a1266: mov rbx, r11
    rbx = v11386;

    // 0x1809a1269: mov r15b, byte ptr [rbp - 0x1f8]
    r15 = t278;

    // 0x1809a1270: mov ecx, r15d
    rcx = t279;

    // 0x1809a127b: add rdi, rax
    rdi = v11349;

    // 0x1809a128f: mov rdi, r8
    rdi = v11375;

    // 0x1809a1292: xor rdi, rax
    rdi = v11441;

    // 0x1809a1299: mov rdx, rdi
    rdx = v11452;

    // 0x1809a12a0: mov r9, rdi
    r9 = v11452;

    // 0x1809a12a3: mov ecx, r15d
    rcx = t280;

    // 0x1809a12b5: xor r9, rdi
    r9 = v11452;

    // 0x1809a12cc: mov r8, r9
    r8 = v11508;

    // 0x1809a12ea: mov r15, qword ptr [rbp - 0xd8]
    r15 = v9011;

    // 0x1809a12f5: mov rax, qword ptr [rbp - 0x48]
    rax = v2982;

    // 0x1809a12f9: sub rax, rdx
    rax = v11548;

    // 0x1809a1306: add rax, rdi
    rax = t281;

    // 0x1809a1309: mov r9, rax
    r9 = v11560;

    // 0x1809a130c: mov r11, rax
    r11 = v11560;

    // 0x1809a130f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v9472;

    // 0x1809a132f: sub r10, rcx
    r10 = v11580;

    // 0x1809a133f: mov r10, qword ptr [rbp - 0x68]
    r10 = v3115;

    // 0x1809a1343: sub r10, r9
    r10 = v11607;

    // 0x1809a1346: add r10, r14
    r10 = t282;

    // 0x1809a1349: sub r10, rdx
    r10 = v11617;

    // 0x1809a134c: imul rax, qword ptr [rbp - 0x40]
    rax = v11599;

    // 0x1809a1351: sub r10, rax
    r10 = t283;

    // 0x1809a1354: add r10, rdi
    r10 = t284;

    // 0x1809a1357: sub r11, r9
    r11 = v11570;

    // 0x1809a135a: sub r11, rax
    r11 = t285;

    // 0x1809a135d: add rax, rcx
    rax = v11633;

    // 0x1809a1364: sub r11, r10
    r11 = v11661;

    // 0x1809a1367: add rax, r10
    rax = v11669;

    // 0x1809a137b: add rcx, r11
    rcx = v11699;

    // 0x1809a138f: mov r13, qword ptr [rbp - 0x50]
    r13 = v3050;

    // 0x1809a1393: imul rax, r13
    rax = t286;

    // 0x1809a1397: mov r11d, eax
    r11 = t287;

    // 0x1809a139f: and r11d, esi
    r11 = t288;

    // 0x1809a13a2: shl r11d, 3
    r11 = t289;

    // 0x1809a13a6: mov ecx, eax
    rcx = t290;

    // 0x1809a13a8: and ecx, 0x1ff000
    rcx = t291;

    // 0x1809a13ae: lea ecx, [r11 + rcx*8]
    rcx = t292;

    // 0x1809a13b2: mov rdx, rax
    rdx = v11734;

    // 0x1809a13b5: shr rdx, 0x18
    rdx = t293;

    // 0x1809a13b9: mov r10d, edx
    r10 = t294;

    // 0x1809a13bc: and r10d, esi
    r10 = t295;

    // 0x1809a13bf: shl r10d, 3
    r10 = t296;

    // 0x1809a13c3: mov edi, eax
    rdi = t297;

    // 0x1809a13c5: shr edi, 0x15
    rdi = t298;

    // 0x1809a13c8: and edi, 7
    rdi = t299;

    // 0x1809a13cb: mov r9d, edx
    r9 = t300;

    // 0x1809a13ce: and r9d, 0xfffff000
    r9 = t301;

    // 0x1809a13d5: lea ebx, [r10 + r9*8]
    rbx = t302;

    // 0x1809a13d9: or edi, ebx
    rdi = t303;

    // 0x1809a13db: and ebx, 0xfffff8
    rbx = t304;

    // 0x1809a13e4: adc edi, 0
    rdi = t305;

    // 0x1809a13e7: mov r11d, edi
    r11 = t305;

    // 0x1809a13ea: shl rdi, 0x18
    rdi = t306;

    // 0x1809a13ee: or rcx, rdi
    rcx = t307;

    // 0x1809a13f6: and r11d, edi
    r11 = t308;

    // 0x1809a13f9: mov rdi, rax
    rdi = v11734;

    // 0x1809a13fc: shr rdi, 0x30
    rdi = t309;

    // 0x1809a1400: mov r9d, edi
    r9 = t310;

    // 0x1809a1403: and r9d, esi
    r9 = t311;

    // 0x1809a1406: shr edx, 0x15
    rdx = t312;

    // 0x1809a1409: and edx, 7
    rdx = t313;

    // 0x1809a140c: and edi, 0x1000
    rdi = t314;

    // 0x1809a1418: seta r14b
    r14 = t315;

    // 0x1809a141f: lea edx, [rdx + r9*8]
    rdx = t316;

    // 0x1809a1423: lea edx, [rdx + rdi*8]
    rdx = t317;

    // 0x1809a1426: adc r14d, edx
    r14 = t318;

    // 0x1809a1433: and rdx, rcx
    rdx = t319;

    // 0x1809a1436: shl r14, 0x30
    r14 = t320;

    // 0x1809a143a: or rdx, r14
    rdx = t321;

    // 0x1809a1447: imul rcx, rdx
    rcx = t322;

    // 0x1809a1455: imul rdi, rdx
    rdi = t323;

    // 0x1809a1459: mov rdx, r12
    rdx = v11572;

    // 0x1809a145c: or rdx, r15
    rdx = v11542;

    // 0x1809a145f: mov r9, qword ptr [rbp - 0x10]
    r9 = v8546;

    // 0x1809a1463: add r9, rdi
    r9 = v12008;

    // 0x1809a146a: add rdi, qword ptr [rbp - 0xc0]
    rdi = v12008;

    // 0x1809a1471: add rcx, r9
    rcx = v12002;

    // 0x1809a1474: sub rdi, r9
    rdi = v12035;

    // 0x1809a1477: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v10798;

    // 0x1809a147e: or r9, qword ptr [rbp - 0xa0]
    r9 = v12059;

    // 0x1809a1485: imul rdi, r9
    rdi = v12051;

    // 0x1809a1489: add rdi, rcx
    rdi = t324;

    // 0x1809a149d: imul rcx, qword ptr [rbp - 8]
    rcx = v12091;

    // 0x1809a14af: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v3022;

    // 0x1809a14cb: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t325;

    // 0x1809a14d3: imul rcx, r9
    rcx = v12131;

    // 0x1809a14d7: add rcx, qword ptr [rbp - 0x38]
    rcx = t326;

    // 0x1809a14e2: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v9753;

    // 0x1809a14f0: mov rdx, qword ptr [rbp - 0x178]
    rdx = v10745;

    // 0x1809a14f7: or rdx, qword ptr [rbp - 0x118]
    rdx = v2924;

    // 0x1809a14fe: or rdx, qword ptr [rbp - 0x1a8]
    rdx = v10629;

    // 0x1809a1505: or rdx, qword ptr [rbp - 0x1d0]
    rdx = v9973;

    // 0x1809a1519: imul rcx, rdx
    rcx = v12197;

    // 0x1809a152a: imul rdx, qword ptr [rbp - 0x110]
    rdx = v3037;

    // 0x1809a1543: mov r10, r8
    r10 = v11524;

    // 0x1809a1572: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8989;

    // 0x1809a1580: add rax, rdx
    rax = t327;

    // 0x1809a1590: or rdi, r12
    rdi = v12292;

    // 0x1809a1593: imul rdi, rax
    rdi = v12270;

    // 0x1809a1597: add rdx, r13
    rdx = t328;

    // 0x1809a159a: sub rdx, rdi
    rdx = t329;

    // 0x1809a159d: imul rdx, r9
    rdx = v12313;

    // 0x1809a15a1: add rdi, rcx
    rdi = t330;

    // 0x1809a15ae: add rax, rdi
    rax = t331;

    // 0x1809a15b1: add rax, rdx
    rax = t332;

    // 0x1809a15dc: mov r8, rdx
    r8 = v12384;

    // 0x1809a161a: mov rdi, rdx
    rdi = v12453;

    // 0x1809a162d: mov rdx, rax
    rdx = v12476;

    // 0x1809a1656: mov r9, r8
    r9 = v12392;

    // 0x1809a165c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5996;

    // 0x1809a1672: mov r12, r9
    r12 = v12536;

    // 0x1809a1679: mov rdx, rcx
    rdx = v12540;

    // 0x1809a16e0: mov rsi, r12
    rsi = v12571;

    // 0x1809a1752: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7405;

    // 0x1809a1760: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12405;

    // 0x1809a17fd: mov r8, qword ptr [rbp - 0x68]
    r8 = v12536;

    // 0x1809a1851: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13079;

    // 0x1809a18c7: mov rax, rdx
    rax = v13458;

    // 0x1809a18ca: mov r8, qword ptr [rbp - 0x50]
    r8 = v12646;

    // 0x1809a18df: sub rcx, rsi
    rcx = v13484;

    // 0x1809a18ea: add r8, rsi
    r8 = v13462;

    // 0x1809a18ed: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3063;

    // 0x1809a18f1: sub rdi, r8
    rdi = t333;

    // 0x1809a18f4: sub rdi, rcx
    rdi = v13514;

    // 0x1809a18f7: add rdi, rdx
    rdi = t334;

    // 0x1809a18fa: mov rdx, rdi
    rdx = v13530;

    // 0x1809a18fd: add rax, qword ptr [rbp - 0xc8]
    rax = t335;

    // 0x1809a1904: sub rax, rsi
    rax = v13540;

    // 0x1809a1907: sub rax, rcx
    rax = v13548;

    // 0x1809a190a: mov rsi, r8
    rsi = v13504;

    // 0x1809a190d: add rsi, rcx
    rsi = v13564;

    // 0x1809a1910: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10893;

    // 0x1809a1914: imul rcx, rdi
    rcx = v13530;

    // 0x1809a1918: sub rax, rcx
    rax = t336;

    // 0x1809a191e: add rsi, rcx
    rsi = t337;

    // 0x1809a1926: sub rdx, rax
    rdx = v13588;

    // 0x1809a1929: add rsi, rax
    rsi = v13596;

    // 0x1809a1936: add rax, rsi
    rax = t338;

    // 0x1809a1941: add rax, rdx
    rax = v13626;

    // 0x1809a194b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3139;

    // 0x1809a1952: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5833;

    // 0x1809a195a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4852;

    // 0x1809a1965: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3195;

    // 0x1809a1970: mov r11, qword ptr [rbp - 0x70]
    r11 = v6058;

    // 0x1809a1974: mov r9, qword ptr [rbp - 0x18]
    r9 = v5996;

    // 0x1809a1986: mov rcx, rdx
    rcx = v13687;

    // 0x1809a1990: mov r15, qword ptr [rbp - 0x80]
    r15 = v7133;

    // 0x1809a19f3: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4793;

    // 0x1809a19fa: add ecx, dword ptr [rbp - 0x190]
    rcx = t339;

    // 0x1809a1a0d: mov rax, qword ptr [rbp - 0x108]
    rax = v4812;

    // 0x1809a1a14: sub eax, r10d
    rax = t58;

    // 0x1809a1a17: add ecx, edx
    rcx = t339;

    // 0x1809a1a19: add ecx, eax
    rcx = t340;

    // 0x1809a1a1b: sub ecx, r8d
    rcx = t340;

    // 0x1809a1a38: mov r8, r11
    r8 = v13671;

    // 0x1809a1a60: sub ecx, r13d
    rcx = t340;

    // 0x1809a1a63: sub ecx, r15d
    rcx = t340;

    // 0x1809a1a66: mov rax, r15
    rax = v14061;

    // 0x1809a1a7c: mov eax, ecx
    rax = t340;

    // 0x1809a1a7e: sub eax, edx
    rax = t340;

    // 0x1809a1a80: mov esi, eax
    rsi = t340;

    // 0x1809a1a82: and eax, 0x4e4f78
    rax = t341;

    // 0x1809a1a87: add eax, eax
    rax = t342;

    // 0x1809a1a8b: add edx, ecx
    rdx = t340;

    // 0x1809a1a8d: add edx, 0xffce4f78
    rdx = t343;

    // 0x1809a1a93: mov ebx, edx
    rbx = t343;

    // 0x1809a1a95: sub edx, eax
    rdx = t344;

    // 0x1809a1a97: mov r10, rdx
    r10 = v14179;

    // 0x1809a1a9a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5833;

    // 0x1809a1ab2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3195;

    // 0x1809a1ad0: mov r12, qword ptr [rbp - 0x50]
    r12 = v13739;

    // 0x1809a1ae6: mov r12, qword ptr [rbp - 0x30]
    r12 = v13782;

    // 0x1809a1af7: mov r12, qword ptr [rbp - 0x68]
    r12 = v13831;

    // 0x1809a1b26: and ecx, eax
    rcx = t345;

    // 0x1809a1b3f: and esi, eax
    rsi = t346;

    // 0x1809a1b48: and ebx, eax
    rbx = t347;

    // 0x1809a1b50: and r10d, eax
    r10 = t348;

    // 0x1809a1b60: mov r10, r11
    r10 = v14189;

    // 0x1809a1b76: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3139;

    // 0x1809a1b86: mov r15, rax
    r15 = v14540;

    // 0x1809a1b90: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4852;

    // 0x1809a1bb1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13687;

    // 0x1809a1bc5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14252;

    // 0x1809a1bf1: mov rdx, r10
    rdx = v14504;

    // 0x1809a1c2d: mov rax, r14
    rax = v14560;

    // 0x1809a1c71: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14288;

    // 0x1809a1c88: mov rbx, rax
    rbx = v14943;

    // 0x1809a1c99: mov r12, qword ptr [rbp - 0x58]
    r12 = v7523;

    // 0x1809a1ca7: mov r15, qword ptr [rbp - 0x68]
    r15 = v14320;

    // 0x1809a1cc2: mov rax, qword ptr [rbp - 0x160]
    rax = v5289;

    // 0x1809a1cc9: and eax, esi
    rax = t349;

    // 0x1809a1ccb: add eax, r12d
    rax = t349;

    // 0x1809a1cd3: mov rbx, r15
    rbx = v14989;

    // 0x1809a1cd9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14564;

    // 0x1809a1ce9: mov r10, qword ptr [rbp - 0x130]
    r10 = v3195;

    // 0x1809a1d04: sub eax, edx
    rax = t349;

    // 0x1809a1d06: mov r10, rdx
    r10 = v15068;

    // 0x1809a1d0b: mov rdi, rsi
    rdi = v15088;

    // 0x1809a1d2d: sub eax, ecx
    rax = t349;

    // 0x1809a1d4c: add eax, edx
    rax = t349;

    // 0x1809a1d5c: mov rsi, rdx
    rsi = v15258;

    // 0x1809a1d69: mov r9, qword ptr [rbp - 0x190]
    r9 = v14540;

    // 0x1809a1d82: mov r11, qword ptr [rbp - 0x18]
    r11 = v14926;

    // 0x1809a1da3: sub eax, esi
    rax = t349;

    // 0x1809a1dbc: sub eax, ebx
    rax = t349;

    // 0x1809a1dc4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14382;

    // 0x1809a1dda: add eax, edx
    rax = t349;

    // 0x1809a1de4: mov r8, rdx
    r8 = v15446;

    // 0x1809a1de7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14531;

    // 0x1809a1df1: mov r9, qword ptr [rbp - 0x28]
    r9 = v14504;

    // 0x1809a1df5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14564;

    // 0x1809a1e15: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6058;

    // 0x1809a1e1c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v14350;

    // 0x1809a1e48: mov r14, r15
    r14 = v15566;

    // 0x1809a1e4b: mov r15, qword ptr [rbp - 0x30]
    r15 = v15124;

    // 0x1809a1e55: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15258;

    // 0x1809a1e75: sub eax, r8d
    rax = t349;

    // 0x1809a1e90: sub eax, r11d
    rax = t349;

    // 0x1809a1e93: mov rsi, r11
    rsi = v15626;

    // 0x1809a1e9a: mov edi, dword ptr [rbp - 0x80]
    rdi = t345;

    // 0x1809a1ea3: adc eax, 0
    rax = t350;

    // 0x1809a1eb9: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7223;

    // 0x1809a1ec3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7523;

    // 0x1809a1eca: sub eax, r14d
    rax = t350;

    // 0x1809a1ecd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14382;

    // 0x1809a1ee4: mov r9, r10
    r9 = v15139;

    // 0x1809a1efa: mov r10, r8
    r10 = v15448;

    // 0x1809a1f42: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v14448;

    // 0x1809a1f4c: sbb eax, ebx
    rax = t350;

    // 0x1809a1f4e: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v4932;

    // 0x1809a1f55: shr r8d, 0x17
    r8 = t351;

    // 0x1809a1f59: mov rbx, qword ptr [rbp - 0x160]
    rbx = v5289;

    // 0x1809a1f60: lea ebx, [r8 + rbx*2]
    rbx = t352;

    // 0x1809a1f8c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14429;

    // 0x1809a1f9a: and ebx, r11d
    rbx = t353;

    // 0x1809a1f9f: sub eax, ebx
    rax = t350;

    // 0x1809a1fa1: mov rdx, rcx
    rdx = v15923;

    // 0x1809a1fa4: shr edx, 0x17
    rdx = t354;

    // 0x1809a1fa7: lea edx, [rdx + rax*2]
    rdx = t355;

    // 0x1809a1faa: and edx, 0xa3
    rdx = t356;

    // 0x1809a1fb0: mov edi, dword ptr [rbp - 0x238]
    rdi = t347;

    // 0x1809a1fbc: adc eax, 0
    rax = t357;

    // 0x1809a1fbf: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v14482;

    // 0x1809a1fc8: sbb eax, edx
    rax = t358;

    // 0x1809a1fca: add eax, 0x51
    rax = t359;

    // 0x1809a1fcd: shl rax, 0x18
    rax = t360;

    // 0x1809a1fd1: or rsi, rax
    rsi = t361;

    // 0x1809a1fef: and rsi, rdx
    rsi = t362;

    // 0x1809a1ff2: or rsi, rax
    rsi = v16163;

    // 0x1809a1fff: imul rax, rsi
    rax = t363;

    // 0x1809a2014: imul rax, rsi
    rax = t364;

    // 0x1809a203d: mov rax, qword ptr [rbp - 0x2b0]
    rax = v13866;

    // 0x1809a204d: mov rsi, qword ptr [rbp - 8]
    rsi = v12453;

    // 0x1809a2057: mov r8, rax
    r8 = v16232;

    // 0x1809a2064: mov ecx, dword ptr [rbp - 0x120]
    rcx = t50;

    // 0x1809a206a: imul eax, ecx
    rax = t365;

    // 0x1809a2074: imul r15d, ecx
    r15 = t366;

    // 0x1809a2078: mov r9d, r15d
    r9 = t366;

    // 0x1809a207b: shl r9d, 0xc
    r9 = t367;

    // 0x1809a207f: lea edi, [rsi + rax]
    rdi = t368;

    // 0x1809a2082: mov rcx, rax
    rcx = v16281;

    // 0x1809a2089: add edi, r9d
    rdi = t369;

    // 0x1809a208c: imul r12d, dword ptr [rbp - 0x1c]
    r12 = t370;

    // 0x1809a2091: mov r10d, r12d
    r10 = t370;

    // 0x1809a2094: shl r10d, 0xc
    r10 = t371;

    // 0x1809a2098: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v12476;

    // 0x1809a209f: lea eax, [r10 + r11]
    rax = t371;

    // 0x1809a20a3: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v12518;

    // 0x1809a20aa: add eax, ebx
    rax = t371;

    // 0x1809a20ac: add eax, edi
    rax = t372;

    // 0x1809a20ae: sub eax, dword ptr [rbp - 0x240]
    rax = t372;

    // 0x1809a20b4: sub eax, dword ptr [rbp - 0x2b8]
    rax = t372;

    // 0x1809a20ba: mov r14, rax
    r14 = v16373;

    // 0x1809a20c9: mov rdi, r8
    rdi = v16272;

    // 0x1809a20f4: add r9d, ecx
    r9 = t373;

    // 0x1809a20f7: mov r8d, r9d
    r8 = t373;

    // 0x1809a20fa: add r9d, r10d
    r9 = t374;

    // 0x1809a20fd: mov r10, qword ptr [rbp - 8]
    r10 = v16253;

    // 0x1809a210a: sub r14d, eax
    r14 = t372;

    // 0x1809a2110: sub r14d, edx
    r14 = t372;

    // 0x1809a2118: sub r14d, edi
    r14 = t372;

    // 0x1809a2125: and r10d, r9d
    r10 = t375;

    // 0x1809a2128: add r10d, r10d
    r10 = t376;

    // 0x1809a212b: mov ecx, r14d
    rcx = t372;

    // 0x1809a212e: sub r14d, r10d
    r14 = t377;

    // 0x1809a2131: mov rbx, r14
    rbx = v16590;

    // 0x1809a2134: mov rdi, qword ptr [rbp - 0x160]
    rdi = v16222;

    // 0x1809a213b: mov r10, rdi
    r10 = v16600;

    // 0x1809a2178: mov edx, dword ptr [rbp - 0x120]
    rdx = t50;

    // 0x1809a217e: imul edx, dword ptr [rbp - 0x10]
    rdx = t378;

    // 0x1809a2188: imul eax, dword ptr [rbp - 0x1c]
    rax = t379;

    // 0x1809a2193: imul r11d, dword ptr [rbp - 0x218]
    r11 = t380;

    // 0x1809a219b: add r11d, edx
    r11 = t381;

    // 0x1809a219e: add r11d, eax
    r11 = t382;

    // 0x1809a21a1: shr r15d, 0xc
    r15 = t383;

    // 0x1809a21a5: add r15d, r11d
    r15 = t384;

    // 0x1809a21a8: shr r12d, 0xc
    r12 = t385;

    // 0x1809a21ac: add r12d, r15d
    r12 = t386;

    // 0x1809a21c2: mov r15, qword ptr [rbp - 0x88]
    r15 = v16439;

    // 0x1809a21cc: mov r14d, ecx
    r14 = t372;

    // 0x1809a21cf: and r14d, eax
    r14 = t387;

    // 0x1809a21d6: and r8d, eax
    r8 = t388;

    // 0x1809a21e7: and r9d, eax
    r9 = t389;

    // 0x1809a21ea: and ebx, eax
    rbx = t390;

    // 0x1809a21ff: seta r10b
    r10 = t391;

    // 0x1809a2206: adc r10d, r12d
    r10 = t392;

    // 0x1809a220e: and eax, r10d
    rax = t393;

    // 0x1809a2224: mov rdx, qword ptr [rbp - 0x128]
    rdx = v13079;

    // 0x1809a2234: lea edx, [rax + rsi]
    rdx = t393;

    // 0x1809a2237: mov r11, rsi
    r11 = v16960;

    // 0x1809a223a: add edx, r8d
    rdx = t394;

    // 0x1809a223d: sub edx, dword ptr [rbp - 0x68]
    rdx = t394;

    // 0x1809a2240: sub edx, dword ptr [rbp - 0x70]
    rdx = t394;

    // 0x1809a224f: add edx, eax
    rdx = t394;

    // 0x1809a2263: sub edx, eax
    rdx = t394;

    // 0x1809a2265: mov rbx, rax
    rbx = v17053;

    // 0x1809a2268: sub edx, edi
    rdx = t394;

    // 0x1809a226c: mov r12, qword ptr [rbp - 0x120]
    r12 = v16827;

    // 0x1809a2276: seta al
    rax = t395;

    // 0x1809a227f: add edx, eax
    rdx = t396;

    // 0x1809a2298: mov rcx, r11
    rcx = v16975;

    // 0x1809a22a2: mov r14, rbx
    r14 = v17077;

    // 0x1809a22b9: sub edx, r8d
    rdx = t396;

    // 0x1809a22e8: sub edx, ebx
    rdx = t396;

    // 0x1809a22ea: mov eax, edx
    rax = t396;

    // 0x1809a22ec: and eax, r8d
    rax = t397;

    // 0x1809a22f8: mov r8, qword ptr [rbp - 8]
    r8 = v16854;

    // 0x1809a2300: seta r11b
    r11 = t398;

    // 0x1809a2308: shr r9d, 0x17
    r9 = t399;

    // 0x1809a230c: lea r9d, [r9 + r10*2]
    r9 = t400;

    // 0x1809a2317: mov rax, qword ptr [rbp - 0x70]
    rax = v17017;

    // 0x1809a231d: mov r13, rcx
    r13 = v17164;

    // 0x1809a232e: and r9d, eax
    r9 = t401;

    // 0x1809a2347: and r9d, eax
    r9 = t402;

    // 0x1809a2362: add r9d, r11d
    r9 = t403;

    // 0x1809a236c: sub edx, r9d
    rdx = t404;

    // 0x1809a236f: and eax, edx
    rax = t405;

    // 0x1809a2377: shl rdx, 0x18
    rdx = t406;

    // 0x1809a237b: or r8, rdx
    r8 = t407;

    // 0x1809a2384: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v14824;

    // 0x1809a2397: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v14531;

    // 0x1809a23b4: mov r10, qword ptr [rbp - 0x160]
    r10 = v16222;

    // 0x1809a23d0: mov rcx, qword ptr [rbp - 0x198]
    rcx = v14638;

    // 0x1809a23d7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v14564;

    // 0x1809a2421: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v15088;

    // 0x1809a24c5: mov rdi, qword ptr [rbp - 0x298]
    rdi = v15598;

    // 0x1809a2514: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v15843;

    // 0x1809a2533: mov rcx, qword ptr [rbp - 0x100]
    rcx = v15894;

    // 0x1809a255f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v13079;

    // 0x1809a2566: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17017;

    // 0x1809a2576: mov rax, qword ptr [rbp - 0xb0]
    rax = v17567;

    // 0x1809a257d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17636;

    // 0x1809a25a1: mov rax, qword ptr [rbp - 0x160]
    rax = v16222;

    // 0x1809a25d0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v16925;

    // 0x1809a25d7: mov esi, dword ptr [rbp - 0x110]
    rsi = t408;

    // 0x1809a25dd: add edx, esi
    rdx = t409;

    // 0x1809a25df: sete al
    rax = t410;

    // 0x1809a25e2: and eax, esi
    rax = t411;

    // 0x1809a25e6: mov r13d, dword ptr [rbp - 0x108]
    r13 = t397;

    // 0x1809a25ed: mov rdx, qword ptr [rbp - 0x178]
    rdx = v17442;

    // 0x1809a25f7: seta sil
    rsi = t412;

    // 0x1809a25fb: or esi, eax
    rsi = t413;

    // 0x1809a2623: mov rax, qword ptr [rbp - 0x270]
    rax = v2673;

    // 0x1809a262a: mov r13, qword ptr [rbp - 0x150]
    r13 = v10713;

    // 0x1809a2634: mov r13, qword ptr [rbp - 0x208]
    r13 = v10868;

    // 0x1809a263f: mov r13, qword ptr [rbp - 0x220]
    r13 = v11040;

    // 0x1809a264a: mov r13, qword ptr [rbp - 0x200]
    r13 = v11422;

    // 0x1809a2655: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v11711;

    // 0x1809a2663: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v12072;

    // 0x1809a2671: mov r13, qword ptr [rbp - 0x1e8]
    r13 = v12107;

    // 0x1809a267f: mov r13, qword ptr [rbp - 0x2e8]
    r13 = v12139;

    // 0x1809a268d: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v12213;

    // 0x1809a269b: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v12343;

    // 0x1809a26a9: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v13638;

    // 0x1809a26b7: mov r13, rax
    r13 = v18482;

    // 0x1809a26ba: seta dl
    rdx = t414;

    // 0x1809a26c6: sete al
    rax = t415;

    // 0x1809a26c9: and eax, dword ptr [rbp - 0x30]
    rax = t416;

    // 0x1809a26cc: or eax, edx
    rax = t417;

    // 0x1809a26d4: add ecx, eax
    rcx = t417;

    // 0x1809a2706: add r10d, esi
    r10 = t418;

    // 0x1809a2709: sub r10d, ecx
    r10 = t419;

    // 0x1809a2716: mov rcx, qword ptr [rbp - 8]
    rcx = v17507;

    // 0x1809a271a: and rcx, rax
    rcx = t420;

    // 0x1809a271d: shl r10, 0x30
    r10 = t421;

    // 0x1809a2721: or rcx, r10
    rcx = t422;

    // 0x1809a272e: imul rax, rcx
    rax = t423;

    // 0x1809a2732: mov rdx, rcx
    rdx = v18820;

    // 0x1809a273f: imul rcx, rdx
    rcx = t424;

    // 0x1809a2743: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v16196;

    // 0x1809a274a: add rax, rsi
    rax = t425;

    // 0x1809a274d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v9011;

    // 0x1809a2758: mov rdi, qword ptr [rbp - 0x98]
    rdi = v16179;

    // 0x1809a275f: add rdi, rax
    rdi = v18857;

    // 0x1809a2762: sub rsi, rax
    rsi = v18841;

    // 0x1809a2765: add rcx, rsi
    rcx = t426;

    // 0x1809a2772: mov rax, qword ptr [rbp - 0x228]
    rax = v3076;

    // 0x1809a277d: add rax, rsi
    rax = v18867;

    // 0x1809a2780: add rdx, rsi
    rdx = v18867;

    // 0x1809a2783: add rsi, qword ptr [rbp - 0x188]
    rsi = v18867;

    // 0x1809a278a: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9472;

    // 0x1809a2795: add rdi, rcx
    rdi = v18859;

    // 0x1809a2798: sub rax, rcx
    rax = v18891;

    // 0x1809a279b: sub rdx, rcx
    rdx = v18899;

    // 0x1809a279e: sub rsi, rcx
    rsi = v18907;

    // 0x1809a27a1: mov rcx, rax
    rcx = v18929;

    // 0x1809a27a4: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v18953;

    // 0x1809a27ac: sub rdx, rcx
    rdx = t427;

    // 0x1809a27af: mov r12, qword ptr [rbp - 0xa0]
    r12 = v10039;

    // 0x1809a27ba: sub rsi, rcx
    rsi = t428;

    // 0x1809a27bd: add rcx, rdx
    rcx = v18955;

    // 0x1809a27c0: sub rsi, rdx
    rsi = v18973;

    // 0x1809a27c3: mov rdx, rdi
    rdx = v18921;

    // 0x1809a27c6: add rdx, rcx
    rdx = t429;

    // 0x1809a27c9: sub rax, rcx
    rax = t430;

    // 0x1809a27cc: mov r14, qword ptr [rbp - 0x78]
    r14 = v10381;

    // 0x1809a27d4: add rdx, rsi
    rdx = v18999;

    // 0x1809a27d7: sub rax, rsi
    rax = v19007;

    // 0x1809a27e2: add rax, rdx
    rax = v19021;

    // 0x1809a27f6: mov rax, qword ptr [rbp - 0x278]
    rax = v2831;

    // 0x1809a280b: mov r13, r11
    r13 = v18851;

    // 0x1809a280e: mov rcx, rax
    rcx = v19062;

    // 0x1809a2811: mov r9, rax
    r9 = v19062;

    // 0x1809a2814: sub rcx, rsi
    rcx = v19086;

    // 0x1809a2851: sub rcx, rax
    rcx = v19090;

    // 0x1809a2854: add rax, rsi
    rax = v19080;

    // 0x1809a2864: mov r10, qword ptr [rbp - 0x230]
    r10 = v2870;

    // 0x1809a287c: add rsi, r10
    rsi = v19165;

    // 0x1809a287f: sub r10, rax
    r10 = v19165;

    // 0x1809a288c: sub r10, rdx
    r10 = v19197;

    // 0x1809a28a0: sub rcx, rdx
    rcx = v19139;

    // 0x1809a28a3: sub rcx, rdi
    rcx = v19239;

    // 0x1809a28b3: add rax, rdx
    rax = v19213;

    // 0x1809a28b6: add rax, rdi
    rax = v19235;

    // 0x1809a28c3: add rcx, rax
    rcx = v19281;

    // 0x1809a28c6: mov r15, qword ptr [rbp - 0x210]
    r15 = v10707;

    // 0x1809a28d1: add rcx, r10
    rcx = v19283;

    // 0x1809a28d4: mov r11, qword ptr [rbp - 0x270]
    r11 = v2673;

    // 0x1809a28fd: add rcx, rax
    rcx = v19332;

    // 0x1809a2937: add rcx, rax
    rcx = v19383;

    // 0x1809a293e: sub rax, rcx
    rax = v19379;

    // 0x1809a294b: add rdx, rax
    rdx = v19405;

    // 0x1809a294e: imul rdx, qword ptr [rbp - 0xe0]
    rdx = v19407;

    // 0x1809a296a: sub rax, rdi
    rax = v19419;

    // 0x1809a297e: sub rax, r8
    rax = v19441;

    // 0x1809a2996: sub rax, r9
    rax = v19463;

    // 0x1809a29aa: add rsi, rcx
    rsi = v19181;

    // 0x1809a29b0: add rsi, rdi
    rsi = v19515;

    // 0x1809a29b3: add rsi, r8
    rsi = v19523;

    // 0x1809a29b6: add rsi, r9
    rsi = v19531;

    // 0x1809a29b9: add rsi, r10
    rsi = v19539;

    // 0x1809a29d0: mov r12, r11
    r12 = v19305;

    // 0x1809a29da: pop rbp
    rbp = v2057;

    // 0x1803f106d: mov rsp, r12
    rsp = v19573;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18497;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18510;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18523;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18536;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v18549;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18562;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18575;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v18601;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18614;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v19041;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v19617;

    // 0x180185aa0: mov rbx, rcx
    rbx = v19615;

    // 0x180185aad: mov rdx, rcx
    rdx = v19615;

    // 0x180185ab0: imul rdx, rax
    rdx = t431;

    // 0x180185ab4: mov r15, rdx
    r15 = v19767;

    // 0x180185ab7: shr r15, 0x20
    r15 = t432;

    // 0x180185abb: mov rcx, rdx
    rcx = v19767;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t433;

    // 0x180185ac2: shr r15, cl
    r15 = t434;

    // 0x180185ac5: xor r15, rdx
    r15 = t435;

    // 0x180185ac8: imul r15, rax
    r15 = t436;

    // 0x180185acc: xor r15, rbx
    r15 = t437;

    // 0x180185ad9: imul rax, r15
    rax = t438;

    // 0x180185ae4: neg rax
    rax = t439;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t440;

    // 0x180185b00: neg rax
    rax = t441;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t442;

    // 0x180185b1c: neg rax
    rax = t443;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t444;

    // 0x180185b38: neg rax
    rax = t445;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t446;

    // 0x180185b57: xor r8, rbx
    r8 = t447;

    // 0x180185b5a: xor r8, rax
    r8 = t448;

    // 0x180185b67: imul rax, r15
    rax = t449;

    // 0x180185b72: sub r9, rax
    r9 = t450;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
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
    *(uint8_t*)0x7fff001fee7f = t458;
    *(uint8_t*)0x7fff001fee7e = t459;
    *(uint8_t*)0x7fff001fee7d = t460;
    *(uint8_t*)0x7fff001fee7c = t461;
    *(uint8_t*)0x7fff001fee7b = t462;
    *(uint8_t*)0x7fff001fee7a = t463;
    *(uint8_t*)0x7fff001fee79 = t464;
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
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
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
    *(uint8_t*)0x7fff001feebf = t472;
    *(uint8_t*)0x7fff001feebe = t473;
    *(uint8_t*)0x7fff001feebd = t474;
    *(uint8_t*)0x7fff001feebc = t475;
    *(uint8_t*)0x7fff001feebb = t476;
    *(uint8_t*)0x7fff001feeba = t477;
    *(uint8_t*)0x7fff001feeb9 = t478;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t479;
    *(uint8_t*)0x7fff001feec6 = t480;
    *(uint8_t*)0x7fff001feec5 = t481;
    *(uint8_t*)0x7fff001feec4 = t482;
    *(uint8_t*)0x7fff001feec3 = t483;
    *(uint8_t*)0x7fff001feec2 = t484;
    *(uint8_t*)0x7fff001feec1 = t485;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t486;
    *(uint8_t*)0x7fff001feee6 = t487;
    *(uint8_t*)0x7fff001feee5 = t488;
    *(uint8_t*)0x7fff001feee4 = t489;
    *(uint8_t*)0x7fff001feee3 = t490;
    *(uint8_t*)0x7fff001feee2 = t491;
    *(uint8_t*)0x7fff001feee1 = t492;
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
    *(uint8_t*)0x7fff001feeff = t493;
    *(uint8_t*)0x7fff001feefe = t494;
    *(uint8_t*)0x7fff001feefd = t495;
    *(uint8_t*)0x7fff001feefc = t496;
    *(uint8_t*)0x7fff001feefb = t497;
    *(uint8_t*)0x7fff001feefa = t498;
    *(uint8_t*)0x7fff001feef9 = t499;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t500;
    *(uint8_t*)0x7fff001fef0e = t501;
    *(uint8_t*)0x7fff001fef0d = t502;
    *(uint8_t*)0x7fff001fef0c = t503;
    *(uint8_t*)0x7fff001fef0b = t504;
    *(uint8_t*)0x7fff001fef0a = t505;
    *(uint8_t*)0x7fff001fef09 = t506;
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
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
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
    *(uint8_t*)0x7fff001fef7f = t521;
    *(uint8_t*)0x7fff001fef7e = t522;
    *(uint8_t*)0x7fff001fef7d = t523;
    *(uint8_t*)0x7fff001fef7c = t524;
    *(uint8_t*)0x7fff001fef7b = t525;
    *(uint8_t*)0x7fff001fef7a = t526;
    *(uint8_t*)0x7fff001fef79 = t527;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ea117: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809fb7f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809fb801: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1809fb813: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1809fb825: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1809fb83a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18099f8d5: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18099f8e4: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x21;
    *(uint8_t*)0x7fff001febbe = 0xd8;
    *(uint8_t*)0x7fff001febbd = 0x33;
    *(uint8_t*)0x7fff001febbc = 0x35;
    *(uint8_t*)0x7fff001febbb = 0xf4;
    *(uint8_t*)0x7fff001febba = 0x62;
    *(uint8_t*)0x7fff001febb9 = 0x1b;
    *(uint64_t*)0x7fff001febb8 = v2831;

    // 0x18099f8f0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t535;
    *(uint8_t*)0x7fff001fedae = t536;
    *(uint8_t*)0x7fff001fedad = t537;
    *(uint8_t*)0x7fff001fedac = t538;
    *(uint8_t*)0x7fff001fedab = t539;
    *(uint8_t*)0x7fff001fedaa = t540;
    *(uint8_t*)0x7fff001feda9 = t541;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x18099f8fc: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t542;
    *(uint8_t*)0x7fff001fec16 = t543;
    *(uint8_t*)0x7fff001fec15 = t544;
    *(uint8_t*)0x7fff001fec14 = t545;
    *(uint8_t*)0x7fff001fec13 = t546;
    *(uint8_t*)0x7fff001fec12 = t547;
    *(uint8_t*)0x7fff001fec11 = t548;
    *(uint64_t*)0x7fff001fec10 = v2857;

    // 0x18099f908: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x7f;
    *(uint8_t*)0x7fff001fec02 = 0xff;
    *(uint8_t*)0x7fff001fec01 = 0xb6;
    *(uint64_t*)0x7fff001fec00 = v2870;

    // 0x18099f914: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t549;
    *(uint8_t*)0x7fff001feda6 = t550;
    *(uint8_t*)0x7fff001feda5 = t551;
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint8_t*)0x7fff001feda3 = t553;
    *(uint8_t*)0x7fff001feda2 = t554;
    *(uint8_t*)0x7fff001feda1 = t555;
    *(uint64_t*)0x7fff001feda0 = v2883;

    // 0x18099f93c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6762042c9ece817;

    // 0x18099f943: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v2924;

    // 0x18099f956: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6762042c9ece818;

    // 0x18099f985: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v2982;

    // 0x18099f998: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3007;

    // 0x18099f9b0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t563;
    *(uint8_t*)0x7fff001fed7e = t564;
    *(uint8_t*)0x7fff001fed7d = t565;
    *(uint8_t*)0x7fff001fed7c = t566;
    *(uint8_t*)0x7fff001fed7b = t567;
    *(uint8_t*)0x7fff001fed7a = t568;
    *(uint8_t*)0x7fff001fed79 = t569;
    *(uint64_t*)0x7fff001fed78 = v3022;

    // 0x18099f9c7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x18099f9d6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t570;
    *(uint8_t*)0x7fff001fede6 = t571;
    *(uint8_t*)0x7fff001fede5 = t572;
    *(uint8_t*)0x7fff001fede4 = t573;
    *(uint8_t*)0x7fff001fede3 = t574;
    *(uint8_t*)0x7fff001fede2 = t575;
    *(uint8_t*)0x7fff001fede1 = t576;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x18099f9e2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t577;
    *(uint8_t*)0x7fff001fedd6 = t578;
    *(uint8_t*)0x7fff001fedd5 = t579;
    *(uint8_t*)0x7fff001fedd4 = t580;
    *(uint8_t*)0x7fff001fedd3 = t581;
    *(uint8_t*)0x7fff001fedd2 = t582;
    *(uint8_t*)0x7fff001fedd1 = t583;
    *(uint64_t*)0x7fff001fedd0 = v3063;

    // 0x18099f9ee: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3076;

    // 0x18099f9fd: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3089;

    // 0x18099fa0c: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v3102;

    // 0x18099fa1b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x18099fa3a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3139;

    // 0x18099fa9d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3230;

    // 0x18099fac8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3282;

    // 0x18099faf3: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v3334;

    // 0x18099fb21: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3386;

    // 0x18099fb35: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0xb7;
    *(uint8_t*)0x7fff001fecce = 0x80;
    *(uint8_t*)0x7fff001feccd = 0xa4;
    *(uint8_t*)0x7fff001feccc = 0x35;
    *(uint8_t*)0x7fff001feccb = 0x2a;
    *(uint8_t*)0x7fff001fecca = 0x69;
    *(uint8_t*)0x7fff001fecc9 = 0xa2;
    *(uint64_t*)0x7fff001fecc8 = v2896;

    // 0x18099fb49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3429;

    // 0x18099fb57: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t584;
    *(uint8_t*)0x7fff001fed6e = t585;
    *(uint8_t*)0x7fff001fed6d = t586;
    *(uint8_t*)0x7fff001fed6c = t587;
    *(uint8_t*)0x7fff001fed6b = t588;
    *(uint8_t*)0x7fff001fed6a = t589;
    *(uint8_t*)0x7fff001fed69 = t590;
    *(uint64_t*)0x7fff001fed68 = v3035;

    // 0x18099fb77: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t591;
    *(uint8_t*)0x7fff001fedf6 = t592;
    *(uint8_t*)0x7fff001fedf5 = t593;
    *(uint8_t*)0x7fff001fedf4 = t594;
    *(uint8_t*)0x7fff001fedf3 = t595;
    *(uint8_t*)0x7fff001fedf2 = t596;
    *(uint8_t*)0x7fff001fedf1 = t597;
    *(uint64_t*)0x7fff001fedf0 = v3479;

    // 0x18099fb80: mov ecx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x18099fb82: and ecx, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x18099fb86: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint32_t*)0x7fff001fedd8 = v3499;

    // 0x18099fb89: lea esi, [rax + 8]
    *(bytes<0>*)<sym> = t603;

    // 0x18099fb8c: and esi, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x18099fb98: mov eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x18099fb9a: and eax, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x18099fba3: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = t607;
    *(uint8_t*)0x7fff001fed52 = t608;
    *(uint8_t*)0x7fff001fed51 = t609;
    *(uint32_t*)0x7fff001fed50 = v3541;

    // 0x18099fba9: cmp esi, edx
    *(bytes<0>*)<sym> = t610;

    // 0x18099fbab: mov eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x18099fbb0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t611;
    *(uint8_t*)0x7fff001fee2e = t612;
    *(uint8_t*)0x7fff001fee2d = t613;
    *(uint8_t*)0x7fff001fee2c = t614;
    *(uint8_t*)0x7fff001fee2b = t615;
    *(uint8_t*)0x7fff001fee2a = t616;
    *(uint8_t*)0x7fff001fee29 = t617;
    *(uint64_t*)0x7fff001fee28 = v3531;

    // 0x18099fbb4: adc eax, 0
    *(bytes<0>*)<sym> = t618;

    // 0x18099fbc0: and ecx, edi
    *(bytes<0>*)<sym> = t619;

    // 0x18099fbc8: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t620;
    *(uint8_t*)0x7fff001fedfe = t621;
    *(uint8_t*)0x7fff001fedfd = t622;
    *(uint8_t*)0x7fff001fedfc = t623;
    *(uint8_t*)0x7fff001fedfb = t624;
    *(uint8_t*)0x7fff001fedfa = t625;
    *(uint8_t*)0x7fff001fedf9 = t626;
    *(uint64_t*)0x7fff001fedf8 = v3529;

    // 0x18099fbd0: cmp ecx, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x18099fbd2: mov eax, edx
    *(bytes<0>*)<sym> = t628;

    // 0x18099fbd7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t629;
    *(uint8_t*)0x7fff001fedbe = t630;
    *(uint8_t*)0x7fff001fedbd = t631;
    *(uint8_t*)0x7fff001fedbc = t632;
    *(uint8_t*)0x7fff001fedbb = t633;
    *(uint8_t*)0x7fff001fedba = t634;
    *(uint8_t*)0x7fff001fedb9 = t635;
    *(uint64_t*)0x7fff001fedb8 = v3632;

    // 0x18099fbdf: movzx eax, ax
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x18099fbfc: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t638;
    *(uint8_t*)0x7fff001fed9e = t639;
    *(uint8_t*)0x7fff001fed9d = t640;
    *(uint8_t*)0x7fff001fed9c = t641;
    *(uint8_t*)0x7fff001fed9b = t642;
    *(uint8_t*)0x7fff001fed9a = t643;
    *(uint8_t*)0x7fff001fed99 = t644;
    *(uint64_t*)0x7fff001fed98 = v3695;

    // 0x18099fc0f: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2956;

    // 0x18099fc1a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v3738;

    // 0x18099fc2e: lea r9d, [r13 + 0xc]
    *(bytes<0>*)<sym> = t652;

    // 0x18099fc32: and r9d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x18099fc37: cmp r9d, 0xc
    *(bytes<0>*)<sym> = t654;

    // 0x18099fc3e: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t655;

    // 0x18099fc4e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t656;

    // 0x18099fc57: and edx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x18099fc59: add edx, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x18099fc68: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t659;
    *(uint8_t*)0x7fff001fed36 = t660;
    *(uint8_t*)0x7fff001fed35 = t661;
    *(uint8_t*)0x7fff001fed34 = t662;
    *(uint8_t*)0x7fff001fed33 = t663;
    *(uint8_t*)0x7fff001fed32 = t664;
    *(uint8_t*)0x7fff001fed31 = t665;
    *(uint64_t*)0x7fff001fed30 = v3871;

    // 0x18099fc84: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3195;

    // 0x18099fc98: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t666;
    *(uint8_t*)0x7fff001fed3e = t667;
    *(uint8_t*)0x7fff001fed3d = t668;
    *(uint8_t*)0x7fff001fed3c = t669;
    *(uint8_t*)0x7fff001fed3b = t670;
    *(uint8_t*)0x7fff001fed3a = t671;
    *(uint8_t*)0x7fff001fed39 = t672;
    *(uint64_t*)0x7fff001fed38 = v3945;

    // 0x18099fd07: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fd0f: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fd19: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xee;
    *(uint64_t*)0x7fff001febc0 = v2673;

    // 0x18099fd2f: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x62ef;

    // 0x18099fd4d: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fd9e: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fda9: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fdba: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fdc8: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fde0: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fdec: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099fe08: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x5564;

    // 0x18099fe36: lea eax, [r8 + 0x10]
    *(bytes<0>*)<sym> = t673;

    // 0x18099fe3f: and eax, esi
    *(bytes<0>*)<sym> = t674;

    // 0x18099fe41: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t675;

    // 0x18099fe4b: adc eax, 0
    *(bytes<0>*)<sym> = t676;

    // 0x18099fe57: and ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x18099fe59: cmp ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t678;

    // 0x18099fe78: movzx eax, ax
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x18099fe92: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t681;
    *(uint8_t*)0x7fff001fed46 = t682;
    *(uint8_t*)0x7fff001fed45 = t683;
    *(uint8_t*)0x7fff001fed44 = t684;
    *(uint8_t*)0x7fff001fed43 = t685;
    *(uint8_t*)0x7fff001fed42 = t686;
    *(uint8_t*)0x7fff001fed41 = t687;
    *(uint64_t*)0x7fff001fed40 = v4683;

    // 0x18099fe9c: mov eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x18099fe9e: shr eax, 2
    *(bytes<0>*)<sym> = t689;

    // 0x18099fea7: and eax, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x18099feaa: imul esi, eax, 0xbca
    *(bytes<0>*)<sym> = t691;

    // 0x18099feb2: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t692;
    *(uint8_t*)0x7fff001fed12 = t693;
    *(uint8_t*)0x7fff001fed11 = t694;
    *(uint32_t*)0x7fff001fed10 = v4718;

    // 0x18099feba: shl eax, 0xc
    *(bytes<0>*)<sym> = t695;

    // 0x18099febf: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = t696;
    *(uint8_t*)0x7fff001feca2 = t697;
    *(uint8_t*)0x7fff001feca1 = t698;
    *(uint32_t*)0x7fff001feca0 = v4742;

    // 0x18099fec5: mov eax, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x18099fec7: shr eax, 0xe
    *(bytes<0>*)<sym> = t699;

    // 0x18099feca: and eax, r8d
    *(bytes<0>*)<sym> = t700;

    // 0x18099fecd: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = t701;
    *(uint8_t*)0x7fff001fee16 = t702;
    *(uint8_t*)0x7fff001fee15 = t703;
    *(uint8_t*)0x7fff001fee14 = t704;
    *(uint32_t*)0x7fff001fee14 = v4770;

    // 0x18099fed0: imul ecx, eax, 0x8c5
    *(bytes<0>*)<sym> = t705;

    // 0x18099fed9: shl r8d, 0xc
    *(bytes<0>*)<sym> = t706;

    // 0x18099fedd: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t707;
    *(uint8_t*)0x7fff001fec9e = t708;
    *(uint8_t*)0x7fff001fec9d = t709;
    *(uint8_t*)0x7fff001fec9c = t710;
    *(uint8_t*)0x7fff001fec9b = t711;
    *(uint8_t*)0x7fff001fec9a = t712;
    *(uint8_t*)0x7fff001fec99 = t713;
    *(uint64_t*)0x7fff001fec98 = v4793;

    // 0x18099fee4: imul eax, edx, 0x8c5
    *(bytes<0>*)<sym> = t714;

    // 0x18099feea: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t715;
    *(uint8_t*)0x7fff001fed2e = t716;
    *(uint8_t*)0x7fff001fed2d = t717;
    *(uint8_t*)0x7fff001fed2c = t718;
    *(uint8_t*)0x7fff001fed2b = t719;
    *(uint8_t*)0x7fff001fed2a = t720;
    *(uint8_t*)0x7fff001fed29 = t721;
    *(uint64_t*)0x7fff001fed28 = v4812;

    // 0x18099fef1: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t722;

    // 0x18099fef8: add r9d, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x18099fefb: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t724;
    *(uint8_t*)0x7fff001fec96 = t725;
    *(uint8_t*)0x7fff001fec95 = t726;
    *(uint8_t*)0x7fff001fec94 = t727;
    *(uint8_t*)0x7fff001fec93 = t728;
    *(uint8_t*)0x7fff001fec92 = t729;
    *(uint8_t*)0x7fff001fec91 = t730;
    *(uint64_t*)0x7fff001fec90 = v4833;

    // 0x18099ff11: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4852;

    // 0x18099ff30: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t731;
    *(uint8_t*)0x7fff001fed4e = t732;
    *(uint8_t*)0x7fff001fed4d = t733;
    *(uint8_t*)0x7fff001fed4c = t734;
    *(uint8_t*)0x7fff001fed4b = t735;
    *(uint8_t*)0x7fff001fed4a = t736;
    *(uint8_t*)0x7fff001fed49 = t737;
    *(uint64_t*)0x7fff001fed48 = v4904;

    // 0x18099ff3c: and r14d, edi
    *(bytes<0>*)<sym> = t738;

    // 0x18099ff42: and eax, edi
    *(bytes<0>*)<sym> = t739;

    // 0x18099ff4c: and edi, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x18099ff4e: and edx, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x18099ff53: and r9d, 0xc89
    *(bytes<0>*)<sym> = t741;

    // 0x18099ff5a: add r9d, r9d
    *(bytes<0>*)<sym> = t742;

    // 0x18099ff5d: neg r9d
    *(bytes<0>*)<sym> = t743;

    // 0x18099ff60: add r9d, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x18099ff63: add r9d, 0x4c89
    *(bytes<0>*)<sym> = t745;

    // 0x18099ff73: lea r15d, [r8 + r11]
    *(bytes<0>*)<sym> = t746;

    // 0x18099ff80: and r10d, r8d
    *(bytes<0>*)<sym> = t747;

    // 0x18099ff89: and ebx, r8d
    *(bytes<0>*)<sym> = t740;

    // 0x18099ff8c: and r15d, r8d
    *(bytes<0>*)<sym> = t748;

    // 0x18099ff8f: and r9d, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x18099ff92: mov dword ptr [rbp - 0xd0], r9d
    *(uint8_t*)0x7fff001fed63 = t750;
    *(uint8_t*)0x7fff001fed62 = t751;
    *(uint8_t*)0x7fff001fed61 = t752;
    *(uint32_t*)0x7fff001fed60 = v5042;

    // 0x18099ffa3: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099ffaa: mov dword ptr [rbp - 0x180], r8d
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18099ffb7: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099ffc0: cmp r15d, r11d
    *(bytes<0>*)<sym> = t753;

    // 0x18099ffc6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5130;

    // 0x18099ffca: imul edx, dword ptr [rbp - 0x120], 0xf88
    *(bytes<0>*)<sym> = t754;

    // 0x18099ffd4: imul edi, dword ptr [rbp - 0x1c], 0xbca
    *(bytes<0>*)<sym> = t755;

    // 0x18099ffdb: add edi, edx
    *(bytes<0>*)<sym> = t756;

    // 0x18099ffeb: and edx, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x18099ffee: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t758;
    *(uint8_t*)0x7fff001fec1e = t759;
    *(uint8_t*)0x7fff001fec1d = t760;
    *(uint8_t*)0x7fff001fec1c = t761;
    *(uint8_t*)0x7fff001fec1b = t762;
    *(uint8_t*)0x7fff001fec1a = t763;
    *(uint8_t*)0x7fff001fec19 = t764;
    *(uint64_t*)0x7fff001fec18 = v5174;

    // 0x18099fff5: imul edx, edx, 0x8c5
    *(bytes<0>*)<sym> = t765;

    // 0x18099fffb: add edx, edi
    *(bytes<0>*)<sym> = t766;

    // 0x18099fffd: shr ecx, 0xc
    *(bytes<0>*)<sym> = t767;

    // 0x1809a0000: shr esi, 0xc
    *(bytes<0>*)<sym> = t768;

    // 0x1809a0003: add esi, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1809a0005: add esi, edx
    *(bytes<0>*)<sym> = t770;

    // 0x1809a000a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t771;
    *(uint8_t*)0x7fff001fec86 = t772;
    *(uint8_t*)0x7fff001fec85 = t773;
    *(uint8_t*)0x7fff001fec84 = t774;
    *(uint8_t*)0x7fff001fec83 = t775;
    *(uint8_t*)0x7fff001fec82 = t776;
    *(uint8_t*)0x7fff001fec81 = t777;
    *(uint64_t*)0x7fff001fec80 = v4932;

    // 0x1809a0013: shr edx, 0xf
    *(bytes<0>*)<sym> = t778;

    // 0x1809a0018: cmp dword ptr [rbp - 0x108], r14d
    *(bytes<0>*)<sym> = t779;

    // 0x1809a0022: cmp ecx, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x1809a0025: adc eax, esi
    *(bytes<0>*)<sym> = t781;

    // 0x1809a002d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t782;
    *(uint8_t*)0x7fff001fecd6 = t783;
    *(uint8_t*)0x7fff001fecd5 = t784;
    *(uint8_t*)0x7fff001fecd4 = t785;
    *(uint8_t*)0x7fff001fecd3 = t786;
    *(uint8_t*)0x7fff001fecd2 = t787;
    *(uint8_t*)0x7fff001fecd1 = t788;
    *(uint64_t*)0x7fff001fecd0 = v5289;

    // 0x1809a0034: shl r9d, 9
    *(bytes<0>*)<sym> = t789;

    // 0x1809a0038: or r9d, edx
    *(bytes<0>*)<sym> = t790;

    // 0x1809a003d: shr eax, 0xe
    *(bytes<0>*)<sym> = t791;

    // 0x1809a0040: shl esi, 0xa
    *(bytes<0>*)<sym> = t792;

    // 0x1809a0043: or esi, eax
    *(bytes<0>*)<sym> = t793;

    // 0x1809a005a: and r9d, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x1809a0067: and ebx, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x1809a0072: cmp dx, r15w
    *(bytes<0>*)<sym> = t795;

    // 0x1809a007a: shr r10d, 0xe
    *(bytes<0>*)<sym> = t796;

    // 0x1809a0082: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t797;

    // 0x1809a0085: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t798;
    *(uint8_t*)0x7fff001fecf6 = t799;
    *(uint8_t*)0x7fff001fecf5 = t800;
    *(uint8_t*)0x7fff001fecf4 = t801;
    *(uint8_t*)0x7fff001fecf3 = t802;
    *(uint8_t*)0x7fff001fecf2 = t803;
    *(uint8_t*)0x7fff001fecf1 = t804;
    *(uint64_t*)0x7fff001fecf0 = v5440;

    // 0x1809a008c: add eax, eax
    *(bytes<0>*)<sym> = t805;

    // 0x1809a008e: or eax, r10d
    *(bytes<0>*)<sym> = t806;

    // 0x1809a0091: and eax, 0x6875
    *(bytes<0>*)<sym> = t807;

    // 0x1809a009b: add ecx, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1809a00a0: sub ecx, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x1809a00a3: sub ecx, eax
    *(bytes<0>*)<sym> = t810;

    // 0x1809a00a7: shl ecx, 0xf
    *(bytes<0>*)<sym> = t811;

    // 0x1809a00aa: or ecx, edx
    *(bytes<0>*)<sym> = t812;

    // 0x1809a00ac: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = t813;
    *(uint8_t*)0x7fff001fed62 = t814;
    *(uint8_t*)0x7fff001fed61 = t815;
    *(uint32_t*)0x7fff001fed60 = v5519;

    // 0x1809a00c9: shr r15d, 6
    *(bytes<0>*)<sym> = t816;

    // 0x1809a00d9: shr r10d, 5
    *(bytes<0>*)<sym> = t817;

    // 0x1809a00e8: and r14d, edx
    *(bytes<0>*)<sym> = t818;

    // 0x1809a00eb: and edi, edx
    *(bytes<0>*)<sym> = t819;

    // 0x1809a00ed: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = t820;
    *(uint8_t*)0x7fff001fecea = t821;
    *(uint8_t*)0x7fff001fece9 = t822;
    *(uint32_t*)0x7fff001fece8 = v5609;

    // 0x1809a00f3: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0107: and r11d, edx
    *(bytes<0>*)<sym> = t794;

    // 0x1809a0110: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0122: cmp r14d, edx
    *(bytes<0>*)<sym> = t823;

    // 0x1809a0129: test dword ptr [rbp - 0x140], 0x7fff
    *(bytes<0>*)<sym> = t824;

    // 0x1809a0141: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a014b: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a015e: shr ebx, 0xe
    *(bytes<0>*)<sym> = t825;

    // 0x1809a0161: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t826;

    // 0x1809a0167: add eax, r8d
    *(bytes<0>*)<sym> = t827;

    // 0x1809a016a: neg eax
    *(bytes<0>*)<sym> = t828;

    // 0x1809a016c: test eax, 0x7fff
    *(bytes<0>*)<sym> = t829;

    // 0x1809a0177: cmp word ptr [rbp - 0x148], r14w
    *(bytes<0>*)<sym> = t830;

    // 0x1809a01b3: movzx eax, cl
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x1809a01b6: shl eax, 0x1e
    *(bytes<0>*)<sym> = t833;

    // 0x1809a01c4: and edi, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x1809a01c6: or edi, eax
    *(bytes<0>*)<sym> = t835;

    // 0x1809a01c8: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = t836;
    *(uint8_t*)0x7fff001fed62 = t837;
    *(uint8_t*)0x7fff001fed61 = t838;
    *(uint32_t*)0x7fff001fed60 = v5899;

    // 0x1809a01d2: lea eax, [r11 + 0x14]
    *(bytes<0>*)<sym> = t839;

    // 0x1809a01db: and eax, edi
    *(bytes<0>*)<sym> = t840;

    // 0x1809a01dd: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t841;

    // 0x1809a01e7: adc eax, 0
    *(bytes<0>*)<sym> = t842;

    // 0x1809a01f3: and ecx, edi
    *(bytes<0>*)<sym> = t843;

    // 0x1809a01f5: cmp ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t844;

    // 0x1809a0214: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5996;

    // 0x1809a0218: movzx eax, ax
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x1809a022f: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t847;
    *(uint8_t*)0x7fff001fecae = t848;
    *(uint8_t*)0x7fff001fecad = t849;
    *(uint8_t*)0x7fff001fecac = t850;
    *(uint8_t*)0x7fff001fecab = t851;
    *(uint8_t*)0x7fff001fecaa = t852;
    *(uint8_t*)0x7fff001feca9 = t853;
    *(uint64_t*)0x7fff001feca8 = v6029;

    // 0x1809a0245: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5833;

    // 0x1809a024e: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v6049;

    // 0x1809a026d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t854;
    *(uint8_t*)0x7fff001fecb6 = t855;
    *(uint8_t*)0x7fff001fecb5 = t856;
    *(uint8_t*)0x7fff001fecb4 = t857;
    *(uint8_t*)0x7fff001fecb3 = t858;
    *(uint8_t*)0x7fff001fecb2 = t859;
    *(uint8_t*)0x7fff001fecb1 = t860;
    *(uint64_t*)0x7fff001fecb0 = v6114;

    // 0x1809a0279: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6058;

    // 0x1809a02c8: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a02d6: mov qword ptr [r14 + r11], rsi
    *(uint64_t*)0x7fff001feba0 = v6269;

    // 0x1809a02e1: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1809a02ea: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a02f4: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a031d: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a034d: mov dword ptr [rbp - 0x140], ebx
    *(uint32_t*)0x7fff001fecf0 = 0x751d;

    // 0x1809a0371: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a037c: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a038d: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a039b: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a03c3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a03c8: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a03e3: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a03f1: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0426: lea edx, [rax + 0x18]
    *(bytes<0>*)<sym> = t861;

    // 0x1809a042e: and edx, esi
    *(bytes<0>*)<sym> = t862;

    // 0x1809a0430: cmp edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t863;

    // 0x1809a0437: adc eax, 0
    *(bytes<0>*)<sym> = t864;

    // 0x1809a0443: and ecx, esi
    *(bytes<0>*)<sym> = t865;

    // 0x1809a0445: cmp ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t866;

    // 0x1809a0453: movzx eax, ax
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x1809a048b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t869;
    *(uint8_t*)0x7fff001fecee = t870;
    *(uint8_t*)0x7fff001feced = t871;
    *(uint8_t*)0x7fff001fecec = t872;
    *(uint8_t*)0x7fff001feceb = t873;
    *(uint8_t*)0x7fff001fecea = t874;
    *(uint8_t*)0x7fff001fece9 = t875;
    *(uint64_t*)0x7fff001fece8 = v6909;

    // 0x1809a04aa: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t876;
    *(uint8_t*)0x7fff001fecf6 = t877;
    *(uint8_t*)0x7fff001fecf5 = t878;
    *(uint8_t*)0x7fff001fecf4 = t879;
    *(uint8_t*)0x7fff001fecf3 = t880;
    *(uint8_t*)0x7fff001fecf2 = t881;
    *(uint8_t*)0x7fff001fecf1 = t882;
    *(uint64_t*)0x7fff001fecf0 = v6966;

    // 0x1809a04bd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd297133942652c8a;

    // 0x1809a04c6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7000;

    // 0x1809a050c: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1809a0556: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v7186;

    // 0x1809a0564: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7133;

    // 0x1809a057b: and dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1809a05b2: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a05b9: mov dword ptr [rbp - 0x210], ecx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1809a05c5: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a05ef: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v7405;

    // 0x1809a0614: cmp dword ptr [rbp - 0x58], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0633: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0636: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7223;

    // 0x1809a0640: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7523;

    // 0x1809a0659: mov dword ptr [rsi + rcx], r8d
    *(uint8_t*)0x7fff001feba3 = t836;
    *(uint8_t*)0x7fff001feba2 = t837;
    *(uint8_t*)0x7fff001feba1 = t838;
    *(uint32_t*)0x7fff001feba0 = v5899;

    // 0x1809a069d: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1809a06a3: cmp bx, di
    *(bytes<0>*)<sym> = 0x6722;

    // 0x1809a06af: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0710: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a072b: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a073d: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0747: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0758: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0771: mov dword ptr [r8 + rax], r14d
    *(uint32_t*)0x7fff001feba0 = 0x7a8efb38;

    // 0x1809a077b: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a0795: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x37dc;

    // 0x1809a07f0: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x18031da0b = 0x0;
    *(uint8_t*)0x18031da0a = 0x0;
    *(uint8_t*)0x18031da09 = 0x0;
    *(uint8_t*)0x18031da08 = 0x0;
    *(uint32_t*)0x18031da08 = 0x0;

    // 0x1809a07f7: add eax, 0x1c
    *(bytes<0>*)<sym> = t883;

    // 0x1809a07ff: and eax, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x1809a0803: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t885;

    // 0x1809a080d: add esi, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x1809a081b: test esi, 0xffffff
    *(bytes<0>*)<sym> = t887;

    // 0x1809a0824: and edx, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x1809a0826: add edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t889;

    // 0x1809a0857: mov dword ptr [rbp - 0x158], edx
    *(uint32_t*)0x7fff001fecd8 = 0x1a0e6d5;

    // 0x1809a0877: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v8271;

    // 0x1809a0887: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t890;
    *(uint8_t*)0x7fff001fee2e = t891;
    *(uint8_t*)0x7fff001fee2d = t892;
    *(uint8_t*)0x7fff001fee2c = t893;
    *(uint8_t*)0x7fff001fee2b = t894;
    *(uint8_t*)0x7fff001fee2a = t895;
    *(uint8_t*)0x7fff001fee29 = t896;
    *(uint64_t*)0x7fff001fee28 = v8321;

    // 0x1809a08a6: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8364;

    // 0x1809a0920: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v8488;

    // 0x1809a0a0f: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v8753;

    // 0x1809a0a23: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8546;

    // 0x1809a0a5a: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v8846;

    // 0x1809a0a68: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xfa;
    *(uint8_t*)0x7fff001fecb6 = 0xc7;
    *(uint8_t*)0x7fff001fecb5 = 0xb9;
    *(uint8_t*)0x7fff001fecb4 = 0xf8;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0x83;
    *(uint8_t*)0x7fff001fecb1 = 0x69;
    *(uint64_t*)0x7fff001fecb0 = v8868;

    // 0x1809a0ab1: mov qword ptr [r9 + rax], r14
    *(uint8_t*)0x7fff001feba7 = 0xb4;
    *(uint8_t*)0x7fff001feba6 = 0x29;
    *(uint8_t*)0x7fff001feba5 = 0xb2;
    *(uint8_t*)0x7fff001feba4 = 0x56;
    *(uint8_t*)0x7fff001feba3 = 0x2b;
    *(uint8_t*)0x7fff001feba2 = 0x11;
    *(uint8_t*)0x7fff001feba1 = 0x28;
    *(uint64_t*)0x7fff001feba0 = v8428;

    // 0x1809a0acc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0x2e;
    *(uint8_t*)0x7fff001fed45 = 0xa2;
    *(uint8_t*)0x7fff001fed44 = 0xac;
    *(uint64_t*)0x7fff001fed40 = v8989;

    // 0x1809a0ae0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9011;

    // 0x1809a0b6d: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v9174;

    // 0x1809a0bab: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x18031da1f = 0x0;
    *(uint8_t*)0x18031da1e = 0x0;
    *(uint8_t*)0x18031da1d = 0x0;
    *(uint8_t*)0x18031da1c = 0x0;
    *(uint8_t*)0x18031da1b = 0x0;
    *(uint8_t*)0x18031da1a = 0x0;
    *(uint8_t*)0x18031da19 = 0x0;
    *(uint8_t*)0x18031da18 = 0x0;
    *(uint8_t*)0x18031da17 = 0x0;
    *(uint8_t*)0x18031da16 = 0x0;
    *(uint8_t*)0x18031da15 = 0x0;
    *(uint8_t*)0x18031da14 = 0x0;
    *(uint8_t*)0x18031da13 = 0x0;
    *(uint8_t*)0x18031da12 = 0x0;
    *(uint8_t*)0x18031da11 = 0x0;
    *(uint128_t*)0x18031da10 = 0x0;

    // 0x1809a0bcb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9288;

    // 0x1809a0c1e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2edce63d412d1f36;

    // 0x1809a0c24: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v9407;

    // 0x1809a0c6a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9472;

    // 0x1809a0c7b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x2;
    *(uint8_t*)0x7fff001fecee = 0x3e;
    *(uint8_t*)0x7fff001feced = 0xb1;
    *(uint8_t*)0x7fff001fecec = 0x8f;
    *(uint8_t*)0x7fff001feceb = 0x2d;
    *(uint8_t*)0x7fff001fecea = 0x80;
    *(uint8_t*)0x7fff001fece9 = 0x94;
    *(uint64_t*)0x7fff001fece8 = v9501;

    // 0x1809a0d1a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9688;

    // 0x1809a0d46: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9e2b7cf30cf6b55a;

    // 0x1809a0d4d: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v9753;

    // 0x1809a0d9a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x27036820e2886701;

    // 0x1809a0da0: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v9861;

    // 0x1809a0db8: mov qword ptr [rbp - 0x1e8], r9
    *(uint64_t*)0x7fff001fec48 = v9620;

    // 0x1809a0df2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x25b4d96dba8129ab;

    // 0x1809a0df8: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v9973;

    // 0x1809a0e30: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10039;

    // 0x1809a0e41: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x6d;
    *(uint8_t*)0x7fff001fecf6 = 0x4;
    *(uint8_t*)0x7fff001fecf5 = 0x3c;
    *(uint8_t*)0x7fff001fecf4 = 0x7f;
    *(uint8_t*)0x7fff001fecf3 = 0xc9;
    *(uint8_t*)0x7fff001fecf2 = 0xc0;
    *(uint8_t*)0x7fff001fecf1 = 0x2c;
    *(uint64_t*)0x7fff001fecf0 = v10068;

    // 0x1809a0e51: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v9720;

    // 0x1809a0e9c: mov ecx, esi
    *(bytes<0>*)<sym> = t897;

    // 0x1809a0ec7: mov ecx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x1809a0efd: mov ecx, esi
    *(bytes<0>*)<sym> = t899;

    // 0x1809a0f50: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10381;

    // 0x1809a0f85: mov ecx, edi
    *(bytes<0>*)<sym> = t900;

    // 0x1809a0fa7: cmp rsi, rax
    *(bytes<0>*)<sym> = t901;

    // 0x1809a0fd1: mov ecx, esi
    *(bytes<0>*)<sym> = t902;

    // 0x1809a1055: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x24;
    *(uint8_t*)0x7fff001fece6 = 0x8e;
    *(uint8_t*)0x7fff001fece5 = 0xf5;
    *(uint8_t*)0x7fff001fece4 = 0xd1;
    *(uint8_t*)0x7fff001fece3 = 0x89;
    *(uint8_t*)0x7fff001fece2 = 0x63;
    *(uint8_t*)0x7fff001fece1 = 0x15;
    *(uint64_t*)0x7fff001fece0 = v10713;

    // 0x1809a1074: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v10745;

    // 0x1809a107e: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10707;

    // 0x1809a1092: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10629;

    // 0x1809a109c: mov qword ptr [rbp - 0x1f0], rdi
    *(uint64_t*)0x7fff001fec40 = v10798;

    // 0x1809a10b7: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10834;

    // 0x1809a10de: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t903;
    *(uint8_t*)0x7fff001fec2e = t904;
    *(uint8_t*)0x7fff001fec2d = t905;
    *(uint8_t*)0x7fff001fec2c = t906;
    *(uint8_t*)0x7fff001fec2b = t907;
    *(uint8_t*)0x7fff001fec2a = t908;
    *(uint8_t*)0x7fff001fec29 = t909;
    *(uint64_t*)0x7fff001fec28 = v10868;

    // 0x1809a1107: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10893;

    // 0x1809a1150: lea ecx, [rbx + 1]
    *(bytes<0>*)<sym> = t910;

    // 0x1809a1169: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11018;

    // 0x1809a1177: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t911;
    *(uint8_t*)0x7fff001fec16 = t912;
    *(uint8_t*)0x7fff001fec15 = t913;
    *(uint8_t*)0x7fff001fec14 = t914;
    *(uint8_t*)0x7fff001fec13 = t915;
    *(uint8_t*)0x7fff001fec12 = t916;
    *(uint8_t*)0x7fff001fec11 = t917;
    *(uint64_t*)0x7fff001fec10 = v11040;

    // 0x1809a1196: and eax, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x1809a11ac: sub edx, r12d
    *(bytes<0>*)<sym> = t919;

    // 0x1809a11e7: cmp rdi, r10
    *(bytes<0>*)<sym> = t920;

    // 0x1809a11ee: add edx, r12d
    *(bytes<0>*)<sym> = t921;

    // 0x1809a11f3: or edi, r9d
    *(bytes<0>*)<sym> = t922;

    // 0x1809a11f9: cmp r15, r10
    *(bytes<0>*)<sym> = t923;

    // 0x1809a1203: cmp rbx, rsi
    *(bytes<0>*)<sym> = t924;

    // 0x1809a1206: adc r12d, edi
    *(bytes<0>*)<sym> = t925;

    // 0x1809a1209: add edx, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x1809a120c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t927;

    // 0x1809a120f: adc edx, r13d
    *(bytes<0>*)<sym> = t928;

    // 0x1809a1212: sub edx, r12d
    *(bytes<0>*)<sym> = t929;

    // 0x1809a1270: mov ecx, r15d
    *(bytes<0>*)<sym> = t930;

    // 0x1809a127e: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t931;
    *(uint8_t*)0x7fff001fec36 = t932;
    *(uint8_t*)0x7fff001fec35 = t933;
    *(uint8_t*)0x7fff001fec34 = t934;
    *(uint8_t*)0x7fff001fec33 = t935;
    *(uint8_t*)0x7fff001fec32 = t936;
    *(uint8_t*)0x7fff001fec31 = t937;
    *(uint64_t*)0x7fff001fec30 = v11422;

    // 0x1809a12a3: mov ecx, r15d
    *(bytes<0>*)<sym> = t930;

    // 0x1809a137e: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v11711;

    // 0x1809a1397: mov r11d, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1809a139f: and r11d, esi
    *(bytes<0>*)<sym> = t939;

    // 0x1809a13a2: shl r11d, 3
    *(bytes<0>*)<sym> = t940;

    // 0x1809a13a6: mov ecx, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1809a13a8: and ecx, 0x1ff000
    *(bytes<0>*)<sym> = t941;

    // 0x1809a13ae: lea ecx, [r11 + rcx*8]
    *(bytes<0>*)<sym> = t942;

    // 0x1809a13b9: mov r10d, edx
    *(bytes<0>*)<sym> = t943;

    // 0x1809a13bc: and r10d, esi
    *(bytes<0>*)<sym> = t944;

    // 0x1809a13bf: shl r10d, 3
    *(bytes<0>*)<sym> = t945;

    // 0x1809a13c3: mov edi, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1809a13c5: shr edi, 0x15
    *(bytes<0>*)<sym> = t946;

    // 0x1809a13c8: and edi, 7
    *(bytes<0>*)<sym> = t947;

    // 0x1809a13cb: mov r9d, edx
    *(bytes<0>*)<sym> = t943;

    // 0x1809a13ce: and r9d, 0xfffff000
    *(bytes<0>*)<sym> = t948;

    // 0x1809a13d5: lea ebx, [r10 + r9*8]
    *(bytes<0>*)<sym> = t949;

    // 0x1809a13d9: or edi, ebx
    *(bytes<0>*)<sym> = t950;

    // 0x1809a13db: and ebx, 0xfffff8
    *(bytes<0>*)<sym> = t951;

    // 0x1809a13e1: cmp ecx, r11d
    *(bytes<0>*)<sym> = t952;

    // 0x1809a13e4: adc edi, 0
    *(bytes<0>*)<sym> = t953;

    // 0x1809a13f6: and r11d, edi
    *(bytes<0>*)<sym> = t954;

    // 0x1809a1400: mov r9d, edi
    *(bytes<0>*)<sym> = t955;

    // 0x1809a1403: and r9d, esi
    *(bytes<0>*)<sym> = t956;

    // 0x1809a1406: shr edx, 0x15
    *(bytes<0>*)<sym> = t957;

    // 0x1809a1409: and edx, 7
    *(bytes<0>*)<sym> = t958;

    // 0x1809a140c: and edi, 0x1000
    *(bytes<0>*)<sym> = t959;

    // 0x1809a1415: cmp r10d, ebx
    *(bytes<0>*)<sym> = t960;

    // 0x1809a141c: cmp r11d, ebx
    *(bytes<0>*)<sym> = t961;

    // 0x1809a141f: lea edx, [rdx + r9*8]
    *(bytes<0>*)<sym> = t962;

    // 0x1809a1423: lea edx, [rdx + rdi*8]
    *(bytes<0>*)<sym> = t963;

    // 0x1809a1426: adc r14d, edx
    *(bytes<0>*)<sym> = t964;

    // 0x1809a148c: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = t965;
    *(uint8_t*)0x7fff001fec46 = t966;
    *(uint8_t*)0x7fff001fec45 = t967;
    *(uint8_t*)0x7fff001fec44 = t968;
    *(uint8_t*)0x7fff001fec43 = t969;
    *(uint8_t*)0x7fff001fec42 = t970;
    *(uint8_t*)0x7fff001fec41 = t971;
    *(uint64_t*)0x7fff001fec40 = v12072;

    // 0x1809a14b7: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t972;
    *(uint8_t*)0x7fff001fec4e = t973;
    *(uint8_t*)0x7fff001fec4d = t974;
    *(uint8_t*)0x7fff001fec4c = t975;
    *(uint8_t*)0x7fff001fec4b = t976;
    *(uint8_t*)0x7fff001fec4a = t977;
    *(uint8_t*)0x7fff001fec49 = t978;
    *(uint64_t*)0x7fff001fec48 = v12107;

    // 0x1809a14db: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t979;
    *(uint8_t*)0x7fff001feb4e = t980;
    *(uint8_t*)0x7fff001feb4d = t981;
    *(uint8_t*)0x7fff001feb4c = t982;
    *(uint8_t*)0x7fff001feb4b = t983;
    *(uint8_t*)0x7fff001feb4a = t984;
    *(uint8_t*)0x7fff001feb49 = t985;
    *(uint64_t*)0x7fff001feb48 = v12139;

    // 0x1809a1532: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xf0;
    *(uint64_t*)0x7fff001fec50 = v12213;

    // 0x1809a15b4: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t986;
    *(uint8_t*)0x7fff001fec5e = t987;
    *(uint8_t*)0x7fff001fec5d = t988;
    *(uint8_t*)0x7fff001fec5c = t989;
    *(uint8_t*)0x7fff001fec5b = t990;
    *(uint8_t*)0x7fff001fec5a = t991;
    *(uint8_t*)0x7fff001fec59 = t992;
    *(uint64_t*)0x7fff001fec58 = v12343;

    // 0x1809a15c5: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x8b;
    *(uint8_t*)0x7fff001fec76 = 0x78;
    *(uint8_t*)0x7fff001fec75 = 0x38;
    *(uint8_t*)0x7fff001fec74 = 0x64;
    *(uint64_t*)0x7fff001fec70 = v12230;

    // 0x1809a15f9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12405;

    // 0x1809a160c: mov dword ptr [rbp - 0x118], ebx
    *(uint32_t*)0x7fff001fed18 = 0x1e0;

    // 0x1809a161d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v12453;

    // 0x1809a1630: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12476;

    // 0x1809a164f: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v12518;

    // 0x1809a1675: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v12536;

    // 0x1809a168b: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v12561;

    // 0x1809a16ac: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12646;

    // 0x1809a170b: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1715: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a173e: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1747: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a174c: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1809a1768: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12946;

    // 0x1809a179c: cmp dword ptr [rbp - 8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a17a3: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a17c6: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13079;

    // 0x1809a17d4: mov dword ptr [rbp - 0x178], edx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1809a180e: cmp dword ptr [rbp - 0x48], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1830: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1849: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a186a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1944: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t993;
    *(uint8_t*)0x7fff001fec66 = t994;
    *(uint8_t*)0x7fff001fec65 = t995;
    *(uint8_t*)0x7fff001fec64 = t996;
    *(uint8_t*)0x7fff001fec63 = t997;
    *(uint8_t*)0x7fff001fec62 = t998;
    *(uint8_t*)0x7fff001fec61 = t999;
    *(uint64_t*)0x7fff001fec60 = v13638;

    // 0x1809a1989: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v13687;

    // 0x1809a19a6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13739;

    // 0x1809a19ba: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13782;

    // 0x1809a19d1: mov dword ptr [rbp - 0x240], ebx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1809a19d9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v13831;

    // 0x1809a19ec: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13866;

    // 0x1809a19fa: add ecx, dword ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = t1000;

    // 0x1809a1a06: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v13896;

    // 0x1809a1a19: add ecx, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x1809a1a1e: mov dword ptr [rbp - 0x244], r10d
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1809a1a4a: mov dword ptr [rbp - 0x23c], r13d
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1809a1a82: and eax, 0x4e4f78
    *(bytes<0>*)<sym> = t1002;

    // 0x1809a1a87: add eax, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x1809a1a8d: add edx, 0xffce4f78
    *(bytes<0>*)<sym> = t1004;

    // 0x1809a1a95: sub edx, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x1809a1ad7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14252;

    // 0x1809a1aed: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v14288;

    // 0x1809a1af1: and dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1809a1afe: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v14320;

    // 0x1809a1b08: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14350;

    // 0x1809a1b1f: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v14382;

    // 0x1809a1b26: and ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1809a1b28: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t1007;
    *(uint8_t*)0x7fff001fedb2 = t1008;
    *(uint8_t*)0x7fff001fedb1 = t1009;
    *(uint32_t*)0x7fff001fedb0 = v14400;

    // 0x1809a1b2e: mov dword ptr [rbp - 0x100], r15d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1809a1b38: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v14429;

    // 0x1809a1b3f: and esi, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1809a1b41: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = t1010;
    *(uint8_t*)0x7fff001feb96 = t1011;
    *(uint8_t*)0x7fff001feb95 = t1012;
    *(uint8_t*)0x7fff001feb94 = t1013;
    *(uint8_t*)0x7fff001feb93 = t1014;
    *(uint8_t*)0x7fff001feb92 = t1015;
    *(uint8_t*)0x7fff001feb91 = t1016;
    *(uint64_t*)0x7fff001feb90 = v14448;

    // 0x1809a1b48: and ebx, eax
    *(bytes<0>*)<sym> = t1017;

    // 0x1809a1b4a: mov dword ptr [rbp - 0x238], ebx
    *(uint8_t*)0x7fff001febfb = t1018;
    *(uint8_t*)0x7fff001febfa = t1019;
    *(uint8_t*)0x7fff001febf9 = t1020;
    *(uint8_t*)0x7fff001febf8 = t1021;
    *(uint32_t*)0x7fff001febf8 = v14466;

    // 0x1809a1b50: and r10d, eax
    *(bytes<0>*)<sym> = t1022;

    // 0x1809a1b53: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = t1023;
    *(uint8_t*)0x7fff001feb8e = t1024;
    *(uint8_t*)0x7fff001feb8d = t1025;
    *(uint8_t*)0x7fff001feb8c = t1026;
    *(uint8_t*)0x7fff001feb8b = t1027;
    *(uint8_t*)0x7fff001feb8a = t1028;
    *(uint8_t*)0x7fff001feb89 = t1029;
    *(uint64_t*)0x7fff001feb88 = v14482;

    // 0x1809a1b70: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x1809a1b89: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14540;

    // 0x1809a1b9d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14564;

    // 0x1809a1bac: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1bbb: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v14603;

    // 0x1809a1bc9: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1bd2: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1bd7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14655;

    // 0x1809a1be1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v14531;

    // 0x1809a1bf4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14504;

    // 0x1809a1bff: mov dword ptr [rbp - 0x1a0], ebx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1809a1c08: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14638;

    // 0x1809a1c1e: cmp dword ptr [rbp - 0x18], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1c27: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1809a1c3f: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v14824;

    // 0x1809a1c48: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v14845;

    // 0x1809a1c52: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x1809a1c5d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14875;

    // 0x1809a1c69: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x1809a1c75: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1c7b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14926;

    // 0x1809a1c8b: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v14943;

    // 0x1809a1c92: mov dword ptr [rbp - 0x25c], r9d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1809a1cab: cmp r15d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1cb2: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1809a1cc9: and eax, esi
    *(bytes<0>*)<sym> = t1030;

    // 0x1809a1cd0: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1d0e: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v15088;

    // 0x1809a1d1c: mov dword ptr [rbp - 0x250], edx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1809a1d27: mov dword ptr [rbp - 0x258], edx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x1809a1d2f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15124;

    // 0x1809a1d3c: cmp dword ptr [rbp - 0x16c], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1d46: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1809a1d53: cmp dword ptr [rbp - 0xf8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1d5f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15258;

    // 0x1809a1d90: mov dword ptr [rbp - 0x16c], r15d
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1809a1dad: mov dword ptr [rbp - 0x24c], r8d
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1809a1db6: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1809a1dbe: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15333;

    // 0x1809a1dcb: cmp ecx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1dd4: mov dword ptr [rbp - 0x234], edx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1809a1dde: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1e61: mov qword ptr [rbp - 0x298], r14
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v15598;

    // 0x1809a1e68: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1809a1e7f: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1809a1e8a: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1809a1e96: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v15626;

    // 0x1809a1e9d: cmp edi, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t1031;

    // 0x1809a1ea3: adc eax, 0
    *(bytes<0>*)<sym> = t1032;

    // 0x1809a1eaf: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1ee7: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15139;

    // 0x1809a1efd: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15448;

    // 0x1809a1f05: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1809a1f0e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15843;

    // 0x1809a1f29: mov dword ptr [rbp - 0x50], r11d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1809a1f30: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15894;

    // 0x1809a1f49: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a1f55: shr r8d, 0x17
    *(bytes<0>*)<sym> = t1033;

    // 0x1809a1f60: lea ebx, [r8 + rbx*2]
    *(bytes<0>*)<sym> = t1034;

    // 0x1809a1f9a: and ebx, r11d
    *(bytes<0>*)<sym> = t1035;

    // 0x1809a1fa4: shr edx, 0x17
    *(bytes<0>*)<sym> = t1036;

    // 0x1809a1fa7: lea edx, [rdx + rax*2]
    *(bytes<0>*)<sym> = t1037;

    // 0x1809a1faa: and edx, 0xa3
    *(bytes<0>*)<sym> = t1038;

    // 0x1809a1fb6: cmp edi, 0xce4f78
    *(bytes<0>*)<sym> = t1039;

    // 0x1809a1fbc: adc eax, 0
    *(bytes<0>*)<sym> = t1040;

    // 0x1809a1fc6: cmp edi, esi
    *(bytes<0>*)<sym> = t1041;

    // 0x1809a1fc8: sbb eax, edx
    *(bytes<0>*)<sym> = t1042;

    // 0x1809a1fca: add eax, 0x51
    *(bytes<0>*)<sym> = t1043;

    // 0x1809a2003: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1044;
    *(uint8_t*)0x7fff001fed9e = t1045;
    *(uint8_t*)0x7fff001fed9d = t1046;
    *(uint8_t*)0x7fff001fed9c = t1047;
    *(uint8_t*)0x7fff001fed9b = t1048;
    *(uint8_t*)0x7fff001fed9a = t1049;
    *(uint8_t*)0x7fff001fed99 = t1050;
    *(uint64_t*)0x7fff001fed98 = v16179;

    // 0x1809a2018: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t1051;
    *(uint8_t*)0x7fff001fec86 = t1052;
    *(uint8_t*)0x7fff001fec85 = t1053;
    *(uint8_t*)0x7fff001fec84 = t1054;
    *(uint8_t*)0x7fff001fec83 = t1055;
    *(uint8_t*)0x7fff001fec82 = t1056;
    *(uint8_t*)0x7fff001fec81 = t1057;
    *(uint64_t*)0x7fff001fec80 = v16196;

    // 0x1809a2046: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x73;
    *(uint8_t*)0x7fff001fecd6 = 0xf1;
    *(uint8_t*)0x7fff001fecd5 = 0x54;
    *(uint8_t*)0x7fff001fecd4 = 0x7c;
    *(uint8_t*)0x7fff001fecd3 = 0xf0;
    *(uint8_t*)0x7fff001fecd2 = 0xb3;
    *(uint8_t*)0x7fff001fecd1 = 0x74;
    *(uint64_t*)0x7fff001fecd0 = v16222;

    // 0x1809a2053: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v16253;

    // 0x1809a206a: imul eax, ecx
    *(bytes<0>*)<sym> = t1058;

    // 0x1809a2074: imul r15d, ecx
    *(bytes<0>*)<sym> = t1059;

    // 0x1809a207b: shl r9d, 0xc
    *(bytes<0>*)<sym> = t1060;

    // 0x1809a207f: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t1061;

    // 0x1809a2085: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1062;
    *(uint8_t*)0x7fff001fedb6 = t1063;
    *(uint8_t*)0x7fff001fedb5 = t1064;
    *(uint8_t*)0x7fff001fedb4 = t1065;
    *(uint8_t*)0x7fff001fedb3 = t1066;
    *(uint8_t*)0x7fff001fedb2 = t1067;
    *(uint8_t*)0x7fff001fedb1 = t1068;
    *(uint64_t*)0x7fff001fedb0 = v16281;

    // 0x1809a2089: add edi, r9d
    *(bytes<0>*)<sym> = t1069;

    // 0x1809a208c: imul r12d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1070;

    // 0x1809a2094: shl r10d, 0xc
    *(bytes<0>*)<sym> = t1071;

    // 0x1809a20ac: add eax, edi
    *(bytes<0>*)<sym> = t1072;

    // 0x1809a20e7: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16439;

    // 0x1809a20f4: add r9d, ecx
    *(bytes<0>*)<sym> = t1073;

    // 0x1809a20fa: add r9d, r10d
    *(bytes<0>*)<sym> = t1074;

    // 0x1809a211b: mov dword ptr [rbp - 8], r10d
    *(uint32_t*)0x7fff001fee28 = 0xf0b37495;

    // 0x1809a2125: and r10d, r9d
    *(bytes<0>*)<sym> = t1075;

    // 0x1809a2128: add r10d, r10d
    *(bytes<0>*)<sym> = t1076;

    // 0x1809a212e: sub r14d, r10d
    *(bytes<0>*)<sym> = t1077;

    // 0x1809a217e: imul edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1078;

    // 0x1809a2188: imul eax, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t1079;

    // 0x1809a2193: imul r11d, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t1080;

    // 0x1809a219b: add r11d, edx
    *(bytes<0>*)<sym> = t1081;

    // 0x1809a219e: add r11d, eax
    *(bytes<0>*)<sym> = t1082;

    // 0x1809a21a1: shr r15d, 0xc
    *(bytes<0>*)<sym> = t1083;

    // 0x1809a21a5: add r15d, r11d
    *(bytes<0>*)<sym> = t1084;

    // 0x1809a21a8: shr r12d, 0xc
    *(bytes<0>*)<sym> = t1085;

    // 0x1809a21ac: add r12d, r15d
    *(bytes<0>*)<sym> = t1086;

    // 0x1809a21cf: and r14d, eax
    *(bytes<0>*)<sym> = t1087;

    // 0x1809a21d2: mov dword ptr [rbp - 0x10], r14d
    *(uint8_t*)0x7fff001fee23 = t1088;
    *(uint8_t*)0x7fff001fee22 = t1089;
    *(uint8_t*)0x7fff001fee21 = t1090;
    *(uint32_t*)0x7fff001fee20 = v16795;

    // 0x1809a21d6: and r8d, eax
    *(bytes<0>*)<sym> = t1091;

    // 0x1809a21e0: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16827;

    // 0x1809a21e7: and r9d, eax
    *(bytes<0>*)<sym> = t1092;

    // 0x1809a21ea: and ebx, eax
    *(bytes<0>*)<sym> = t1093;

    // 0x1809a21ec: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t1094;
    *(uint8_t*)0x7fff001fee2e = t1095;
    *(uint8_t*)0x7fff001fee2d = t1096;
    *(uint8_t*)0x7fff001fee2c = t1097;
    *(uint8_t*)0x7fff001fee2b = t1098;
    *(uint8_t*)0x7fff001fee2a = t1099;
    *(uint8_t*)0x7fff001fee29 = t1100;
    *(uint64_t*)0x7fff001fee28 = v16854;

    // 0x1809a21f5: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x54;
    *(uint8_t*)0x7fff001fedd1 = 0x7c;
    *(uint32_t*)0x7fff001fedd0 = 0x547cf0;

    // 0x1809a21fb: cmp dword ptr [rbp - 0x80], r8d
    *(bytes<0>*)<sym> = t1101;

    // 0x1809a2203: cmp r9d, r8d
    *(bytes<0>*)<sym> = t1102;

    // 0x1809a2206: adc r10d, r12d
    *(bytes<0>*)<sym> = t1103;

    // 0x1809a220e: and eax, r10d
    *(bytes<0>*)<sym> = t1104;

    // 0x1809a2211: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t1105;
    *(uint8_t*)0x7fff001fed1e = t1106;
    *(uint8_t*)0x7fff001fed1d = t1107;
    *(uint8_t*)0x7fff001fed1c = t1108;
    *(uint8_t*)0x7fff001fed1b = t1109;
    *(uint8_t*)0x7fff001fed1a = t1110;
    *(uint8_t*)0x7fff001fed19 = t1111;
    *(uint64_t*)0x7fff001fed18 = v16925;

    // 0x1809a221a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a223a: add edx, r8d
    *(bytes<0>*)<sym> = t1112;

    // 0x1809a2245: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a224b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17017;

    // 0x1809a2253: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2273: cmp r12d, r14d
    *(bytes<0>*)<sym> = t1113;

    // 0x1809a2279: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = t1114;

    // 0x1809a227f: add edx, eax
    *(bytes<0>*)<sym> = t1115;

    // 0x1809a2284: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a22a5: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17077;

    // 0x1809a22bf: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1809a22cc: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x54;
    *(uint8_t*)0x7fff001fec79 = 0x7c;
    *(uint32_t*)0x7fff001fec78 = 0x547cf0;

    // 0x1809a22d5: mov dword ptr [rbp - 0x90], r11d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1809a22e2: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x54;
    *(uint8_t*)0x7fff001fec71 = 0x7c;
    *(uint32_t*)0x7fff001fec70 = 0x547cf0;

    // 0x1809a22ec: and eax, r8d
    *(bytes<0>*)<sym> = t1116;

    // 0x1809a22ef: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = t1117;
    *(uint8_t*)0x7fff001fed2a = t1118;
    *(uint8_t*)0x7fff001fed29 = t1119;
    *(uint32_t*)0x7fff001fed28 = v17274;

    // 0x1809a22fc: cmp r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1120;

    // 0x1809a2304: mov dword ptr [rbp - 0x30], r11d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t1121;

    // 0x1809a2308: shr r9d, 0x17
    *(bytes<0>*)<sym> = t1122;

    // 0x1809a230c: lea r9d, [r9 + r10*2]
    *(bytes<0>*)<sym> = t1123;

    // 0x1809a232e: and r9d, eax
    *(bytes<0>*)<sym> = t1124;

    // 0x1809a2338: mov dword ptr [rbp - 0x218], ebx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1809a2347: and r9d, eax
    *(bytes<0>*)<sym> = t1125;

    // 0x1809a2355: mov dword ptr [rbp - 0x1c], r10d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x54;
    *(uint8_t*)0x7fff001fee15 = 0x7c;
    *(uint8_t*)0x7fff001fee14 = 0xf0;
    *(uint32_t*)0x7fff001fee14 = 0x547cf0;

    // 0x1809a235b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x54;
    *(uint8_t*)0x7fff001fecb9 = 0x7c;
    *(uint64_t*)0x7fff001fecb8 = v17442;

    // 0x1809a2362: add r9d, r11d
    *(bytes<0>*)<sym> = t1126;

    // 0x1809a2365: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = t1127;
    *(uint8_t*)0x7fff001fedaa = t1128;
    *(uint8_t*)0x7fff001feda9 = t1129;
    *(uint32_t*)0x7fff001feda8 = v17460;

    // 0x1809a236c: sub edx, r9d
    *(bytes<0>*)<sym> = t1130;

    // 0x1809a236f: and eax, edx
    *(bytes<0>*)<sym> = t1131;

    // 0x1809a2371: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = t1132;
    *(uint8_t*)0x7fff001fecfa = t1133;
    *(uint8_t*)0x7fff001fecf9 = t1134;
    *(uint32_t*)0x7fff001fecf8 = v17485;

    // 0x1809a237e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t1135;
    *(uint8_t*)0x7fff001fee2e = t1136;
    *(uint8_t*)0x7fff001fee2d = t1137;
    *(uint8_t*)0x7fff001fee2c = t1138;
    *(uint8_t*)0x7fff001fee2b = t1139;
    *(uint8_t*)0x7fff001fee2a = t1140;
    *(uint8_t*)0x7fff001fee29 = t1141;
    *(uint64_t*)0x7fff001fee28 = v17507;

    // 0x1809a238b: cmp dword ptr [rbp - 0x28], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a23ad: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17567;

    // 0x1809a23c7: cmp dword ptr [rbp - 0x260], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a23ed: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17636;

    // 0x1809a23f3: cmp dword ptr [rbp - 0x2d8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a23fe: cmp dword ptr [rbp - 0x254], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a240d: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1809a2418: cmp dword ptr [rbp - 0x190], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a242e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2444: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1809a244c: cmp dword ptr [rbp - 0x258], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2457: cmp dword ptr [rbp - 0x25c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2466: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1809a2485: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a248e: mov dword ptr [rbp - 0x38], r12d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1809a2494: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a249c: cmp dword ptr [rbp - 0x16c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a24b6: cmp dword ptr [rbp - 0x264], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a24d1: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a24e3: cmp dword ptr [rbp - 0xf8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a24ef: cmp dword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a250d: cmp dword ptr [rbp - 0x60], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2521: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a253a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2541: cmp dword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2557: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a25b1: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a25b9: test dword ptr [rbp - 0x90], 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a25d7: mov esi, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t1114;

    // 0x1809a25dd: add edx, esi
    *(bytes<0>*)<sym> = t1142;

    // 0x1809a25e2: and eax, esi
    *(bytes<0>*)<sym> = t1143;

    // 0x1809a25f4: cmp edx, r13d
    *(bytes<0>*)<sym> = t1144;

    // 0x1809a25fb: or esi, eax
    *(bytes<0>*)<sym> = t1145;

    // 0x1809a25ff: cmp edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a2608: cmp dword ptr [rbp - 0x218], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a261c: cmp dword ptr [rbp - 0x138], r13d
    *(bytes<0>*)<sym> = t1146;

    // 0x1809a2631: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0x8e;
    *(uint8_t*)0x7fff001fee45 = 0xf5;
    *(uint8_t*)0x7fff001fee44 = 0xd1;
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0x63;
    *(uint8_t*)0x7fff001fee41 = 0x15;
    *(uint64_t*)0x7fff001fee40 = v18484;

    // 0x1809a263b: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t1147;
    *(uint8_t*)0x7fff001fee4e = t1148;
    *(uint8_t*)0x7fff001fee4d = t1149;
    *(uint8_t*)0x7fff001fee4c = t1150;
    *(uint8_t*)0x7fff001fee4b = t1151;
    *(uint8_t*)0x7fff001fee4a = t1152;
    *(uint8_t*)0x7fff001fee49 = t1153;
    *(uint64_t*)0x7fff001fee48 = v18497;

    // 0x1809a2646: mov qword ptr [rax + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t1154;
    *(uint8_t*)0x7fff001fee7e = t1155;
    *(uint8_t*)0x7fff001fee7d = t1156;
    *(uint8_t*)0x7fff001fee7c = t1157;
    *(uint8_t*)0x7fff001fee7b = t1158;
    *(uint8_t*)0x7fff001fee7a = t1159;
    *(uint8_t*)0x7fff001fee79 = t1160;
    *(uint64_t*)0x7fff001fee78 = v18510;

    // 0x1809a2651: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t1161;
    *(uint8_t*)0x7fff001feebe = t1162;
    *(uint8_t*)0x7fff001feebd = t1163;
    *(uint8_t*)0x7fff001feebc = t1164;
    *(uint8_t*)0x7fff001feebb = t1165;
    *(uint8_t*)0x7fff001feeba = t1166;
    *(uint8_t*)0x7fff001feeb9 = t1167;
    *(uint64_t*)0x7fff001feeb8 = v18523;

    // 0x1809a265c: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v18536;

    // 0x1809a266a: mov qword ptr [rax + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t1168;
    *(uint8_t*)0x7fff001feece = t1169;
    *(uint8_t*)0x7fff001feecd = t1170;
    *(uint8_t*)0x7fff001feecc = t1171;
    *(uint8_t*)0x7fff001feecb = t1172;
    *(uint8_t*)0x7fff001feeca = t1173;
    *(uint8_t*)0x7fff001feec9 = t1174;
    *(uint64_t*)0x7fff001feec8 = v18549;

    // 0x1809a2678: mov qword ptr [rax + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t1175;
    *(uint8_t*)0x7fff001feee6 = t1176;
    *(uint8_t*)0x7fff001feee5 = t1177;
    *(uint8_t*)0x7fff001feee4 = t1178;
    *(uint8_t*)0x7fff001feee3 = t1179;
    *(uint8_t*)0x7fff001feee2 = t1180;
    *(uint8_t*)0x7fff001feee1 = t1181;
    *(uint64_t*)0x7fff001feee0 = v18562;

    // 0x1809a2686: mov qword ptr [rax + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t1182;
    *(uint8_t*)0x7fff001feefe = t1183;
    *(uint8_t*)0x7fff001feefd = t1184;
    *(uint8_t*)0x7fff001feefc = t1185;
    *(uint8_t*)0x7fff001feefb = t1186;
    *(uint8_t*)0x7fff001feefa = t1187;
    *(uint8_t*)0x7fff001feef9 = t1188;
    *(uint64_t*)0x7fff001feef8 = v18575;

    // 0x1809a2694: mov qword ptr [rax + 0xc0], r13
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v18588;

    // 0x1809a26a2: mov qword ptr [rax + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t1189;
    *(uint8_t*)0x7fff001fef0e = t1190;
    *(uint8_t*)0x7fff001fef0d = t1191;
    *(uint8_t*)0x7fff001fef0c = t1192;
    *(uint8_t*)0x7fff001fef0b = t1193;
    *(uint8_t*)0x7fff001fef0a = t1194;
    *(uint8_t*)0x7fff001fef09 = t1195;
    *(uint64_t*)0x7fff001fef08 = v18601;

    // 0x1809a26b0: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t1196;
    *(uint8_t*)0x7fff001fef36 = t1197;
    *(uint8_t*)0x7fff001fef35 = t1198;
    *(uint8_t*)0x7fff001fef34 = t1199;
    *(uint8_t*)0x7fff001fef33 = t1200;
    *(uint8_t*)0x7fff001fef32 = t1201;
    *(uint8_t*)0x7fff001fef31 = t1202;
    *(uint64_t*)0x7fff001fef30 = v18614;

    // 0x1809a26bf: cmp dword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v17460;

    // 0x1809a26c9: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1203;

    // 0x1809a26cc: or eax, edx
    *(bytes<0>*)<sym> = t1204;

    // 0x1809a2706: add r10d, esi
    *(bytes<0>*)<sym> = t1205;

    // 0x1809a2709: sub r10d, ecx
    *(bytes<0>*)<sym> = t1206;

    // 0x1809a27e5: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1207;
    *(uint8_t*)0x7fff001fefb6 = t1208;
    *(uint8_t*)0x7fff001fefb5 = t1209;
    *(uint8_t*)0x7fff001fefb4 = t1210;
    *(uint8_t*)0x7fff001fefb3 = t1211;
    *(uint8_t*)0x7fff001fefb2 = t1212;
    *(uint8_t*)0x7fff001fefb1 = t1213;
    *(uint64_t*)0x7fff001fefb0 = v19041;

    // 0x1809a28db: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v19297;

    // 0x1809a2900: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v19334;

    // 0x1809a2911: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v19353;

    // 0x1809a2918: mov qword ptr [r11 + 0x1b0], r8
    *(uint64_t*)0x7fff001feff0 = v19157;

    // 0x1803f1070: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1075;

    // 0x1803f107d: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1082;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t1214;
    *(uint8_t*)0x7fff001feff6 = t1215;
    *(uint8_t*)0x7fff001feff5 = t1216;
    *(uint8_t*)0x7fff001feff4 = t1217;
    *(uint8_t*)0x7fff001feff3 = t1218;
    *(uint8_t*)0x7fff001feff2 = t1219;
    *(uint8_t*)0x7fff001feff1 = t1220;
    *(uint64_t*)0x7fff001feff0 = v19623;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t1221;
    *(uint8_t*)0x7fff001fefee = t1222;
    *(uint8_t*)0x7fff001fefed = t1223;
    *(uint8_t*)0x7fff001fefec = t1224;
    *(uint8_t*)0x7fff001fefeb = t1225;
    *(uint8_t*)0x7fff001fefea = t1226;
    *(uint8_t*)0x7fff001fefe9 = t1227;
    *(uint64_t*)0x7fff001fefe8 = v19627;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v19637;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t1228;
    *(uint8_t*)0x7fff001fefde = t1229;
    *(uint8_t*)0x7fff001fefdd = t1230;
    *(uint8_t*)0x7fff001fefdc = t1231;
    *(uint8_t*)0x7fff001fefdb = t1232;
    *(uint8_t*)0x7fff001fefda = t1233;
    *(uint8_t*)0x7fff001fefd9 = t1234;
    *(uint64_t*)0x7fff001fefd8 = v19643;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1235;
    *(uint8_t*)0x7fff001fefd6 = t1236;
    *(uint8_t*)0x7fff001fefd5 = t1237;
    *(uint8_t*)0x7fff001fefd4 = t1238;
    *(uint8_t*)0x7fff001fefd3 = t1239;
    *(uint8_t*)0x7fff001fefd2 = t1240;
    *(uint8_t*)0x7fff001fefd1 = t1241;
    *(uint64_t*)0x7fff001fefd0 = v19601;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t1242;
    *(uint8_t*)0x7fff001fefce = t1243;
    *(uint8_t*)0x7fff001fefcd = t1244;
    *(uint8_t*)0x7fff001fefcc = t1245;
    *(uint8_t*)0x7fff001fefcb = t1246;
    *(uint8_t*)0x7fff001fefca = t1247;
    *(uint8_t*)0x7fff001fefc9 = t1248;
    *(uint64_t*)0x7fff001fefc8 = v19635;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1249;
    *(uint8_t*)0x0 = t1249;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1250;
    *(uint8_t*)0x0 = t1250;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1251;
    *(uint8_t*)0x0 = t1251;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1252;
    *(uint8_t*)0x0 = t1252;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1253;
    *(uint8_t*)0x0 = t1253;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1254;
    *(uint8_t*)0x0 = t1254;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1255;
    *(uint8_t*)0x0 = t1255;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1256;
    *(uint8_t*)0x0 = t1256;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1257;
    *(uint8_t*)0x0 = t1257;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1258;
    *(uint8_t*)0x0 = t1258;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1259;
    *(uint8_t*)0x0 = t1259;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1260;
    *(uint8_t*)0x0 = t1260;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1261;
    *(uint8_t*)0x0 = t1261;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1262;
    *(uint8_t*)0x0 = t1262;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1263;
    *(uint8_t*)0x0 = t1263;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1264;
    *(uint8_t*)0x0 = t1264;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1265;
    *(uint8_t*)0x0 = t1265;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1266;
    *(uint8_t*)0x0 = t1266;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1267;
    *(uint8_t*)0x0 = t1267;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1268;
    *(uint8_t*)0x0 = t1268;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1269;
    *(uint8_t*)0x0 = t1269;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1270;
    *(uint8_t*)0x0 = t1270;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1271;
    *(uint8_t*)0x0 = t1271;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1272;
    *(uint8_t*)0x0 = t1272;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1273;
    *(uint8_t*)0x0 = t1273;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1274;
    *(uint8_t*)0x0 = t1274;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1275;
    *(uint8_t*)0x0 = t1275;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1276;
    *(uint8_t*)0x0 = t1276;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1277;
    *(uint8_t*)0x0 = t1277;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1278;
    *(uint8_t*)0x0 = t1278;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1279;
    *(uint8_t*)0x0 = t1279;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1280;
    *(uint8_t*)0x0 = t1280;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1281;
    *(uint8_t*)0x0 = t1281;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1282;
    *(uint8_t*)0x0 = t1282;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1283;
    *(uint8_t*)0x0 = t1283;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1284;
    *(uint8_t*)0x0 = t1284;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1285;
    *(uint8_t*)0x0 = t1285;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1286;
    *(uint8_t*)0x0 = t1286;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1287;
    *(uint8_t*)0x0 = t1287;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1288;
    *(uint8_t*)0x0 = t1288;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1289;
    *(uint8_t*)0x0 = t1289;
```
