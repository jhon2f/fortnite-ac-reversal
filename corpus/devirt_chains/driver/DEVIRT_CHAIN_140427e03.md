# Devirtualized pseudocode — chain driver_140427e03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427e03` |
| seed | `0x515e1cf4310e125` |
| insns_emulated | `4000` |
| expected_insns | `4754` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140c6c84e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3690 |
| raw mem_writes | 2486 |
| stmts after lifting | 6176 |
| constant-only writes before fold | 3699 |
| constant-only writes after fold  | 3699 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 3057 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xa5ce438df3151d1a
   rcx = 0xadcad3d71de4a27a
   rdx = 0x1
   r12 = 0x1b035fcacfa702b
   r13 = 0xfffffffffffffb90
   rsp = 0x7fff001fecd0
   rip = 0x140c6c858
```

## CSE common sub-expressions

```
    t1 = (v8913 * v8915)
    t2 = -(v8931)
    t3 = (v8915 - v8935)
    t4 = -(v8935)
    t5 = (v8973 + v8995)
    t6 = (v8983 - v8995)
    t7 = (v8975 - v8995)
    t8 = (v8999 + v9023)
    t9 = (v9035 - v9023)
   t10 = (v9065 + v9027)
   t11 = zext<?>(v9092)
   t12 = zext<?>(v9095)
   t13 = zext<?>(v9105)
   t14 = zext<?>(v9108)
   t15 = zext<?>(v9116)
   t16 = zext<?>(v9125)
   t17 = zext<?>(v9134)
   t18 = zext<?>(v9142)
   t19 = zext<?>(v9151)
   t20 = zext<?>(v9154)
   t21 = zext<?>(v9163)
   t22 = (v9171 >> 0x1b)
   t23 = zext<?>(v9180)
   t24 = zext<?>(v9183)
   t25 = (v9191 >> 0x1a)
   t26 = zext<?>(v9200)
   t27 = concat(0x0, (((~(v9217) & ~(v9221)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v9233)
   t29 = zext<?>(v9244)
   t30 = zext<?>(v9253)
   t31 = (v9254 << 0x1b)
   t32 = (v9264 | v9164)
   t33 = zext<?>(v9278)
   t34 = (v9286 >> 0x36)
   t35 = (v9090 >> 0x35)
   t36 = zext<?>(v9302)
   t37 = zext<?>(v9310)
   t38 = zext<?>(v9318)
   t39 = zext<?>(v9326)
   t40 = concat(0x0, ((v9347 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v9351)
   t42 = concat(0x0, (((~(v9368) & ~(v9372)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v9376)
   t44 = zext<?>(v9384)
   t45 = concat(extract<63:16>(v9288), (extract<15:0>(v9288) + zext<?>(v9395)))
   t46 = zext<?>(v9409)
   t47 = zext<?>(v9418)
   t48 = (v9419 << 0x36)
   t49 = (v9271 & v9434)
   t50 = (v9436 | v9427)
   t51 = (v9452 * v9454)
   t52 = (v9456 - v9443)
   t53 = (v9468 + v9443)
   t54 = (v9443 * v9450)
   t55 = (v9474 - v9468)
   t56 = (v9492 * v9494)
   t57 = (v9496 - v9472)
   t58 = (v9524 * v9494)
   t59 = (v9526 - v9472)
   t60 = (v9538 - v9518)
   t61 = (v9518 + v9556)
   t62 = (v9560 + v9562)
   t63 = (v9508 - v9562)
   t64 = (v9580 - v9472)
   t65 = (v9590 - v9518)
   t66 = (v9598 - v9556)
   t67 = (v9564 + v9614)
   t68 = (v9606 - v9614)
   t69 = (v9634 + v9618)
   t70 = (v9657 * v9661)
   t71 = (v9667 + v9663)
   t72 = (v9731 - v9661)
   t73 = (v9712 - v9747)
   t74 = (v9669 + v9751)
   t75 = (v9771 - v9661)
   t76 = (v9789 - v9747)
   t77 = (v9779 + v9704)
   t78 = (v9805 + v9747)
   t79 = (v9821 + v9858)
   t80 = (v10182 * v10184)
   t81 = -(v10198)
   t82 = (v10206 - v10198)
   t83 = (v10256 + v10240)
   t84 = (v10790 * v10794)
   t85 = (v10800 + v10796)
   t86 = (v10792 * v10810)
   t87 = (v10812 + v9694)
   t88 = (v10816 - v10794)
   t89 = (v10838 - v10834)
   t90 = (v10802 + v10840)
   t91 = (v9694 + v10810)
   t92 = (v10856 - v10794)
   t93 = (v10878 - v10834)
   t94 = (v9704 + v10794)
   t95 = (v10898 + v10834)
   t96 = (v10914 + v10894)
   t97 = (v10794 - v10932)
   t98 = (v10947 + v10939)
   t99 = -(v11240)
  t100 = (v11252 + v11274)
  t101 = -(v11274)
  t102 = (v11294 + v11278)
  t103 = (v14147 & v14143)
  t104 = (v14156 * v12042)
  t105 = (v14162 & v14143)
  t106 = zext<?>(v14186)
  t107 = zext<?>(v14189)
  t108 = zext<?>(v14197)
  t109 = (v14206 & 0xfffffffffff00000)
  t110 = (v14198 + (v14208 * 0x2))
  t111 = (v14228 & v14215)
  t112 = (v14215 + v14145)
  t113 = (v14237 & v14143)
  t114 = (v14145 >> 0x28)
  t115 = zext<?>(v14274)
  t116 = (v14294 >> 0x27)
  t117 = (v14303 >> 0x28)
  t118 = zext<?>(v14312)
  t119 = zext<?>(v14331)
  t120 = (v14158 >> 0x27)
  t121 = zext<?>(v14354)
  t122 = zext<?>(v14362)
  t123 = zext<?>(v14378)
  t124 = zext<?>(v14387)
  t125 = (v14388 << 0x28)
  t126 = (v14396 | v14261)
  t127 = (v14410 - v14403)
  t128 = -(v14446)
  t129 = (v14448 & v14143)
  t130 = -(v14334)
  t131 = (v14465 & v14143)
  t132 = zext<?>(v14495)
  t133 = zext<?>(v14512)
  t134 = zext<?>(v14521)
  t135 = (v14522 << 0x28)
  t136 = (v14530 | v14480)
  t137 = (v14546 ^ v14544)
  t138 = (v14550 * v14544)
  t139 = (v14561 >> 0x3c)
  t140 = (v14570 >> 0x20)
  t141 = (v14572 >> (zext<64>(extract<7:0>(v14563)) & 0x3f))
  t142 = (v14588 ^ v14586)
  t143 = (v14590 * v14586)
  t144 = (v14601 >> 0x3c)
  t145 = (v14610 >> 0x20)
  t146 = (v14612 >> (zext<64>(extract<7:0>(v14603)) & 0x3f))
  t147 = (v14579 ^ v14557)
  t148 = (v14626 * v14544)
  t149 = (v14619 ^ v14597)
  t150 = (v14637 * v14586)
  t151 = (v14633 ^ v14644)
  t152 = (v14655 ^ v14648)
  t153 = (v14677 ^ v14664)
  t154 = (v14679 * v14664)
  t155 = (v14690 >> 0x3c)
  t156 = (v14699 >> 0x20)
  t157 = (v14701 >> (zext<64>(extract<7:0>(v14692)) & 0x3f))
  t158 = (v14708 ^ v14686)
  t159 = (v14715 * v14664)
  t160 = (v14722 ^ v14644)
  t161 = (v14744 ^ v14726)
  t162 = (v14746 | v14657)
  t163 = concat(0x0, ((v14765 == 1) ? 0x1 : 0x0))
  t164 = (v14771 ^ v14769)
  t165 = (v14773 * v14769)
  t166 = (v14784 >> 0x3c)
  t167 = (v14793 >> 0x20)
  t168 = (v14795 >> (zext<64>(extract<7:0>(v14786)) & 0x3f))
  t169 = (v14802 ^ v14780)
  t170 = (v14809 * v14769)
  t171 = (v14816 ^ v14644)
  t172 = concat(0x0, ((v14835 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v14841)
  t174 = (v14851 + v14403)
  t175 = (v14412 * v14842)
  t176 = (v14859 - v14084)
  t177 = (v14884 + v14867)
  t178 = (v15325 + v15327)
  t179 = (v15329 + 0x2)
  t180 = (v15337 & v15345)
  t181 = zext<?>(v15362)
  t182 = (v15363 << 0x28)
  t183 = (v15371 | v15347)
  t184 = (v15387 - v15378)
  t185 = (v15399 + v15378)
  t186 = (v15389 * v14871)
  t187 = (v15407 + v15415)
  t188 = (v15419 - v15297)
  t189 = (v16722 * v11977)
  t190 = (v16730 ^ v16728)
  t191 = (v16734 * v16728)
  t192 = (v16745 >> 0x3c)
  t193 = (v16754 >> 0x20)
  t194 = (v16756 >> (zext<64>(extract<7:0>(v16747)) & 0x3f))
  t195 = (v16763 ^ v16741)
  t196 = (v16779 ^ v16777)
  t197 = (v16781 * v16777)
  t198 = (v16792 >> 0x3c)
  t199 = (v16801 >> 0x20)
  t200 = (v16803 >> (zext<64>(extract<7:0>(v16794)) & 0x3f))
  t201 = (v16770 * v16728)
  t202 = (v16810 ^ v16788)
  t203 = (v16821 * v16777)
  t204 = (v16828 ^ v16817)
  t205 = (v16841 ^ v16839)
  t206 = (v16843 * v16839)
  t207 = (v16854 >> 0x3c)
  t208 = (v16863 >> 0x20)
  t209 = (v16865 >> (zext<64>(extract<7:0>(v16856)) & 0x3f))
  t210 = (v16879 ^ v16832)
  t211 = (v16872 ^ v16850)
  t212 = (v16901 * v16839)
  t213 = (v16908 ^ v16817)
  t214 = (v16919 ^ v16912)
  t215 = (v16981 | v16921)
  t216 = concat(extract<63:8>(v16921), ((v16988 == 1) ? 0x1 : 0x0))
  t217 = (v16994 ^ v16992)
  t218 = (v17009 * v16992)
  t219 = (v17020 >> 0x3c)
  t220 = (v17029 >> 0x20)
  t221 = (v17031 >> (zext<64>(extract<7:0>(v17022)) & 0x3f))
  t222 = concat(extract<63:8>(v16921), 0x0)
  t223 = (v17038 ^ v17016)
  t224 = (v17052 * v16992)
  t225 = (v17059 ^ v16817)
  t226 = (v17070 ^ v17063)
  t227 = concat(0x0, ((v17084 == 1) ? 0x1 : 0x0))
  t228 = (v17103 ^ v17101)
  t229 = (v17105 * v17101)
  t230 = (v17116 >> 0x3c)
  t231 = (v17125 >> 0x20)
  t232 = (v17127 >> (zext<64>(extract<7:0>(v17118)) & 0x3f))
  t233 = (v17134 ^ v17112)
  t234 = (v17163 * v17101)
  t235 = (v17170 ^ v16817)
  t236 = (v17174 - v16960)
  t237 = (v17225 ^ v17221)
  t238 = (v17227 * v17221)
  t239 = (v17238 >> 0x3c)
  t240 = (v17247 >> 0x20)
  t241 = (v17249 >> (zext<64>(extract<7:0>(v17240)) & 0x3f))
  t242 = (v17263 + v17202)
  t243 = (v17256 ^ v17234)
  t244 = (v17273 * v17221)
  t245 = (v17286 ^ v17284)
  t246 = (v17288 * v17284)
  t247 = (v17299 >> 0x3c)
  t248 = (v17308 >> 0x20)
  t249 = (v17310 >> (zext<64>(extract<7:0>(v17301)) & 0x3f))
  t250 = (v17317 ^ v17295)
  t251 = (v17324 * v17284)
  t252 = (v17280 ^ v17331)
  t253 = (v17342 ^ v17335)
  t254 = (v17353 ^ v17351)
  t255 = (v17355 * v17351)
  t256 = (v17366 >> 0x3c)
  t257 = (v17375 >> 0x20)
  t258 = (v17377 >> (zext<64>(extract<7:0>(v17368)) & 0x3f))
  t259 = (v17384 ^ v17362)
  t260 = (v17391 * v17351)
  t261 = (v17398 ^ v17331)
  t262 = (v17411 ^ v17409)
  t263 = (v17413 * v17409)
  t264 = (v17424 >> 0x3c)
  t265 = (v17433 >> 0x20)
  t266 = (v17435 >> (zext<64>(extract<7:0>(v17426)) & 0x3f))
  t267 = (v17449 ^ v17402)
  t268 = (v17451 | v17344)
  t269 = (v17442 ^ v17420)
  t270 = (v17465 * v17409)
  t271 = (v17472 ^ v17331)
  t272 = (v17483 ^ v17476)
  t273 = (v17485 | v17458)
  t274 = concat(0x0, ((v17560 == 0) ? 0x1 : 0x0))
  t275 = (v18273 ^ v18275)
  t276 = (v18277 * v18275)
  t277 = (v18288 >> 0x3c)
  t278 = (v18297 >> 0x20)
  t279 = (v18299 >> (zext<64>(extract<7:0>(v18290)) & 0x3f))
  t280 = (v18306 ^ v18284)
  t281 = (v18343 * v18275)
  t282 = (v18350 ^ v14644)
  t283 = (v18376 - v18378)
  t284 = (v18424 + v18416)
  t285 = zext<?>(v18548)
  t286 = zext<?>(v18553)
  t287 = zext<?>(v18561)
  t288 = zext<?>(v18570)
  t289 = zext<?>(v18575)
  t290 = (v18584 >> 0x1b)
  t291 = (v18593 >> 0x1b)
  t292 = zext<?>(v18602)
  t293 = (v18610 - v18528)
  t294 = zext<?>(v18677)
  t295 = zext<?>(v18680)
  t296 = zext<?>(v18688)
  t297 = zext<?>(v18696)
  t298 = (v18704 >> 0x1c)
  t299 = (v18713 >> 0x1c)
  t300 = zext<?>(v18722)
  t301 = zext<?>(v18725)
  t302 = concat(0x0, (((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, (((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v18767)
  t305 = zext<?>(v18778)
  t306 = zext<?>(v18786)
  t307 = zext<?>(v18795)
  t308 = zext<?>(v18804)
  t309 = (v18796 << 0x1c)
  t310 = (v18697 | v18812)
  t311 = (v18826 >> 0x37)
  t312 = (v18835 >> 0x37)
  t313 = zext<?>(v18844)
  t314 = (v18852 >> 0x38)
  t315 = (v18546 >> 0x38)
  t316 = concat(extract<63:8>(v18726), (((~(v18870) & ~(v18874)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v18878)
  t318 = concat(extract<63:8>(v18879), ((v18892 == 1) ? 0x1 : 0x0))
  t319 = concat(0x0, ((((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0) & ((v18892 == 1) ? 0x1 : 0x0)))
  t320 = concat(0x0, (((((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0) & ((v18892 == 1) ? 0x1 : 0x0)) | (((~(v18870) & ~(v18874)) == 1) ? 0x1 : 0x0)))
  t321 = concat(0x826b0035d94ecc, (((~(v18912) & ~(v18916)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v18954)
  t323 = zext<?>(v18963)
  t324 = concat(0x57d1e6e9fd1c03, ((v18977 == 1) ? 0x1 : 0x0))
  t325 = concat(0x0, ((((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0) & ((v18977 == 1) ? 0x1 : 0x0)))
  t326 = concat(0x0, (((((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0) & ((v18977 == 1) ? 0x1 : 0x0)) | (((~(v18912) & ~(v18916)) == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, ((((((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0) & ((v18977 == 1) ? 0x1 : 0x0)) | (((~(v18912) & ~(v18916)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18844)))
  t328 = concat(extract<63:8>(v18861), (extract<7:0>(v18861) + extract<7:0>(v18854)))
  t329 = concat(extract<63:8>(v18861), ((extract<7:0>(v18861) + extract<7:0>(v18854)) + (((((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0) & ((v18892 == 1) ? 0x1 : 0x0)) | (((~(v18870) & ~(v18874)) == 1) ? 0x1 : 0x0))))
  t330 = concat(extract<63:8>(v18861), (((extract<7:0>(v18861) + extract<7:0>(v18854)) + (((((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0) & ((v18892 == 1) ? 0x1 : 0x0)) | (((~(v18870) & ~(v18874)) == 1) ? 0x1 : 0x0))) - ((((((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0) & ((v18977 == 1) ? 0x1 : 0x0)) | (((~(v18912) & ~(v18916)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18844))))
  t331 = (v19027 & v18819)
  t332 = zext<?>(v19037)
  t333 = (v19038 << 0x38)
  t334 = (v19029 | v19040)
  t335 = (v19065 - v19067)
  t336 = (v19067 + v18651)
  t337 = (v19069 - v18651)
  t338 = (v19192 & v18551)
  t339 = (v19194 + v19194)
  t340 = (v18551 + v19209)
  t341 = (v19211 - v19201)
  t342 = (v19213 & v19223)
  t343 = (v19232 >> 0x29)
  t344 = (v19241 >> 0x28)
  t345 = zext<?>(v19252)
  t346 = zext<?>(v19268)
  t347 = (v19215 & v19223)
  t348 = zext<?>(v19292)
  t349 = zext<?>(v19301)
  t350 = (v19302 << 0x29)
  t351 = (v19310 | v19277)
  t352 = (v19324 * v19326)
  t353 = (v19332 * v19326)
  t354 = (v19326 - v19317)
  t355 = (v19348 + v19317)
  t356 = (v19328 - v19352)
  t357 = (v19364 - v19352)
  t358 = (v19370 - v19352)
  t359 = (v19334 - v19352)
  t360 = (v19517 * v19519)
  t361 = (v19519 - v19525)
  t362 = (v19527 - v19510)
  t363 = (v19535 + v19543)
  t364 = (v19521 + v19559)
  t365 = (v19567 - v19525)
  t366 = (v19575 - v19555)
  t367 = (v19545 - v19555)
  t368 = (v19555 + v19601)
  t369 = (v19620 + v19525)
  t370 = (v19745 | v16881)
  t371 = (v19243 - v19758)
  t372 = concat(extract<63:8>(v19525), 0x1)
  t373 = (v19747 | v16921)
  t374 = concat(extract<63:8>(v19664), ((v19782 == 0) ? 0x1 : 0x0))
  t375 = concat(extract<63:8>(v19664), (((v19782 == 0) ? 0x1 : 0x0) | 0x1))
  t376 = concat(extract<63:8>(v19664), ((((v19782 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t377 = zext<?>(v19862)
  t378 = (v19760 * v19865)
  t379 = (v19872 + v19758)
  t380 = (v20000 * v20002)
  t381 = (v20002 - v19993)
  t382 = (v20004 - v19993)
  t383 = (v19993 + v20018)
  t384 = (v20022 - v20018)
  t385 = (v20008 - v20018)
  t386 = (v19510 + v20321)
  t387 = (v20331 - v20323)
  t388 = (v20333 + v20341)
  t389 = (v19559 + v16732)
  t390 = (v20359 - v20361)
  t391 = (v20351 - v20321)
  t392 = (v20381 - v20377)
  t393 = (v20343 - v20377)
  t394 = (v20423 + v20321)
  t395 = (v20425 + v20377)
  t396 = (v20468 * v19865)
  t397 = (v20474 + v20470)
  t398 = (v20476 * v11990)
  t399 = (v20517 * v20321)
  t400 = (v20538 * v20536)
  t401 = (v20540 + v20519)
  t402 = (v20532 * v20515)
  t403 = (v20565 * v20321)
  t404 = (v20567 + v20558)
  t405 = (v20579 * v20321)
  t406 = (v20581 + v20552)
  t407 = (v20613 + v20571)
  t408 = (v20623 * v20536)
  t409 = (v20615 + v20605)
  t410 = (v20625 + v20605)
  t411 = (v20373 + v20361)
  t412 = (v20727 - v20719)
  t413 = (v20877 + v20869)
  t414 = (v20881 & v20889)
  t415 = (v20879 - v20783)
  t416 = -(v20914)
  t417 = zext<?>(v20947)
  t418 = (v20948 << 0x28)
  t419 = (v20956 | v20898)
  t420 = (v20970 * v20963)
  t421 = (v20972 + v20924)
  t422 = (v21115 - v21061)
  t423 = (v21143 + v21141)
  t424 = extract<63:56>(v2048)
  t425 = extract<55:48>(v2048)
  t426 = extract<47:40>(v2048)
  t427 = extract<39:32>(v2048)
  t428 = extract<31:24>(v2048)
  t429 = extract<23:16>(v2048)
  t430 = extract<15:8>(v2048)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2058)
  t446 = extract<55:48>(v2058)
  t447 = extract<47:40>(v2058)
  t448 = extract<39:32>(v2058)
  t449 = extract<31:24>(v2058)
  t450 = extract<23:16>(v2058)
  t451 = extract<15:8>(v2058)
  t452 = extract<63:56>(v2056)
  t453 = extract<55:48>(v2056)
  t454 = extract<47:40>(v2056)
  t455 = extract<39:32>(v2056)
  t456 = extract<31:24>(v2056)
  t457 = extract<23:16>(v2056)
  t458 = extract<15:8>(v2056)
  t459 = extract<63:56>(v2051)
  t460 = extract<55:48>(v2051)
  t461 = extract<47:40>(v2051)
  t462 = extract<39:32>(v2051)
  t463 = extract<31:24>(v2051)
  t464 = extract<23:16>(v2051)
  t465 = extract<15:8>(v2051)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2057)
  t481 = extract<55:48>(v2057)
  t482 = extract<47:40>(v2057)
  t483 = extract<39:32>(v2057)
  t484 = extract<31:24>(v2057)
  t485 = extract<23:16>(v2057)
  t486 = extract<15:8>(v2057)
  t487 = extract<63:56>(v2403)
  t488 = extract<55:48>(v2403)
  t489 = extract<47:40>(v2403)
  t490 = extract<39:32>(v2403)
  t491 = extract<31:24>(v2403)
  t492 = extract<23:16>(v2403)
  t493 = extract<15:8>(v2403)
  t494 = extract<63:56>(v2059)
  t495 = extract<55:48>(v2059)
  t496 = extract<47:40>(v2059)
  t497 = extract<39:32>(v2059)
  t498 = extract<31:24>(v2059)
  t499 = extract<23:16>(v2059)
  t500 = extract<15:8>(v2059)
  t501 = extract<63:56>(v2049)
  t502 = extract<55:48>(v2049)
  t503 = extract<47:40>(v2049)
  t504 = extract<39:32>(v2049)
  t505 = extract<31:24>(v2049)
  t506 = extract<23:16>(v2049)
  t507 = extract<15:8>(v2049)
  t508 = extract<63:56>(v2805)
  t509 = extract<55:48>(v2805)
  t510 = extract<47:40>(v2805)
  t511 = extract<39:32>(v2805)
  t512 = extract<31:24>(v2805)
  t513 = extract<23:16>(v2805)
  t514 = extract<15:8>(v2805)
  t515 = extract<63:56>(v2818)
  t516 = extract<55:48>(v2818)
  t517 = extract<47:40>(v2818)
  t518 = extract<39:32>(v2818)
  t519 = extract<31:24>(v2818)
  t520 = extract<23:16>(v2818)
  t521 = extract<15:8>(v2818)
  t522 = extract<63:56>(v2953)
  t523 = extract<55:48>(v2953)
  t524 = extract<47:40>(v2953)
  t525 = extract<39:32>(v2953)
  t526 = extract<31:24>(v2953)
  t527 = extract<23:16>(v2953)
  t528 = extract<15:8>(v2953)
  t529 = extract<63:56>(v2966)
  t530 = extract<55:48>(v2966)
  t531 = extract<47:40>(v2966)
  t532 = extract<39:32>(v2966)
  t533 = extract<31:24>(v2966)
  t534 = extract<23:16>(v2966)
  t535 = extract<15:8>(v2966)
  t536 = extract<63:56>(v2992)
  t537 = extract<55:48>(v2992)
  t538 = extract<47:40>(v2992)
  t539 = extract<39:32>(v2992)
  t540 = extract<31:24>(v2992)
  t541 = extract<23:16>(v2992)
  t542 = extract<15:8>(v2992)
  t543 = extract<63:56>(v3018)
  t544 = extract<55:48>(v3018)
  t545 = extract<47:40>(v3018)
  t546 = extract<39:32>(v3018)
  t547 = extract<31:24>(v3018)
  t548 = extract<23:16>(v3018)
  t549 = extract<15:8>(v3018)
  t550 = extract<63:56>(v3031)
  t551 = extract<55:48>(v3031)
  t552 = extract<47:40>(v3031)
  t553 = extract<39:32>(v3031)
  t554 = extract<31:24>(v3031)
  t555 = extract<23:16>(v3031)
  t556 = extract<15:8>(v3031)
  t557 = extract<63:56>(v3044)
  t558 = extract<55:48>(v3044)
  t559 = extract<47:40>(v3044)
  t560 = extract<39:32>(v3044)
  t561 = extract<31:24>(v3044)
  t562 = extract<23:16>(v3044)
  t563 = extract<15:8>(v3044)
  t564 = extract<63:56>(v9069)
  t565 = extract<55:48>(v9069)
  t566 = extract<47:40>(v9069)
  t567 = extract<39:32>(v9069)
  t568 = extract<31:24>(v9069)
  t569 = extract<23:16>(v9069)
  t570 = extract<15:8>(v9069)
  t571 = extract<31:0>(v9090)
  t572 = (v9092 & 0x7ffffff)
  t573 = (v9105 & 0xcebcaf)
  t574 = (v9108 + v9108)
  t575 = (0xcebcaf + extract<31:0>(v9090))
  t576 = (v9125 & 0x7ffffff)
  t577 = -(v9116)
  t578 = extract<31:0>((v9090 + v9143))
  t579 = (v9151 + 0xcebcaf)
  t580 = (v9154 & 0x7ffffff)
  t581 = extract<31:0>(v9173)
  t582 = (v9180 & 0x7ffffff)
  t583 = (extract<31:0>(v9193) & 0x2747564)
  t584 = (v9163 - v9134)
  t585 = (v9134 - v9095)
  t586 = ((extract<31:0>(v9173) + 0x53a3ab2) + zext<?>(v9227))
  t587 = (v9233 - v9200)
  t588 = (v9244 - extract<31:0>(v9223))
  t589 = (v9253 & 0x7ffffff)
  t590 = (extract<31:0>(v9295) & 0xcd)
  t591 = (v9233 & 0x7ffffff)
  t592 = (v9200 | extract<31:0>(v9223))
  t593 = -(v9318)
  t594 = (v9326 & 0x7ffffff)
  t595 = (extract<31:0>(v9349) & extract<31:0>(v9223))
  t596 = (v9278 - v9310)
  t597 = (extract<31:0>(v9374) | v9351)
  t598 = (v9376 + v9302)
  t599 = (v9310 - v9183)
  t600 = (extract<31:0>(v9401) - v9384)
  t601 = (v9409 + 0x266)
  t602 = extract<63:56>(v9638)
  t603 = extract<55:48>(v9638)
  t604 = extract<47:40>(v9638)
  t605 = extract<39:32>(v9638)
  t606 = extract<31:24>(v9638)
  t607 = extract<23:16>(v9638)
  t608 = extract<15:8>(v9638)
  t609 = extract<63:56>(v9862)
  t610 = extract<55:48>(v9862)
  t611 = extract<47:40>(v9862)
  t612 = extract<39:32>(v9862)
  t613 = extract<31:24>(v9862)
  t614 = extract<23:16>(v9862)
  t615 = extract<15:8>(v9862)
  t616 = extract<63:56>(v10260)
  t617 = extract<55:48>(v10260)
  t618 = extract<47:40>(v10260)
  t619 = extract<39:32>(v10260)
  t620 = extract<31:24>(v10260)
  t621 = extract<23:16>(v10260)
  t622 = extract<15:8>(v10260)
  t623 = extract<63:56>(v11135)
  t624 = extract<55:48>(v11135)
  t625 = extract<47:40>(v11135)
  t626 = extract<39:32>(v11135)
  t627 = extract<31:24>(v11135)
  t628 = extract<23:16>(v11135)
  t629 = extract<15:8>(v11135)
  t630 = extract<63:56>(v11148)
  t631 = extract<55:48>(v11148)
  t632 = extract<47:40>(v11148)
  t633 = extract<39:32>(v11148)
  t634 = extract<31:24>(v11148)
  t635 = extract<23:16>(v11148)
  t636 = extract<15:8>(v11148)
  t637 = extract<63:56>(v11161)
  t638 = extract<55:48>(v11161)
  t639 = extract<47:40>(v11161)
  t640 = extract<39:32>(v11161)
  t641 = extract<31:24>(v11161)
  t642 = extract<23:16>(v11161)
  t643 = extract<15:8>(v11161)
  t644 = extract<63:56>(v11174)
  t645 = extract<55:48>(v11174)
  t646 = extract<47:40>(v11174)
  t647 = extract<39:32>(v11174)
  t648 = extract<31:24>(v11174)
  t649 = extract<23:16>(v11174)
  t650 = extract<15:8>(v11174)
  t651 = extract<63:56>(v10922)
  t652 = extract<55:48>(v10922)
  t653 = extract<47:40>(v10922)
  t654 = extract<39:32>(v10922)
  t655 = extract<31:24>(v10922)
  t656 = extract<23:16>(v10922)
  t657 = extract<15:8>(v10922)
  t658 = extract<63:56>(v11084)
  t659 = extract<55:48>(v11084)
  t660 = extract<47:40>(v11084)
  t661 = extract<39:32>(v11084)
  t662 = extract<31:24>(v11084)
  t663 = extract<23:16>(v11084)
  t664 = extract<15:8>(v11084)
  t665 = extract<63:56>(v11298)
  t666 = extract<55:48>(v11298)
  t667 = extract<47:40>(v11298)
  t668 = extract<39:32>(v11298)
  t669 = extract<31:24>(v11298)
  t670 = extract<23:16>(v11298)
  t671 = extract<15:8>(v11298)
  t672 = extract<63:56>(v11669)
  t673 = extract<55:48>(v11669)
  t674 = extract<47:40>(v11669)
  t675 = extract<39:32>(v11669)
  t676 = extract<31:24>(v11669)
  t677 = extract<23:16>(v11669)
  t678 = extract<15:8>(v11669)
  t679 = extract<63:56>(v11709)
  t680 = extract<55:48>(v11709)
  t681 = extract<47:40>(v11709)
  t682 = extract<39:32>(v11709)
  t683 = extract<31:24>(v11709)
  t684 = extract<23:16>(v11709)
  t685 = extract<15:8>(v11709)
  t686 = extract<63:56>(v11853)
  t687 = extract<55:48>(v11853)
  t688 = extract<47:40>(v11853)
  t689 = extract<39:32>(v11853)
  t690 = extract<31:24>(v11853)
  t691 = extract<23:16>(v11853)
  t692 = extract<15:8>(v11853)
  t693 = extract<63:56>(v11899)
  t694 = extract<55:48>(v11899)
  t695 = extract<47:40>(v11899)
  t696 = extract<39:32>(v11899)
  t697 = extract<31:24>(v11899)
  t698 = extract<23:16>(v11899)
  t699 = extract<15:8>(v11899)
  t700 = extract<63:56>(v11912)
  t701 = extract<55:48>(v11912)
  t702 = extract<47:40>(v11912)
  t703 = extract<39:32>(v11912)
  t704 = extract<31:24>(v11912)
  t705 = extract<23:16>(v11912)
  t706 = extract<15:8>(v11912)
  t707 = extract<63:56>(v11925)
  t708 = extract<55:48>(v11925)
  t709 = extract<47:40>(v11925)
  t710 = extract<39:32>(v11925)
  t711 = extract<31:24>(v11925)
  t712 = extract<23:16>(v11925)
  t713 = extract<15:8>(v11925)
  t714 = extract<63:56>(v11951)
  t715 = extract<55:48>(v11951)
  t716 = extract<47:40>(v11951)
  t717 = extract<39:32>(v11951)
  t718 = extract<31:24>(v11951)
  t719 = extract<23:16>(v11951)
  t720 = extract<15:8>(v11951)
  t721 = extract<63:56>(v11977)
  t722 = extract<55:48>(v11977)
  t723 = extract<47:40>(v11977)
  t724 = extract<39:32>(v11977)
  t725 = extract<31:24>(v11977)
  t726 = extract<23:16>(v11977)
  t727 = extract<15:8>(v11977)
  t728 = extract<63:56>(v11990)
  t729 = extract<55:48>(v11990)
  t730 = extract<47:40>(v11990)
  t731 = extract<39:32>(v11990)
  t732 = extract<31:24>(v11990)
  t733 = extract<23:16>(v11990)
  t734 = extract<15:8>(v11990)
  t735 = extract<63:56>(v12003)
  t736 = extract<55:48>(v12003)
  t737 = extract<47:40>(v12003)
  t738 = extract<39:32>(v12003)
  t739 = extract<31:24>(v12003)
  t740 = extract<23:16>(v12003)
  t741 = extract<15:8>(v12003)
  t742 = extract<63:56>(v12016)
  t743 = extract<55:48>(v12016)
  t744 = extract<47:40>(v12016)
  t745 = extract<39:32>(v12016)
  t746 = extract<31:24>(v12016)
  t747 = extract<23:16>(v12016)
  t748 = extract<15:8>(v12016)
  t749 = extract<63:56>(v12029)
  t750 = extract<55:48>(v12029)
  t751 = extract<47:40>(v12029)
  t752 = extract<39:32>(v12029)
  t753 = extract<31:24>(v12029)
  t754 = extract<23:16>(v12029)
  t755 = extract<15:8>(v12029)
  t756 = extract<63:56>(v12042)
  t757 = extract<55:48>(v12042)
  t758 = extract<47:40>(v12042)
  t759 = extract<39:32>(v12042)
  t760 = extract<31:24>(v12042)
  t761 = extract<23:16>(v12042)
  t762 = extract<15:8>(v12042)
  t763 = extract<63:56>(v14164)
  t764 = extract<55:48>(v14164)
  t765 = extract<47:40>(v14164)
  t766 = extract<39:32>(v14164)
  t767 = extract<31:24>(v14164)
  t768 = extract<23:16>(v14164)
  t769 = extract<15:8>(v14164)
  t770 = extract<31:0>(v14158)
  t771 = (v14186 & 0xfffff)
  t772 = (v14189 + v14189)
  t773 = extract<63:56>(v14215)
  t774 = extract<55:48>(v14215)
  t775 = extract<47:40>(v14215)
  t776 = extract<39:32>(v14215)
  t777 = extract<31:24>(v14215)
  t778 = extract<23:16>(v14215)
  t779 = extract<15:8>(v14215)
  t780 = (v14239 - v14149)
  t781 = extract<63:56>(v14239)
  t782 = extract<55:48>(v14239)
  t783 = extract<47:40>(v14239)
  t784 = extract<39:32>(v14239)
  t785 = extract<31:24>(v14239)
  t786 = extract<23:16>(v14239)
  t787 = extract<15:8>(v14239)
  t788 = (extract<31:0>(v14246) + zext<?>(v14255))
  t789 = extract<63:56>(v14275)
  t790 = extract<55:48>(v14275)
  t791 = extract<47:40>(v14275)
  t792 = extract<39:32>(v14275)
  t793 = extract<31:24>(v14274)
  t794 = extract<23:16>(v14274)
  t795 = extract<15:8>(v14274)
  t796 = (0xfffff & extract<31:0>(v14305))
  t797 = extract<63:56>(v14305)
  t798 = extract<55:48>(v14305)
  t799 = extract<47:40>(v14305)
  t800 = extract<39:32>(v14305)
  t801 = extract<31:24>(v14305)
  t802 = extract<23:16>(v14305)
  t803 = extract<15:8>(v14305)
  t804 = extract<31:0>((v14296 + (v14313 * 0x2)))
  t805 = extract<63:56>(v14158)
  t806 = extract<55:48>(v14158)
  t807 = extract<47:40>(v14158)
  t808 = extract<39:32>(v14158)
  t809 = extract<31:24>(v14158)
  t810 = extract<23:16>(v14158)
  t811 = extract<15:8>(v14158)
  t812 = (extract<31:0>(v14347) & 0x1e00000)
  t813 = (v14354 | v14331)
  t814 = (v14230 - v14198)
  t815 = (v14362 + zext<?>(v14372))
  t816 = (v14274 + v14378)
  t817 = zext<?>(v14489)
  t818 = (v14456 - 0x1)
  t819 = ((v14495 + 0xffffffff) + zext<?>(v14506))
  t820 = (v14512 - extract<31:0>(v14305))
  t821 = extract<63:56>(v14548)
  t822 = extract<55:48>(v14548)
  t823 = extract<47:40>(v14548)
  t824 = extract<39:32>(v14548)
  t825 = extract<31:24>(v14548)
  t826 = extract<23:16>(v14548)
  t827 = extract<15:8>(v14548)
  t828 = extract<63:56>(v14644)
  t829 = extract<55:48>(v14644)
  t830 = extract<47:40>(v14644)
  t831 = extract<39:32>(v14644)
  t832 = extract<31:24>(v14644)
  t833 = extract<23:16>(v14644)
  t834 = extract<15:8>(v14644)
  t835 = (v14820 - v14827)
  t836 = (extract<31:0>(v14839) & extract<31:0>(v14767))
  t837 = extract<63:56>(v14842)
  t838 = extract<55:48>(v14842)
  t839 = extract<47:40>(v14842)
  t840 = extract<39:32>(v14842)
  t841 = extract<31:24>(v14841)
  t842 = extract<23:16>(v14841)
  t843 = extract<15:8>(v14841)
  t844 = (v15347 - v14239)
  t845 = ((v14378 + v14274) + zext<?>(v15356))
  t846 = extract<63:56>(v16881)
  t847 = extract<55:48>(v16881)
  t848 = extract<47:40>(v16881)
  t849 = extract<39:32>(v16881)
  t850 = extract<31:24>(v16881)
  t851 = extract<23:16>(v16881)
  t852 = extract<15:8>(v16881)
  t853 = extract<63:56>(v16921)
  t854 = extract<55:48>(v16921)
  t855 = extract<47:40>(v16921)
  t856 = extract<39:32>(v16921)
  t857 = extract<31:24>(v16921)
  t858 = extract<23:16>(v16921)
  t859 = extract<15:8>(v16921)
  t860 = extract<63:56>(v16732)
  t861 = extract<55:48>(v16732)
  t862 = extract<47:40>(v16732)
  t863 = extract<39:32>(v16732)
  t864 = extract<31:24>(v16732)
  t865 = extract<23:16>(v16732)
  t866 = extract<15:8>(v16732)
  t867 = extract<63:56>(v17079)
  t868 = extract<55:48>(v17079)
  t869 = extract<47:40>(v17079)
  t870 = extract<39:32>(v17079)
  t871 = extract<31:24>(v17079)
  t872 = extract<23:16>(v17079)
  t873 = extract<15:8>(v17079)
  t874 = extract<63:56>(v18354)
  t875 = extract<55:48>(v18354)
  t876 = extract<47:40>(v18354)
  t877 = extract<39:32>(v18354)
  t878 = extract<31:24>(v18354)
  t879 = extract<23:16>(v18354)
  t880 = extract<15:8>(v18354)
  t881 = extract<31:0>(v18546)
  t882 = (v18548 & extract<31:0>(v18551))
  t883 = (v18553 + v18553)
  t884 = extract<31:0>((v18551 + v18546))
  t885 = (v18570 - v18561)
  t886 = (extract<31:0>(v18586) & extract<31:0>(v18595))
  t887 = extract<63:56>(v18612)
  t888 = extract<55:48>(v18612)
  t889 = extract<47:40>(v18612)
  t890 = extract<39:32>(v18612)
  t891 = extract<31:24>(v18612)
  t892 = extract<23:16>(v18612)
  t893 = extract<15:8>(v18612)
  t894 = extract<31:0>(v18551)
  t895 = (v18677 & 0xfffffff)
  t896 = (v18570 & 0xfffffff)
  t897 = (v18575 & 0xfffffff)
  t898 = extract<31:0>((v18715 + v18706))
  t899 = (extract<31:0>(v18706) & 0xfffffff)
  t900 = (v18680 - v18688)
  t901 = (v18696 - v18688)
  t902 = (v18722 + extract<31:0>(v18748))
  t903 = (v18767 & 0xfffffff)
  t904 = (v18767 - v18602)
  t905 = (v18786 - extract<31:0>(v18765))
  t906 = (0xfffffff & v18795)
  t907 = (extract<31:0>(v18828) & extract<31:0>(v18837))
  t908 = (v18725 - v18778)
  t909 = (extract<31:0>(v18715) + extract<31:0>(v18748))
  t910 = (v18878 & 0xfffffff)
  t911 = (v18804 - v18778)
  t912 = (v18602 + extract<31:0>(v18765))
  t913 = -(v18954)
  t914 = (v18963 & 0xfffffff)
  t915 = (((extract<7:0>(v18861) + extract<7:0>(v18854)) + (((((~(v18742) & ~(v18746)) == 1) ? 0x1 : 0x0) & ((v18892 == 1) ? 0x1 : 0x0)) | (((~(v18870) & ~(v18874)) == 1) ? 0x1 : 0x0))) - ((((((~(v18759) & ~(v18763)) == 1) ? 0x1 : 0x0) & ((v18977 == 1) ? 0x1 : 0x0)) | (((~(v18912) & ~(v18916)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18844)))
  t916 = zext<?>(v19036)
  t917 = extract<63:56>(v19047)
  t918 = extract<55:48>(v19047)
  t919 = extract<47:40>(v19047)
  t920 = extract<39:32>(v19047)
  t921 = extract<31:24>(v19047)
  t922 = extract<23:16>(v19047)
  t923 = extract<15:8>(v19047)
  t924 = extract<63:56>(v19173)
  t925 = extract<55:48>(v19173)
  t926 = extract<47:40>(v19173)
  t927 = extract<39:32>(v19173)
  t928 = extract<31:24>(v19173)
  t929 = extract<23:16>(v19173)
  t930 = extract<15:8>(v19173)
  t931 = (extract<31:0>(v19245) & 0x19a9d1)
  t932 = (v19225 - v19209)
  t933 = (extract<31:0>(v19234) + zext<?>(v19262))
  t934 = (v19225 - v19277)
  t935 = (v19268 - (v19252 + zext<?>(v19286)))
  t936 = (v19292 + 0x4cd4e8)
  t937 = extract<63:56>(v19799)
  t938 = extract<55:48>(v19799)
  t939 = extract<47:40>(v19799)
  t940 = extract<39:32>(v19799)
  t941 = extract<31:24>(v19799)
  t942 = extract<23:16>(v19799)
  t943 = extract<15:8>(v19799)
  t944 = extract<63:56>(v19498)
  t945 = extract<55:48>(v19498)
  t946 = extract<47:40>(v19498)
  t947 = extract<39:32>(v19498)
  t948 = extract<31:24>(v19498)
  t949 = extract<23:16>(v19498)
  t950 = extract<15:8>(v19498)
  t951 = extract<63:56>(v19664)
  t952 = extract<55:48>(v19664)
  t953 = extract<47:40>(v19664)
  t954 = extract<39:32>(v19664)
  t955 = extract<31:24>(v19664)
  t956 = extract<23:16>(v19664)
  t957 = extract<15:8>(v19664)
  t958 = extract<63:56>(v19741)
  t959 = extract<55:48>(v19741)
  t960 = extract<47:40>(v19741)
  t961 = extract<39:32>(v19741)
  t962 = extract<31:24>(v19741)
  t963 = extract<23:16>(v19741)
  t964 = extract<15:8>(v19741)
  t965 = ((((v19782 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)
  t966 = zext<?>(v19861)
  t967 = extract<63:56>(v19876)
  t968 = extract<55:48>(v19876)
  t969 = extract<47:40>(v19876)
  t970 = extract<39:32>(v19876)
  t971 = extract<31:24>(v19876)
  t972 = extract<23:16>(v19876)
  t973 = extract<15:8>(v19876)
  t974 = extract<63:56>(v20078)
  t975 = extract<55:48>(v20078)
  t976 = extract<47:40>(v20078)
  t977 = extract<39:32>(v20078)
  t978 = extract<31:24>(v20078)
  t979 = extract<23:16>(v20078)
  t980 = extract<15:8>(v20078)
  t981 = extract<63:56>(v20449)
  t982 = extract<55:48>(v20449)
  t983 = extract<47:40>(v20449)
  t984 = extract<39:32>(v20449)
  t985 = extract<31:24>(v20449)
  t986 = extract<23:16>(v20449)
  t987 = extract<15:8>(v20449)
  t988 = extract<63:56>(v20484)
  t989 = extract<55:48>(v20484)
  t990 = extract<47:40>(v20484)
  t991 = extract<39:32>(v20484)
  t992 = extract<31:24>(v20484)
  t993 = extract<23:16>(v20484)
  t994 = extract<15:8>(v20484)
  t995 = extract<63:56>(v20669)
  t996 = extract<55:48>(v20669)
  t997 = extract<47:40>(v20669)
  t998 = extract<39:32>(v20669)
  t999 = extract<31:24>(v20669)
  t1000 = extract<23:16>(v20669)
  t1001 = extract<15:8>(v20669)
  t1002 = extract<63:56>(v20704)
  t1003 = extract<55:48>(v20704)
  t1004 = extract<47:40>(v20704)
  t1005 = extract<39:32>(v20704)
  t1006 = extract<31:24>(v20704)
  t1007 = extract<23:16>(v20704)
  t1008 = extract<15:8>(v20704)
  t1009 = (v20898 - v14164)
  t1010 = (extract<31:0>(v14305) + zext<?>(v20941))
  t1011 = extract<63:56>(v21026)
  t1012 = extract<55:48>(v21026)
  t1013 = extract<47:40>(v21026)
  t1014 = extract<39:32>(v21026)
  t1015 = extract<31:24>(v21026)
  t1016 = extract<23:16>(v21026)
  t1017 = extract<15:8>(v21026)
  t1018 = extract<63:56>(v21430)
  t1019 = extract<55:48>(v21430)
  t1020 = extract<47:40>(v21430)
  t1021 = extract<39:32>(v21430)
  t1022 = extract<31:24>(v21430)
  t1023 = extract<23:16>(v21430)
  t1024 = extract<15:8>(v21430)
  t1025 = extract<63:56>(v21470)
  t1026 = extract<55:48>(v21470)
  t1027 = extract<47:40>(v21470)
  t1028 = extract<39:32>(v21470)
  t1029 = extract<31:24>(v21470)
  t1030 = extract<23:16>(v21470)
  t1031 = extract<15:8>(v21470)
  t1032 = extract<63:56>(v21483)
  t1033 = extract<55:48>(v21483)
  t1034 = extract<47:40>(v21483)
  t1035 = extract<39:32>(v21483)
  t1036 = extract<31:24>(v21483)
  t1037 = extract<23:16>(v21483)
  t1038 = extract<15:8>(v21483)
  t1039 = extract<63:56>(v21656)
  t1040 = extract<55:48>(v21656)
  t1041 = extract<47:40>(v21656)
  t1042 = extract<39:32>(v21656)
  t1043 = extract<31:24>(v21656)
  t1044 = extract<23:16>(v21656)
  t1045 = extract<15:8>(v21656)
  t1046 = extract<63:56>(v21673)
  t1047 = extract<55:48>(v21673)
  t1048 = extract<47:40>(v21673)
  t1049 = extract<39:32>(v21673)
  t1050 = extract<31:24>(v21673)
  t1051 = extract<23:16>(v21673)
  t1052 = extract<15:8>(v21673)
  t1053 = extract<63:56>(v21686)
  t1054 = extract<55:48>(v21686)
  t1055 = extract<47:40>(v21686)
  t1056 = extract<39:32>(v21686)
  t1057 = extract<31:24>(v21686)
  t1058 = extract<23:16>(v21686)
  t1059 = extract<15:8>(v21686)
  t1060 = extract<63:56>(v21712)
  t1061 = extract<55:48>(v21712)
  t1062 = extract<47:40>(v21712)
  t1063 = extract<39:32>(v21712)
  t1064 = extract<31:24>(v21712)
  t1065 = extract<23:16>(v21712)
  t1066 = extract<15:8>(v21712)
  t1067 = extract<63:56>(v21738)
  t1068 = extract<55:48>(v21738)
  t1069 = extract<47:40>(v21738)
  t1070 = extract<39:32>(v21738)
  t1071 = extract<31:24>(v21738)
  t1072 = extract<23:16>(v21738)
  t1073 = extract<15:8>(v21738)
  t1074 = extract<63:56>(v21751)
  t1075 = extract<55:48>(v21751)
  t1076 = extract<47:40>(v21751)
  t1077 = extract<39:32>(v21751)
  t1078 = extract<31:24>(v21751)
  t1079 = extract<23:16>(v21751)
  t1080 = extract<15:8>(v21751)
  t1081 = extract<63:56>(v21764)
  t1082 = extract<55:48>(v21764)
  t1083 = extract<47:40>(v21764)
  t1084 = extract<39:32>(v21764)
  t1085 = extract<31:24>(v21764)
  t1086 = extract<23:16>(v21764)
  t1087 = extract<15:8>(v21764)
  t1088 = extract<63:56>(v21777)
  t1089 = extract<55:48>(v21777)
  t1090 = extract<47:40>(v21777)
  t1091 = extract<39:32>(v21777)
  t1092 = extract<31:24>(v21777)
  t1093 = extract<23:16>(v21777)
  t1094 = extract<15:8>(v21777)
  t1095 = extract<63:56>(v21790)
  t1096 = extract<55:48>(v21790)
  t1097 = extract<47:40>(v21790)
  t1098 = extract<39:32>(v21790)
  t1099 = extract<31:24>(v21790)
  t1100 = extract<23:16>(v21790)
  t1101 = extract<15:8>(v21790)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425df4b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3d991: mov rbp, rsp
    rbp = v2770;

    // 0x141c3d99b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c3d9a6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c3d9b2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c3d9be: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141c3d9c6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141c3da09: mov rcx, rdx
    rcx = v2879;

    // 0x141c3da0c: mov r8, rdx
    r8 = v2879;

    // 0x141c3da2b: imul rdx, rdi
    rdx = v2901;

    // 0x141c3da3c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c3da48: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c3da57: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c3da63: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c3da72: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c3da81: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c3da90: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c3da9f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3dac9: mov rdx, r8
    rdx = v2889;

    // 0x141c3dacc: mov r15, r8
    r15 = v2889;

    // 0x141c3dae3: imul rsi, rdi
    rsi = v3095;

    // 0x141c3dae7: mov r14, rdi
    r14 = v2875;

    // 0x141c3db08: or rax, rcx
    rax = v3059;

    // 0x141c3db15: mov rdx, rax
    rdx = v3145;

    // 0x141c3db18: xor rdx, rdi
    rdx = v3152;

    // 0x141c3db1f: mov rcx, rdx
    rcx = v3163;

    // 0x141c3db26: mov rsi, rdx
    rsi = v3163;

    // 0x141c3db3d: mov r9, rax
    r9 = v3145;

    // 0x141c3db40: xor r9, r8
    r9 = v3199;

    // 0x141c3db47: mov rcx, r9
    rcx = v3210;

    // 0x141c3db4e: mov rdx, r9
    rdx = v3210;

    // 0x141c3db70: mov r8, rax
    r8 = v3145;

    // 0x141c3db73: xor r8, rdi
    r8 = v3261;

    // 0x141c3db7a: mov rcx, r8
    rcx = v3272;

    // 0x141c3db81: mov r9, r8
    r9 = v3272;

    // 0x141c3dbc6: mov r11, rdi
    r11 = v3348;

    // 0x141c3dbdc: or r8, rcx
    r8 = v3303;

    // 0x141c3dbf3: xor rax, r8
    rax = v3406;

    // 0x141c3dbfa: mov rcx, rax
    rcx = v3415;

    // 0x141c3dc01: mov r9, rax
    r9 = v3415;

    // 0x141c3dc37: imul rax, rcx
    rax = v3493;

    // 0x141c3dc3b: mov r12, rcx
    r12 = v3486;

    // 0x141c3dc4b: mov r11, r10
    r11 = v2831;

    // 0x141c3dc55: imul rdi, r14
    rdi = v3520;

    // 0x141c3dc78: mov rdi, rdx
    rdi = v3582;

    // 0x141c3dc7b: xor rdi, rsi
    rdi = v3584;

    // 0x141c3dc82: mov rcx, rdi
    rcx = v3595;

    // 0x141c3dc89: mov rax, rdi
    rax = v3595;

    // 0x141c3dc90: shr rax, cl
    rax = v3610;

    // 0x141c3dca4: mov r8, rdx
    r8 = v3582;

    // 0x141c3dca7: xor r8, rdi
    r8 = v3635;

    // 0x141c3dcae: mov rcx, r8
    rcx = v3646;

    // 0x141c3dcb5: mov rsi, r8
    rsi = v3646;

    // 0x141c3dcd3: mov r8, rdx
    r8 = v3582;

    // 0x141c3dcd6: xor r8, rdi
    r8 = v3693;

    // 0x141c3dcdd: mov rcx, r8
    rcx = v3704;

    // 0x141c3dce4: mov r9, r8
    r9 = v3704;

    // 0x141c3dd1f: mov rax, r13
    rax = v2833;

    // 0x141c3dd31: or r15, rcx
    r15 = v3735;

    // 0x141c3dd41: xor rdx, r9
    rdx = v3806;

    // 0x141c3dd48: mov rcx, rdx
    rcx = v3815;

    // 0x141c3dd4f: mov r10, rdx
    r10 = v3815;

    // 0x141c3dd7d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3348;

    // 0x141c3dd85: imul rcx, r9
    rcx = v3898;

    // 0x141c3dd96: imul r8, r14
    r8 = v3912;

    // 0x141c3ddb5: mov r10, rdi
    r10 = v3950;

    // 0x141c3ddb8: xor r10, r9
    r10 = v3952;

    // 0x141c3ddbf: mov rcx, r10
    rcx = v3963;

    // 0x141c3ddc6: mov r8, r10
    r8 = v3963;

    // 0x141c3dde1: mov r10, rdi
    r10 = v3950;

    // 0x141c3dde4: xor r10, r9
    r10 = v4003;

    // 0x141c3ddeb: mov rcx, r10
    rcx = v4014;

    // 0x141c3ddf2: mov r11, r10
    r11 = v4014;

    // 0x141c3de1d: mov r11, rdi
    r11 = v3950;

    // 0x141c3de20: xor r11, r10
    r11 = v4070;

    // 0x141c3de27: mov rcx, r11
    rcx = v4081;

    // 0x141c3de2e: mov rbx, r11
    rbx = v4081;

    // 0x141c3de70: or r10, r9
    r10 = v4063;

    // 0x141c3de81: xor rdi, r9
    rdi = v4183;

    // 0x141c3de88: mov rcx, rdi
    rcx = v4192;

    // 0x141c3de8f: mov r12, rdi
    r12 = v4192;

    // 0x141c3dec1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3486;

    // 0x141c3decb: imul rsi, rdi
    rsi = v4282;

    // 0x141c3decf: mov r12, qword ptr [rbp - 0x40]
    r12 = v2889;

    // 0x141c3dee0: imul rbx, qword ptr [rbp - 0x10]
    rbx = v4298;

    // 0x141c3df02: or r13, r15
    r13 = v3797;

    // 0x141c3df08: or rcx, r10
    rcx = v4174;

    // 0x141c3df27: mov r9, r10
    r9 = v4371;

    // 0x141c3df2a: xor r9, rdi
    r9 = v4375;

    // 0x141c3df31: mov rcx, r9
    rcx = v4386;

    // 0x141c3df38: mov r11, r9
    r11 = v4386;

    // 0x141c3df53: mov r9, r10
    r9 = v4371;

    // 0x141c3df56: xor r9, rdi
    r9 = v4426;

    // 0x141c3df5d: mov rcx, r9
    rcx = v4437;

    // 0x141c3df64: mov r14, r9
    r14 = v4437;

    // 0x141c3df8f: mov r9, r10
    r9 = v4371;

    // 0x141c3df92: xor r9, rdi
    r9 = v4493;

    // 0x141c3df99: mov rcx, r9
    rcx = v4504;

    // 0x141c3dfa0: mov r14, r9
    r14 = v4504;

    // 0x141c3dfc1: mov r14, rcx
    r14 = v4553;

    // 0x141c3dfce: xor r10, rdi
    r10 = v4562;

    // 0x141c3dfd5: mov rcx, r10
    rcx = v4571;

    // 0x141c3dfdc: mov r9, r10
    r9 = v4571;

    // 0x141c3dfe6: or r14, rbx
    r14 = v4486;

    // 0x141c3e013: or rcx, r14
    rcx = v4600;

    // 0x141c3e029: mov r13, qword ptr [rbp - 0x30]
    r13 = v3348;

    // 0x141c3e031: imul rax, rbx
    rax = v4711;

    // 0x141c3e042: imul r8, qword ptr [rbp - 0x10]
    r8 = v4725;

    // 0x141c3e062: mov r9, qword ptr [rbp - 0x28]
    r9 = v3778;

    // 0x141c3e069: mov rax, r13
    rax = v4709;

    // 0x141c3e086: mov rax, rcx
    rax = v4763;

    // 0x141c3e089: mov r11, rcx
    r11 = v4763;

    // 0x141c3e08c: xor r11, r8
    r11 = v4796;

    // 0x141c3e093: mov rcx, r11
    rcx = v4809;

    // 0x141c3e09a: mov rdx, r11
    rdx = v4809;

    // 0x141c3e0ae: mov r14, rax
    r14 = v4798;

    // 0x141c3e0b1: mov r12, rax
    r12 = v4798;

    // 0x141c3e0b4: xor r14, rdi
    r14 = v4838;

    // 0x141c3e0bb: mov rcx, r14
    rcx = v4851;

    // 0x141c3e0c2: mov rax, r14
    rax = v4851;

    // 0x141c3e0f8: mov r8, r12
    r8 = v4842;

    // 0x141c3e0fb: xor r8, rdx
    r8 = v4918;

    // 0x141c3e102: mov rcx, r8
    rcx = v4940;

    // 0x141c3e109: mov r11, r8
    r11 = v4940;

    // 0x141c3e12c: or rcx, rdi
    rcx = v4911;

    // 0x141c3e143: mov r8, r12
    r8 = v4842;

    // 0x141c3e146: xor r8, rdi
    r8 = v5023;

    // 0x141c3e14d: mov rcx, r8
    rcx = v5034;

    // 0x141c3e154: mov r11, r8
    r11 = v5034;

    // 0x141c3e19d: mov rdx, r13
    rdx = v4709;

    // 0x141c3e1b3: mov r14, rcx
    r14 = v5138;

    // 0x141c3e1b6: mov r9, rcx
    r9 = v5138;

    // 0x141c3e1b9: xor r14, rdi
    r14 = v5140;

    // 0x141c3e1c0: mov rcx, r14
    rcx = v5153;

    // 0x141c3e1c7: mov r8, r14
    r8 = v5153;

    // 0x141c3e1ef: mov r14, r9
    r14 = v5144;

    // 0x141c3e1f2: xor r14, rdi
    r14 = v5203;

    // 0x141c3e1f9: mov rcx, r14
    rcx = v5214;

    // 0x141c3e200: mov rdx, r14
    rdx = v5214;

    // 0x141c3e21e: mov r14, r9
    r14 = v5144;

    // 0x141c3e228: xor r14, rdi
    r14 = v5261;

    // 0x141c3e22f: mov rcx, r14
    rcx = v5283;

    // 0x141c3e236: mov r12, r14
    r12 = v5283;

    // 0x141c3e26e: imul r15, rbx
    r15 = v4788;

    // 0x141c3e274: or rdi, rcx
    rdi = v5314;

    // 0x141c3e284: mov r14, r9
    r14 = v5144;

    // 0x141c3e287: xor r14, rdi
    r14 = v5386;

    // 0x141c3e28e: mov rcx, r14
    rcx = v5397;

    // 0x141c3e295: mov r12, r14
    r12 = v5397;

    // 0x141c3e2c4: imul r11, rcx
    r11 = v5184;

    // 0x141c3e2ea: add rsi, rcx
    rsi = v5522;

    // 0x141c3e305: mov r8, qword ptr [rbp - 0x28]
    r8 = v3778;

    // 0x141c3e30c: mov r9, r13
    r9 = v4709;

    // 0x141c3e30f: mov rdx, r13
    rdx = v4709;

    // 0x141c3e31f: mov r11, rsi
    r11 = v5544;

    // 0x141c3e322: xor r11, rdi
    r11 = v5569;

    // 0x141c3e329: mov rcx, r11
    rcx = v5580;

    // 0x141c3e330: mov r10, r11
    r10 = v5580;

    // 0x141c3e358: mov rdi, rsi
    rdi = v5544;

    // 0x141c3e35b: xor rdi, rdx
    rdi = v5630;

    // 0x141c3e362: mov rcx, rdi
    rcx = v5641;

    // 0x141c3e369: mov r11, rdi
    r11 = v5641;

    // 0x141c3e394: mov r11, rsi
    r11 = v5544;

    // 0x141c3e397: xor r11, rdx
    r11 = v5697;

    // 0x141c3e39e: mov rcx, r11
    rcx = v5708;

    // 0x141c3e3a5: mov r14, r11
    r14 = v5708;

    // 0x141c3e3c8: or rcx, rdi
    rcx = v5690;

    // 0x141c3e3df: mov r11, rsi
    r11 = v5544;

    // 0x141c3e3e2: xor r11, rdi
    r11 = v5791;

    // 0x141c3e3e9: mov rcx, r11
    rcx = v5802;

    // 0x141c3e3f0: mov r14, r11
    r14 = v5802;

    // 0x141c3e425: imul rbx, rax
    rbx = v5611;

    // 0x141c3e429: mov r13, rbx
    r13 = v5892;

    // 0x141c3e439: mov rax, r9
    rax = v5557;

    // 0x141c3e47f: mov rdi, rsi
    rdi = v5544;

    // 0x141c3e482: mov r14, rsi
    r14 = v5544;

    // 0x141c3e485: xor r14, r9
    r14 = v6023;

    // 0x141c3e48c: mov rcx, r14
    rcx = v6036;

    // 0x141c3e493: mov rsi, r14
    rsi = v6036;

    // 0x141c3e4a7: mov rdx, rdi
    rdx = v6025;

    // 0x141c3e4aa: xor rdx, r8
    rdx = v6065;

    // 0x141c3e4b1: mov rcx, rdx
    rcx = v6076;

    // 0x141c3e4b8: mov rax, rdx
    rax = v6076;

    // 0x141c3e4ea: mov rdx, rdi
    rdx = v6025;

    // 0x141c3e4ed: mov r8, rdi
    r8 = v6025;

    // 0x141c3e4f7: xor rdx, rax
    rdx = v6143;

    // 0x141c3e4fe: mov rcx, rdx
    rcx = v6167;

    // 0x141c3e505: mov rdi, rdx
    rdi = v6167;

    // 0x141c3e526: mov r9, rax
    r9 = v6216;

    // 0x141c3e533: mov rdx, r8
    rdx = v6147;

    // 0x141c3e536: xor rdx, rax
    rdx = v6225;

    // 0x141c3e53d: mov rcx, rdx
    rcx = v6236;

    // 0x141c3e544: mov rdi, rdx
    rdi = v6236;

    // 0x141c3e5a3: imul r11, rax
    r11 = v5919;

    // 0x141c3e5c4: mov r14, qword ptr [rbp - 0x10]
    r14 = v3107;

    // 0x141c3e5cc: add r15, rcx
    r15 = v6449;

    // 0x141c3e620: mov r8, r13
    r8 = v6473;

    // 0x141c3e623: xor r8, rdi
    r8 = v6530;

    // 0x141c3e62a: mov rcx, r8
    rcx = v6541;

    // 0x141c3e631: mov rsi, r8
    rsi = v6541;

    // 0x141c3e64f: mov r8, r13
    r8 = v6473;

    // 0x141c3e652: xor r8, rdi
    r8 = v6588;

    // 0x141c3e659: mov rcx, r8
    rcx = v6599;

    // 0x141c3e660: mov r9, r8
    r9 = v6599;

    // 0x141c3e68b: mov r10, r13
    r10 = v6473;

    // 0x141c3e68e: xor r10, r8
    r10 = v6655;

    // 0x141c3e695: mov rcx, r10
    rcx = v6666;

    // 0x141c3e69c: mov r9, r10
    r9 = v6666;

    // 0x141c3e6ba: mov r10, r13
    r10 = v6473;

    // 0x141c3e6bd: xor r10, r8
    r10 = v6713;

    // 0x141c3e6c4: mov rcx, r10
    rcx = v6724;

    // 0x141c3e6cb: mov rbx, r10
    rbx = v6724;

    // 0x141c3e6e2: or rcx, rdi
    rcx = v6648;

    // 0x141c3e703: or rsi, rcx
    rsi = v6762;

    // 0x141c3e71a: mov rsi, rcx
    rsi = v6832;

    // 0x141c3e71d: mov r8, r15
    r8 = v6486;

    // 0x141c3e72e: imul rcx, rsi
    rcx = v6843;

    // 0x141c3e732: mov r9, rsi
    r9 = v6839;

    // 0x141c3e739: mov rax, qword ptr [rbp - 0x68]
    rax = v2979;

    // 0x141c3e749: imul rdx, r14
    rdx = v6882;

    // 0x141c3e75e: mov r15, qword ptr [rbp - 0x28]
    r15 = v3778;

    // 0x141c3e765: mov rcx, r8
    rcx = v6841;

    // 0x141c3e785: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3348;

    // 0x141c3e79e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6025;

    // 0x141c3e7b9: imul r12, r9
    r12 = v6952;

    // 0x141c3e7f7: mov rbx, r9
    rbx = v7116;

    // 0x141c3e7fa: xor rbx, r8
    rbx = v7123;

    // 0x141c3e801: mov rcx, rbx
    rcx = v7134;

    // 0x141c3e808: mov r10, rbx
    r10 = v7134;

    // 0x141c3e823: mov rdi, r9
    rdi = v7116;

    // 0x141c3e826: xor rdi, r8
    rdi = v7174;

    // 0x141c3e82d: mov rcx, rdi
    rcx = v7185;

    // 0x141c3e834: mov rbx, rdi
    rbx = v7185;

    // 0x141c3e86f: mov rdx, r9
    rdx = v7116;

    // 0x141c3e872: xor rdx, rdi
    rdx = v7271;

    // 0x141c3e879: mov rcx, rdx
    rcx = v7282;

    // 0x141c3e880: mov r10, rdx
    r10 = v7282;

    // 0x141c3e88a: or r8, qword ptr [rbp - 0x88]
    r8 = v6385;

    // 0x141c3e8bb: mov rdi, r9
    rdi = v7116;

    // 0x141c3e8be: xor rdi, rax
    rdi = v7365;

    // 0x141c3e8c5: mov rcx, rdi
    rcx = v7376;

    // 0x141c3e8cc: mov r10, rdi
    r10 = v7376;

    // 0x141c3e8f6: or rax, rdx
    rax = v7363;

    // 0x141c3e8f9: or rax, r8
    rax = v7311;

    // 0x141c3e8fc: imul rax, rsi
    rax = v6981;

    // 0x141c3e91a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2831;

    // 0x141c3e921: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2979;

    // 0x141c3e947: mov rax, qword ptr [rbp - 0x10]
    rax = v3107;

    // 0x141c3e94f: add r11, rsi
    r11 = v7559;

    // 0x141c3e952: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3348;

    // 0x141c3e95d: mov r14, qword ptr [rbp - 0x48]
    r14 = v6839;

    // 0x141c3e961: imul rdx, r14
    rdx = v7583;

    // 0x141c3e96b: imul rcx, rax
    rcx = v7605;

    // 0x141c3e993: mov r8, rax
    r8 = v7655;

    // 0x141c3e9a0: mov r12, qword ptr [rbp - 0x60]
    r12 = v4842;

    // 0x141c3e9a4: mov rdi, r12
    rdi = v7667;

    // 0x141c3e9a7: xor rdi, rsi
    rdi = v7665;

    // 0x141c3e9ae: mov rcx, rdi
    rcx = v7678;

    // 0x141c3e9b5: mov rax, rdi
    rax = v7678;

    // 0x141c3e9da: mov rsi, r12
    rsi = v7667;

    // 0x141c3e9dd: xor rsi, rdx
    rsi = v7737;

    // 0x141c3e9e4: mov rcx, rsi
    rcx = v7748;

    // 0x141c3e9eb: mov rdi, rsi
    rdi = v7748;

    // 0x141c3ea16: mov rsi, r12
    rsi = v7667;

    // 0x141c3ea19: xor rsi, rdx
    rsi = v7804;

    // 0x141c3ea20: mov rcx, rsi
    rcx = v7815;

    // 0x141c3ea27: mov rdi, rsi
    rdi = v7815;

    // 0x141c3ea5b: imul rdi, r14
    rdi = v7875;

    // 0x141c3ea79: mov r8, r12
    r8 = v7667;

    // 0x141c3ea7c: xor r8, rdx
    r8 = v7908;

    // 0x141c3ea83: mov rcx, r8
    rcx = v7919;

    // 0x141c3ea8a: mov r10, r8
    r10 = v7919;

    // 0x141c3ea91: shr r10, cl
    r10 = v7934;

    // 0x141c3eaca: mov rsi, r12
    rsi = v7667;

    // 0x141c3eacd: xor rsi, r10
    rsi = v8008;

    // 0x141c3ead4: mov rcx, rsi
    rcx = v8019;

    // 0x141c3eadb: mov r8, rsi
    r8 = v8019;

    // 0x141c3eb00: mov r10, r14
    r10 = v7599;

    // 0x141c3eb03: imul r10, rax
    r10 = v8077;

    // 0x141c3eb27: mov r15, qword ptr [rbp - 0x10]
    r15 = v3107;

    // 0x141c3eb32: sub r10, rsi
    r10 = v8081;

    // 0x141c3eb42: mov r8, rax
    r8 = v8152;

    // 0x141c3eb45: imul r8, rcx
    r8 = v8160;

    // 0x141c3eb49: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7432;

    // 0x141c3eb4d: or rcx, qword ptr [rbp - 0x78]
    rcx = v7345;

    // 0x141c3eb5b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6910;

    // 0x141c3eb80: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7256;

    // 0x141c3eb94: xor r9, rdx
    r9 = v8229;

    // 0x141c3eb9b: mov rcx, r9
    rcx = v8238;

    // 0x141c3eba2: mov r11, r9
    r11 = v8238;

    // 0x141c3ebd8: mov r11, r13
    r11 = v6473;

    // 0x141c3ebdb: xor r11, rbx
    r11 = v8316;

    // 0x141c3ebe2: mov rcx, r11
    rcx = v8327;

    // 0x141c3ebe9: mov r9, r11
    r9 = v8327;

    // 0x141c3ec00: mov r15, r13
    r15 = v6473;

    // 0x141c3ec03: xor r15, r11
    r15 = v8363;

    // 0x141c3ec0a: mov rcx, r15
    rcx = v8374;

    // 0x141c3ec11: mov r12, r15
    r12 = v8374;

    // 0x141c3ec33: mov rbx, r13
    rbx = v6473;

    // 0x141c3ec36: xor rbx, r11
    rbx = v8425;

    // 0x141c3ec3d: mov rcx, rbx
    rcx = v8436;

    // 0x141c3ec44: mov r15, rbx
    r15 = v8436;

    // 0x141c3ec75: mov r15, r11
    r15 = v8501;

    // 0x141c3ec86: xor r13, r11
    r13 = v8521;

    // 0x141c3ec8d: mov rcx, r13
    rcx = v8530;

    // 0x141c3ec94: mov rbx, r13
    rbx = v8530;

    // 0x141c3eca8: mov r12, qword ptr [rbp - 0x18]
    r12 = v8211;

    // 0x141c3ecac: imul rdx, r12
    rdx = v8308;

    // 0x141c3ecd0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6367;

    // 0x141c3ecd4: mov r9, qword ptr [rbp - 0x10]
    r9 = v3107;

    // 0x141c3ecdd: mov r15, rcx
    r15 = v8635;

    // 0x141c3ece0: mov r11, qword ptr [rbp - 0x50]
    r11 = v5458;

    // 0x141c3ecf1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5144;

    // 0x141c3ecf8: xor rbx, r9
    rbx = v8653;

    // 0x141c3ecff: mov rcx, rbx
    rcx = v8664;

    // 0x141c3ed06: mov r13, rbx
    r13 = v8664;

    // 0x141c3ed2b: imul rax, r15
    rax = v8730;

    // 0x141c3ed2f: mov rbx, r15
    rbx = v8642;

    // 0x141c3ed56: add rdi, rsi
    rdi = v8797;

    // 0x141c3ed6f: mov rdx, rax
    rdx = v8839;

    // 0x141c3ed72: imul r9, r11
    r9 = v8789;

    // 0x141c3ed7a: mov rax, qword ptr [rbp - 0x28]
    rax = v3778;

    // 0x141c3ed86: mov rax, r14
    rax = v8179;

    // 0x141c3eda4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2805;

    // 0x141c3edab: imul rdx, rdi
    rdx = t1;

    // 0x141c3edaf: sub rdx, rax
    rdx = v8917;

    // 0x141c3edb2: mov r8, qword ptr [rbp - 0x48]
    r8 = v6839;

    // 0x141c3edb6: imul rdx, r8
    rdx = v8921;

    // 0x141c3edba: lea rsi, [rdx + rax]
    rsi = v8931;

    // 0x141c3edc2: sub rax, rdx
    rax = t2;

    // 0x141c3edc5: mov r13, qword ptr [rbp - 0x20]
    r13 = v7990;

    // 0x141c3edcd: sub rdi, rsi
    rdi = t3;

    // 0x141c3edd0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8183;

    // 0x141c3edd4: sub rcx, rsi
    rcx = t4;

    // 0x141c3edd7: lea rdx, [rsi + rax]
    rdx = v8935;

    // 0x141c3eddb: sub rdi, rax
    rdi = v8955;

    // 0x141c3edde: sub rcx, rax
    rcx = v8965;

    // 0x141c3ede1: mov rax, rdi
    rax = v8975;

    // 0x141c3ede4: mov r15, qword ptr [rbp - 0x60]
    r15 = v8124;

    // 0x141c3ede8: imul rax, r15
    rax = v8991;

    // 0x141c3edec: add rdx, rax
    rdx = t5;

    // 0x141c3edef: sub rcx, rax
    rcx = t6;

    // 0x141c3edf2: sub rdi, rax
    rdi = t7;

    // 0x141c3edf5: imul rcx, r12
    rcx = v9007;

    // 0x141c3edf9: add rdx, rcx
    rdx = t8;

    // 0x141c3edfc: mov rax, rdi
    rax = v9015;

    // 0x141c3edff: sub rax, rcx
    rax = t9;

    // 0x141c3ee02: mov rcx, rbx
    rcx = v8742;

    // 0x141c3ee0c: imul rax, rcx
    rax = v9037;

    // 0x141c3ee10: add rax, rdx
    rax = t10;

    // 0x141c3ee20: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2966;

    // 0x141c3ee27: mov eax, r11d
    rax = t11;

    // 0x141c3ee2a: and eax, r10d
    rax = t12;

    // 0x141c3ee32: mov ecx, r11d
    rcx = t13;

    // 0x141c3ee35: and ecx, ebx
    rcx = t14;

    // 0x141c3ee37: add ecx, ecx
    rcx = t15;

    // 0x141c3ee39: add ebx, r11d
    rbx = t16;

    // 0x141c3ee3c: and ebx, r10d
    rbx = t17;

    // 0x141c3ee3f: neg ecx
    rcx = t18;

    // 0x141c3ee41: lea edi, [r11 + rcx]
    rdi = t19;

    // 0x141c3ee45: add edi, 0xcebcaf
    rdi = t20;

    // 0x141c3ee4b: and edi, r10d
    rdi = t21;

    // 0x141c3ee4e: mov rdx, r11
    rdx = v9090;

    // 0x141c3ee51: shr rdx, 0x1b
    rdx = t22;

    // 0x141c3ee55: mov esi, edx
    rsi = t23;

    // 0x141c3ee57: and esi, r10d
    rsi = t24;

    // 0x141c3ee5a: mov rcx, r11
    rcx = v9090;

    // 0x141c3ee5d: shr rcx, 0x1a
    rcx = t25;

    // 0x141c3ee61: and ecx, 0x2747564
    rcx = t26;

    // 0x141c3ee6c: seta r9b
    r9 = t27;

    // 0x141c3ee72: adc edx, 0x53a3ab2
    rdx = t28;

    // 0x141c3ee78: mov eax, edx
    rax = t28;

    // 0x141c3ee7a: sub eax, ecx
    rax = t29;

    // 0x141c3ee7c: sub eax, r9d
    rax = t30;

    // 0x141c3ee7f: mov ebx, eax
    rbx = t30;

    // 0x141c3ee81: shl rax, 0x1b
    rax = t31;

    // 0x141c3ee85: or rax, rdi
    rax = t32;

    // 0x141c3ee88: and ebx, r10d
    rbx = t33;

    // 0x141c3ee8b: mov rdi, r11
    rdi = v9090;

    // 0x141c3ee8e: shr rdi, 0x36
    rdi = t34;

    // 0x141c3ee92: shr r11, 0x35
    r11 = t35;

    // 0x141c3ee96: and r11d, 0xcd
    r11 = t36;

    // 0x141c3ee9d: and edx, r10d
    rdx = t37;

    // 0x141c3eea0: or ecx, r9d
    rcx = t38;

    // 0x141c3eea3: neg ecx
    rcx = t39;

    // 0x141c3eeae: sete r10b
    r10 = t40;

    // 0x141c3eeb2: and r10d, r9d
    r10 = t41;

    // 0x141c3eeb9: seta cl
    rcx = t42;

    // 0x141c3eebc: or ecx, r10d
    rcx = t43;

    // 0x141c3eebf: add ecx, r11d
    rcx = t44;

    // 0x141c3eec4: adc di, 0
    rdi = t45;

    // 0x141c3eec8: sub edi, ecx
    rdi = t46;

    // 0x141c3eeca: add edi, 0x266
    rdi = t47;

    // 0x141c3eed0: shl rdi, 0x36
    rdi = t48;

    // 0x141c3eede: and rax, rcx
    rax = t49;

    // 0x141c3eee1: or rax, rdi
    rax = t50;

    // 0x141c3eef2: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2818;

    // 0x141c3eef9: imul rsi, r11
    rsi = t51;

    // 0x141c3eefd: sub rsi, rax
    rsi = t52;

    // 0x141c3ef00: imul rsi, r8
    rsi = v9460;

    // 0x141c3ef04: lea rdx, [rsi + rax]
    rdx = t53;

    // 0x141c3ef08: imul rax, rcx
    rax = t54;

    // 0x141c3ef0c: sub rax, rsi
    rax = t55;

    // 0x141c3ef0f: mov r12, r13
    r12 = v8949;

    // 0x141c3ef20: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3031;

    // 0x141c3ef27: imul rcx, r9
    rcx = t56;

    // 0x141c3ef2b: sub rcx, rdx
    rcx = t57;

    // 0x141c3ef2e: sub rcx, rax
    rcx = v9500;

    // 0x141c3ef31: mov rsi, rcx
    rsi = v9508;

    // 0x141c3ef34: imul rsi, r15
    rsi = v9516;

    // 0x141c3ef38: mov r13, r15
    r13 = v8993;

    // 0x141c3ef45: imul rdi, r9
    rdi = t58;

    // 0x141c3ef49: sub rdi, rdx
    rdi = t59;

    // 0x141c3ef4c: sub rdi, rax
    rdi = v9530;

    // 0x141c3ef4f: sub rdi, rsi
    rdi = t60;

    // 0x141c3ef52: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8211;

    // 0x141c3ef56: imul rdi, rbx
    rdi = v9546;

    // 0x141c3ef5a: lea r9, [rdx + rax]
    r9 = v9472;

    // 0x141c3ef5e: lea r10, [rsi + rdi]
    r10 = t61;

    // 0x141c3ef62: add r9, r10
    r9 = t62;

    // 0x141c3ef65: sub rcx, r10
    rcx = t63;

    // 0x141c3ef68: mov r10, r11
    r10 = v9454;

    // 0x141c3ef6b: sub r10, rdx
    r10 = t64;

    // 0x141c3ef6e: sub r10, rax
    r10 = v9582;

    // 0x141c3ef71: sub r10, rsi
    r10 = t65;

    // 0x141c3ef74: sub r10, rdi
    r10 = t66;

    // 0x141c3ef77: imul rcx, qword ptr [rbp - 0x58]
    rcx = v9572;

    // 0x141c3ef7c: add r9, rcx
    r9 = t67;

    // 0x141c3ef7f: sub r10, rcx
    r10 = t68;

    // 0x141c3ef82: imul r10, qword ptr [rbp - 0x50]
    r10 = v9626;

    // 0x141c3ef87: add r10, r9
    r10 = t69;

    // 0x141c3ef9f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2953;

    // 0x141c3efa6: imul rax, rdx
    rax = t70;

    // 0x141c3efb4: add rdi, rax
    rdi = t71;

    // 0x141c3efc5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2909;

    // 0x141c3eff7: sub rsi, rdx
    rsi = t72;

    // 0x141c3effa: imul rsi, r8
    rsi = v9739;

    // 0x141c3effe: sub rax, rsi
    rax = t73;

    // 0x141c3f001: add rdi, rax
    rdi = t74;

    // 0x141c3f00b: mov rax, rdx
    rax = v9661;

    // 0x141c3f00e: sub rcx, rdx
    rcx = t75;

    // 0x141c3f011: sub rcx, rdi
    rcx = v9781;

    // 0x141c3f014: sub rcx, rsi
    rcx = t76;

    // 0x141c3f017: add rax, r15
    rax = t77;

    // 0x141c3f01a: add rax, rsi
    rax = t78;

    // 0x141c3f01d: add rax, rdi
    rax = v9813;

    // 0x141c3f020: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9047;

    // 0x141c3f024: mov r12, r13
    r12 = v9522;

    // 0x141c3f031: imul rcx, rdx
    rcx = v9797;

    // 0x141c3f035: add rax, rcx
    rax = t79;

    // 0x141c3f04b: mov r11, r14
    r11 = v8179;

    // 0x141c3f083: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7625;

    // 0x141c3f08a: mov r8, qword ptr [rbp - 0x108]
    r8 = v7707;

    // 0x141c3f0b7: or r14, r13
    r14 = v10018;

    // 0x141c3f105: or r14, rdi
    r14 = v10166;

    // 0x141c3f116: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2992;

    // 0x141c3f11d: imul rcx, rsi
    rcx = t80;

    // 0x141c3f121: sub rcx, r14
    rcx = v10186;

    // 0x141c3f124: imul rcx, qword ptr [rbp - 0x48]
    rcx = v10190;

    // 0x141c3f12d: sub rsi, r14
    rsi = v10184;

    // 0x141c3f130: lea rdx, [rcx + r14]
    rdx = v10198;

    // 0x141c3f134: sub rax, rcx
    rax = t81;

    // 0x141c3f137: sub rsi, rcx
    rsi = t82;

    // 0x141c3f13a: mov rcx, rsi
    rcx = v10224;

    // 0x141c3f13d: mov r8, qword ptr [rbp - 0x20]
    r8 = v7990;

    // 0x141c3f145: add rdx, rax
    rdx = v10214;

    // 0x141c3f148: sub rcx, rax
    rcx = v10232;

    // 0x141c3f14b: imul rcx, qword ptr [rbp - 0x40]
    rcx = v10248;

    // 0x141c3f150: add rcx, rdx
    rcx = t83;

    // 0x141c3f168: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3005;

    // 0x141c3f16f: sub rax, rdi
    rax = v10281;

    // 0x141c3f181: mov rax, qword ptr [rbp - 0x148]
    rax = v3464;

    // 0x141c3f188: or rax, qword ptr [rbp - 0x150]
    rax = v3386;

    // 0x141c3f192: mov rax, qword ptr [rbp - 0x130]
    rax = v5083;

    // 0x141c3f199: or rax, qword ptr [rbp - 0x138]
    rax = v5003;

    // 0x141c3f1a3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5858;

    // 0x141c3f1aa: or rsi, qword ptr [rbp - 0x120]
    rsi = v5771;

    // 0x141c3f1dd: sub rsi, rcx
    rsi = v10391;

    // 0x141c3f1e0: mov r8, rsi
    r8 = v10395;

    // 0x141c3f1e7: mov rax, qword ptr [rbp - 0xf0]
    rax = v6025;

    // 0x141c3f29c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3005;

    // 0x141c3f2a7: add rcx, r8
    rcx = v10405;

    // 0x141c3f2ad: mov rdi, rcx
    rdi = v10692;

    // 0x141c3f2b0: sub rdi, r10
    rdi = v10700;

    // 0x141c3f2b3: add rdi, rdx
    rdi = v10676;

    // 0x141c3f2b6: mov r11, qword ptr [rbp - 0x18]
    r11 = v8211;

    // 0x141c3f2ba: imul rdi, r11
    rdi = v10710;

    // 0x141c3f2be: add r8, rdi
    r8 = v10720;

    // 0x141c3f2c1: add rax, r8
    rax = v10724;

    // 0x141c3f2ca: imul rsi, qword ptr [rbp - 0x58]
    rsi = v10740;

    // 0x141c3f2d5: mov r12, qword ptr [rbp - 0x50]
    r12 = v8646;

    // 0x141c3f2dd: add rcx, rax
    rcx = v10760;

    // 0x141c3f2ee: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3031;

    // 0x141c3f2f5: imul rdx, rdi
    rdx = t84;

    // 0x141c3f303: add rsi, rdx
    rsi = t85;

    // 0x141c3f306: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3018;

    // 0x141c3f30d: imul rax, rdx
    rax = t86;

    // 0x141c3f311: add rax, r9
    rax = t87;

    // 0x141c3f314: sub rax, rdi
    rax = t88;

    // 0x141c3f317: mov r10, qword ptr [rbp - 0x48]
    r10 = v6839;

    // 0x141c3f31b: imul rax, r10
    rax = v10824;

    // 0x141c3f31f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9712;

    // 0x141c3f326: sub r8, rax
    r8 = t89;

    // 0x141c3f329: add rsi, r8
    rsi = t90;

    // 0x141c3f32c: add r9, rdx
    r9 = t91;

    // 0x141c3f32f: mov r14, qword ptr [rbp - 0x20]
    r14 = v7990;

    // 0x141c3f337: sub r9, rdi
    r9 = t92;

    // 0x141c3f33a: sub r9, rsi
    r9 = v10870;

    // 0x141c3f33d: sub r9, rax
    r9 = t93;

    // 0x141c3f340: imul r9, qword ptr [rbp - 0x40]
    r9 = v10886;

    // 0x141c3f345: add r15, rdi
    r15 = t94;

    // 0x141c3f348: add r15, rax
    r15 = t95;

    // 0x141c3f34b: add r15, rsi
    r15 = v10906;

    // 0x141c3f34e: add r15, r9
    r15 = t96;

    // 0x141c3f35f: sub rdi, rax
    rdi = t97;

    // 0x141c3f36c: add rdx, rdi
    rdx = t98;

    // 0x141c3f3ba: mov r9, r11
    r9 = v10718;

    // 0x141c3f3c5: imul rdi, rdx
    rdi = v10949;

    // 0x141c3f3d6: add rdi, rdx
    rdi = v11070;

    // 0x141c3f3d9: mov r8, qword ptr [rbp - 0x160]
    r8 = v3044;

    // 0x141c3f3e0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8183;

    // 0x141c3f3e4: sub r8, rbx
    r8 = v11092;

    // 0x141c3f3e9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7968;

    // 0x141c3f3f7: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x141c3f3fe: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8892;

    // 0x141c3f409: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9069;

    // 0x141c3f415: mov r11, qword ptr [rbp - 0xc8]
    r11 = v9638;

    // 0x141c3f421: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9862;

    // 0x141c3f42d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10260;

    // 0x141c3f45a: mov r11, qword ptr [rbp - 0x60]
    r11 = v8124;

    // 0x141c3f461: mov rsi, r8
    rsi = v11096;

    // 0x141c3f464: imul rax, r8
    rax = v11096;

    // 0x141c3f468: sub rdx, rbx
    rdx = v11076;

    // 0x141c3f46b: lea rcx, [rax + rbx]
    rcx = v11240;

    // 0x141c3f46f: sub rdx, rax
    rdx = t99;

    // 0x141c3f475: mov rax, rsi
    rax = v11262;

    // 0x141c3f478: mov r8, r9
    r8 = v11047;

    // 0x141c3f47b: imul rdx, r9
    rdx = v11254;

    // 0x141c3f47f: add rcx, rdx
    rcx = t100;

    // 0x141c3f482: sub rax, rdx
    rax = t101;

    // 0x141c3f485: imul rax, qword ptr [rbp - 0x10]
    rax = v11286;

    // 0x141c3f48a: add rax, rcx
    rax = t102;

    // 0x141c3f4b4: mov rax, rcx
    rax = v11331;

    // 0x141c3f4b7: sub rax, rdx
    rax = v11333;

    // 0x141c3f4ba: imul rax, r11
    rax = v11335;

    // 0x141c3f4be: add rax, rdx
    rax = v11343;

    // 0x141c3f4c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8278;

    // 0x141c3f4d5: imul rdx, r9
    rdx = v11367;

    // 0x141c3f4df: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8642;

    // 0x141c3f4e3: imul rcx, rbx
    rcx = v11387;

    // 0x141c3f4e7: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8704;

    // 0x141c3f4f7: mov r9, rsi
    r9 = v11419;

    // 0x141c3f521: mov r15, qword ptr [rbp - 0x50]
    r15 = v8646;

    // 0x141c3f525: imul rsi, r15
    rsi = v11431;

    // 0x141c3f534: mov rsi, r10
    rsi = v10832;

    // 0x141c3f537: or rsi, r14
    rsi = v11498;

    // 0x141c3f54c: imul r9, rsi
    r9 = v11511;

    // 0x141c3f55a: imul rsi, rax
    rsi = v11523;

    // 0x141c3f56c: imul rcx, r11
    rcx = v11531;

    // 0x141c3f580: imul rdx, r8
    rdx = v11547;

    // 0x141c3f58a: imul rax, rbx
    rax = v11567;

    // 0x141c3f591: mov r8, rsi
    r8 = v11579;

    // 0x141c3f5a1: imul rsi, r15
    rsi = v11591;

    // 0x141c3f5cc: pop rbp
    rbp = v2057;

    // 0x141ffb69c: mov rbp, rsp
    rbp = v11674;

    // 0x141ffb6a6: mov rax, qword ptr [r12]
    rax = v11122;

    // 0x141ffb6b1: mov rax, qword ptr [r12 + 8]
    rax = v11135;

    // 0x141ffb6ba: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141ffb6c2: mov r11, qword ptr [r12 + 0x198]
    r11 = v11479;

    // 0x141ffb705: mov rcx, rdx
    rcx = v11770;

    // 0x141ffb708: mov r8, rdx
    r8 = v11770;

    // 0x141ffb71f: mov rdi, rsi
    rdi = v11766;

    // 0x141ffb725: add rax, rdx
    rax = v11806;

    // 0x141ffb735: mov rdx, r8
    rdx = v11780;

    // 0x141ffb738: mov r15, r8
    r15 = v11780;

    // 0x141ffb74b: mov rdx, qword ptr [r12 + 0x30]
    rdx = v11148;

    // 0x141ffb75b: mov r13, rdi
    r13 = v11804;

    // 0x141ffb761: add rcx, rsi
    rcx = v11872;

    // 0x141ffb76b: mov rdx, qword ptr [r12 + 0x48]
    rdx = v11161;

    // 0x141ffb777: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141ffb783: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141ffb792: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141ffb7a1: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v11174;

    // 0x141ffb7b0: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v10782;

    // 0x141ffb7bf: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v10922;

    // 0x141ffb7ce: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141ffb7dd: mov rdx, qword ptr [r12 + 0x120]
    rdx = v11084;

    // 0x141ffb7ec: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141ffb7fb: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ffb80a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v11298;

    // 0x141ffb83f: or rax, rcx
    rax = v12061;

    // 0x141ffb84c: mov rdx, rax
    rdx = v12079;

    // 0x141ffb84f: xor rdx, rdi
    rdx = v12086;

    // 0x141ffb856: mov rcx, rdx
    rcx = v12097;

    // 0x141ffb85d: mov rsi, rdx
    rsi = v12097;

    // 0x141ffb874: mov r9, rax
    r9 = v12079;

    // 0x141ffb877: xor r9, r8
    r9 = v12133;

    // 0x141ffb87e: mov rcx, r9
    rcx = v12144;

    // 0x141ffb885: mov rdx, r9
    rdx = v12144;

    // 0x141ffb8a7: mov r8, rax
    r8 = v12079;

    // 0x141ffb8aa: xor r8, rdi
    r8 = v12195;

    // 0x141ffb8b1: mov rcx, r8
    rcx = v12206;

    // 0x141ffb8b8: mov r9, r8
    r9 = v12206;

    // 0x141ffb8f0: mov r14, r11
    r14 = v11724;

    // 0x141ffb8fd: mov r11, r10
    r11 = v11722;

    // 0x141ffb903: mov r10, rdi
    r10 = v12286;

    // 0x141ffb919: or r8, rcx
    r8 = v12237;

    // 0x141ffb929: xor rax, r8
    rax = v12333;

    // 0x141ffb930: mov rcx, rax
    rcx = v12342;

    // 0x141ffb937: mov r9, rax
    r9 = v12342;

    // 0x141ffb96a: imul rax, rcx
    rax = v12421;

    // 0x141ffb96e: mov r12, r15
    r12 = v11833;

    // 0x141ffb97e: mov r15, r11
    r15 = v12284;

    // 0x141ffb990: add rsi, rdi
    rsi = v12477;

    // 0x141ffb99d: mov rsi, qword ptr [rax + rsi]
    rsi = v2792;

    // 0x141ffb9ab: mov rdx, rsi
    rdx = v12510;

    // 0x141ffb9b5: mov rcx, rdx
    rcx = v12523;

    // 0x141ffb9bc: mov rdi, rdx
    rdi = v12523;

    // 0x141ffb9d7: mov rdx, rsi
    rdx = v12510;

    // 0x141ffb9e1: mov rcx, rdx
    rcx = v12574;

    // 0x141ffb9e8: mov r8, rdx
    r8 = v12574;

    // 0x141ffba17: mov r8, rsi
    r8 = v12510;

    // 0x141ffba21: mov rcx, r8
    rcx = v12652;

    // 0x141ffba28: mov r9, r8
    r9 = v12652;

    // 0x141ffba5a: mov rdx, r14
    rdx = v12273;

    // 0x141ffba85: mov rcx, rsi
    rcx = v12765;

    // 0x141ffba8c: mov r14, rsi
    r14 = v12765;

    // 0x141ffbab5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12403;

    // 0x141ffbabb: mov rax, qword ptr [rbp - 0x20]
    rax = v12286;

    // 0x141ffbac3: imul rcx, rsi
    rcx = v12848;

    // 0x141ffbad7: add r9, r10
    r9 = v12878;

    // 0x141ffbaf3: mov rdi, r9
    rdi = v12900;

    // 0x141ffbafd: mov rcx, rdi
    rcx = v12913;

    // 0x141ffbb04: mov r10, rdi
    r10 = v12913;

    // 0x141ffbb1f: mov rdi, r9
    rdi = v12900;

    // 0x141ffbb29: mov rcx, rdi
    rcx = v12964;

    // 0x141ffbb30: mov r11, rdi
    r11 = v12964;

    // 0x141ffbb51: mov rsi, rcx
    rsi = v13013;

    // 0x141ffbb62: mov r11, r9
    r11 = v12900;

    // 0x141ffbb6c: mov rcx, r11
    rcx = v13044;

    // 0x141ffbb73: mov r14, r11
    r14 = v13044;

    // 0x141ffbbb5: mov rcx, rdi
    rcx = v13093;

    // 0x141ffbbd0: mov rcx, r9
    rcx = v13157;

    // 0x141ffbbd7: mov r13, r9
    r13 = v13157;

    // 0x141ffbc0b: mov r13, qword ptr [rbp - 0x10]
    r13 = v12403;

    // 0x141ffbc16: imul rcx, r10
    rcx = v13247;

    // 0x141ffbc21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12284;

    // 0x141ffbc30: add r14, r11
    r14 = v13279;

    // 0x141ffbc72: mov r14, rdx
    r14 = v13334;

    // 0x141ffbc7c: mov rcx, r14
    rcx = v13351;

    // 0x141ffbc83: mov rbx, r14
    rbx = v13351;

    // 0x141ffbc97: mov r12, rdx
    r12 = v13334;

    // 0x141ffbca1: mov rcx, r12
    rcx = v13391;

    // 0x141ffbca8: mov r8, r12
    r8 = v13391;

    // 0x141ffbce1: mov r14, rdx
    r14 = v13334;

    // 0x141ffbceb: mov rcx, r14
    rcx = v13480;

    // 0x141ffbcf2: mov r15, r14
    r15 = v13480;

    // 0x141ffbd13: mov r12, rcx
    r12 = v13529;

    // 0x141ffbd27: mov rcx, rdx
    rcx = v13547;

    // 0x141ffbd2e: mov r15, rdx
    r15 = v13547;

    // 0x141ffbd35: shr r15, cl
    r15 = v13562;

    // 0x141ffbd86: mov r12, qword ptr [rbp - 0x20]
    r12 = v12286;

    // 0x141ffbd8e: imul rcx, rdx
    rcx = v13709;

    // 0x141ffbd92: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11833;

    // 0x141ffbda2: mov r15, qword ptr [rbp - 0x18]
    r15 = v11870;

    // 0x141ffbdaa: add rax, r11
    rax = v13741;

    // 0x141ffbdb7: mov rdx, qword ptr [rcx + rax]
    rdx = v2792;

    // 0x141ffbdc5: mov rdi, rdx
    rdi = v13765;

    // 0x141ffbdcf: mov rcx, rdi
    rcx = v13778;

    // 0x141ffbdd6: mov rax, rdi
    rax = v13778;

    // 0x141ffbdf1: mov r8, rdx
    r8 = v13765;

    // 0x141ffbdfb: mov rcx, r8
    rcx = v13829;

    // 0x141ffbe02: mov rdi, r8
    rdi = v13829;

    // 0x141ffbe20: mov r8, rdx
    r8 = v13765;

    // 0x141ffbe2a: mov rcx, r8
    rcx = v13887;

    // 0x141ffbe31: mov r9, r8
    r9 = v13887;

    // 0x141ffbe38: shr r9, cl
    r9 = v13902;

    // 0x141ffbe69: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12728;

    // 0x141ffbe96: mov rcx, rdx
    rcx = v13998;

    // 0x141ffbe9d: mov r10, rdx
    r10 = v13998;

    // 0x141ffbece: mov r13, qword ptr [rbp - 0x30]
    r13 = v13689;

    // 0x141ffbed9: imul r13, rax
    r13 = v14082;

    // 0x141ffbf0c: mov r9, qword ptr [rbp - 0x50]
    r9 = v11709;

    // 0x141ffbf10: mov rdx, r9
    rdx = v14145;

    // 0x141ffbf13: and rdx, r12
    rdx = t103;

    // 0x141ffbf20: imul r11, qword ptr [rbp - 0xf0]
    r11 = t104;

    // 0x141ffbf28: mov rax, r11
    rax = v14158;

    // 0x141ffbf2b: and rax, r12
    rax = t105;

    // 0x141ffbf2e: mov r10, rax
    r10 = v14164;

    // 0x141ffbf3d: mov ecx, r11d
    rcx = t106;

    // 0x141ffbf40: and ecx, eax
    rcx = t107;

    // 0x141ffbf42: add ecx, ecx
    rcx = t108;

    // 0x141ffbf44: mov rdi, r11
    rdi = v14158;

    // 0x141ffbf47: and rdi, 0xfffffffffff00000
    rdi = t109;

    // 0x141ffbf4e: lea rsi, [rcx + rdi*2]
    rsi = t110;

    // 0x141ffbf60: and rdi, rsi
    rdi = t111;

    // 0x141ffbf63: lea rbx, [rsi + r9]
    rbx = t112;

    // 0x141ffbf67: and rbx, r12
    rbx = t113;

    // 0x141ffbf6a: shr r9, 0x28
    r9 = t114;

    // 0x141ffbf71: mov rsi, rbx
    rsi = v14239;

    // 0x141ffbf7b: adc r9d, 0
    r9 = t115;

    // 0x141ffbf83: mov rdx, r10
    rdx = v14171;

    // 0x141ffbf86: shr rdx, 0x27
    rdx = t116;

    // 0x141ffbf8a: mov rbx, r11
    rbx = v14158;

    // 0x141ffbf8d: shr rbx, 0x28
    rbx = t117;

    // 0x141ffbf91: and eax, ebx
    rax = t118;

    // 0x141ffbf9a: lea eax, [rdx + rax*2]
    rax = t119;

    // 0x141ffbf9d: mov rdx, r11
    rdx = v14158;

    // 0x141ffbfa7: shr r11, 0x27
    r11 = t120;

    // 0x141ffbfab: and r11d, 0x1e00000
    r11 = t121;

    // 0x141ffbfb2: or r11d, eax
    r11 = t122;

    // 0x141ffbfb8: adc r11d, 0
    r11 = t123;

    // 0x141ffbfbc: add r9d, r11d
    r9 = t124;

    // 0x141ffbfbf: shl r9, 0x28
    r9 = t125;

    // 0x141ffbfc3: or r9, rsi
    r9 = t126;

    // 0x141ffbfcd: sub r15, r9
    r15 = t127;

    // 0x141ffbfe9: mov rax, rdi
    rax = v14422;

    // 0x141ffbfef: mov rcx, rdx
    rcx = v14334;

    // 0x141ffbff2: neg rcx
    rcx = t128;

    // 0x141ffbff5: and rcx, r12
    rcx = t129;

    // 0x141ffbff8: mov r10, rdi
    r10 = v14422;

    // 0x141ffbffb: sub r10, rdx
    r10 = t130;

    // 0x141ffc002: and r10, r12
    r10 = t131;

    // 0x141ffc008: adc edi, 0
    rdi = t132;

    // 0x141ffc00f: adc edi, -1
    rdi = t133;

    // 0x141ffc012: sub edi, ebx
    rdi = t134;

    // 0x141ffc014: shl rdi, 0x28
    rdi = t135;

    // 0x141ffc018: or rdi, r10
    rdi = t136;

    // 0x141ffc025: mov r12, rdi
    r12 = v14537;

    // 0x141ffc028: mov rbx, rdi
    rbx = v14537;

    // 0x141ffc02b: xor r12, r10
    r12 = t137;

    // 0x141ffc02e: imul r12, r10
    r12 = t138;

    // 0x141ffc032: mov rcx, r12
    rcx = v14557;

    // 0x141ffc035: shr rcx, 0x3c
    rcx = t139;

    // 0x141ffc039: mov rax, r12
    rax = v14557;

    // 0x141ffc03c: shr rax, 0x20
    rax = t140;

    // 0x141ffc040: shr rax, cl
    rax = t141;

    // 0x141ffc04d: mov rdx, rbx
    rdx = v14548;

    // 0x141ffc050: xor rdx, rdi
    rdx = t142;

    // 0x141ffc053: imul rdx, rdi
    rdx = t143;

    // 0x141ffc057: mov rcx, rdx
    rcx = v14597;

    // 0x141ffc05a: shr rcx, 0x3c
    rcx = t144;

    // 0x141ffc05e: mov rsi, rdx
    rsi = v14597;

    // 0x141ffc061: shr rsi, 0x20
    rsi = t145;

    // 0x141ffc065: shr rsi, cl
    rsi = t146;

    // 0x141ffc068: xor rax, r12
    rax = t147;

    // 0x141ffc06b: imul rax, r10
    rax = t148;

    // 0x141ffc06f: xor rsi, rdx
    rsi = t149;

    // 0x141ffc072: imul rsi, rdi
    rsi = t150;

    // 0x141ffc076: xor rax, rsi
    rax = t151;

    // 0x141ffc083: xor rdx, rax
    rdx = t152;

    // 0x141ffc097: mov rdi, rbx
    rdi = v14548;

    // 0x141ffc09a: xor rdi, rax
    rdi = t153;

    // 0x141ffc09d: imul rdi, rax
    rdi = t154;

    // 0x141ffc0a1: mov rcx, rdi
    rcx = v14686;

    // 0x141ffc0a4: shr rcx, 0x3c
    rcx = t155;

    // 0x141ffc0a8: mov r10, rdi
    r10 = v14686;

    // 0x141ffc0ab: shr r10, 0x20
    r10 = t156;

    // 0x141ffc0af: shr r10, cl
    r10 = t157;

    // 0x141ffc0b2: xor r10, rdi
    r10 = t158;

    // 0x141ffc0b5: imul r10, rax
    r10 = t159;

    // 0x141ffc0b9: xor r10, rsi
    r10 = t160;

    // 0x141ffc0ca: xor rcx, r10
    rcx = t161;

    // 0x141ffc0cf: or rcx, rdx
    rcx = t162;

    // 0x141ffc0d2: sete al
    rax = t163;

    // 0x141ffc0df: mov rdi, rbx
    rdi = v14548;

    // 0x141ffc0e2: xor rdi, rdx
    rdi = t164;

    // 0x141ffc0e5: imul rdi, rdx
    rdi = t165;

    // 0x141ffc0e9: mov rcx, rdi
    rcx = v14780;

    // 0x141ffc0ec: shr rcx, 0x3c
    rcx = t166;

    // 0x141ffc0f0: mov r10, rdi
    r10 = v14780;

    // 0x141ffc0f3: shr r10, 0x20
    r10 = t167;

    // 0x141ffc0f7: shr r10, cl
    r10 = t168;

    // 0x141ffc0fa: xor r10, rdi
    r10 = t169;

    // 0x141ffc0fd: imul r10, rdx
    r10 = t170;

    // 0x141ffc101: xor r10, rsi
    r10 = t171;

    // 0x141ffc116: sete cl
    rcx = t172;

    // 0x141ffc119: and ecx, eax
    rcx = t173;

    // 0x141ffc11b: mov r10, qword ptr [rbp - 0x68]
    r10 = v12284;

    // 0x141ffc122: add r8, r9
    r8 = t174;

    // 0x141ffc125: imul r15, rcx
    r15 = t175;

    // 0x141ffc129: mov rbx, rcx
    rbx = v14842;

    // 0x141ffc130: sub r8, r13
    r8 = t176;

    // 0x141ffc133: add r8, r15
    r8 = t177;

    // 0x141ffc13c: mov rax, qword ptr [rbp - 0x58]
    rax = v14098;

    // 0x141ffc140: sub r8, rax
    r8 = v14892;

    // 0x141ffc143: add r14, rax
    r14 = v14908;

    // 0x141ffc146: mov r13, qword ptr [rbp - 0x70]
    r13 = v14130;

    // 0x141ffc14e: add r14, r8
    r14 = v14926;

    // 0x141ffc16a: mov r8, rax
    r8 = v14950;

    // 0x141ffc174: mov rcx, r8
    rcx = v14963;

    // 0x141ffc17b: mov rsi, r8
    rsi = v14963;

    // 0x141ffc18f: mov r9, rax
    r9 = v14950;

    // 0x141ffc192: mov r14, rax
    r14 = v14950;

    // 0x141ffc19c: mov rcx, r9
    rcx = v15005;

    // 0x141ffc1a3: mov rax, r9
    rax = v15005;

    // 0x141ffc1d5: mov rsi, r14
    rsi = v14996;

    // 0x141ffc1e3: mov rcx, rsi
    rcx = v15094;

    // 0x141ffc1ea: mov rdi, rsi
    rdi = v15094;

    // 0x141ffc23a: mov rdx, r14
    rdx = v14996;

    // 0x141ffc244: mov r14, rcx
    r14 = v15185;

    // 0x141ffc247: mov rcx, rdx
    rcx = v15196;

    // 0x141ffc24e: mov r9, rdx
    r9 = v15196;

    // 0x141ffc27d: mov r9, qword ptr [rbp - 0x30]
    r9 = v13689;

    // 0x141ffc284: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12286;

    // 0x141ffc28b: imul r9, rcx
    r9 = v15289;

    // 0x141ffc28f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11833;

    // 0x141ffc299: mov r15, qword ptr [rbp - 0x18]
    r15 = v11870;

    // 0x141ffc2a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11709;

    // 0x141ffc2a5: mov r8, qword ptr [rbp - 0x80]
    r8 = v14215;

    // 0x141ffc2a9: add rdx, r8
    rdx = t178;

    // 0x141ffc2ac: add rdx, 2
    rdx = t179;

    // 0x141ffc2ba: and rdx, r8
    rdx = t180;

    // 0x141ffc2c4: adc r11d, dword ptr [rbp - 0x78]
    r11 = t181;

    // 0x141ffc2c8: shl r11, 0x28
    r11 = t182;

    // 0x141ffc2cc: or r11, rdx
    r11 = t183;

    // 0x141ffc2d6: mov rdx, r12
    rdx = v15385;

    // 0x141ffc2d9: sub rdx, r11
    rdx = t184;

    // 0x141ffc2dc: mov r14, r10
    r14 = v14849;

    // 0x141ffc2e2: add rdi, r11
    rdi = t185;

    // 0x141ffc2e5: imul rdx, rbx
    rdx = t186;

    // 0x141ffc2e9: add rdi, rdx
    rdi = t187;

    // 0x141ffc2ec: sub rdi, r9
    rdi = t188;

    // 0x141ffc2f5: sub rdi, rcx
    rdi = v15427;

    // 0x141ffc2f8: add rsi, rcx
    rsi = v15443;

    // 0x141ffc2ff: add rsi, rdi
    rsi = v15459;

    // 0x141ffc31a: mov rsi, rcx
    rsi = v15481;

    // 0x141ffc31d: mov r9, rcx
    r9 = v15481;

    // 0x141ffc327: mov rcx, rsi
    rcx = v15496;

    // 0x141ffc32e: mov rdi, rsi
    rdi = v15496;

    // 0x141ffc349: mov r8, r9
    r8 = v15487;

    // 0x141ffc34c: mov r10, r9
    r10 = v15487;

    // 0x141ffc356: mov rcx, r8
    rcx = v15549;

    // 0x141ffc35d: mov rdx, r8
    rdx = v15549;

    // 0x141ffc396: mov rcx, r9
    rcx = v15625;

    // 0x141ffc39d: mov rdi, r9
    rdi = v15625;

    // 0x141ffc3bb: mov r9, r10
    r9 = v15540;

    // 0x141ffc3c5: mov rcx, r9
    rcx = v15683;

    // 0x141ffc3cc: mov r10, r9
    r10 = v15683;

    // 0x141ffc407: mov r11, qword ptr [rbp - 0x48]
    r11 = v12728;

    // 0x141ffc40e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v11938;

    // 0x141ffc415: mov r8, r12
    r8 = v15385;

    // 0x141ffc440: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13628;

    // 0x141ffc455: imul rax, rdx
    rax = v15858;

    // 0x141ffc459: mov rsi, rdx
    rsi = v15851;

    // 0x141ffc45c: mov rdx, rdi
    rdx = v15766;

    // 0x141ffc479: add r9, rcx
    r9 = v15902;

    // 0x141ffc4a0: imul r8, rsi
    r8 = v15952;

    // 0x141ffc4aa: mov rdi, rdx
    rdi = v15866;

    // 0x141ffc4b4: mov r10, r15
    r10 = v15319;

    // 0x141ffc4b7: add r9, rax
    r9 = v15990;

    // 0x141ffc4db: mov r8, qword ptr [rbp - 0x20]
    r8 = v12286;

    // 0x141ffc4e2: imul r8, rsi
    r8 = v16044;

    // 0x141ffc4e6: mov rbx, rsi
    rbx = v15864;

    // 0x141ffc518: sub rax, rdx
    rax = v16104;

    // 0x141ffc521: add r9, rdx
    r9 = v16140;

    // 0x141ffc528: add r9, rax
    r9 = v16148;

    // 0x141ffc54c: mov r14, r11
    r14 = v15757;

    // 0x141ffc56f: mov r8, rcx
    r8 = v16227;

    // 0x141ffc580: mov r12, qword ptr [rbp - 0x90]
    r12 = v13334;

    // 0x141ffc587: mov rdi, r12
    rdi = v16243;

    // 0x141ffc591: mov rcx, rdi
    rcx = v16254;

    // 0x141ffc598: mov rax, rdi
    rax = v16254;

    // 0x141ffc59f: shr rax, cl
    rax = v16269;

    // 0x141ffc5a2: add r8, rdx
    r8 = v16235;

    // 0x141ffc5bd: mov rsi, r12
    rsi = v16243;

    // 0x141ffc5c7: mov rcx, rsi
    rcx = v16324;

    // 0x141ffc5ce: mov rdi, rsi
    rdi = v16324;

    // 0x141ffc5db: mov r9, rdi
    r9 = v16353;

    // 0x141ffc5e8: mov rdi, r12
    rdi = v16243;

    // 0x141ffc5f2: mov rcx, rdi
    rcx = v16373;

    // 0x141ffc5f9: mov r8, rdi
    r8 = v16373;

    // 0x141ffc64b: mov r8, r12
    r8 = v16243;

    // 0x141ffc655: mov rcx, r8
    rcx = v16492;

    // 0x141ffc65c: mov r9, r8
    r9 = v16492;

    // 0x141ffc69b: mov r9, r12
    r9 = v16243;

    // 0x141ffc6a5: mov rcx, r9
    rcx = v16595;

    // 0x141ffc6ac: mov r8, r9
    r8 = v16595;

    // 0x141ffc6f5: sub rax, rsi
    rax = v16698;

    // 0x141ffc6f8: imul rax, rbx
    rax = v16700;

    // 0x141ffc6fc: add rax, rsi
    rax = v16708;

    // 0x141ffc6ff: mov r11, rax
    r11 = v16712;

    // 0x141ffc70c: imul rax, qword ptr [rbp - 0xe8]
    rax = t189;

    // 0x141ffc71e: mov rsi, rax
    rsi = v16724;

    // 0x141ffc721: mov r9, rax
    r9 = v16724;

    // 0x141ffc724: xor rsi, rdx
    rsi = t190;

    // 0x141ffc727: imul rsi, rdx
    rsi = t191;

    // 0x141ffc72b: mov rcx, rsi
    rcx = v16741;

    // 0x141ffc72e: shr rcx, 0x3c
    rcx = t192;

    // 0x141ffc732: mov rax, rsi
    rax = v16741;

    // 0x141ffc735: shr rax, 0x20
    rax = t193;

    // 0x141ffc739: shr rax, cl
    rax = t194;

    // 0x141ffc73c: xor rax, rsi
    rax = t195;

    // 0x141ffc749: mov r8, r9
    r8 = v16732;

    // 0x141ffc74c: xor r8, rdi
    r8 = t196;

    // 0x141ffc74f: imul r8, rdi
    r8 = t197;

    // 0x141ffc753: mov rcx, r8
    rcx = v16788;

    // 0x141ffc756: shr rcx, 0x3c
    rcx = t198;

    // 0x141ffc75a: mov rsi, r8
    rsi = v16788;

    // 0x141ffc75d: shr rsi, 0x20
    rsi = t199;

    // 0x141ffc761: shr rsi, cl
    rsi = t200;

    // 0x141ffc764: imul rax, rdx
    rax = t201;

    // 0x141ffc768: xor rsi, r8
    rsi = t202;

    // 0x141ffc76b: imul rsi, rdi
    rsi = t203;

    // 0x141ffc76f: xor rsi, rax
    rsi = t204;

    // 0x141ffc77c: mov rdi, r9
    rdi = v16732;

    // 0x141ffc77f: xor rdi, rdx
    rdi = t205;

    // 0x141ffc782: imul rdi, rdx
    rdi = t206;

    // 0x141ffc786: mov rcx, rdi
    rcx = v16850;

    // 0x141ffc789: shr rcx, 0x3c
    rcx = t207;

    // 0x141ffc78d: mov r8, rdi
    r8 = v16850;

    // 0x141ffc790: shr r8, 0x20
    r8 = t208;

    // 0x141ffc794: shr r8, cl
    r8 = t209;

    // 0x141ffc7a1: xor rcx, rsi
    rcx = t210;

    // 0x141ffc7a4: mov rsi, rcx
    rsi = v16881;

    // 0x141ffc7ae: xor r8, rdi
    r8 = t211;

    // 0x141ffc7b1: imul r8, rdx
    r8 = t212;

    // 0x141ffc7b5: xor r8, rax
    r8 = t213;

    // 0x141ffc7c2: xor rdx, r8
    rdx = t214;

    // 0x141ffc7d2: mov r15, r14
    r15 = v16197;

    // 0x141ffc7e2: mov rbx, r11
    rbx = v16720;

    // 0x141ffc7f0: mov r12, rdi
    r12 = v16975;

    // 0x141ffc7f3: mov rcx, rsi
    rcx = v16888;

    // 0x141ffc7f6: or rcx, rdx
    rcx = t215;

    // 0x141ffc7f9: sete dl
    rdx = t216;

    // 0x141ffc806: mov r8, r9
    r8 = v16732;

    // 0x141ffc809: mov r11, r9
    r11 = v16732;

    // 0x141ffc810: xor r8, rsi
    r8 = t217;

    // 0x141ffc813: imul r8, rsi
    r8 = t218;

    // 0x141ffc817: mov rcx, r8
    rcx = v17016;

    // 0x141ffc81a: shr rcx, 0x3c
    rcx = t219;

    // 0x141ffc81e: mov r9, r8
    r9 = v17016;

    // 0x141ffc821: shr r9, 0x20
    r9 = t220;

    // 0x141ffc825: shr r9, cl
    r9 = t221;

    // 0x141ffc828: and dl, r10b
    rdx = t222;

    // 0x141ffc82b: xor r9, r8
    r9 = t223;

    // 0x141ffc82e: imul r9, rsi
    r9 = t224;

    // 0x141ffc832: xor r9, rax
    r9 = t225;

    // 0x141ffc841: xor rsi, r9
    rsi = t226;

    // 0x141ffc84b: sete cl
    rcx = t227;

    // 0x141ffc84e: mov rdi, rcx
    rdi = v17097;

    // 0x141ffc85b: mov r9, r11
    r9 = v16996;

    // 0x141ffc85e: xor r9, rsi
    r9 = t228;

    // 0x141ffc861: imul r9, rsi
    r9 = t229;

    // 0x141ffc865: mov rcx, r9
    rcx = v17112;

    // 0x141ffc868: shr rcx, 0x3c
    rcx = t230;

    // 0x141ffc86c: mov r8, r9
    r8 = v17112;

    // 0x141ffc86f: shr r8, 0x20
    r8 = t231;

    // 0x141ffc873: shr r8, cl
    r8 = t232;

    // 0x141ffc87b: mov r14, rdi
    r14 = v17143;

    // 0x141ffc885: xor r8, r9
    r8 = t233;

    // 0x141ffc888: imul r8, rsi
    r8 = t234;

    // 0x141ffc88c: xor r8, rax
    r8 = t235;

    // 0x141ffc88f: sub r8, rbx
    r8 = t236;

    // 0x141ffc892: mov rdi, rbx
    rdi = v16960;

    // 0x141ffc899: sub r8, r12
    r8 = v17181;

    // 0x141ffc8ad: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11925;

    // 0x141ffc8b4: mov rdx, rsi
    rdx = v17223;

    // 0x141ffc8b7: xor rdx, rax
    rdx = t237;

    // 0x141ffc8ba: imul rdx, rax
    rdx = t238;

    // 0x141ffc8be: mov rcx, rdx
    rcx = v17234;

    // 0x141ffc8c1: shr rcx, 0x3c
    rcx = t239;

    // 0x141ffc8c5: mov r9, rdx
    r9 = v17234;

    // 0x141ffc8c8: shr r9, 0x20
    r9 = t240;

    // 0x141ffc8cc: shr r9, cl
    r9 = t241;

    // 0x141ffc8d9: add r11, r8
    r11 = t242;

    // 0x141ffc8dc: xor r9, rdx
    r9 = t243;

    // 0x141ffc8df: imul r9, rax
    r9 = t244;

    // 0x141ffc8ed: mov rdx, rsi
    rdx = v17223;

    // 0x141ffc8f0: xor rdx, rax
    rdx = t245;

    // 0x141ffc8f3: imul rdx, rax
    rdx = t246;

    // 0x141ffc8f7: mov rcx, rdx
    rcx = v17295;

    // 0x141ffc8fa: shr rcx, 0x3c
    rcx = t247;

    // 0x141ffc8fe: mov r8, rdx
    r8 = v17295;

    // 0x141ffc901: shr r8, 0x20
    r8 = t248;

    // 0x141ffc905: shr r8, cl
    r8 = t249;

    // 0x141ffc908: xor r8, rdx
    r8 = t250;

    // 0x141ffc90b: imul r8, rax
    r8 = t251;

    // 0x141ffc90f: xor r9, r8
    r9 = t252;

    // 0x141ffc91c: xor rdx, r9
    rdx = t253;

    // 0x141ffc929: mov r10, rsi
    r10 = v17223;

    // 0x141ffc92c: xor r10, r9
    r10 = t254;

    // 0x141ffc92f: imul r10, r9
    r10 = t255;

    // 0x141ffc933: mov rcx, r10
    rcx = v17362;

    // 0x141ffc936: shr rcx, 0x3c
    rcx = t256;

    // 0x141ffc93a: mov rax, r10
    rax = v17362;

    // 0x141ffc93d: shr rax, 0x20
    rax = t257;

    // 0x141ffc941: shr rax, cl
    rax = t258;

    // 0x141ffc944: xor rax, r10
    rax = t259;

    // 0x141ffc947: imul rax, r9
    rax = t260;

    // 0x141ffc94b: xor rax, r8
    rax = t261;

    // 0x141ffc958: mov r10, rsi
    r10 = v17223;

    // 0x141ffc95b: xor r10, r9
    r10 = t262;

    // 0x141ffc95e: imul r10, r9
    r10 = t263;

    // 0x141ffc962: mov rcx, r10
    rcx = v17420;

    // 0x141ffc965: shr rcx, 0x3c
    rcx = t264;

    // 0x141ffc969: mov rbx, r10
    rbx = v17420;

    // 0x141ffc96c: shr rbx, 0x20
    rbx = t265;

    // 0x141ffc970: shr rbx, cl
    rbx = t266;

    // 0x141ffc97d: xor rcx, rax
    rcx = t267;

    // 0x141ffc980: or rcx, rdx
    rcx = t268;

    // 0x141ffc983: xor rbx, r10
    rbx = t269;

    // 0x141ffc986: imul rbx, r9
    rbx = t270;

    // 0x141ffc98a: xor rbx, r8
    rbx = t271;

    // 0x141ffc997: xor rax, rbx
    rax = t272;

    // 0x141ffc9a5: mov rsi, r13
    rsi = v14934;

    // 0x141ffc9ab: lea r9, [rdi + r12]
    r9 = v17189;

    // 0x141ffc9af: add r9, r11
    r9 = v17518;

    // 0x141ffc9ca: or rax, rcx
    rax = t273;

    // 0x141ffc9cd: setne r14b
    r14 = t274;

    // 0x141ffc9d4: mov r15, qword ptr [rbp - 0x58]
    r15 = v14996;

    // 0x141ffc9e0: mov r11, qword ptr [rbp - 0xb8]
    r11 = v15487;

    // 0x141ffca73: mov rcx, r13
    rcx = v17703;

    // 0x141ffca8f: mov rdx, rcx
    rdx = v17850;

    // 0x141ffca92: mov r15, rcx
    r15 = v17850;

    // 0x141ffca95: xor rdx, rax
    rdx = v17857;

    // 0x141ffca9c: mov rcx, rdx
    rcx = v17870;

    // 0x141ffcaa3: mov r11, rdx
    r11 = v17870;

    // 0x141ffcab7: mov r8, r15
    r8 = v17861;

    // 0x141ffcaba: xor r8, rsi
    r8 = v17899;

    // 0x141ffcac1: mov rcx, r8
    rcx = v17910;

    // 0x141ffcac8: mov rbx, r8
    rbx = v17910;

    // 0x141ffcacf: shr rbx, cl
    rbx = v17925;

    // 0x141ffcafd: mov rsi, r15
    rsi = v17861;

    // 0x141ffcb00: xor rsi, rax
    rsi = v17980;

    // 0x141ffcb07: mov rcx, rsi
    rcx = v17991;

    // 0x141ffcb0e: mov r8, rsi
    r8 = v17991;

    // 0x141ffcb3f: mov r8, r15
    r8 = v17861;

    // 0x141ffcb49: xor r8, rsi
    r8 = v18057;

    // 0x141ffcb50: mov rcx, r8
    rcx = v18079;

    // 0x141ffcb57: mov rbx, r8
    rbx = v18079;

    // 0x141ffcb84: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15914;

    // 0x141ffcb88: mov r14, qword ptr [rcx + rdx]
    r14 = v2792;

    // 0x141ffcba0: mov rdi, rcx
    rdi = v18166;

    // 0x141ffcbb1: mov rdx, r15
    rdx = v17861;

    // 0x141ffcbb4: xor rdx, rax
    rdx = v18186;

    // 0x141ffcbbb: mov rcx, rdx
    rcx = v18197;

    // 0x141ffcbc2: mov rsi, rdx
    rsi = v18197;

    // 0x141ffcbdd: mov rax, rsi
    rax = v18237;

    // 0x141ffcbe3: sub rax, r10
    rax = v18257;

    // 0x141ffcbe6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14548;

    // 0x141ffcbf7: xor rdx, r8
    rdx = t275;

    // 0x141ffcbfa: imul rdx, r8
    rdx = t276;

    // 0x141ffcbfe: mov rcx, rdx
    rcx = v18284;

    // 0x141ffcc01: shr rcx, 0x3c
    rcx = t277;

    // 0x141ffcc05: mov r9, rdx
    r9 = v18284;

    // 0x141ffcc08: shr r9, 0x20
    r9 = t278;

    // 0x141ffcc0c: shr r9, cl
    r9 = t279;

    // 0x141ffcc1c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14842;

    // 0x141ffcc27: xor r9, rdx
    r9 = t280;

    // 0x141ffcc2a: imul r9, r8
    r9 = t281;

    // 0x141ffcc2e: xor r9, qword ptr [rbp - 0x60]
    r9 = t282;

    // 0x141ffcc3a: mov rax, r9
    rax = v18354;

    // 0x141ffcc3d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16960;

    // 0x141ffcc41: sub rax, rdi
    rax = t283;

    // 0x141ffcc44: mov r8, qword ptr [rbp - 0x108]
    r8 = v16979;

    // 0x141ffcc4b: sub rax, r8
    rax = v18380;

    // 0x141ffcc4e: mov r9, qword ptr [rbp - 0x18]
    r9 = v17492;

    // 0x141ffcc52: sub rax, r9
    rax = v18390;

    // 0x141ffcc55: sub rax, r10
    rax = v18400;

    // 0x141ffcc58: sub rax, rcx
    rax = v18408;

    // 0x141ffcc65: add rdx, rax
    rdx = t284;

    // 0x141ffcc68: mov rax, rdi
    rax = v18378;

    // 0x141ffcc72: add rax, r8
    rax = v18436;

    // 0x141ffcc75: add rax, r9
    rax = v18444;

    // 0x141ffcc78: add rax, r10
    rax = v18452;

    // 0x141ffcc7b: add rax, rcx
    rax = v18460;

    // 0x141ffcc8f: add rax, rdx
    rax = v18482;

    // 0x141ffcc96: mov rax, qword ptr [rbp - 0x48]
    rax = v12728;

    // 0x141ffcca9: mov r13, qword ptr [rbp - 0x78]
    r13 = v16732;

    // 0x141ffccad: mov eax, r13d
    rax = t285;

    // 0x141ffccb0: mov r15, qword ptr [rbp - 0xd8]
    r15 = v11925;

    // 0x141ffccb7: and eax, r15d
    rax = t286;

    // 0x141ffccba: add eax, eax
    rax = t287;

    // 0x141ffccbc: lea ebx, [r15 + r13]
    rbx = t288;

    // 0x141ffccc0: mov ecx, ebx
    rcx = t288;

    // 0x141ffccc2: sub ebx, eax
    rbx = t289;

    // 0x141ffccc4: mov rdi, r15
    rdi = v18551;

    // 0x141ffccc7: shr rdi, 0x1b
    rdi = t290;

    // 0x141ffcccb: mov rax, r13
    rax = v18546;

    // 0x141ffccce: shr rax, 0x1b
    rax = t291;

    // 0x141ffccd2: and edi, eax
    rdi = t292;

    // 0x141ffccd4: mov rax, qword ptr [rbp - 0x50]
    rax = v11709;

    // 0x141ffccd8: sub rax, r14
    rax = t293;

    // 0x141ffccdf: mov r14, qword ptr [rbp - 0x40]
    r14 = v15864;

    // 0x141ffcce3: or r14, qword ptr [rbp - 0x30]
    r14 = v18631;

    // 0x141ffcceb: imul r14, rax
    r14 = v18612;

    // 0x141ffccef: mov rax, qword ptr [rbp - 0x88]
    rax = v17143;

    // 0x141ffccf6: or rax, qword ptr [rbp - 0x68]
    rax = v16962;

    // 0x141ffcd04: mov edx, r15d
    rdx = t294;

    // 0x141ffcd07: and edx, r10d
    rdx = t295;

    // 0x141ffcd0a: and ecx, r10d
    rcx = t296;

    // 0x141ffcd0d: and ebx, r10d
    rbx = t297;

    // 0x141ffcd10: mov rax, r15
    rax = v18551;

    // 0x141ffcd13: shr rax, 0x1c
    rax = t298;

    // 0x141ffcd17: mov r12, r13
    r12 = v18546;

    // 0x141ffcd1a: shr r12, 0x1c
    r12 = t299;

    // 0x141ffcd1e: lea r11d, [r12 + rax]
    r11 = t300;

    // 0x141ffcd22: and eax, r10d
    rax = t301;

    // 0x141ffcd2a: seta r8b
    r8 = t302;

    // 0x141ffcd33: seta r9b
    r9 = t303;

    // 0x141ffcd37: add r11d, r8d
    r11 = t304;

    // 0x141ffcd3a: mov esi, r11d
    rsi = t304;

    // 0x141ffcd3d: and esi, r10d
    rsi = t305;

    // 0x141ffcd40: sub r11d, edi
    r11 = t306;

    // 0x141ffcd43: sub r11d, r9d
    r11 = t307;

    // 0x141ffcd46: and r10d, r11d
    r10 = t308;

    // 0x141ffcd49: shl r11, 0x1c
    r11 = t309;

    // 0x141ffcd4d: or rbx, r11
    rbx = t310;

    // 0x141ffcd50: mov rdx, r15
    rdx = v18551;

    // 0x141ffcd53: shr rdx, 0x37
    rdx = t311;

    // 0x141ffcd57: mov rcx, r13
    rcx = v18546;

    // 0x141ffcd5a: shr rcx, 0x37
    rcx = t312;

    // 0x141ffcd5e: and edx, ecx
    rdx = t313;

    // 0x141ffcd60: mov r11, r15
    r11 = v18551;

    // 0x141ffcd63: shr r11, 0x38
    r11 = t314;

    // 0x141ffcd67: shr r13, 0x38
    r13 = t315;

    // 0x141ffcd6d: seta al
    rax = t316;

    // 0x141ffcd70: add r12d, r8d
    r12 = t317;

    // 0x141ffcd7a: sete r12b
    r12 = t318;

    // 0x141ffcd7e: and r8b, r12b
    r8 = t319;

    // 0x141ffcd81: or r8b, al
    r8 = t320;

    // 0x141ffcd91: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v16004;

    // 0x141ffcd98: mov rax, qword ptr [rax + rsi]
    rax = v2792;

    // 0x141ffcda3: seta al
    rax = t321;

    // 0x141ffcdb0: mov r10, qword ptr [rbp - 0xa8]
    r10 = v16160;

    // 0x141ffcdb7: mov r12, qword ptr [rbp - 0x118]
    r12 = v16283;

    // 0x141ffcdc2: add edi, r9d
    rdi = t322;

    // 0x141ffcdc5: neg edi
    rdi = t323;

    // 0x141ffcdcd: sete sil
    rsi = t324;

    // 0x141ffcdd1: and r9b, sil
    r9 = t325;

    // 0x141ffcdd4: or r9b, al
    r9 = t326;

    // 0x141ffcdd7: add r9b, dl
    r9 = t327;

    // 0x141ffcdda: add r13b, r11b
    r13 = t328;

    // 0x141ffcddd: add r13b, r8b
    r13 = t329;

    // 0x141ffcde0: sub r13b, r9b
    r13 = t330;

    // 0x141ffcded: and rdx, rbx
    rdx = t331;

    // 0x141ffcdf0: movzx eax, r13b
    rax = t332;

    // 0x141ffcdf4: shl rax, 0x38
    rax = t333;

    // 0x141ffcdf8: or rdx, rax
    rdx = t334;

    // 0x141ffce02: mov rax, rdx
    rax = v19047;

    // 0x141ffce05: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18528;

    // 0x141ffce09: sub rax, rcx
    rax = t335;

    // 0x141ffce0c: add rcx, r14
    rcx = t336;

    // 0x141ffce0f: sub rax, r14
    rax = t337;

    // 0x141ffce12: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18612;

    // 0x141ffce19: mov r12, qword ptr [rbp - 0x10]
    r12 = v18657;

    // 0x141ffce21: add rcx, rax
    rcx = v19077;

    // 0x141ffce24: sub rdx, rax
    rdx = v19095;

    // 0x141ffce27: mov r8, qword ptr [rbp - 0x20]
    r8 = v18166;

    // 0x141ffce2b: mov rax, r8
    rax = v19125;

    // 0x141ffce2e: mov r13, qword ptr [rbp - 0x38]
    r13 = v18325;

    // 0x141ffce32: or rax, r13
    rax = v19129;

    // 0x141ffce39: mov r11, qword ptr [rbp - 0x80]
    r11 = v17538;

    // 0x141ffce3d: or rax, r11
    rax = v19149;

    // 0x141ffce4b: add rdx, rcx
    rdx = v19109;

    // 0x141ffce5c: and rax, r15
    rax = t338;

    // 0x141ffce5f: add rax, rax
    rax = t339;

    // 0x141ffce6c: lea rcx, [r15 + rdx]
    rcx = t340;

    // 0x141ffce70: mov rsi, rcx
    rsi = v19211;

    // 0x141ffce73: sub rcx, rax
    rcx = t341;

    // 0x141ffce80: and rsi, r10
    rsi = t342;

    // 0x141ffce83: mov rax, r15
    rax = v18551;

    // 0x141ffce86: shr rax, 0x29
    rax = t343;

    // 0x141ffce8a: mov rdi, r15
    rdi = v18551;

    // 0x141ffce8d: mov r14, r15
    r14 = v18551;

    // 0x141ffce90: shr rdi, 0x28
    rdi = t344;

    // 0x141ffce94: and edi, 0x19a9d1
    rdi = t345;

    // 0x141ffce9d: adc eax, 0
    rax = t346;

    // 0x141ffcea0: and rcx, r10
    rcx = t347;

    // 0x141ffcea6: sbb eax, edi
    rax = t348;

    // 0x141ffcea8: add eax, 0x4cd4e8
    rax = t349;

    // 0x141ffcead: shl rax, 0x29
    rax = t350;

    // 0x141ffceb1: or rax, rcx
    rax = t351;

    // 0x141ffcebe: mov rdx, qword ptr [rbp - 0x160]
    rdx = v11853;

    // 0x141ffcec5: imul r10, rdx
    r10 = t352;

    // 0x141ffced3: imul rcx, rdx
    rcx = t353;

    // 0x141ffced7: sub rdx, rax
    rdx = t354;

    // 0x141ffceda: mov rbx, qword ptr [rbp - 0x18]
    rbx = v18633;

    // 0x141ffcede: imul rdx, rbx
    rdx = v19338;

    // 0x141ffcee2: add rdx, rax
    rdx = t355;

    // 0x141ffceef: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14996;

    // 0x141ffcf05: sub r10, rdx
    r10 = t356;

    // 0x141ffcf0c: sub rax, rdx
    rax = t357;

    // 0x141ffcf0f: sub rax, r10
    rax = v19386;

    // 0x141ffcf12: sub rsi, rdx
    rsi = t358;

    // 0x141ffcf15: sub rsi, r10
    rsi = v19402;

    // 0x141ffcf18: sub rcx, rdx
    rcx = t359;

    // 0x141ffcf1b: sub rcx, r10
    rcx = v19418;

    // 0x141ffcf1e: add r10, rdx
    r10 = v19352;

    // 0x141ffcf25: mov r12, r11
    r12 = v19149;

    // 0x141ffcf28: sub rsi, rax
    rsi = v19410;

    // 0x141ffcf2b: sub rcx, rax
    rcx = v19426;

    // 0x141ffcf2e: add r10, rax
    r10 = v19434;

    // 0x141ffcf35: sub rcx, rsi
    rcx = v19456;

    // 0x141ffcf38: add r10, rsi
    r10 = v19464;

    // 0x141ffcf3b: mov r8, r13
    r8 = v19129;

    // 0x141ffcf42: add r10, rcx
    r10 = v19484;

    // 0x141ffcf4f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12728;

    // 0x141ffcf60: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11899;

    // 0x141ffcf67: imul r9, rcx
    r9 = t360;

    // 0x141ffcf6b: mov r15, qword ptr [rbp - 0x170]
    r15 = v11912;

    // 0x141ffcf72: sub rcx, r15
    rcx = t361;

    // 0x141ffcf75: sub rcx, rdi
    rcx = t362;

    // 0x141ffcf82: add rcx, r13
    rcx = t363;

    // 0x141ffcf85: mov rax, rbx
    rax = v19346;

    // 0x141ffcf88: imul rax, rcx
    rax = v19545;

    // 0x141ffcf8f: add r9, r13
    r9 = t364;

    // 0x141ffcf92: sub r9, r15
    r9 = t365;

    // 0x141ffcf95: sub r9, rax
    r9 = t366;

    // 0x141ffcf98: sub rcx, rax
    rcx = t367;

    // 0x141ffcfac: add rax, rsi
    rax = t368;

    // 0x141ffcfaf: add rax, r15
    rax = t369;

    // 0x141ffcfb2: mov r11, qword ptr [rbp - 0x10]
    r11 = v18657;

    // 0x141ffcfba: sub rcx, r9
    rcx = v19591;

    // 0x141ffcfbd: add rax, r9
    rax = v19628;

    // 0x141ffcfc0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v19151;

    // 0x141ffcfcb: add rax, rcx
    rax = v19650;

    // 0x141ffcfce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15864;

    // 0x141ffcfd2: or rcx, r11
    rcx = v19672;

    // 0x141ffcfd5: mov r9, r12
    r9 = v19446;

    // 0x141ffcfd8: or r9, qword ptr [rbp - 0x98]
    r9 = v16555;

    // 0x141ffcfe6: or r9, qword ptr [rbp - 0x90]
    r9 = v19690;

    // 0x141ffcfed: or r9, r8
    r9 = v19697;

    // 0x141ffcff3: or r9, qword ptr [rbp - 0x20]
    r9 = v19711;

    // 0x141ffd001: imul r11, r9
    r11 = v19725;

    // 0x141ffd012: imul rbx, r15
    rbx = v19525;

    // 0x141ffd016: mov r8, qword ptr [rbp - 0x120]
    r8 = v17079;

    // 0x141ffd01d: or r8, qword ptr [rbp - 0x130]
    r8 = t370;

    // 0x141ffd02a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v19047;

    // 0x141ffd031: sub r14, rdx
    r14 = t371;

    // 0x141ffd034: mov r15b, byte ptr [rbp - 1]
    r15 = t372;

    // 0x141ffd03b: or r8, qword ptr [rbp - 0x138]
    r8 = t373;

    // 0x141ffd042: mov r12, qword ptr [rbp - 0x178]
    r12 = v11120;

    // 0x141ffd049: mov r8, qword ptr [rbp - 0x28]
    r8 = v18490;

    // 0x141ffd051: mov r8, qword ptr [rbp - 0x50]
    r8 = v19173;

    // 0x141ffd069: setne al
    rax = t374;

    // 0x141ffd06c: or al, r15b
    rax = t375;

    // 0x141ffd06f: and al, r11b
    rax = t376;

    // 0x141ffd072: movzx r10d, al
    r10 = t377;

    // 0x141ffd076: or r10, rsi
    r10 = v19863;

    // 0x141ffd079: imul r14, r10
    r14 = t378;

    // 0x141ffd07d: add r14, rdx
    r14 = t379;

    // 0x141ffd080: mov rax, qword ptr [rbp - 0x110]
    rax = v18147;

    // 0x141ffd087: mov r8, rax
    r8 = v19884;

    // 0x141ffd098: mov r15, rax
    r15 = v19884;

    // 0x141ffd0b3: mov r8, r15
    r8 = v19906;

    // 0x141ffd0cd: or rax, r8
    rax = v19944;

    // 0x141ffd0da: mov r11, qword ptr [rbp - 0x180]
    r11 = v11951;

    // 0x141ffd0e1: imul r8, r11
    r8 = t380;

    // 0x141ffd0e5: sub r11, rax
    r11 = t381;

    // 0x141ffd0e8: mov rbx, r11
    rbx = v20008;

    // 0x141ffd0eb: imul rbx, qword ptr [rbp - 0x18]
    rbx = v20016;

    // 0x141ffd0f0: sub r8, rax
    r8 = t382;

    // 0x141ffd0f3: add rax, rbx
    rax = t383;

    // 0x141ffd0f6: sub r8, rbx
    r8 = t384;

    // 0x141ffd0f9: sub r11, rbx
    r11 = t385;

    // 0x141ffd101: add rax, r8
    rax = v20030;

    // 0x141ffd104: sub r11, r8
    r11 = v20046;

    // 0x141ffd10b: add r11, rax
    r11 = v20058;

    // 0x141ffd12e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v11964;

    // 0x141ffd143: mov rax, r15
    rax = v20114;

    // 0x141ffd149: add rbx, rax
    rbx = v20118;

    // 0x141ffd151: add r8, rbx
    r8 = v20099;

    // 0x141ffd168: add r14, rax
    r14 = v20118;

    // 0x141ffd16b: add rax, qword ptr [rbp - 0x140]
    rax = v20118;

    // 0x141ffd172: sub r14, rbx
    r14 = v20168;

    // 0x141ffd175: sub rax, rbx
    rax = v20176;

    // 0x141ffd178: imul rcx, r11
    rcx = v20160;

    // 0x141ffd188: mov r15, qword ptr [rbp - 0x80]
    r15 = v17538;

    // 0x141ffd190: sub r11, r14
    r11 = v20212;

    // 0x141ffd193: sub rax, r14
    rax = v20220;

    // 0x141ffd196: add rcx, r14
    rcx = v20228;

    // 0x141ffd19e: sub rax, r11
    rax = v20250;

    // 0x141ffd1a1: add rcx, r11
    rcx = v20258;

    // 0x141ffd1b1: mov r14, qword ptr [rbp - 0x38]
    r14 = v18325;

    // 0x141ffd1b9: add r8, rax
    r8 = v20298;

    // 0x141ffd1c4: mov r8, qword ptr [rbp - 0x188]
    r8 = v12003;

    // 0x141ffd1cb: add rdi, r8
    rdi = t386;

    // 0x141ffd1ce: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11977;

    // 0x141ffd1d5: sub rcx, rdi
    rcx = t387;

    // 0x141ffd1e2: add rcx, rax
    rcx = t388;

    // 0x141ffd1e5: add r13, qword ptr [rbp - 0x78]
    r13 = t389;

    // 0x141ffd1e9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12042;

    // 0x141ffd1f0: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v18922;

    // 0x141ffd1f7: sub rdi, rbx
    rdi = t390;

    // 0x141ffd1fa: mov rax, qword ptr [rbp - 0x18]
    rax = v18633;

    // 0x141ffd1fe: imul rdi, rax
    rdi = v20363;

    // 0x141ffd202: imul rax, rcx
    rax = v20343;

    // 0x141ffd206: sub r13, r8
    r13 = t391;

    // 0x141ffd209: sub r13, rax
    r13 = t392;

    // 0x141ffd20c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18657;

    // 0x141ffd214: sub rcx, rax
    rcx = t393;

    // 0x141ffd217: sub rcx, r13
    rcx = v20403;

    // 0x141ffd21e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v19601;

    // 0x141ffd222: add rsi, r8
    rsi = t394;

    // 0x141ffd225: add rsi, rax
    rsi = t395;

    // 0x141ffd228: add rsi, r13
    rsi = v20433;

    // 0x141ffd22b: add rsi, rcx
    rsi = v20441;

    // 0x141ffd240: imul rax, r10
    rax = t396;

    // 0x141ffd24e: add rcx, rax
    rcx = t397;

    // 0x141ffd251: imul rcx, qword ptr [rbp - 0x190]
    rcx = t398;

    // 0x141ffd261: mov r11, qword ptr [rbp - 0x98]
    r11 = v16555;

    // 0x141ffd26f: or r11, qword ptr [rbp - 0x90]
    r11 = v20501;

    // 0x141ffd284: imul rcx, r8
    rcx = t399;

    // 0x141ffd288: mov r10, qword ptr [rbp - 0x40]
    r10 = v15864;

    // 0x141ffd28f: imul r11, r8
    r11 = v20321;

    // 0x141ffd29d: mov rsi, r11
    rsi = v20532;

    // 0x141ffd2a0: imul rsi, r13
    rsi = t400;

    // 0x141ffd2a4: add rsi, rcx
    rsi = t401;

    // 0x141ffd2a7: imul r11, rax
    r11 = t402;

    // 0x141ffd2bd: imul rcx, r8
    rcx = t403;

    // 0x141ffd2c1: add rcx, rax
    rcx = t404;

    // 0x141ffd2ce: imul rax, r8
    rax = t405;

    // 0x141ffd2d2: add rax, r11
    rax = t406;

    // 0x141ffd2d9: add rsi, rax
    rsi = v20544;

    // 0x141ffd2dc: sub r11, rax
    r11 = v20552;

    // 0x141ffd2e9: add rax, rcx
    rax = t407;

    // 0x141ffd2ec: mov rcx, r8
    rcx = v20321;

    // 0x141ffd2ef: imul rcx, r13
    rcx = t408;

    // 0x141ffd2f3: add rax, r11
    rax = t409;

    // 0x141ffd2f6: add rcx, r11
    rcx = t410;

    // 0x141ffd2fd: add rsi, rax
    rsi = v20597;

    // 0x141ffd300: sub rcx, rax
    rcx = v20637;

    // 0x141ffd308: add rcx, rsi
    rcx = v20649;

    // 0x141ffd31d: imul rax, r9
    rax = v20688;

    // 0x141ffd32e: imul rcx, qword ptr [rbp - 0x198]
    rcx = v12016;

    // 0x141ffd33e: add rdi, rbx
    rdi = t411;

    // 0x141ffd341: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v12029;

    // 0x141ffd348: sub r9, rdi
    r9 = t412;

    // 0x141ffd359: mov rbx, qword ptr [rbp - 0x128]
    rbx = v17861;

    // 0x141ffd360: mov rsi, rbx
    rsi = v20743;

    // 0x141ffd363: xor rsi, rax
    rsi = v20741;

    // 0x141ffd36a: mov rcx, rsi
    rcx = v20754;

    // 0x141ffd371: mov rdx, rsi
    rdx = v20754;

    // 0x141ffd37b: add r9, rdi
    r9 = v20719;

    // 0x141ffd388: xor rbx, rdi
    rbx = v20791;

    // 0x141ffd38f: mov rcx, rbx
    rcx = v20800;

    // 0x141ffd396: mov r8, rbx
    r8 = v20800;

    // 0x141ffd3cb: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14158;

    // 0x141ffd3d2: mov rax, rcx
    rax = v20877;

    // 0x141ffd3d5: add rcx, rdx
    rcx = t413;

    // 0x141ffd3e2: and rcx, rsi
    rcx = t414;

    // 0x141ffd3e5: mov rdi, rcx
    rdi = v20891;

    // 0x141ffd3e8: sub rax, r9
    rax = t415;

    // 0x141ffd3eb: mov rcx, rax
    rcx = v20900;

    // 0x141ffd3f2: mov rsi, r9
    rsi = v20783;

    // 0x141ffd3f5: neg rsi
    rsi = t416;

    // 0x141ffd3f8: sub rsi, rcx
    rsi = v20916;

    // 0x141ffd406: adc edx, dword ptr [rbp - 0x150]
    rdx = t417;

    // 0x141ffd40c: shl rdx, 0x28
    rdx = t418;

    // 0x141ffd410: or rdx, rdi
    rdx = t419;

    // 0x141ffd41d: imul rdi, rdx
    rdi = t420;

    // 0x141ffd421: add rdi, rsi
    rdi = t421;

    // 0x141ffd424: sub rax, rcx
    rax = v20900;

    // 0x141ffd427: add rcx, r9
    rcx = v20783;

    // 0x141ffd42a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v18166;

    // 0x141ffd432: sub rax, rdi
    rax = v20984;

    // 0x141ffd435: add rcx, rdi
    rcx = v20992;

    // 0x141ffd43c: add rcx, rax
    rcx = v21014;

    // 0x141ffd451: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v16417;

    // 0x141ffd45b: imul rax, r10
    rax = v21049;

    // 0x141ffd473: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v18237;

    // 0x141ffd47d: sub rsi, rcx
    rsi = v21085;

    // 0x141ffd491: mov rsi, qword ptr [rbp - 0x70]
    rsi = v18354;

    // 0x141ffd495: sub rsi, rax
    rsi = t422;

    // 0x141ffd498: sub rsi, rcx
    rsi = v21117;

    // 0x141ffd49b: sub rsi, rdx
    rsi = v21125;

    // 0x141ffd49e: mov r9, rsi
    r9 = v21133;

    // 0x141ffd4ab: add rsi, r9
    rsi = t423;

    // 0x141ffd4b5: add rax, rcx
    rax = v21153;

    // 0x141ffd4b8: add rax, rdx
    rax = v21161;

    // 0x141ffd4cc: add rcx, rsi
    rcx = v21179;

    // 0x141ffd4e1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v16676;

    // 0x141ffd501: lea rdx, [rcx + rdi]
    rdx = v21224;

    // 0x141ffd505: imul rdx, r10
    rdx = v21226;

    // 0x141ffd51e: sub rcx, rsi
    rcx = v21232;

    // 0x141ffd536: sub rcx, r8
    rcx = v21254;

    // 0x141ffd54a: sub rcx, r9
    rcx = v21276;

    // 0x141ffd565: sub rcx, r10
    rcx = v21298;

    // 0x141ffd56f: add rax, qword ptr [rbp - 0xd0]
    rax = v11938;

    // 0x141ffd579: add rax, rsi
    rax = v21356;

    // 0x141ffd57c: add rax, r8
    rax = v21364;

    // 0x141ffd57f: add rax, r9
    rax = v21372;

    // 0x141ffd582: add rax, r10
    rax = v21380;

    // 0x141ffd585: add rax, rcx
    rax = v21388;

    // 0x141ffd5a0: pop rbp
    rbp = v11669;

    // 0x140c6c1e7: mov rbp, rsp
    rbp = v21435;

    // 0x140c6c1ea: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x140c6c1f1: mov rax, qword ptr [r12]
    rax = v19786;

    // 0x140c6c1fc: mov rax, qword ptr [r12 + 8]
    rax = v19799;

    // 0x140c6c205: mov rax, qword ptr [r12 + 0x30]
    rax = v19498;

    // 0x140c6c211: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c6c219: mov r9, qword ptr [r12 + 0x198]
    r9 = v21191;

    // 0x140c6c24e: mov r8, rsi
    r8 = v21547;

    // 0x140c6c255: mov rcx, rdx
    rcx = v21496;

    // 0x140c6c258: mov rsi, rdx
    rsi = v21496;

    // 0x140c6c272: mov r10, rcx
    r10 = v21568;

    // 0x140c6c292: mov r13, r10
    r13 = v21593;

    // 0x140c6c2ad: mov rdx, qword ptr [r12 + 0x48]
    rdx = v19664;

    // 0x140c6c2b9: imul rcx, r8
    rcx = v21597;

    // 0x140c6c2bd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v19741;

    // 0x140c6c2c9: mov rdx, qword ptr [r12 + 0x88]
    rdx = v19876;

    // 0x140c6c2d5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140c6c2e4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v20078;

    // 0x140c6c2f3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v20302;

    // 0x140c6c302: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v20449;

    // 0x140c6c311: mov rdx, qword ptr [r12 + 0x120]
    rdx = v20669;

    // 0x140c6c320: mov rdx, qword ptr [r12 + 0x150]
    rdx = v20704;

    // 0x140c6c32c: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140c6c33b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v21026;

    // 0x140c6c34e: imul rax, r8
    rax = v21637;

    // 0x140c6c352: mov r15, r8
    r15 = v21549;

    // 0x140c6c35d: mov r12, rdi
    r12 = v21551;

    // 0x140c6c366: or rdi, rcx
    rdi = v21803;

    // 0x140c6c376: mov r14, r9
    r14 = v21498;

    // 0x140c6c387: mov r8, rbx
    r8 = v21866;

    // 0x140c6c397: mov r10, rdi
    r10 = v21835;

    // 0x140c6c39a: xor r10, r9
    r10 = v21884;

    // 0x140c6c3a1: mov rcx, r10
    rcx = v21895;

    // 0x140c6c3a8: mov rsi, r10
    rsi = v21895;

    // 0x140c6c3d0: mov r10, rdi
    r10 = v21835;

    // 0x140c6c3d3: xor r10, r9
    r10 = v21945;

    // 0x140c6c3da: mov rcx, r10
    rcx = v21956;

    // 0x140c6c3e1: mov r8, r10
    r8 = v21956;

    // 0x140c6c3ff: mov r10, rdi
    r10 = v21835;

    // 0x140c6c402: xor r10, r9
    r10 = v22003;

    // 0x140c6c409: mov rcx, r10
    rcx = v22014;

    // 0x140c6c410: mov r11, r10
    r11 = v22014;

    // 0x140c6c441: or r9, rcx
    r9 = v22045;

    // 0x140c6c452: xor rdi, r9
    rdi = v22095;

    // 0x140c6c459: mov rcx, rdi
    rcx = v22104;

    // 0x140c6c460: mov r10, rdi
    r10 = v22104;

    // 0x140c6c49a: imul rax, rsi
    rax = v21926;

    // 0x140c6c49e: mov r13, rsi
    r13 = v22170;

    // 0x140c6c4a8: imul rcx, r15
    rcx = v22212;

    // 0x140c6c4ac: mov rax, qword ptr [rcx + r12]
    rax = v18147;

    // 0x140c6c4bd: mov rsi, rbx
    rsi = v21866;

    // 0x140c6c4cd: mov r9, rax
    r9 = v22224;

    // 0x140c6c4d7: mov rcx, r9
    rcx = v22256;

    // 0x140c6c4de: mov r10, r9
    r10 = v22256;

    // 0x140c6c506: mov rdi, rax
    rdi = v22224;

    // 0x140c6c510: mov rcx, rdi
    rcx = v22317;

    // 0x140c6c517: mov r9, rdi
    r9 = v22317;

    // 0x140c6c538: mov rdi, rcx
    rdi = v22366;

    // 0x140c6c549: mov r9, rax
    r9 = v22224;

    // 0x140c6c553: mov rcx, r9
    rcx = v22397;

    // 0x140c6c55a: mov r11, r9
    r11 = v22397;

    // 0x140c6c59a: mov rcx, rax
    rcx = v22489;

    // 0x140c6c5a1: mov r15, rax
    r15 = v22489;

    // 0x140c6c5d2: imul rax, rdx
    rax = v22287;

    // 0x140c6c5ea: imul rcx, qword ptr [rbp - 0x28]
    rcx = v22592;

    // 0x140c6c601: mov r9, qword ptr [rbp - 0x38]
    r9 = v21498;

    // 0x140c6c60c: mov rax, rbx
    rax = v21866;

    // 0x140c6c61c: mov r10, rdx
    r10 = v22606;

    // 0x140c6c626: mov rcx, r10
    rcx = v22651;

    // 0x140c6c62d: mov r14, r10
    r14 = v22651;

    // 0x140c6c655: mov r10, rdx
    r10 = v22606;

    // 0x140c6c65f: mov rcx, r10
    rcx = v22712;

    // 0x140c6c666: mov r8, r10
    r8 = v22712;

    // 0x140c6c684: xor r10, r14
    r10 = 0x90cee335d623d119;

    // 0x140c6c691: mov r14, rdx
    r14 = v22606;

    // 0x140c6c69b: mov rcx, r14
    rcx = v22779;

    // 0x140c6c6a2: mov r15, r14
    r15 = v22779;

    // 0x140c6c6c0: xor r14, r15
    r14 = 0xde733ed9afdbe1a6;

    // 0x140c6c6c5: mov rcx, r14
    rcx = v22828;

    // 0x140c6c6e0: mov rcx, rdx
    rcx = v22862;

    // 0x140c6c6e7: mov rax, rdx
    rax = v22862;

    // 0x140c6c707: xor r15, rax
    r15 = 0x2253a3c76d9281ea;

    // 0x140c6c715: mov rdx, qword ptr [rbp - 0x50]
    rdx = v22170;

    // 0x140c6c71d: imul rax, rdi
    rax = v22682;

    // 0x140c6c73f: xor r12, r9
    r12 = 0x1b035fcacfa702b;

    // 0x140c6c74f: add r13, rbx
    r13 = 0xfffffffffffffb90;

    // 0x140c6c756: imul rcx, qword ptr [rbp - 0x28]
    rcx = v22981;

    // 0x140c6c775: mov rdi, rax
    rdi = v23036;

    // 0x140c6c778: mov r8, rax
    r8 = v23036;

    // 0x140c6c782: mov rcx, rdi
    rcx = v23055;

    // 0x140c6c789: mov rax, rdi
    rax = v23055;

    // 0x140c6c796: imul rax, rsi
    rax = 0xa5ce438df3151d1a;

    // 0x140c6c7a4: mov r9, r8
    r9 = v23046;

    // 0x140c6c7ae: mov rcx, r9
    rcx = v23106;

    // 0x140c6c7b5: mov rdi, r9
    rdi = v23106;

    // 0x140c6c7d3: mov r11, r8
    r11 = v23046;

    // 0x140c6c7e1: mov rcx, r11
    rcx = v23175;

    // 0x140c6c7e8: mov rbx, r11
    rbx = v23175;

    // 0x140c6c7fc: xor rsi, rdi
    rsi = 0x4d73b74d85365a70;

    // 0x140c6c815: xor rdi, rbx
    rdi = 0xc99b6b58e10462c;

    // 0x140c6c81f: movabs r9, 0x31baa6699ab29ac5
    r9 = 0x31baa6699ab29ac5;

    // 0x140c6c829: mov r11, r8
    r11 = v23046;

    // 0x140c6c82f: imul r11, r9
    r11 = 0x6216362fd992f4d2;

    // 0x140c6c833: mov rcx, r11
    rcx = v23271;

    // 0x140c6c83a: mov rbx, r11
    rbx = v23271;

    // 0x140c6c84b: xor rbx, rax
    rbx = 0x8179977909ed7aa8;

    // 0x140c6c84e: movabs rcx, 0xadcad3d71de4a27a
    rcx = 0xadcad3d71de4a27a;

    // 0x140427e0b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x140427e10;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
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
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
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
    *(uint8_t*)0x7fff001fee97 = t438;
    *(uint8_t*)0x7fff001fee96 = t439;
    *(uint8_t*)0x7fff001fee95 = t440;
    *(uint8_t*)0x7fff001fee94 = t441;
    *(uint8_t*)0x7fff001fee93 = t442;
    *(uint8_t*)0x7fff001fee92 = t443;
    *(uint8_t*)0x7fff001fee91 = t444;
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
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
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
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t466;
    *(uint8_t*)0x7fff001fef3e = t467;
    *(uint8_t*)0x7fff001fef3d = t468;
    *(uint8_t*)0x7fff001fef3c = t469;
    *(uint8_t*)0x7fff001fef3b = t470;
    *(uint8_t*)0x7fff001fef3a = t471;
    *(uint8_t*)0x7fff001fef39 = t472;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t473;
    *(uint8_t*)0x7fff001fef46 = t474;
    *(uint8_t*)0x7fff001fef45 = t475;
    *(uint8_t*)0x7fff001fef44 = t476;
    *(uint8_t*)0x7fff001fef43 = t477;
    *(uint8_t*)0x7fff001fef42 = t478;
    *(uint8_t*)0x7fff001fef41 = t479;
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
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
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
    *(uint8_t*)0x7fff001fef97 = t487;
    *(uint8_t*)0x7fff001fef96 = t488;
    *(uint8_t*)0x7fff001fef95 = t489;
    *(uint8_t*)0x7fff001fef94 = t490;
    *(uint8_t*)0x7fff001fef93 = t491;
    *(uint8_t*)0x7fff001fef92 = t492;
    *(uint8_t*)0x7fff001fef91 = t493;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t494;
    *(uint8_t*)0x7fff001fef9e = t495;
    *(uint8_t*)0x7fff001fef9d = t496;
    *(uint8_t*)0x7fff001fef9c = t497;
    *(uint8_t*)0x7fff001fef9b = t498;
    *(uint8_t*)0x7fff001fef9a = t499;
    *(uint8_t*)0x7fff001fef99 = t500;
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
    *(uint8_t*)0x7fff001fefb7 = t501;
    *(uint8_t*)0x7fff001fefb6 = t502;
    *(uint8_t*)0x7fff001fefb5 = t503;
    *(uint8_t*)0x7fff001fefb4 = t504;
    *(uint8_t*)0x7fff001fefb3 = t505;
    *(uint8_t*)0x7fff001fefb2 = t506;
    *(uint8_t*)0x7fff001fefb1 = t507;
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

    // 0x140427e1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425df4ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425df4db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3d990: push rbp
    *(uint8_t*)0x7fff001fee37 = t480;
    *(uint8_t*)0x7fff001fee36 = t481;
    *(uint8_t*)0x7fff001fee35 = t482;
    *(uint8_t*)0x7fff001fee34 = t483;
    *(uint8_t*)0x7fff001fee33 = t484;
    *(uint8_t*)0x7fff001fee32 = t485;
    *(uint8_t*)0x7fff001fee31 = t486;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3d99f: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141c3d9ab: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t508;
    *(uint8_t*)0x7fff001fed76 = t509;
    *(uint8_t*)0x7fff001fed75 = t510;
    *(uint8_t*)0x7fff001fed74 = t511;
    *(uint8_t*)0x7fff001fed73 = t512;
    *(uint8_t*)0x7fff001fed72 = t513;
    *(uint8_t*)0x7fff001fed71 = t514;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141c3d9b7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x141c3d9e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fa6e6ba53461985;

    // 0x141c3d9f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fa6e6ba53461986;

    // 0x141c3da24: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2909;

    // 0x141c3da35: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141c3da41: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v2953;

    // 0x141c3da50: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t529;
    *(uint8_t*)0x7fff001fed86 = t530;
    *(uint8_t*)0x7fff001fed85 = t531;
    *(uint8_t*)0x7fff001fed84 = t532;
    *(uint8_t*)0x7fff001fed83 = t533;
    *(uint8_t*)0x7fff001fed82 = t534;
    *(uint8_t*)0x7fff001fed81 = t535;
    *(uint64_t*)0x7fff001fed80 = v2966;

    // 0x141c3da5f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2979;

    // 0x141c3da6b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t536;
    *(uint8_t*)0x7fff001fed5e = t537;
    *(uint8_t*)0x7fff001fed5d = t538;
    *(uint8_t*)0x7fff001fed5c = t539;
    *(uint8_t*)0x7fff001fed5b = t540;
    *(uint8_t*)0x7fff001fed5a = t541;
    *(uint8_t*)0x7fff001fed59 = t542;
    *(uint64_t*)0x7fff001fed58 = v2992;

    // 0x141c3da7a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3005;

    // 0x141c3da89: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t543;
    *(uint8_t*)0x7fff001fecde = t544;
    *(uint8_t*)0x7fff001fecdd = t545;
    *(uint8_t*)0x7fff001fecdc = t546;
    *(uint8_t*)0x7fff001fecdb = t547;
    *(uint8_t*)0x7fff001fecda = t548;
    *(uint8_t*)0x7fff001fecd9 = t549;
    *(uint64_t*)0x7fff001fecd8 = v3018;

    // 0x141c3da98: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t554;
    *(uint8_t*)0x7fff001fed3a = t555;
    *(uint8_t*)0x7fff001fed39 = t556;
    *(uint64_t*)0x7fff001fed38 = v3031;

    // 0x141c3daa7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t557;
    *(uint8_t*)0x7fff001fecd6 = t558;
    *(uint8_t*)0x7fff001fecd5 = t559;
    *(uint8_t*)0x7fff001fecd4 = t560;
    *(uint8_t*)0x7fff001fecd3 = t561;
    *(uint8_t*)0x7fff001fecd2 = t562;
    *(uint8_t*)0x7fff001fecd1 = t563;
    *(uint64_t*)0x7fff001fecd0 = v3044;

    // 0x141c3dacf: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2889;

    // 0x141c3dbc9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3348;

    // 0x141c3dbdf: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v3386;

    // 0x141c3dc22: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3464;

    // 0x141c3dc3e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3486;

    // 0x141c3dc4e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x141c3dc59: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3107;

    // 0x141c3de59: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3778;

    // 0x141c3debe: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141c3dfe9: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4600;

    // 0x141c3e00e: mov dword ptr [rbp - 0x34], edx
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x141c3e01e: mov dword ptr [rbp - 0xe4], eax
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141c3e0f4: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4842;

    // 0x141c3e12f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5003;

    // 0x141c3e175: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5083;

    // 0x141c3e189: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141c3e221: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5144;

    // 0x141c3e254: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5199;

    // 0x141c3e2b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e2c0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5458;

    // 0x141c3e3cb: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v5771;

    // 0x141c3e414: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5858;

    // 0x141c3e460: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c3e469: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e46e: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141c3e4f0: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v6025;

    // 0x141c3e551: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v6265;

    // 0x141c3e568: mov dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x141c3e582: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141c3e595: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6367;

    // 0x141c3e59c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6385;

    // 0x141c3e606: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v4600;

    // 0x141c3e735: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6839;

    // 0x141c3e750: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v6910;

    // 0x141c3e7c9: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e7d0: cmp bx, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141c3e857: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3e85d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7256;

    // 0x141c3e8aa: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7345;

    // 0x141c3e8ef: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7432;

    // 0x141c3e972: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v7625;

    // 0x141c3e9c2: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v7707;

    // 0x141c3ea64: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7888;

    // 0x141c3eaab: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7968;

    // 0x141c3eabc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7990;

    // 0x141c3eaef: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v8059;

    // 0x141c3eb2e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8124;

    // 0x141c3eb71: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8183;

    // 0x141c3eb86: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8211;

    // 0x141c3ebb6: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v8278;

    // 0x141c3ec78: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8501;

    // 0x141c3ecc4: mov dword ptr [rbp - 0x78], r9d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141c3ed1e: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v8704;

    // 0x141c3ed32: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v8642;

    // 0x141c3ed76: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v8646;

    // 0x141c3ed8f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8892;

    // 0x141c3ee08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9047;

    // 0x141c3ee13: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t564;
    *(uint8_t*)0x7fff001fed76 = t565;
    *(uint8_t*)0x7fff001fed75 = t566;
    *(uint8_t*)0x7fff001fed74 = t567;
    *(uint8_t*)0x7fff001fed73 = t568;
    *(uint8_t*)0x7fff001fed72 = t569;
    *(uint8_t*)0x7fff001fed71 = t570;
    *(uint64_t*)0x7fff001fed70 = v9069;

    // 0x141c3ee27: mov eax, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x141c3ee2a: and eax, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x141c3ee32: mov ecx, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x141c3ee35: and ecx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141c3ee37: add ecx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x141c3ee39: add ebx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x141c3ee3c: and ebx, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x141c3ee3f: neg ecx
    *(bytes<0>*)<sym> = t577;

    // 0x141c3ee41: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t578;

    // 0x141c3ee45: add edi, 0xcebcaf
    *(bytes<0>*)<sym> = t579;

    // 0x141c3ee4b: and edi, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x141c3ee55: mov esi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x141c3ee57: and esi, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141c3ee61: and ecx, 0x2747564
    *(bytes<0>*)<sym> = t583;

    // 0x141c3ee6a: cmp edi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141c3ee70: cmp ebx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141c3ee72: adc edx, 0x53a3ab2
    *(bytes<0>*)<sym> = t586;

    // 0x141c3ee7a: sub eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x141c3ee7c: sub eax, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x141c3ee88: and ebx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x141c3ee96: and r11d, 0xcd
    *(bytes<0>*)<sym> = t590;

    // 0x141c3ee9d: and edx, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x141c3eea0: or ecx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141c3eea3: neg ecx
    *(bytes<0>*)<sym> = t593;

    // 0x141c3eea8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t594;

    // 0x141c3eeb2: and r10d, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x141c3eeb7: cmp ebx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x141c3eebc: or ecx, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x141c3eebf: add ecx, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x141c3eec2: cmp edx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x141c3eec8: sub edi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x141c3eeca: add edi, 0x266
    *(bytes<0>*)<sym> = t601;

    // 0x141c3ef8a: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t602;
    *(uint8_t*)0x7fff001fed6e = t603;
    *(uint8_t*)0x7fff001fed6d = t604;
    *(uint8_t*)0x7fff001fed6c = t605;
    *(uint8_t*)0x7fff001fed6b = t606;
    *(uint8_t*)0x7fff001fed6a = t607;
    *(uint8_t*)0x7fff001fed69 = t608;
    *(uint64_t*)0x7fff001fed68 = v9638;

    // 0x141c3efed: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9712;

    // 0x141c3f02d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9840;

    // 0x141c3f038: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t609;
    *(uint8_t*)0x7fff001fed66 = t610;
    *(uint8_t*)0x7fff001fed65 = t611;
    *(uint8_t*)0x7fff001fed64 = t612;
    *(uint8_t*)0x7fff001fed63 = t613;
    *(uint8_t*)0x7fff001fed62 = t614;
    *(uint8_t*)0x7fff001fed61 = t615;
    *(uint64_t*)0x7fff001fed60 = v9862;

    // 0x141c3f065: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f073: cmp eax, edx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141c3f091: mov qword ptr [rax + rdx], r8
    *(uint64_t*)0x7fff001fecb8 = v9961;

    // 0x141c3f0bd: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f0c5: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f0dc: test esi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141c3f0ea: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141c3f153: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t616;
    *(uint8_t*)0x7fff001fed5e = t617;
    *(uint8_t*)0x7fff001fed5d = t618;
    *(uint8_t*)0x7fff001fed5c = t619;
    *(uint8_t*)0x7fff001fed5b = t620;
    *(uint8_t*)0x7fff001fed5a = t621;
    *(uint8_t*)0x7fff001fed59 = t622;
    *(uint64_t*)0x7fff001fed58 = v10260;

    // 0x141c3f207: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f229: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f236: test ax, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f265: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f270: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f37d: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v8501;

    // 0x141c3f38f: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v6265;

    // 0x141c3f405: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v11122;

    // 0x141c3f410: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t623;
    *(uint8_t*)0x7fff001fee4e = t624;
    *(uint8_t*)0x7fff001fee4d = t625;
    *(uint8_t*)0x7fff001fee4c = t626;
    *(uint8_t*)0x7fff001fee4b = t627;
    *(uint8_t*)0x7fff001fee4a = t628;
    *(uint8_t*)0x7fff001fee49 = t629;
    *(uint64_t*)0x7fff001fee48 = v11135;

    // 0x141c3f41c: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t630;
    *(uint8_t*)0x7fff001fee76 = t631;
    *(uint8_t*)0x7fff001fee75 = t632;
    *(uint8_t*)0x7fff001fee74 = t633;
    *(uint8_t*)0x7fff001fee73 = t634;
    *(uint8_t*)0x7fff001fee72 = t635;
    *(uint8_t*)0x7fff001fee71 = t636;
    *(uint64_t*)0x7fff001fee70 = v11148;

    // 0x141c3f428: mov qword ptr [r12 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t637;
    *(uint8_t*)0x7fff001fee8e = t638;
    *(uint8_t*)0x7fff001fee8d = t639;
    *(uint8_t*)0x7fff001fee8c = t640;
    *(uint8_t*)0x7fff001fee8b = t641;
    *(uint8_t*)0x7fff001fee8a = t642;
    *(uint8_t*)0x7fff001fee89 = t643;
    *(uint64_t*)0x7fff001fee88 = v11161;

    // 0x141c3f434: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t644;
    *(uint8_t*)0x7fff001fef2e = t645;
    *(uint8_t*)0x7fff001fef2d = t646;
    *(uint8_t*)0x7fff001fef2c = t647;
    *(uint8_t*)0x7fff001fef2b = t648;
    *(uint8_t*)0x7fff001fef2a = t649;
    *(uint8_t*)0x7fff001fef29 = t650;
    *(uint64_t*)0x7fff001fef28 = v11174;

    // 0x141c3f43c: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10782;

    // 0x141c3f444: mov qword ptr [r12 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t651;
    *(uint8_t*)0x7fff001fef3e = t652;
    *(uint8_t*)0x7fff001fef3d = t653;
    *(uint8_t*)0x7fff001fef3c = t654;
    *(uint8_t*)0x7fff001fef3b = t655;
    *(uint8_t*)0x7fff001fef3a = t656;
    *(uint8_t*)0x7fff001fef39 = t657;
    *(uint64_t*)0x7fff001fef38 = v10922;

    // 0x141c3f44c: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t658;
    *(uint8_t*)0x7fff001fef66 = t659;
    *(uint8_t*)0x7fff001fef65 = t660;
    *(uint8_t*)0x7fff001fef64 = t661;
    *(uint8_t*)0x7fff001fef63 = t662;
    *(uint8_t*)0x7fff001fef62 = t663;
    *(uint8_t*)0x7fff001fef61 = t664;
    *(uint64_t*)0x7fff001fef60 = v11084;

    // 0x141c3f48d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v11298;

    // 0x141c3f52c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11479;

    // 0x141ffb69b: push rbp
    *(uint8_t*)0x7fff001fee37 = t672;
    *(uint8_t*)0x7fff001fee36 = t673;
    *(uint8_t*)0x7fff001fee35 = t674;
    *(uint8_t*)0x7fff001fee34 = t675;
    *(uint8_t*)0x7fff001fee33 = t676;
    *(uint8_t*)0x7fff001fee32 = t677;
    *(uint8_t*)0x7fff001fee31 = t678;
    *(uint64_t*)0x7fff001fee30 = v11669;

    // 0x141ffb6aa: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v11696;

    // 0x141ffb6b6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t679;
    *(uint8_t*)0x7fff001fede6 = t680;
    *(uint8_t*)0x7fff001fede5 = t681;
    *(uint8_t*)0x7fff001fede4 = t682;
    *(uint8_t*)0x7fff001fede3 = t683;
    *(uint8_t*)0x7fff001fede2 = t684;
    *(uint8_t*)0x7fff001fede1 = t685;
    *(uint64_t*)0x7fff001fede0 = v11709;

    // 0x141ffb6e1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbcfb79e4d9bd81d3;

    // 0x141ffb6f4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbcfb79e4d9bd81d4;

    // 0x141ffb750: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t686;
    *(uint8_t*)0x7fff001fecd6 = t687;
    *(uint8_t*)0x7fff001fecd5 = t688;
    *(uint8_t*)0x7fff001fecd4 = t689;
    *(uint8_t*)0x7fff001fecd3 = t690;
    *(uint8_t*)0x7fff001fecd2 = t691;
    *(uint8_t*)0x7fff001fecd1 = t692;
    *(uint64_t*)0x7fff001fecd0 = v11853;

    // 0x141ffb764: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v11120;

    // 0x141ffb770: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t693;
    *(uint8_t*)0x7fff001fecce = t694;
    *(uint8_t*)0x7fff001feccd = t695;
    *(uint8_t*)0x7fff001feccc = t696;
    *(uint8_t*)0x7fff001feccb = t697;
    *(uint8_t*)0x7fff001fecca = t698;
    *(uint8_t*)0x7fff001fecc9 = t699;
    *(uint64_t*)0x7fff001fecc8 = v11899;

    // 0x141ffb77c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t700;
    *(uint8_t*)0x7fff001fecc6 = t701;
    *(uint8_t*)0x7fff001fecc5 = t702;
    *(uint8_t*)0x7fff001fecc4 = t703;
    *(uint8_t*)0x7fff001fecc3 = t704;
    *(uint8_t*)0x7fff001fecc2 = t705;
    *(uint8_t*)0x7fff001fecc1 = t706;
    *(uint64_t*)0x7fff001fecc0 = v11912;

    // 0x141ffb78b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t707;
    *(uint8_t*)0x7fff001fed5e = t708;
    *(uint8_t*)0x7fff001fed5d = t709;
    *(uint8_t*)0x7fff001fed5c = t710;
    *(uint8_t*)0x7fff001fed5b = t711;
    *(uint8_t*)0x7fff001fed5a = t712;
    *(uint8_t*)0x7fff001fed59 = t713;
    *(uint64_t*)0x7fff001fed58 = v11925;

    // 0x141ffb79a: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v11938;

    // 0x141ffb7a9: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t714;
    *(uint8_t*)0x7fff001fecb6 = t715;
    *(uint8_t*)0x7fff001fecb5 = t716;
    *(uint8_t*)0x7fff001fecb4 = t717;
    *(uint8_t*)0x7fff001fecb3 = t718;
    *(uint8_t*)0x7fff001fecb2 = t719;
    *(uint8_t*)0x7fff001fecb1 = t720;
    *(uint64_t*)0x7fff001fecb0 = v11951;

    // 0x141ffb7b8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11964;

    // 0x141ffb7c7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t721;
    *(uint8_t*)0x7fff001fed4e = t722;
    *(uint8_t*)0x7fff001fed4d = t723;
    *(uint8_t*)0x7fff001fed4c = t724;
    *(uint8_t*)0x7fff001fed4b = t725;
    *(uint8_t*)0x7fff001fed4a = t726;
    *(uint8_t*)0x7fff001fed49 = t727;
    *(uint64_t*)0x7fff001fed48 = v11977;

    // 0x141ffb7d6: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t728;
    *(uint8_t*)0x7fff001feca6 = t729;
    *(uint8_t*)0x7fff001feca5 = t730;
    *(uint8_t*)0x7fff001feca4 = t731;
    *(uint8_t*)0x7fff001feca3 = t732;
    *(uint8_t*)0x7fff001feca2 = t733;
    *(uint8_t*)0x7fff001feca1 = t734;
    *(uint64_t*)0x7fff001feca0 = v11990;

    // 0x141ffb7e5: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t735;
    *(uint8_t*)0x7fff001fecae = t736;
    *(uint8_t*)0x7fff001fecad = t737;
    *(uint8_t*)0x7fff001fecac = t738;
    *(uint8_t*)0x7fff001fecab = t739;
    *(uint8_t*)0x7fff001fecaa = t740;
    *(uint8_t*)0x7fff001feca9 = t741;
    *(uint64_t*)0x7fff001feca8 = v12003;

    // 0x141ffb7f4: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t742;
    *(uint8_t*)0x7fff001fec9e = t743;
    *(uint8_t*)0x7fff001fec9d = t744;
    *(uint8_t*)0x7fff001fec9c = t745;
    *(uint8_t*)0x7fff001fec9b = t746;
    *(uint8_t*)0x7fff001fec9a = t747;
    *(uint8_t*)0x7fff001fec99 = t748;
    *(uint64_t*)0x7fff001fec98 = v12016;

    // 0x141ffb803: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t749;
    *(uint8_t*)0x7fff001fec96 = t750;
    *(uint8_t*)0x7fff001fec95 = t751;
    *(uint8_t*)0x7fff001fec94 = t752;
    *(uint8_t*)0x7fff001fec93 = t753;
    *(uint8_t*)0x7fff001fec92 = t754;
    *(uint8_t*)0x7fff001fec91 = t755;
    *(uint64_t*)0x7fff001fec90 = v12029;

    // 0x141ffb812: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t756;
    *(uint8_t*)0x7fff001fed46 = t757;
    *(uint8_t*)0x7fff001fed45 = t758;
    *(uint8_t*)0x7fff001fed44 = t759;
    *(uint8_t*)0x7fff001fed43 = t760;
    *(uint8_t*)0x7fff001fed42 = t761;
    *(uint8_t*)0x7fff001fed41 = t762;
    *(uint64_t*)0x7fff001fed40 = v12042;

    // 0x141ffb906: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12286;

    // 0x141ffb955: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb962: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12403;

    // 0x141ffb971: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v11833;

    // 0x141ffb981: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v12284;

    // 0x141ffb988: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v11870;

    // 0x141ffba09: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12623;

    // 0x141ffba49: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12701;

    // 0x141ffbb54: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13013;

    // 0x141ffbb9e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x46;
    *(uint8_t*)0x7fff001fedee = 0xa7;
    *(uint8_t*)0x7fff001feded = 0x52;
    *(uint8_t*)0x7fff001fedec = 0x51;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0x7b;
    *(uint8_t*)0x7fff001fede9 = 0x12;
    *(uint64_t*)0x7fff001fede8 = v12728;

    // 0x141ffbc05: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141ffbcda: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v13334;

    // 0x141ffbd3b: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v13576;

    // 0x141ffbd5e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13628;

    // 0x141ffbd82: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13689;

    // 0x141ffbebb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4c76840aad307380;

    // 0x141ffbec8: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141ffbee8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14098;

    // 0x141ffbef8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8d4f4a4cb8209df4;

    // 0x141ffbefe: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v14130;

    // 0x141ffbf31: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t763;
    *(uint8_t*)0x7fff001fecde = t764;
    *(uint8_t*)0x7fff001fecdd = t765;
    *(uint8_t*)0x7fff001fecdc = t766;
    *(uint8_t*)0x7fff001fecdb = t767;
    *(uint8_t*)0x7fff001fecda = t768;
    *(uint8_t*)0x7fff001fecd9 = t769;
    *(uint64_t*)0x7fff001fecd8 = v14164;

    // 0x141ffbf3d: mov ecx, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x141ffbf40: and ecx, eax
    *(bytes<0>*)<sym> = t771;

    // 0x141ffbf42: add ecx, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x141ffbf52: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t773;
    *(uint8_t*)0x7fff001fedb6 = t774;
    *(uint8_t*)0x7fff001fedb5 = t775;
    *(uint8_t*)0x7fff001fedb4 = t776;
    *(uint8_t*)0x7fff001fedb3 = t777;
    *(uint8_t*)0x7fff001fedb2 = t778;
    *(uint8_t*)0x7fff001fedb1 = t779;
    *(uint64_t*)0x7fff001fedb0 = v14215;

    // 0x141ffbf6e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t780;

    // 0x141ffbf74: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t781;
    *(uint8_t*)0x7fff001fed6e = t782;
    *(uint8_t*)0x7fff001fed6d = t783;
    *(uint8_t*)0x7fff001fed6c = t784;
    *(uint8_t*)0x7fff001fed6b = t785;
    *(uint8_t*)0x7fff001fed6a = t786;
    *(uint8_t*)0x7fff001fed69 = t787;
    *(uint64_t*)0x7fff001fed68 = v14239;

    // 0x141ffbf7b: adc r9d, 0
    *(bytes<0>*)<sym> = t788;

    // 0x141ffbf7f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t789;
    *(uint8_t*)0x7fff001fedbe = t790;
    *(uint8_t*)0x7fff001fedbd = t791;
    *(uint8_t*)0x7fff001fedbc = t792;
    *(uint8_t*)0x7fff001fedbb = t793;
    *(uint8_t*)0x7fff001fedba = t794;
    *(uint8_t*)0x7fff001fedb9 = t795;
    *(uint64_t*)0x7fff001fedb8 = v14275;

    // 0x141ffbf91: and eax, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x141ffbf93: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t797;
    *(uint8_t*)0x7fff001fece6 = t798;
    *(uint8_t*)0x7fff001fece5 = t799;
    *(uint8_t*)0x7fff001fece4 = t800;
    *(uint8_t*)0x7fff001fece3 = t801;
    *(uint8_t*)0x7fff001fece2 = t802;
    *(uint8_t*)0x7fff001fece1 = t803;
    *(uint64_t*)0x7fff001fece0 = v14305;

    // 0x141ffbf9a: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t804;

    // 0x141ffbfa0: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t805;
    *(uint8_t*)0x7fff001fecee = t806;
    *(uint8_t*)0x7fff001feced = t807;
    *(uint8_t*)0x7fff001fecec = t808;
    *(uint8_t*)0x7fff001feceb = t809;
    *(uint8_t*)0x7fff001fecea = t810;
    *(uint8_t*)0x7fff001fece9 = t811;
    *(uint64_t*)0x7fff001fece8 = v14158;

    // 0x141ffbfab: and r11d, 0x1e00000
    *(bytes<0>*)<sym> = t812;

    // 0x141ffbfb2: or r11d, eax
    *(bytes<0>*)<sym> = t813;

    // 0x141ffbfb5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t814;

    // 0x141ffbfb8: adc r11d, 0
    *(bytes<0>*)<sym> = t815;

    // 0x141ffbfbc: add r9d, r11d
    *(bytes<0>*)<sym> = t816;

    // 0x141ffbfe2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v14422;

    // 0x141ffc005: cmp r10, rax
    *(bytes<0>*)<sym> = v14480;

    // 0x141ffc008: adc edi, 0
    *(bytes<0>*)<sym> = t817;

    // 0x141ffc00b: cmp rcx, 1
    *(bytes<0>*)<sym> = t818;

    // 0x141ffc00f: adc edi, -1
    *(bytes<0>*)<sym> = t819;

    // 0x141ffc012: sub edi, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x141ffc090: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t821;
    *(uint8_t*)0x7fff001fed76 = t822;
    *(uint8_t*)0x7fff001fed75 = t823;
    *(uint8_t*)0x7fff001fed74 = t824;
    *(uint8_t*)0x7fff001fed73 = t825;
    *(uint8_t*)0x7fff001fed72 = t826;
    *(uint8_t*)0x7fff001fed71 = t827;
    *(uint64_t*)0x7fff001fed70 = v14548;

    // 0x141ffc0bc: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t828;
    *(uint8_t*)0x7fff001fedd6 = t829;
    *(uint8_t*)0x7fff001fedd5 = t830;
    *(uint8_t*)0x7fff001fedd4 = t831;
    *(uint8_t*)0x7fff001fedd3 = t832;
    *(uint8_t*)0x7fff001fedd2 = t833;
    *(uint8_t*)0x7fff001fedd1 = t834;
    *(uint64_t*)0x7fff001fedd0 = v14644;

    // 0x141ffc10e: cmp r10, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x141ffc119: and ecx, eax
    *(bytes<0>*)<sym> = t836;

    // 0x141ffc12c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t837;
    *(uint8_t*)0x7fff001fedfe = t838;
    *(uint8_t*)0x7fff001fedfd = t839;
    *(uint8_t*)0x7fff001fedfc = t840;
    *(uint8_t*)0x7fff001fedfb = t841;
    *(uint8_t*)0x7fff001fedfa = t842;
    *(uint8_t*)0x7fff001fedf9 = t843;
    *(uint64_t*)0x7fff001fedf8 = v14842;

    // 0x141ffc1d8: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v14996;

    // 0x141ffc26e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8832e21d818ecce2;

    // 0x141ffc2bd: cmp rdx, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t844;

    // 0x141ffc2c4: adc r11d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t845;

    // 0x141ffc388: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v15487;

    // 0x141ffc435: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v13576;

    // 0x141ffc47c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v15914;

    // 0x141ffc4ba: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v16004;

    // 0x141ffc4e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15864;

    // 0x141ffc52b: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v16160;

    // 0x141ffc5a5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v16283;

    // 0x141ffc611: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v16417;

    // 0x141ffc63a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16468;

    // 0x141ffc682: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v16555;

    // 0x141ffc6cc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2b5d2a2a593862a9;

    // 0x141ffc6d2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v16659;

    // 0x141ffc6e3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16676;

    // 0x141ffc7a7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t846;
    *(uint8_t*)0x7fff001fed06 = t847;
    *(uint8_t*)0x7fff001fed05 = t848;
    *(uint8_t*)0x7fff001fed04 = t849;
    *(uint8_t*)0x7fff001fed03 = t850;
    *(uint8_t*)0x7fff001fed02 = t851;
    *(uint8_t*)0x7fff001fed01 = t852;
    *(uint64_t*)0x7fff001fed00 = v16881;

    // 0x141ffc7c5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t853;
    *(uint8_t*)0x7fff001fecfe = t854;
    *(uint8_t*)0x7fff001fecfd = t855;
    *(uint8_t*)0x7fff001fecfc = t856;
    *(uint8_t*)0x7fff001fecfb = t857;
    *(uint8_t*)0x7fff001fecfa = t858;
    *(uint8_t*)0x7fff001fecf9 = t859;
    *(uint64_t*)0x7fff001fecf8 = v16921;

    // 0x141ffc7e8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v16962;

    // 0x141ffc80c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t860;
    *(uint8_t*)0x7fff001fedbe = t861;
    *(uint8_t*)0x7fff001fedbd = t862;
    *(uint8_t*)0x7fff001fedbc = t863;
    *(uint8_t*)0x7fff001fedbb = t864;
    *(uint8_t*)0x7fff001fedba = t865;
    *(uint8_t*)0x7fff001fedb9 = t866;
    *(uint64_t*)0x7fff001fedb8 = v16732;

    // 0x141ffc844: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t867;
    *(uint8_t*)0x7fff001fed16 = t868;
    *(uint8_t*)0x7fff001fed15 = t869;
    *(uint8_t*)0x7fff001fed14 = t870;
    *(uint8_t*)0x7fff001fed13 = t871;
    *(uint8_t*)0x7fff001fed12 = t872;
    *(uint8_t*)0x7fff001fed11 = t873;
    *(uint64_t*)0x7fff001fed10 = v17079;

    // 0x141ffc87e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17143;

    // 0x141ffc895: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v16960;

    // 0x141ffc89c: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v16979;

    // 0x141ffc99e: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v17492;

    // 0x141ffc9c2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v17538;

    // 0x141ffca08: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x11;

    // 0x141ffca0f: cmp al, r12b
    *(bytes<0>*)<sym> = 0x6f;

    // 0x141ffca44: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x67;

    // 0x141ffca55: cmp bl, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x141ffca5a: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x68;

    // 0x141ffcaed: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffcb2f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffcb42: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17861;

    // 0x141ffcb77: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffcb8c: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x82;
    *(uint8_t*)0x7fff001fed26 = 0x6b;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x35;
    *(uint8_t*)0x7fff001fed23 = 0xd9;
    *(uint8_t*)0x7fff001fed22 = 0x4e;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v18147;

    // 0x141ffcba3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18166;

    // 0x141ffcbd6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xf9;
    *(uint8_t*)0x7fff001fed7e = 0x87;
    *(uint8_t*)0x7fff001fed7d = 0xf1;
    *(uint8_t*)0x7fff001fed7c = 0xf2;
    *(uint8_t*)0x7fff001fed7b = 0x5e;
    *(uint8_t*)0x7fff001fed7a = 0x20;
    *(uint8_t*)0x7fff001fed79 = 0xb8;
    *(uint64_t*)0x7fff001fed78 = v18237;

    // 0x141ffcc23: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v18325;

    // 0x141ffcc32: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t874;
    *(uint8_t*)0x7fff001fedc6 = t875;
    *(uint8_t*)0x7fff001fedc5 = t876;
    *(uint8_t*)0x7fff001fedc4 = t877;
    *(uint8_t*)0x7fff001fedc3 = t878;
    *(uint8_t*)0x7fff001fedc2 = t879;
    *(uint8_t*)0x7fff001fedc1 = t880;
    *(uint64_t*)0x7fff001fedc0 = v18354;

    // 0x141ffcc92: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v18490;

    // 0x141ffcca5: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v18528;

    // 0x141ffccad: mov eax, r13d
    *(bytes<0>*)<sym> = t881;

    // 0x141ffccb7: and eax, r15d
    *(bytes<0>*)<sym> = t882;

    // 0x141ffccba: add eax, eax
    *(bytes<0>*)<sym> = t883;

    // 0x141ffccbc: lea ebx, [r15 + r13]
    *(bytes<0>*)<sym> = t884;

    // 0x141ffccc2: sub ebx, eax
    *(bytes<0>*)<sym> = t885;

    // 0x141ffccd2: and edi, eax
    *(bytes<0>*)<sym> = t886;

    // 0x141ffccdb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t887;
    *(uint8_t*)0x7fff001fede6 = t888;
    *(uint8_t*)0x7fff001fede5 = t889;
    *(uint8_t*)0x7fff001fede4 = t890;
    *(uint8_t*)0x7fff001fede3 = t891;
    *(uint8_t*)0x7fff001fede2 = t892;
    *(uint8_t*)0x7fff001fede1 = t893;
    *(uint64_t*)0x7fff001fede0 = v18612;

    // 0x141ffcce7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v18633;

    // 0x141ffccfa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18657;

    // 0x141ffcd04: mov edx, r15d
    *(bytes<0>*)<sym> = t894;

    // 0x141ffcd07: and edx, r10d
    *(bytes<0>*)<sym> = t895;

    // 0x141ffcd0a: and ecx, r10d
    *(bytes<0>*)<sym> = t896;

    // 0x141ffcd0d: and ebx, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x141ffcd1e: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t898;

    // 0x141ffcd22: and eax, r10d
    *(bytes<0>*)<sym> = t899;

    // 0x141ffcd28: cmp edx, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x141ffcd31: cmp ebx, ecx
    *(bytes<0>*)<sym> = t901;

    // 0x141ffcd37: add r11d, r8d
    *(bytes<0>*)<sym> = t902;

    // 0x141ffcd3d: and esi, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x141ffcd40: sub r11d, edi
    *(bytes<0>*)<sym> = t904;

    // 0x141ffcd43: sub r11d, r9d
    *(bytes<0>*)<sym> = t905;

    // 0x141ffcd46: and r10d, r11d
    *(bytes<0>*)<sym> = t906;

    // 0x141ffcd5e: and edx, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x141ffcd6b: cmp eax, esi
    *(bytes<0>*)<sym> = t908;

    // 0x141ffcd70: add r12d, r8d
    *(bytes<0>*)<sym> = t909;

    // 0x141ffcd73: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t910;

    // 0x141ffcd84: cmp r10d, esi
    *(bytes<0>*)<sym> = t911;

    // 0x141ffcd9c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x82;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x35;
    *(uint8_t*)0x7fff001fed73 = 0xd9;
    *(uint8_t*)0x7fff001fed72 = 0x4e;
    *(uint8_t*)0x7fff001fed71 = 0xcc;
    *(uint64_t*)0x7fff001fed70 = v18922;

    // 0x141ffcdbe: mov qword ptr [rsi + r10], r12
    *(uint64_t*)0x7fff001fed30 = v18941;

    // 0x141ffcdc2: add edi, r9d
    *(bytes<0>*)<sym> = t912;

    // 0x141ffcdc5: neg edi
    *(bytes<0>*)<sym> = t913;

    // 0x141ffcdc7: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t914;

    // 0x141ffcdf0: movzx eax, r13b
    *(bytes<0>*)<sym> = t915;
    *(bytes<0>*)<sym> = t916;

    // 0x141ffcdfb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t917;
    *(uint8_t*)0x7fff001fed86 = t918;
    *(uint8_t*)0x7fff001fed85 = t919;
    *(uint8_t*)0x7fff001fed84 = t920;
    *(uint8_t*)0x7fff001fed83 = t921;
    *(uint8_t*)0x7fff001fed82 = t922;
    *(uint8_t*)0x7fff001fed81 = t923;
    *(uint64_t*)0x7fff001fed80 = v19047;

    // 0x141ffce35: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v19131;

    // 0x141ffce40: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19151;

    // 0x141ffce4e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t924;
    *(uint8_t*)0x7fff001fede6 = t925;
    *(uint8_t*)0x7fff001fede5 = t926;
    *(uint8_t*)0x7fff001fede4 = t927;
    *(uint8_t*)0x7fff001fede3 = t928;
    *(uint8_t*)0x7fff001fede2 = t929;
    *(uint8_t*)0x7fff001fede1 = t930;
    *(uint64_t*)0x7fff001fede0 = v19173;

    // 0x141ffce94: and edi, 0x19a9d1
    *(bytes<0>*)<sym> = t931;

    // 0x141ffce9a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t932;

    // 0x141ffce9d: adc eax, 0
    *(bytes<0>*)<sym> = t933;

    // 0x141ffcea3: cmp rsi, rcx
    *(bytes<0>*)<sym> = t934;

    // 0x141ffcea6: sbb eax, edi
    *(bytes<0>*)<sym> = t935;

    // 0x141ffcea8: add eax, 0x4cd4e8
    *(bytes<0>*)<sym> = t936;

    // 0x141ffcfa8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v19601;

    // 0x141ffd04d: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x7d;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0x7c;
    *(uint8_t*)0x7fff001fee44 = 0xd6;
    *(uint8_t*)0x7fff001fee43 = 0x61;
    *(uint8_t*)0x7fff001fee42 = 0x12;
    *(uint8_t*)0x7fff001fee41 = 0x1d;
    *(uint64_t*)0x7fff001fee40 = v19786;

    // 0x141ffd055: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t937;
    *(uint8_t*)0x7fff001fee4e = t938;
    *(uint8_t*)0x7fff001fee4d = t939;
    *(uint8_t*)0x7fff001fee4c = t940;
    *(uint8_t*)0x7fff001fee4b = t941;
    *(uint8_t*)0x7fff001fee4a = t942;
    *(uint8_t*)0x7fff001fee49 = t943;
    *(uint64_t*)0x7fff001fee48 = v19799;

    // 0x141ffd05a: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t944;
    *(uint8_t*)0x7fff001fee76 = t945;
    *(uint8_t*)0x7fff001fee75 = t946;
    *(uint8_t*)0x7fff001fee74 = t947;
    *(uint8_t*)0x7fff001fee73 = t948;
    *(uint8_t*)0x7fff001fee72 = t949;
    *(uint8_t*)0x7fff001fee71 = t950;
    *(uint64_t*)0x7fff001fee70 = v19498;

    // 0x141ffd05f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t951;
    *(uint8_t*)0x7fff001fee8e = t952;
    *(uint8_t*)0x7fff001fee8d = t953;
    *(uint8_t*)0x7fff001fee8c = t954;
    *(uint8_t*)0x7fff001fee8b = t955;
    *(uint8_t*)0x7fff001fee8a = t956;
    *(uint8_t*)0x7fff001fee89 = t957;
    *(uint64_t*)0x7fff001fee88 = v19664;

    // 0x141ffd064: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t958;
    *(uint8_t*)0x7fff001fee96 = t959;
    *(uint8_t*)0x7fff001fee95 = t960;
    *(uint8_t*)0x7fff001fee94 = t961;
    *(uint8_t*)0x7fff001fee93 = t962;
    *(uint8_t*)0x7fff001fee92 = t963;
    *(uint8_t*)0x7fff001fee91 = t964;
    *(uint64_t*)0x7fff001fee90 = v19741;

    // 0x141ffd072: movzx r10d, al
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x141ffd0aa: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xfffffe35d94ecc6f;

    // 0x141ffd0b9: cmp r11, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ffd0be: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t967;
    *(uint8_t*)0x7fff001feece = t968;
    *(uint8_t*)0x7fff001feecd = t969;
    *(uint8_t*)0x7fff001feecc = t970;
    *(uint8_t*)0x7fff001feecb = t971;
    *(uint8_t*)0x7fff001feeca = t972;
    *(uint8_t*)0x7fff001feec9 = t973;
    *(uint64_t*)0x7fff001feec8 = v19876;

    // 0x141ffd10e: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t974;
    *(uint8_t*)0x7fff001fef2e = t975;
    *(uint8_t*)0x7fff001fef2d = t976;
    *(uint8_t*)0x7fff001fef2c = t977;
    *(uint8_t*)0x7fff001fef2b = t978;
    *(uint8_t*)0x7fff001fef2a = t979;
    *(uint8_t*)0x7fff001fef29 = t980;
    *(uint64_t*)0x7fff001fef28 = v20078;

    // 0x141ffd1bc: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20302;

    // 0x141ffd22e: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t981;
    *(uint8_t*)0x7fff001fef3e = t982;
    *(uint8_t*)0x7fff001fef3d = t983;
    *(uint8_t*)0x7fff001fef3c = t984;
    *(uint8_t*)0x7fff001fef3b = t985;
    *(uint8_t*)0x7fff001fef3a = t986;
    *(uint8_t*)0x7fff001fef39 = t987;
    *(uint64_t*)0x7fff001fef38 = v20449;

    // 0x141ffd259: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t988;
    *(uint8_t*)0x7fff001fef46 = t989;
    *(uint8_t*)0x7fff001fef45 = t990;
    *(uint8_t*)0x7fff001fef44 = t991;
    *(uint8_t*)0x7fff001fef43 = t992;
    *(uint8_t*)0x7fff001fef42 = t993;
    *(uint8_t*)0x7fff001fef41 = t994;
    *(uint64_t*)0x7fff001fef40 = v20484;

    // 0x141ffd30b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t995;
    *(uint8_t*)0x7fff001fef66 = t996;
    *(uint8_t*)0x7fff001fef65 = t997;
    *(uint8_t*)0x7fff001fef64 = t998;
    *(uint8_t*)0x7fff001fef63 = t999;
    *(uint8_t*)0x7fff001fef62 = t1000;
    *(uint8_t*)0x7fff001fef61 = t1001;
    *(uint64_t*)0x7fff001fef60 = v20669;

    // 0x141ffd336: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1002;
    *(uint8_t*)0x7fff001fef96 = t1003;
    *(uint8_t*)0x7fff001fef95 = t1004;
    *(uint8_t*)0x7fff001fef94 = t1005;
    *(uint8_t*)0x7fff001fef93 = t1006;
    *(uint8_t*)0x7fff001fef92 = t1007;
    *(uint8_t*)0x7fff001fef91 = t1008;
    *(uint64_t*)0x7fff001fef90 = v20704;

    // 0x141ffd3ff: cmp rdi, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t1009;

    // 0x141ffd406: adc edx, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t1010;

    // 0x141ffd43f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1011;
    *(uint8_t*)0x7fff001fefb6 = t1012;
    *(uint8_t*)0x7fff001fefb5 = t1013;
    *(uint8_t*)0x7fff001fefb4 = t1014;
    *(uint8_t*)0x7fff001fefb3 = t1015;
    *(uint8_t*)0x7fff001fefb2 = t1016;
    *(uint8_t*)0x7fff001fefb1 = t1017;
    *(uint64_t*)0x7fff001fefb0 = v21026;

    // 0x141ffd4cf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0xa3;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0x3b;
    *(uint64_t*)0x7fff001fefd8 = v21191;

    // 0x140c6c1e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t1018;
    *(uint8_t*)0x7fff001fee36 = t1019;
    *(uint8_t*)0x7fff001fee35 = t1020;
    *(uint8_t*)0x7fff001fee34 = t1021;
    *(uint8_t*)0x7fff001fee33 = t1022;
    *(uint8_t*)0x7fff001fee32 = t1023;
    *(uint8_t*)0x7fff001fee31 = t1024;
    *(uint64_t*)0x7fff001fee30 = v21430;

    // 0x140c6c1f5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x7d;
    *(uint8_t*)0x7fff001fed2e = 0xa3;
    *(uint8_t*)0x7fff001fed2d = 0x7c;
    *(uint8_t*)0x7fff001fed2c = 0xd6;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0x12;
    *(uint8_t*)0x7fff001fed29 = 0x1d;
    *(uint64_t*)0x7fff001fed28 = v21457;

    // 0x140c6c201: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1025;
    *(uint8_t*)0x7fff001fedce = t1026;
    *(uint8_t*)0x7fff001fedcd = t1027;
    *(uint8_t*)0x7fff001fedcc = t1028;
    *(uint8_t*)0x7fff001fedcb = t1029;
    *(uint8_t*)0x7fff001fedca = t1030;
    *(uint8_t*)0x7fff001fedc9 = t1031;
    *(uint64_t*)0x7fff001fedc8 = v21470;

    // 0x140c6c20a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1032;
    *(uint8_t*)0x7fff001fed6e = t1033;
    *(uint8_t*)0x7fff001fed6d = t1034;
    *(uint8_t*)0x7fff001fed6c = t1035;
    *(uint8_t*)0x7fff001fed6b = t1036;
    *(uint8_t*)0x7fff001fed6a = t1037;
    *(uint8_t*)0x7fff001fed69 = t1038;
    *(uint64_t*)0x7fff001fed68 = v21483;

    // 0x140c6c22d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1e8041e6a756b469;

    // 0x140c6c234: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21517;

    // 0x140c6c247: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1e8041e6a756b46a;

    // 0x140c6c25b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v21496;

    // 0x140c6c295: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v21593;

    // 0x140c6c2a6: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v19784;

    // 0x140c6c2b2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t1039;
    *(uint8_t*)0x7fff001fed3e = t1040;
    *(uint8_t*)0x7fff001fed3d = t1041;
    *(uint8_t*)0x7fff001fed3c = t1042;
    *(uint8_t*)0x7fff001fed3b = t1043;
    *(uint8_t*)0x7fff001fed3a = t1044;
    *(uint8_t*)0x7fff001fed39 = t1045;
    *(uint64_t*)0x7fff001fed38 = v21656;

    // 0x140c6c2c2: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t1046;
    *(uint8_t*)0x7fff001fece6 = t1047;
    *(uint8_t*)0x7fff001fece5 = t1048;
    *(uint8_t*)0x7fff001fece4 = t1049;
    *(uint8_t*)0x7fff001fece3 = t1050;
    *(uint8_t*)0x7fff001fece2 = t1051;
    *(uint8_t*)0x7fff001fece1 = t1052;
    *(uint64_t*)0x7fff001fece0 = v21673;

    // 0x140c6c2d1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t1053;
    *(uint8_t*)0x7fff001fedd6 = t1054;
    *(uint8_t*)0x7fff001fedd5 = t1055;
    *(uint8_t*)0x7fff001fedd4 = t1056;
    *(uint8_t*)0x7fff001fedd3 = t1057;
    *(uint8_t*)0x7fff001fedd2 = t1058;
    *(uint8_t*)0x7fff001fedd1 = t1059;
    *(uint64_t*)0x7fff001fedd0 = v21686;

    // 0x140c6c2dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v21699;

    // 0x140c6c2ec: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t1060;
    *(uint8_t*)0x7fff001fecde = t1061;
    *(uint8_t*)0x7fff001fecdd = t1062;
    *(uint8_t*)0x7fff001fecdc = t1063;
    *(uint8_t*)0x7fff001fecdb = t1064;
    *(uint8_t*)0x7fff001fecda = t1065;
    *(uint8_t*)0x7fff001fecd9 = t1066;
    *(uint64_t*)0x7fff001fecd8 = v21712;

    // 0x140c6c2fb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21725;

    // 0x140c6c30a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t1067;
    *(uint8_t*)0x7fff001fed36 = t1068;
    *(uint8_t*)0x7fff001fed35 = t1069;
    *(uint8_t*)0x7fff001fed34 = t1070;
    *(uint8_t*)0x7fff001fed33 = t1071;
    *(uint8_t*)0x7fff001fed32 = t1072;
    *(uint8_t*)0x7fff001fed31 = t1073;
    *(uint64_t*)0x7fff001fed30 = v21738;

    // 0x140c6c319: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t1074;
    *(uint8_t*)0x7fff001fecd6 = t1075;
    *(uint8_t*)0x7fff001fecd5 = t1076;
    *(uint8_t*)0x7fff001fecd4 = t1077;
    *(uint8_t*)0x7fff001fecd3 = t1078;
    *(uint8_t*)0x7fff001fecd2 = t1079;
    *(uint8_t*)0x7fff001fecd1 = t1080;
    *(uint64_t*)0x7fff001fecd0 = v21751;

    // 0x140c6c328: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t1081;
    *(uint8_t*)0x7fff001fedde = t1082;
    *(uint8_t*)0x7fff001feddd = t1083;
    *(uint8_t*)0x7fff001feddc = t1084;
    *(uint8_t*)0x7fff001feddb = t1085;
    *(uint8_t*)0x7fff001fedda = t1086;
    *(uint8_t*)0x7fff001fedd9 = t1087;
    *(uint64_t*)0x7fff001fedd8 = v21764;

    // 0x140c6c334: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1088;
    *(uint8_t*)0x7fff001feda6 = t1089;
    *(uint8_t*)0x7fff001feda5 = t1090;
    *(uint8_t*)0x7fff001feda4 = t1091;
    *(uint8_t*)0x7fff001feda3 = t1092;
    *(uint8_t*)0x7fff001feda2 = t1093;
    *(uint8_t*)0x7fff001feda1 = t1094;
    *(uint64_t*)0x7fff001feda0 = v21777;

    // 0x140c6c343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1095;
    *(uint8_t*)0x7fff001fed4e = t1096;
    *(uint8_t*)0x7fff001fed4d = t1097;
    *(uint8_t*)0x7fff001fed4c = t1098;
    *(uint8_t*)0x7fff001fed4b = t1099;
    *(uint8_t*)0x7fff001fed4a = t1100;
    *(uint8_t*)0x7fff001fed49 = t1101;
    *(uint64_t*)0x7fff001fed48 = v21790;

    // 0x140c6c355: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21549;

    // 0x140c6c379: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0xa3;
    *(uint8_t*)0x7fff001fedfd = 0x92;
    *(uint8_t*)0x7fff001fedfc = 0x90;
    *(uint8_t*)0x7fff001fedfb = 0xac;
    *(uint8_t*)0x7fff001fedfa = 0x77;
    *(uint8_t*)0x7fff001fedf9 = 0x3b;
    *(uint64_t*)0x7fff001fedf8 = v21498;

    // 0x140c6c480: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6c4a1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22170;

    // 0x140c6c53b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xba;
    *(uint8_t*)0x7fff001fee2e = 0x39;
    *(uint8_t*)0x7fff001fee2d = 0x6d;
    *(uint8_t*)0x7fff001fee2c = 0xc0;
    *(uint8_t*)0x7fff001fee2b = 0x87;
    *(uint8_t*)0x7fff001fee2a = 0x53;
    *(uint8_t*)0x7fff001fee29 = 0x8f;
    *(uint64_t*)0x7fff001fee28 = v22366;

    // 0x140c6c57b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v22446;

    // 0x140c6c608: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfd;
    *(uint64_t*)0x7fff001fee10 = v21866;

    // 0x140c6c712: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140c6c7d6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v23046;

    // 0x140c6c81b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23247;
```
