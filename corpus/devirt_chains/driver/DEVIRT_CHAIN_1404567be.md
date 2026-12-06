# Devirtualized pseudocode — chain driver_1404567be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404567be` |
| seed | `0x330cd890bd4237d7` |
| insns_emulated | `4000` |
| expected_insns | `829` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141020b4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3561 |
| raw mem_writes | 4334 |
| stmts after lifting | 7895 |
| constant-only writes before fold | 5082 |
| constant-only writes after fold  | 5082 |
| byte-stores coalesced | 478 |
| stmts killed by DCE | 4310 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x278c21b8e9f5f9ce
   rcx = 0x0
   rdx = 0x1
   r12 = 0x7fff001feff8
   r13 = 0x7ce6d46a94b3bdd8
   rsp = 0x7fff001fecc8
   rip = 0x141020b52
```

## CSE common sub-expressions

```
    t1 = (v2964 ^ v2962)
    t2 = (v2966 * v2962)
    t3 = (v2977 >> 0x3c)
    t4 = (v2986 >> 0x20)
    t5 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
    t6 = (v3004 ^ v3002)
    t7 = (v3006 * v3002)
    t8 = (v3017 >> 0x3c)
    t9 = (v3026 >> 0x20)
   t10 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
   t11 = (v2995 ^ v2973)
   t12 = (v3042 * v2962)
   t13 = (v3035 ^ v3013)
   t14 = (v3055 * v3002)
   t15 = (v3099 ^ v3053)
   t16 = concat(0x0, ((v3120 == 1) ? 0x1 : 0x0))
   t17 = (v3126 ^ v3124)
   t18 = (v3128 * v3124)
   t19 = (v3139 >> 0x3c)
   t20 = (v3148 >> 0x20)
   t21 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t22 = (v3157 ^ v3135)
   t23 = (v3164 * v3124)
   t24 = (v3171 ^ v3110)
   t25 = concat(0x0, ((v3208 == 1) ? 0x1 : 0x0))
   t26 = (v3214 ^ v3212)
   t27 = (v3216 * v3212)
   t28 = (v3227 >> 0x3c)
   t29 = (v3236 >> 0x20)
   t30 = (v3238 >> (zext<64>(extract<7:0>(v3229)) & 0x3f))
   t31 = (v3245 ^ v3223)
   t32 = (v3252 * v3212)
   t33 = (v3259 ^ v3110)
   t34 = concat(0x0, ((v3285 == 1) ? 0x1 : 0x0))
   t35 = (v3676 - v2833)
   t36 = (v3826 ^ v3824)
   t37 = (v3828 * v3824)
   t38 = (v3839 >> 0x3c)
   t39 = (v3848 >> 0x20)
   t40 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t41 = (v3866 ^ v3864)
   t42 = (v3868 * v3864)
   t43 = (v3879 >> 0x3c)
   t44 = (v3888 >> 0x20)
   t45 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t46 = (v3857 ^ v3835)
   t47 = (v3904 * v3824)
   t48 = (v3897 ^ v3875)
   t49 = (v3915 * v3864)
   t50 = (v3922 ^ v3911)
   t51 = (v3933 ^ v3926)
   t52 = (v3944 ^ v3942)
   t53 = (v3946 * v3942)
   t54 = (v3957 >> 0x3c)
   t55 = (v3966 >> 0x20)
   t56 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t57 = (v3975 ^ v3953)
   t58 = (v3982 * v3942)
   t59 = (v3989 ^ v3911)
   t60 = (v4000 ^ v3993)
   t61 = (v4002 | v3935)
   t62 = concat(0x0, ((v4021 == 1) ? 0x1 : 0x0))
   t63 = (v4027 ^ v4025)
   t64 = (v4029 * v4025)
   t65 = (v4040 >> 0x3c)
   t66 = (v4049 >> 0x20)
   t67 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t68 = (v4058 ^ v4036)
   t69 = (v4065 * v4025)
   t70 = (v4072 ^ v3911)
   t71 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4102)
   t73 = (v3689 * v4207)
   t74 = (v4218 - v2833)
   t75 = (v4222 - v4214)
   t76 = (v4214 + v2833)
   t77 = zext<?>(v4254)
   t78 = zext<?>(v4257)
   t79 = (v4265 >> 0x1a)
   t80 = concat(0x0, ((v4294 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4302)
   t82 = (v4311 << 0x1a)
   t83 = (v4258 | v4313)
   t84 = (v4327 >> 0x34)
   t85 = concat(0x0, ((v4348 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4352)
   t87 = zext<?>(v4360)
   t88 = (v4369 & v4320)
   t89 = (v4361 << 0x34)
   t90 = (v4371 | v4378)
   t91 = (v4425 | v4207)
   t92 = (v3676 - v4385)
   t93 = (v4840 * v4623)
   t94 = (v4846 - v4385)
   t95 = (v4848 - v4842)
   t96 = (v4864 + v4385)
   t97 = (v5122 ^ v5118)
   t98 = (v5124 * v5118)
   t99 = (v5135 >> 0x3c)
  t100 = (v5144 >> 0x20)
  t101 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
  t102 = (v5153 ^ v5131)
  t103 = (v5172 * v5118)
  t104 = (v5185 ^ v5183)
  t105 = (v5187 * v5183)
  t106 = (v5198 >> 0x3c)
  t107 = (v5207 >> 0x20)
  t108 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
  t109 = (v5216 ^ v5194)
  t110 = (v5223 * v5183)
  t111 = (v5179 ^ v5230)
  t112 = (v5243 ^ v5241)
  t113 = (v5245 * v5241)
  t114 = (v5256 >> 0x3c)
  t115 = (v5265 >> 0x20)
  t116 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t117 = (v5281 ^ v5234)
  t118 = (v5274 ^ v5252)
  t119 = (v5303 * v5241)
  t120 = (v5310 ^ v5230)
  t121 = (v5323 ^ v5321)
  t122 = (v5325 * v5321)
  t123 = (v5336 >> 0x3c)
  t124 = (v5345 >> 0x20)
  t125 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t126 = (v5361 ^ v5314)
  t127 = (v5354 ^ v5332)
  t128 = (v5383 * v5321)
  t129 = (v5390 ^ v5230)
  t130 = (v5401 ^ v5394)
  t131 = (v5448 | v5290)
  t132 = (v5450 | v5403)
  t133 = concat(0x0, ((v5462 == 1) ? 0x1 : 0x0))
  t134 = (v5491 ^ v5508)
  t135 = (v5510 * v5508)
  t136 = (v5521 >> 0x3c)
  t137 = (v5530 >> 0x20)
  t138 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t139 = (v5539 ^ v5517)
  t140 = (v5546 * v5508)
  t141 = (v5553 ^ v5230)
  t142 = (v5575 - v5164)
  t143 = (v5593 + v5585)
  t144 = (v5607 ^ v5603)
  t145 = (v5609 * v5603)
  t146 = (v5620 >> 0x3c)
  t147 = (v5629 >> 0x20)
  t148 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t149 = (v5638 ^ v5616)
  t150 = (v5645 * v5603)
  t151 = (v5652 ^ v3110)
  t152 = (v5688 - v5164)
  t153 = (v5749 + v5741)
  t154 = (v5831 * v4623)
  t155 = (v5845 - v5839)
  t156 = (v5863 - v5605)
  t157 = (v5403 | v5283)
  t158 = (v6141 | v5363)
  t159 = concat(0x0, ((v6161 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v6161 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = zext<?>(v6247)
  t162 = (v6266 * v6268)
  t163 = (v6341 - v6345)
  t164 = (v5656 - v6524)
  t165 = (v6620 + v6612)
  t166 = (v6683 + v5557)
  t167 = zext<?>(v10352)
  t168 = (v10727 ^ v10725)
  t169 = (v10729 * v10725)
  t170 = (v10740 >> 0x3c)
  t171 = (v10749 >> 0x20)
  t172 = (v10751 >> (zext<64>(extract<7:0>(v10742)) & 0x3f))
  t173 = (v10758 ^ v10736)
  t174 = (v10774 ^ v10772)
  t175 = (v10776 * v10772)
  t176 = (v10787 >> 0x3c)
  t177 = (v10796 >> 0x20)
  t178 = (v10798 >> (zext<64>(extract<7:0>(v10789)) & 0x3f))
  t179 = (v10765 * v10725)
  t180 = (v10805 ^ v10783)
  t181 = (v10816 * v10772)
  t182 = (v10812 ^ v10823)
  t183 = (v10836 ^ v10834)
  t184 = (v10840 * v10834)
  t185 = (v10851 >> 0x3c)
  t186 = (v10860 >> 0x20)
  t187 = (v10862 >> (zext<64>(extract<7:0>(v10853)) & 0x3f))
  t188 = (v10876 ^ v10827)
  t189 = (v10869 ^ v10847)
  t190 = (v10885 * v10834)
  t191 = (v10892 ^ v10823)
  t192 = (v10903 ^ v10896)
  t193 = (v10905 | v10878)
  t194 = concat(0x6657f40e8968b6, ((v10959 == 1) ? 0x1 : 0x0))
  t195 = (v10965 ^ v10963)
  t196 = (v10978 * v10963)
  t197 = (v10989 >> 0x3c)
  t198 = (v10998 >> 0x20)
  t199 = (v11000 >> (zext<64>(extract<7:0>(v10991)) & 0x3f))
  t200 = (v11007 ^ v10985)
  t201 = (v11014 * v10963)
  t202 = (v11021 ^ v10823)
  t203 = concat(0x0, ((v11056 == 1) ? 0x1 : 0x0))
  t204 = (v11064 ^ v11062)
  t205 = (v11066 * v11062)
  t206 = (v11077 >> 0x3c)
  t207 = (v11086 >> 0x20)
  t208 = (v11088 >> (zext<64>(extract<7:0>(v11079)) & 0x3f))
  t209 = (v11095 ^ v11073)
  t210 = (v11124 * v11062)
  t211 = (v11131 ^ v10823)
  t212 = (v11161 - v11153)
  t213 = (v11175 ^ v11171)
  t214 = (v11177 * v11171)
  t215 = (v11188 >> 0x3c)
  t216 = (v11197 >> 0x20)
  t217 = (v11199 >> (zext<64>(extract<7:0>(v11190)) & 0x3f))
  t218 = (v11213 + v11163)
  t219 = (v11206 ^ v11184)
  t220 = (v11223 * v11171)
  t221 = (v11236 ^ v11234)
  t222 = (v11238 * v11234)
  t223 = (v11249 >> 0x3c)
  t224 = (v11258 >> 0x20)
  t225 = (v11260 >> (zext<64>(extract<7:0>(v11251)) & 0x3f))
  t226 = (v11267 ^ v11245)
  t227 = (v11274 * v11234)
  t228 = (v11230 ^ v11281)
  t229 = (v11294 ^ v11292)
  t230 = (v11296 * v11292)
  t231 = (v11307 >> 0x3c)
  t232 = (v11316 >> 0x20)
  t233 = (v11318 >> (zext<64>(extract<7:0>(v11309)) & 0x3f))
  t234 = (v11332 ^ v11285)
  t235 = (v11325 ^ v11303)
  t236 = (v11341 * v11292)
  t237 = (v11348 ^ v11281)
  t238 = (v11359 ^ v11352)
  t239 = (v11361 | v11334)
  t240 = (v11377 ^ v11375)
  t241 = (v11379 * v11375)
  t242 = (v11390 >> 0x3c)
  t243 = (v11399 >> 0x20)
  t244 = (v11401 >> (zext<64>(extract<7:0>(v11392)) & 0x3f))
  t245 = (v11408 ^ v11386)
  t246 = (v11415 * v11375)
  t247 = (v11422 ^ v11281)
  t248 = (v11433 ^ v11426)
  t249 = (v11435 | v11368)
  t250 = concat(0x0, ((v11458 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v11502)
  t252 = zext<?>(v12325)
  t253 = zext<?>(v12330)
  t254 = zext<?>(v12338)
  t255 = zext<?>(v12347)
  t256 = zext<?>(v12356)
  t257 = (v12367 >> 0x1c)
  t258 = (v12376 >> 0x1c)
  t259 = zext<?>(v12385)
  t260 = zext<?>(v12395)
  t261 = zext<?>(v12398)
  t262 = zext<?>(v12406)
  t263 = zext<?>(v12414)
  t264 = (v12365 >> 0x1d)
  t265 = (v12429 >> 0x1d)
  t266 = zext<?>(v12438)
  t267 = zext<?>(v12441)
  t268 = concat(0x0, (((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, (((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v12483)
  t271 = zext<?>(v12494)
  t272 = zext<?>(v12502)
  t273 = zext<?>(v12511)
  t274 = zext<?>(v12520)
  t275 = (v12512 << 0x1d)
  t276 = (v12415 | v12528)
  t277 = (v12542 >> 0x39)
  t278 = (v12553 >> 0x39)
  t279 = zext<?>(v12562)
  t280 = (v12570 >> 0x3a)
  t281 = (v12579 >> 0x3a)
  t282 = concat(extract<63:8>(v12442), (((~(v12592) & ~(v12596)) == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v12600)
  t284 = concat(extract<63:8>(v12601), ((v12614 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, ((((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0) & ((v12614 == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, (((((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0) & ((v12614 == 1) ? 0x1 : 0x0)) | (((~(v12592) & ~(v12596)) == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v12442), (((~(v12634) & ~(v12638)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v12642)
  t289 = zext<?>(v12651)
  t290 = concat(extract<63:8>(v12652), ((v12665 == 1) ? 0x1 : 0x0))
  t291 = concat(0x0, ((((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0) & ((v12665 == 1) ? 0x1 : 0x0)))
  t292 = concat(0x0, (((((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0) & ((v12665 == 1) ? 0x1 : 0x0)) | (((~(v12634) & ~(v12638)) == 1) ? 0x1 : 0x0)))
  t293 = concat(0x0, ((((((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0) & ((v12665 == 1) ? 0x1 : 0x0)) | (((~(v12634) & ~(v12638)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12562)))
  t294 = concat(extract<63:8>(v12583), (extract<7:0>(v12583) + extract<7:0>(v12572)))
  t295 = concat(extract<63:8>(v12583), ((extract<7:0>(v12583) + extract<7:0>(v12572)) + (((((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0) & ((v12614 == 1) ? 0x1 : 0x0)) | (((~(v12592) & ~(v12596)) == 1) ? 0x1 : 0x0))))
  t296 = concat(extract<63:8>(v12583), (((extract<7:0>(v12583) + extract<7:0>(v12572)) + (((((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0) & ((v12614 == 1) ? 0x1 : 0x0)) | (((~(v12592) & ~(v12596)) == 1) ? 0x1 : 0x0))) - ((((((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0) & ((v12665 == 1) ? 0x1 : 0x0)) | (((~(v12634) & ~(v12638)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12562))))
  t297 = (v12715 & v12535)
  t298 = zext<?>(v12725)
  t299 = (v12726 << 0x3a)
  t300 = (v12737 + v12728)
  t301 = (v12888 * v12890)
  t302 = (v12994 - v12959)
  t303 = (v13148 * v12581)
  t304 = (v13173 - v13171)
  t305 = zext<?>(v13329)
  t306 = (v13339 * v13337)
  t307 = zext<?>(v13373)
  t308 = (v13374 * 0x128)
  t309 = (v13341 + v13381)
  t310 = concat(0x0, (((~(v13402) & ~(v13406)) == 1) ? 0x1 : 0x0))
  t311 = (v13408 << 0x3a)
  t312 = (v13410 | v13385)
  t313 = (v13424 * v13417)
  t314 = (v13426 - v13365)
  t315 = (v13492 - v13484)
  t316 = (v13502 + v13494)
  t317 = -(v13690)
  t318 = (v13877 + v13706)
  t319 = -(v13879)
  t320 = (v14068 - v14072)
  t321 = (v14090 + v14082)
  t322 = -(v14124)
  t323 = (v17263 - v17265)
  t324 = (v17267 + v17256)
  t325 = (v17283 + v17275)
  t326 = (v17293 + v17265)
  t327 = (v17305 * v17307)
  t328 = (v17307 - v17297)
  t329 = (v17309 - v17297)
  t330 = zext<?>(v17511)
  t331 = zext<?>(v17519)
  t332 = zext<?>(v17524)
  t333 = (v17485 * v17509)
  t334 = zext<?>(v17559)
  t335 = zext<?>(v17567)
  t336 = (v17575 >> 0x19)
  t337 = zext<?>(v17604)
  t338 = zext<?>(v17607)
  t339 = concat(0x0, (((~(v17624) & ~(v17628)) == 1) ? 0x1 : 0x0))
  t340 = concat(0x0, (((~(v17641) & ~(v17645)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v17649)
  t342 = zext<?>(v17660)
  t343 = zext<?>(v17668)
  t344 = zext<?>(v17677)
  t345 = zext<?>(v17686)
  t346 = (v17678 << 0x19)
  t347 = (v17568 | v17694)
  t348 = (v17509 >> 0x32)
  t349 = zext<?>(v17746)
  t350 = concat(0x0, (((~(v17763) & ~(v17767)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v17788)
  t352 = concat(0x0, ((v17809 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v17813)
  t354 = zext<?>(v17821)
  t355 = concat(0x0, (((~(v17838) & ~(v17842)) == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v17911)
  t357 = zext<?>(v17920)
  t358 = concat(0x0, ((v17941 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v17945)
  t360 = zext<?>(v17953)
  t361 = zext<?>(v17961)
  t362 = zext<?>(v17972)
  t363 = zext<?>(v17981)
  t364 = zext<?>(v17990)
  t365 = (v17999 & v17701)
  t366 = (v17991 << 0x32)
  t367 = (v18001 | v18008)
  t368 = -(v18015)
  t369 = (v18040 + v18015)
  t370 = -(v18044)
  t371 = (v20184 - v20169)
  t372 = (v20186 - v20149)
  t373 = (v20257 + v20194)
  t374 = (v20149 + v20169)
  t375 = (v20527 - v20044)
  t376 = (v20535 - v20070)
  t377 = (v20551 + v20543)
  t378 = (v21138 & v21140)
  t379 = (v21142 + v21142)
  t380 = (v21157 + v21140)
  t381 = (v21159 - v21149)
  t382 = (v21167 & v21202)
  t383 = (v21211 >> 0x28)
  t384 = (v21220 >> 0x27)
  t385 = zext<?>(v21229)
  t386 = zext<?>(v21247)
  t387 = (v21177 & v21202)
  t388 = zext<?>(v21282)
  t389 = zext<?>(v21406)
  t390 = (v21407 << 0x28)
  t391 = (v21420 | v21256)
  t392 = (v21427 >> 0x2)
  t393 = (v23419 - v23421)
  t394 = (v23473 + v23421)
  t395 = (v23498 - v23227)
  t396 = (v23514 - v23227)
  t397 = (v23510 + v23227)
  t398 = (v23516 - v23510)
  t399 = (v23500 - v23510)
  t400 = zext<?>(v23943)
  t401 = zext<?>(v23951)
  t402 = zext<?>(v23962)
  t403 = zext<?>(v23971)
  t404 = (v23972 << 0x28)
  t405 = (v23990 + v23998)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = (v3103 - v3112)
  t491 = extract<63:56>(v3110)
  t492 = extract<55:48>(v3110)
  t493 = extract<47:40>(v3110)
  t494 = extract<39:32>(v3110)
  t495 = extract<31:24>(v3110)
  t496 = extract<23:16>(v3110)
  t497 = extract<15:8>(v3110)
  t498 = (v3193 - v3200)
  t499 = (v3270 - v3277)
  t500 = extract<63:56>(v3399)
  t501 = extract<55:48>(v3399)
  t502 = extract<47:40>(v3399)
  t503 = extract<39:32>(v3399)
  t504 = extract<31:24>(v3399)
  t505 = extract<23:16>(v3399)
  t506 = extract<15:8>(v3399)
  t507 = extract<63:56>(v3442)
  t508 = extract<55:48>(v3442)
  t509 = extract<47:40>(v3442)
  t510 = extract<39:32>(v3442)
  t511 = extract<31:24>(v3442)
  t512 = extract<23:16>(v3442)
  t513 = extract<15:8>(v3442)
  t514 = extract<63:56>(v3481)
  t515 = extract<55:48>(v3481)
  t516 = extract<47:40>(v3481)
  t517 = extract<39:32>(v3481)
  t518 = extract<31:24>(v3481)
  t519 = extract<23:16>(v3481)
  t520 = extract<15:8>(v3481)
  t521 = extract<63:56>(v3507)
  t522 = extract<55:48>(v3507)
  t523 = extract<47:40>(v3507)
  t524 = extract<39:32>(v3507)
  t525 = extract<31:24>(v3507)
  t526 = extract<23:16>(v3507)
  t527 = extract<15:8>(v3507)
  t528 = extract<63:56>(v3520)
  t529 = extract<55:48>(v3520)
  t530 = extract<47:40>(v3520)
  t531 = extract<39:32>(v3520)
  t532 = extract<31:24>(v3520)
  t533 = extract<23:16>(v3520)
  t534 = extract<15:8>(v3520)
  t535 = (v4076 - v4083)
  t536 = (extract<31:0>(v4100) & extract<31:0>(v4023))
  t537 = extract<31:0>((v4220 + v4252))
  t538 = (v4254 & 0x3ffffff)
  t539 = extract<63:56>(v4220)
  t540 = extract<55:48>(v4220)
  t541 = extract<47:40>(v4220)
  t542 = extract<39:32>(v4220)
  t543 = extract<31:24>(v4220)
  t544 = extract<23:16>(v4220)
  t545 = extract<15:8>(v4220)
  t546 = (v4257 - 0x80c)
  t547 = (extract<31:0>(v4278) + extract<31:0>(v4300))
  t548 = (v4302 & 0x3ffffff)
  t549 = (extract<31:0>(v4350) & extract<31:0>(v4300))
  t550 = (v4352 + extract<31:0>(v4329))
  t551 = extract<63:56>((v3676 - v4385))
  t552 = extract<55:48>((v3676 - v4385))
  t553 = extract<47:40>((v3676 - v4385))
  t554 = extract<39:32>((v3676 - v4385))
  t555 = extract<31:24>((v3676 - v4385))
  t556 = extract<23:16>((v3676 - v4385))
  t557 = extract<15:8>((v3676 - v4385))
  t558 = extract<63:56>(v4623)
  t559 = extract<55:48>(v4623)
  t560 = extract<47:40>(v4623)
  t561 = extract<39:32>(v4623)
  t562 = extract<31:24>(v4623)
  t563 = extract<23:16>(v4623)
  t564 = extract<15:8>(v4623)
  t565 = extract<63:56>(v5283)
  t566 = extract<55:48>(v5283)
  t567 = extract<47:40>(v5283)
  t568 = extract<39:32>(v5283)
  t569 = extract<31:24>(v5283)
  t570 = extract<23:16>(v5283)
  t571 = extract<15:8>(v5283)
  t572 = extract<63:56>(v5363)
  t573 = extract<55:48>(v5363)
  t574 = extract<47:40>(v5363)
  t575 = extract<39:32>(v5363)
  t576 = extract<31:24>(v5363)
  t577 = extract<23:16>(v5363)
  t578 = extract<15:8>(v5363)
  t579 = extract<63:56>(v5493)
  t580 = extract<55:48>(v5493)
  t581 = extract<47:40>(v5493)
  t582 = extract<39:32>(v5493)
  t583 = extract<31:24>(v5493)
  t584 = extract<23:16>(v5493)
  t585 = extract<15:8>(v5493)
  t586 = extract<63:56>(v5557)
  t587 = extract<55:48>(v5557)
  t588 = extract<47:40>(v5557)
  t589 = extract<39:32>(v5557)
  t590 = extract<31:24>(v5557)
  t591 = extract<23:16>(v5557)
  t592 = extract<15:8>(v5557)
  t593 = extract<63:56>(v5915)
  t594 = extract<55:48>(v5915)
  t595 = extract<47:40>(v5915)
  t596 = extract<39:32>(v5915)
  t597 = extract<31:24>(v5915)
  t598 = extract<23:16>(v5915)
  t599 = extract<15:8>(v5915)
  t600 = extract<63:56>(v6148)
  t601 = extract<55:48>(v6148)
  t602 = extract<47:40>(v6148)
  t603 = extract<39:32>(v6148)
  t604 = extract<31:24>(v6148)
  t605 = extract<23:16>(v6148)
  t606 = extract<15:8>(v6148)
  t607 = extract<63:56>(v6187)
  t608 = extract<55:48>(v6187)
  t609 = extract<47:40>(v6187)
  t610 = extract<39:32>(v6187)
  t611 = extract<31:24>(v6187)
  t612 = extract<23:16>(v6187)
  t613 = extract<15:8>(v6187)
  t614 = extract<63:56>(v6200)
  t615 = extract<55:48>(v6200)
  t616 = extract<47:40>(v6200)
  t617 = extract<39:32>(v6200)
  t618 = extract<31:24>(v6200)
  t619 = extract<23:16>(v6200)
  t620 = extract<15:8>(v6200)
  t621 = extract<63:56>(v6213)
  t622 = extract<55:48>(v6213)
  t623 = extract<47:40>(v6213)
  t624 = extract<39:32>(v6213)
  t625 = extract<31:24>(v6213)
  t626 = extract<23:16>(v6213)
  t627 = extract<15:8>(v6213)
  t628 = (((v6161 == 0) ? 0x1 : 0x0) | 0x1)
  t629 = zext<?>(v6246)
  t630 = extract<63:56>(v6278)
  t631 = extract<55:48>(v6278)
  t632 = extract<47:40>(v6278)
  t633 = extract<39:32>(v6278)
  t634 = extract<31:24>(v6278)
  t635 = extract<23:16>(v6278)
  t636 = extract<15:8>(v6278)
  t637 = extract<63:56>(v6326)
  t638 = extract<55:48>(v6326)
  t639 = extract<47:40>(v6326)
  t640 = extract<39:32>(v6326)
  t641 = extract<31:24>(v6326)
  t642 = extract<23:16>(v6326)
  t643 = extract<15:8>(v6326)
  t644 = extract<63:56>(v6734)
  t645 = extract<55:48>(v6734)
  t646 = extract<47:40>(v6734)
  t647 = extract<39:32>(v6734)
  t648 = extract<31:24>(v6734)
  t649 = extract<23:16>(v6734)
  t650 = extract<15:8>(v6734)
  t651 = extract<63:56>(v6945)
  t652 = extract<55:48>(v6945)
  t653 = extract<47:40>(v6945)
  t654 = extract<39:32>(v6945)
  t655 = extract<31:24>(v6945)
  t656 = extract<23:16>(v6945)
  t657 = extract<15:8>(v6945)
  t658 = extract<63:56>(v6921)
  t659 = extract<55:48>(v6921)
  t660 = extract<47:40>(v6921)
  t661 = extract<39:32>(v6921)
  t662 = extract<31:24>(v6921)
  t663 = extract<23:16>(v6921)
  t664 = extract<15:8>(v6921)
  t665 = extract<63:56>(v6943)
  t666 = extract<55:48>(v6943)
  t667 = extract<47:40>(v6943)
  t668 = extract<39:32>(v6943)
  t669 = extract<31:24>(v6943)
  t670 = extract<23:16>(v6943)
  t671 = extract<15:8>(v6943)
  t672 = extract<63:56>(v6919)
  t673 = extract<55:48>(v6919)
  t674 = extract<47:40>(v6919)
  t675 = extract<39:32>(v6919)
  t676 = extract<31:24>(v6919)
  t677 = extract<23:16>(v6919)
  t678 = extract<15:8>(v6919)
  t679 = extract<63:56>(v6929)
  t680 = extract<55:48>(v6929)
  t681 = extract<47:40>(v6929)
  t682 = extract<39:32>(v6929)
  t683 = extract<31:24>(v6929)
  t684 = extract<23:16>(v6929)
  t685 = extract<15:8>(v6929)
  t686 = extract<63:56>(v6961)
  t687 = extract<55:48>(v6961)
  t688 = extract<47:40>(v6961)
  t689 = extract<39:32>(v6961)
  t690 = extract<31:24>(v6961)
  t691 = extract<23:16>(v6961)
  t692 = extract<15:8>(v6961)
  t693 = extract<63:56>(v6951)
  t694 = extract<55:48>(v6951)
  t695 = extract<47:40>(v6951)
  t696 = extract<39:32>(v6951)
  t697 = extract<31:24>(v6951)
  t698 = extract<23:16>(v6951)
  t699 = extract<15:8>(v6951)
  t700 = extract<63:56>(v6959)
  t701 = extract<55:48>(v6959)
  t702 = extract<47:40>(v6959)
  t703 = extract<39:32>(v6959)
  t704 = extract<31:24>(v6959)
  t705 = extract<23:16>(v6959)
  t706 = extract<15:8>(v6959)
  t707 = extract<63:56>(v6915)
  t708 = extract<55:48>(v6915)
  t709 = extract<47:40>(v6915)
  t710 = extract<39:32>(v6915)
  t711 = extract<31:24>(v6915)
  t712 = extract<23:16>(v6915)
  t713 = extract<15:8>(v6915)
  t714 = extract<63:56>(v7156)
  t715 = extract<55:48>(v7156)
  t716 = extract<47:40>(v7156)
  t717 = extract<39:32>(v7156)
  t718 = extract<31:24>(v7156)
  t719 = extract<23:16>(v7156)
  t720 = extract<15:8>(v7156)
  t721 = extract<63:56>(v7162)
  t722 = extract<55:48>(v7162)
  t723 = extract<47:40>(v7162)
  t724 = extract<39:32>(v7162)
  t725 = extract<31:24>(v7162)
  t726 = extract<23:16>(v7162)
  t727 = extract<15:8>(v7162)
  t728 = extract<63:56>(v7153)
  t729 = extract<55:48>(v7153)
  t730 = extract<47:40>(v7153)
  t731 = extract<39:32>(v7153)
  t732 = extract<31:24>(v7153)
  t733 = extract<23:16>(v7153)
  t734 = extract<15:8>(v7153)
  t735 = extract<63:56>(v7144)
  t736 = extract<55:48>(v7144)
  t737 = extract<47:40>(v7144)
  t738 = extract<39:32>(v7144)
  t739 = extract<31:24>(v7144)
  t740 = extract<23:16>(v7144)
  t741 = extract<15:8>(v7144)
  t742 = extract<63:56>(v7159)
  t743 = extract<55:48>(v7159)
  t744 = extract<47:40>(v7159)
  t745 = extract<39:32>(v7159)
  t746 = extract<31:24>(v7159)
  t747 = extract<23:16>(v7159)
  t748 = extract<15:8>(v7159)
  t749 = extract<63:56>(v7165)
  t750 = extract<55:48>(v7165)
  t751 = extract<47:40>(v7165)
  t752 = extract<39:32>(v7165)
  t753 = extract<31:24>(v7165)
  t754 = extract<23:16>(v7165)
  t755 = extract<15:8>(v7165)
  t756 = extract<63:56>(v7147)
  t757 = extract<55:48>(v7147)
  t758 = extract<47:40>(v7147)
  t759 = extract<39:32>(v7147)
  t760 = extract<31:24>(v7147)
  t761 = extract<23:16>(v7147)
  t762 = extract<15:8>(v7147)
  t763 = extract<63:56>(v7513)
  t764 = extract<55:48>(v7513)
  t765 = extract<47:40>(v7513)
  t766 = extract<39:32>(v7513)
  t767 = extract<31:24>(v7513)
  t768 = extract<23:16>(v7513)
  t769 = extract<15:8>(v7513)
  t770 = extract<63:56>(v7150)
  t771 = extract<55:48>(v7150)
  t772 = extract<47:40>(v7150)
  t773 = extract<39:32>(v7150)
  t774 = extract<31:24>(v7150)
  t775 = extract<23:16>(v7150)
  t776 = extract<15:8>(v7150)
  t777 = extract<63:56>(v7928)
  t778 = extract<55:48>(v7928)
  t779 = extract<47:40>(v7928)
  t780 = extract<39:32>(v7928)
  t781 = extract<31:24>(v7928)
  t782 = extract<23:16>(v7928)
  t783 = extract<15:8>(v7928)
  t784 = extract<63:56>(v8017)
  t785 = extract<55:48>(v8017)
  t786 = extract<47:40>(v8017)
  t787 = extract<39:32>(v8017)
  t788 = extract<31:24>(v8017)
  t789 = extract<23:16>(v8017)
  t790 = extract<15:8>(v8017)
  t791 = extract<63:56>(v8050)
  t792 = extract<55:48>(v8050)
  t793 = extract<47:40>(v8050)
  t794 = extract<39:32>(v8050)
  t795 = extract<31:24>(v8050)
  t796 = extract<23:16>(v8050)
  t797 = extract<15:8>(v8050)
  t798 = extract<63:56>(v8063)
  t799 = extract<55:48>(v8063)
  t800 = extract<47:40>(v8063)
  t801 = extract<39:32>(v8063)
  t802 = extract<31:24>(v8063)
  t803 = extract<23:16>(v8063)
  t804 = extract<15:8>(v8063)
  t805 = extract<63:56>(v8115)
  t806 = extract<55:48>(v8115)
  t807 = extract<47:40>(v8115)
  t808 = extract<39:32>(v8115)
  t809 = extract<31:24>(v8115)
  t810 = extract<23:16>(v8115)
  t811 = extract<15:8>(v8115)
  t812 = extract<63:56>(v8141)
  t813 = extract<55:48>(v8141)
  t814 = extract<47:40>(v8141)
  t815 = extract<39:32>(v8141)
  t816 = extract<31:24>(v8141)
  t817 = extract<23:16>(v8141)
  t818 = extract<15:8>(v8141)
  t819 = extract<63:56>(v8154)
  t820 = extract<55:48>(v8154)
  t821 = extract<47:40>(v8154)
  t822 = extract<39:32>(v8154)
  t823 = extract<31:24>(v8154)
  t824 = extract<23:16>(v8154)
  t825 = extract<15:8>(v8154)
  t826 = extract<31:0>(v3399)
  t827 = extract<63:56>(v10838)
  t828 = extract<55:48>(v10838)
  t829 = extract<47:40>(v10838)
  t830 = extract<39:32>(v10838)
  t831 = (v11034 - v11041)
  t832 = extract<63:56>(v11135)
  t833 = extract<55:48>(v11135)
  t834 = extract<47:40>(v11135)
  t835 = extract<39:32>(v11135)
  t836 = extract<31:24>(v11135)
  t837 = extract<23:16>(v11135)
  t838 = extract<15:8>(v11135)
  t839 = extract<31:0>(v11460)
  t840 = extract<31:0>(v12323)
  t841 = (v12325 & extract<31:0>(v12328))
  t842 = (v12330 + v12330)
  t843 = extract<31:0>((v12323 + v12328))
  t844 = (v12347 - v12338)
  t845 = (extract<31:0>(v12378) & extract<31:0>(v12369))
  t846 = extract<31:0>(v12365)
  t847 = (v12395 & 0x1fffffff)
  t848 = (v12347 & 0x1fffffff)
  t849 = (v12356 & 0x1fffffff)
  t850 = extract<31:0>((v12431 + v12422))
  t851 = (extract<31:0>(v12422) & 0x1fffffff)
  t852 = (v12398 - v12406)
  t853 = (v12414 - v12406)
  t854 = (v12438 + extract<31:0>(v12464))
  t855 = (v12483 & 0x1fffffff)
  t856 = (v12483 - v12385)
  t857 = (v12502 - extract<31:0>(v12481))
  t858 = (0x1fffffff & v12511)
  t859 = (extract<31:0>(v12544) & extract<31:0>(v12555))
  t860 = (v12441 - v12494)
  t861 = (extract<31:0>(v12431) + extract<31:0>(v12464))
  t862 = (v12600 & 0x1fffffff)
  t863 = (v12520 - v12494)
  t864 = (v12385 + extract<31:0>(v12481))
  t865 = -(v12642)
  t866 = (v12651 & 0x1fffffff)
  t867 = (((extract<7:0>(v12583) + extract<7:0>(v12572)) + (((((~(v12458) & ~(v12462)) == 1) ? 0x1 : 0x0) & ((v12614 == 1) ? 0x1 : 0x0)) | (((~(v12592) & ~(v12596)) == 1) ? 0x1 : 0x0))) - ((((((~(v12475) & ~(v12479)) == 1) ? 0x1 : 0x0) & ((v12665 == 1) ? 0x1 : 0x0)) | (((~(v12634) & ~(v12638)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12562)))
  t868 = zext<?>(v12724)
  t869 = extract<63:56>(v13022)
  t870 = extract<55:48>(v13022)
  t871 = extract<47:40>(v13022)
  t872 = extract<39:32>(v13022)
  t873 = extract<31:24>(v13022)
  t874 = extract<23:16>(v13022)
  t875 = extract<15:8>(v13022)
  t876 = extract<63:56>(v13156)
  t877 = extract<55:48>(v13156)
  t878 = extract<47:40>(v13156)
  t879 = extract<39:32>(v13156)
  t880 = extract<31:24>(v13156)
  t881 = extract<23:16>(v13156)
  t882 = extract<15:8>(v13156)
  t883 = extract<63:56>(v13196)
  t884 = extract<55:48>(v13196)
  t885 = extract<47:40>(v13196)
  t886 = extract<39:32>(v13196)
  t887 = extract<31:24>(v13196)
  t888 = extract<23:16>(v13196)
  t889 = extract<15:8>(v13196)
  t890 = (v10352 >> 0x1d)
  t891 = (v10352 & 0x1fffffff)
  t892 = (v13381 - v13385)
  t893 = extract<63:56>(v13702)
  t894 = extract<55:48>(v13702)
  t895 = extract<47:40>(v13702)
  t896 = extract<39:32>(v13702)
  t897 = extract<31:24>(v13702)
  t898 = extract<23:16>(v13702)
  t899 = extract<15:8>(v13702)
  t900 = extract<63:56>(v13879)
  t901 = extract<55:48>(v13879)
  t902 = extract<47:40>(v13879)
  t903 = extract<39:32>(v13879)
  t904 = extract<31:24>(v13879)
  t905 = extract<23:16>(v13879)
  t906 = extract<15:8>(v13879)
  t907 = extract<63:56>(v14144)
  t908 = extract<55:48>(v14144)
  t909 = extract<47:40>(v14144)
  t910 = extract<39:32>(v14144)
  t911 = extract<31:24>(v14144)
  t912 = extract<23:16>(v14144)
  t913 = extract<15:8>(v14144)
  t914 = extract<63:56>(v14574)
  t915 = extract<55:48>(v14574)
  t916 = extract<47:40>(v14574)
  t917 = extract<39:32>(v14574)
  t918 = extract<31:24>(v14574)
  t919 = extract<23:16>(v14574)
  t920 = extract<15:8>(v14574)
  t921 = extract<63:56>(v15595)
  t922 = extract<55:48>(v15595)
  t923 = extract<47:40>(v15595)
  t924 = extract<39:32>(v15595)
  t925 = extract<31:24>(v15595)
  t926 = extract<23:16>(v15595)
  t927 = extract<15:8>(v15595)
  t928 = extract<63:56>(v15608)
  t929 = extract<55:48>(v15608)
  t930 = extract<47:40>(v15608)
  t931 = extract<39:32>(v15608)
  t932 = extract<31:24>(v15608)
  t933 = extract<23:16>(v15608)
  t934 = extract<15:8>(v15608)
  t935 = extract<63:56>(v15634)
  t936 = extract<55:48>(v15634)
  t937 = extract<47:40>(v15634)
  t938 = extract<39:32>(v15634)
  t939 = extract<31:24>(v15634)
  t940 = extract<23:16>(v15634)
  t941 = extract<15:8>(v15634)
  t942 = extract<63:56>(v15686)
  t943 = extract<55:48>(v15686)
  t944 = extract<47:40>(v15686)
  t945 = extract<39:32>(v15686)
  t946 = extract<31:24>(v15686)
  t947 = extract<23:16>(v15686)
  t948 = extract<15:8>(v15686)
  t949 = (0x10f159f7 | extract<31:0>(v17509))
  t950 = extract<31:0>((v17116 + v17509))
  t951 = (v17519 - v17511)
  t952 = extract<63:56>(v17533)
  t953 = extract<55:48>(v17533)
  t954 = extract<47:40>(v17533)
  t955 = extract<39:32>(v17533)
  t956 = extract<31:24>(v17533)
  t957 = extract<23:16>(v17533)
  t958 = extract<15:8>(v17533)
  t959 = (v17519 & 0x1ffffff)
  t960 = (v17524 & 0x1ffffff)
  t961 = extract<31:0>((v17588 + v17577))
  t962 = (0x38fc1608 | extract<31:0>(v17577))
  t963 = (0xf159f7 - v17559)
  t964 = (v17567 - v17559)
  t965 = (v17604 + extract<31:0>(v17630))
  t966 = (v17649 & 0x1ffffff)
  t967 = (v17649 - v17607)
  t968 = (v17668 - extract<31:0>(v17647))
  t969 = (0x1ffffff & v17677)
  t970 = extract<63:56>(v17708)
  t971 = extract<55:48>(v17708)
  t972 = extract<47:40>(v17708)
  t973 = extract<39:32>(v17708)
  t974 = extract<31:24>(v17708)
  t975 = extract<23:16>(v17708)
  t976 = extract<15:8>(v17708)
  t977 = (0x269c | extract<31:0>(v17708))
  t978 = (0xfc1608 - v17660)
  t979 = (extract<31:0>(v17577) + extract<31:0>(v17630))
  t980 = (v17788 & 0x1ffffff)
  t981 = (extract<31:0>(v17811) & extract<31:0>(v17630))
  t982 = (v17813 | extract<31:0>(v17769))
  t983 = (v17686 - v17660)
  t984 = extract<63:56>(v17366)
  t985 = extract<55:48>(v17366)
  t986 = extract<47:40>(v17366)
  t987 = extract<39:32>(v17366)
  t988 = extract<31:24>(v17366)
  t989 = extract<23:16>(v17366)
  t990 = extract<15:8>(v17366)
  t991 = extract<63:56>(v17883)
  t992 = extract<55:48>(v17883)
  t993 = extract<47:40>(v17883)
  t994 = extract<39:32>(v17883)
  t995 = extract<31:24>(v17883)
  t996 = extract<23:16>(v17883)
  t997 = extract<15:8>(v17883)
  t998 = (v17607 + extract<31:0>(v17647))
  t999 = -(v17911)
  t1000 = (v17920 & 0x1ffffff)
  t1001 = (extract<31:0>(v17943) & extract<31:0>(v17647))
  t1002 = (v17945 | extract<31:0>(v17909))
  t1003 = (v17953 + v17746)
  t1004 = (0x269c + extract<31:0>(v17708))
  t1005 = (v17972 + v17821)
  t1006 = (v17981 - v17961)
  t1007 = extract<63:56>(v18104)
  t1008 = extract<55:48>(v18104)
  t1009 = extract<47:40>(v18104)
  t1010 = extract<39:32>(v18104)
  t1011 = extract<31:24>(v18104)
  t1012 = extract<23:16>(v18104)
  t1013 = extract<15:8>(v18104)
  t1014 = extract<63:56>(v18779)
  t1015 = extract<55:48>(v18779)
  t1016 = extract<47:40>(v18779)
  t1017 = extract<39:32>(v18779)
  t1018 = extract<31:24>(v18779)
  t1019 = extract<23:16>(v18779)
  t1020 = extract<15:8>(v18779)
  t1021 = extract<63:56>(v18783)
  t1022 = extract<55:48>(v18783)
  t1023 = extract<47:40>(v18783)
  t1024 = extract<39:32>(v18783)
  t1025 = extract<31:24>(v18783)
  t1026 = extract<23:16>(v18783)
  t1027 = extract<15:8>(v18783)
  t1028 = extract<63:56>(v18785)
  t1029 = extract<55:48>(v18785)
  t1030 = extract<47:40>(v18785)
  t1031 = extract<39:32>(v18785)
  t1032 = extract<31:24>(v18785)
  t1033 = extract<23:16>(v18785)
  t1034 = extract<15:8>(v18785)
  t1035 = extract<63:56>(v18803)
  t1036 = extract<55:48>(v18803)
  t1037 = extract<47:40>(v18803)
  t1038 = extract<39:32>(v18803)
  t1039 = extract<31:24>(v18803)
  t1040 = extract<23:16>(v18803)
  t1041 = extract<15:8>(v18803)
  t1042 = extract<63:56>(v18807)
  t1043 = extract<55:48>(v18807)
  t1044 = extract<47:40>(v18807)
  t1045 = extract<39:32>(v18807)
  t1046 = extract<31:24>(v18807)
  t1047 = extract<23:16>(v18807)
  t1048 = extract<15:8>(v18807)
  t1049 = extract<63:56>(v18815)
  t1050 = extract<55:48>(v18815)
  t1051 = extract<47:40>(v18815)
  t1052 = extract<39:32>(v18815)
  t1053 = extract<31:24>(v18815)
  t1054 = extract<23:16>(v18815)
  t1055 = extract<15:8>(v18815)
  t1056 = extract<63:56>(v18825)
  t1057 = extract<55:48>(v18825)
  t1058 = extract<47:40>(v18825)
  t1059 = extract<39:32>(v18825)
  t1060 = extract<31:24>(v18825)
  t1061 = extract<23:16>(v18825)
  t1062 = extract<15:8>(v18825)
  t1063 = extract<63:56>(v20169)
  t1064 = extract<55:48>(v20169)
  t1065 = extract<47:40>(v20169)
  t1066 = extract<39:32>(v20169)
  t1067 = extract<31:24>(v20169)
  t1068 = extract<23:16>(v20169)
  t1069 = extract<15:8>(v20169)
  t1070 = extract<63:56>(v20721)
  t1071 = extract<55:48>(v20721)
  t1072 = extract<47:40>(v20721)
  t1073 = extract<39:32>(v20721)
  t1074 = extract<31:24>(v20721)
  t1075 = extract<23:16>(v20721)
  t1076 = extract<15:8>(v20721)
  t1077 = extract<63:56>(v20734)
  t1078 = extract<55:48>(v20734)
  t1079 = extract<47:40>(v20734)
  t1080 = extract<39:32>(v20734)
  t1081 = extract<31:24>(v20734)
  t1082 = extract<23:16>(v20734)
  t1083 = extract<15:8>(v20734)
  t1084 = extract<63:56>(v20773)
  t1085 = extract<55:48>(v20773)
  t1086 = extract<47:40>(v20773)
  t1087 = extract<39:32>(v20773)
  t1088 = extract<31:24>(v20773)
  t1089 = extract<23:16>(v20773)
  t1090 = extract<15:8>(v20773)
  t1091 = (extract<31:0>(v21222) & 0x2a74eb)
  t1092 = (v21204 - v21237)
  t1093 = (extract<31:0>(v21213) + zext<?>(v21241))
  t1094 = (v21204 - v21256)
  t1095 = extract<63:56>(v21256)
  t1096 = extract<55:48>(v21256)
  t1097 = extract<47:40>(v21256)
  t1098 = extract<39:32>(v21256)
  t1099 = extract<31:24>(v21256)
  t1100 = extract<23:16>(v21256)
  t1101 = extract<15:8>(v21256)
  t1102 = (v21247 - (v21229 + zext<?>(v21265)))
  t1103 = extract<63:56>(v21283)
  t1104 = extract<55:48>(v21283)
  t1105 = extract<47:40>(v21283)
  t1106 = extract<39:32>(v21283)
  t1107 = extract<31:24>(v21282)
  t1108 = extract<23:16>(v21282)
  t1109 = extract<15:8>(v21282)
  t1110 = extract<31:0>((0x153a75 + v21291))
  t1111 = extract<63:56>(v21407)
  t1112 = extract<55:48>(v21407)
  t1113 = extract<47:40>(v21407)
  t1114 = extract<39:32>(v21407)
  t1115 = extract<31:24>((0x153a75 + v21291))
  t1116 = extract<23:16>((0x153a75 + v21291))
  t1117 = extract<15:8>((0x153a75 + v21291))
  t1118 = extract<63:56>(v21434)
  t1119 = extract<55:48>(v21434)
  t1120 = extract<47:40>(v21434)
  t1121 = extract<39:32>(v21434)
  t1122 = extract<31:24>(v21434)
  t1123 = extract<23:16>(v21434)
  t1124 = extract<15:8>(v21434)
  t1125 = extract<63:56>(v21441)
  t1126 = extract<55:48>(v21441)
  t1127 = extract<47:40>(v21441)
  t1128 = extract<39:32>(v21441)
  t1129 = extract<31:24>(v21441)
  t1130 = extract<23:16>(v21441)
  t1131 = extract<15:8>(v21441)
  t1132 = extract<63:56>(v23477)
  t1133 = extract<55:48>(v23477)
  t1134 = extract<47:40>(v23477)
  t1135 = extract<39:32>(v23477)
  t1136 = extract<31:24>(v23477)
  t1137 = extract<23:16>(v23477)
  t1138 = extract<15:8>(v23477)
  t1139 = extract<63:56>(v23548)
  t1140 = extract<55:48>(v23548)
  t1141 = extract<47:40>(v23548)
  t1142 = extract<39:32>(v23548)
  t1143 = extract<31:24>(v23548)
  t1144 = extract<23:16>(v23548)
  t1145 = extract<15:8>(v23548)
  t1146 = extract<63:56>(v23567)
  t1147 = extract<55:48>(v23567)
  t1148 = extract<47:40>(v23567)
  t1149 = extract<39:32>(v23567)
  t1150 = extract<31:24>(v23567)
  t1151 = extract<23:16>(v23567)
  t1152 = extract<15:8>(v23567)
  t1153 = (v21406 | 0xfff)
  t1154 = -(v23943)
  t1155 = (v21282 + v23951)
  t1156 = (v23962 + 0x154a74)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423cf69b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eb73d8: mov rbp, rsp
    rbp = v2809;

    // 0x141eb73e2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141eb73ea: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x141eb73f2: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x141eb745d: add rax, rdx
    rax = v2946;

    // 0x141eb746a: mov rsi, r15
    rsi = v2833;

    // 0x141eb746d: xor rsi, rdx
    rsi = t1;

    // 0x141eb7470: imul rsi, rdx
    rsi = t2;

    // 0x141eb7474: mov rcx, rsi
    rcx = v2973;

    // 0x141eb7477: shr rcx, 0x3c
    rcx = t3;

    // 0x141eb747b: mov rbx, rsi
    rbx = v2973;

    // 0x141eb747e: shr rbx, 0x20
    rbx = t4;

    // 0x141eb7482: shr rbx, cl
    rbx = t5;

    // 0x141eb748f: mov r9, r15
    r9 = v2833;

    // 0x141eb7492: xor r9, rdi
    r9 = t6;

    // 0x141eb7495: imul r9, rdi
    r9 = t7;

    // 0x141eb7499: mov rcx, r9
    rcx = v3013;

    // 0x141eb749c: shr rcx, 0x3c
    rcx = t8;

    // 0x141eb74a0: mov r10, r9
    r10 = v3013;

    // 0x141eb74a3: shr r10, 0x20
    r10 = t9;

    // 0x141eb74a7: shr r10, cl
    r10 = t10;

    // 0x141eb74aa: xor rbx, rsi
    rbx = t11;

    // 0x141eb74ad: imul rbx, rdx
    rbx = t12;

    // 0x141eb74b1: mov rsi, rbx
    rsi = v3049;

    // 0x141eb74b4: xor r10, r9
    r10 = t13;

    // 0x141eb74cc: mov r14, rcx
    r14 = v3064;

    // 0x141eb74d3: imul r10, rdi
    r10 = t14;

    // 0x141eb74d7: xor r10, rsi
    r10 = t15;

    // 0x141eb74da: mov r8, rsi
    r8 = v3053;

    // 0x141eb74ea: sete dl
    rdx = t16;

    // 0x141eb74f7: mov rdi, r15
    rdi = v2833;

    // 0x141eb74fa: xor rdi, rsi
    rdi = t17;

    // 0x141eb74fd: imul rdi, rsi
    rdi = t18;

    // 0x141eb7501: mov rcx, rdi
    rcx = v3135;

    // 0x141eb7504: shr rcx, 0x3c
    rcx = t19;

    // 0x141eb7508: mov r9, rdi
    r9 = v3135;

    // 0x141eb750b: shr r9, 0x20
    r9 = t20;

    // 0x141eb750f: shr r9, cl
    r9 = t21;

    // 0x141eb7512: xor r9, rdi
    r9 = t22;

    // 0x141eb7515: imul r9, rsi
    r9 = t23;

    // 0x141eb751f: xor r9, r8
    r9 = t24;

    // 0x141eb752f: sete bl
    rbx = t25;

    // 0x141eb753c: mov rdi, r15
    rdi = v2833;

    // 0x141eb753f: xor rdi, rsi
    rdi = t26;

    // 0x141eb7542: imul rdi, rsi
    rdi = t27;

    // 0x141eb7546: mov rcx, rdi
    rcx = v3223;

    // 0x141eb7549: shr rcx, 0x3c
    rcx = t28;

    // 0x141eb754d: mov r9, rdi
    r9 = v3223;

    // 0x141eb7550: shr r9, 0x20
    r9 = t29;

    // 0x141eb7554: shr r9, cl
    r9 = t30;

    // 0x141eb7557: xor r9, rdi
    r9 = t31;

    // 0x141eb755a: imul r9, rsi
    r9 = t32;

    // 0x141eb7560: xor r9, r8
    r9 = t33;

    // 0x141eb7578: sete dl
    rdx = t34;

    // 0x141eb757d: mov rsi, rdx
    rsi = v3293;

    // 0x141eb759d: or rdx, rsi
    rdx = v3342;

    // 0x141eb75aa: imul rcx, rdx
    rcx = v3356;

    // 0x141eb75c9: imul rcx, rdx
    rcx = v3383;

    // 0x141eb75da: imul rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141eb75f7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141eb75ff: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141eb7614: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141eb7620: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141eb762c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141eb763b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141eb764a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141eb7659: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141eb7665: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x141eb7688: mov r9, rdi
    r9 = v3561;

    // 0x141eb768b: xor r9, rsi
    r9 = v3563;

    // 0x141eb7692: mov rcx, r9
    rcx = v3574;

    // 0x141eb7699: mov rax, r9
    rax = v3574;

    // 0x141eb76ad: mov r11, rdi
    r11 = v3561;

    // 0x141eb76b0: xor r11, r10
    r11 = v3603;

    // 0x141eb76b7: mov rcx, r11
    rcx = v3614;

    // 0x141eb76c5: mov r12, r11
    r12 = v3614;

    // 0x141eb76e8: sub r11, r15
    r11 = t35;

    // 0x141eb7711: mov rsi, rdi
    rsi = v3561;

    // 0x141eb7714: xor rsi, rax
    rsi = v3734;

    // 0x141eb771b: mov rcx, rsi
    rcx = v3745;

    // 0x141eb7722: mov r9, rsi
    r9 = v3745;

    // 0x141eb7729: shr r9, cl
    r9 = v3760;

    // 0x141eb7748: mov r8, rcx
    r8 = v3809;

    // 0x141eb775c: mov r9, r15
    r9 = v2833;

    // 0x141eb775f: xor r9, rsi
    r9 = t36;

    // 0x141eb7762: imul r9, rsi
    r9 = t37;

    // 0x141eb7766: mov rcx, r9
    rcx = v3835;

    // 0x141eb7769: shr rcx, 0x3c
    rcx = t38;

    // 0x141eb776d: mov rax, r9
    rax = v3835;

    // 0x141eb7770: shr rax, 0x20
    rax = t39;

    // 0x141eb7774: shr rax, cl
    rax = t40;

    // 0x141eb7781: mov rbx, r15
    rbx = v2833;

    // 0x141eb7784: xor rbx, r10
    rbx = t41;

    // 0x141eb7787: imul rbx, r10
    rbx = t42;

    // 0x141eb778b: mov rcx, rbx
    rcx = v3875;

    // 0x141eb778e: shr rcx, 0x3c
    rcx = t43;

    // 0x141eb7792: mov r14, rbx
    r14 = v3875;

    // 0x141eb7795: shr r14, 0x20
    r14 = t44;

    // 0x141eb7799: shr r14, cl
    r14 = t45;

    // 0x141eb779c: xor rax, r9
    rax = t46;

    // 0x141eb779f: imul rax, rsi
    rax = t47;

    // 0x141eb77a3: xor r14, rbx
    r14 = t48;

    // 0x141eb77a6: imul r14, r10
    r14 = t49;

    // 0x141eb77aa: xor r14, rax
    r14 = t50;

    // 0x141eb77b7: xor r9, r14
    r9 = t51;

    // 0x141eb77c4: mov r10, r15
    r10 = v2833;

    // 0x141eb77c7: xor r10, rsi
    r10 = t52;

    // 0x141eb77ca: imul r10, rsi
    r10 = t53;

    // 0x141eb77ce: mov rcx, r10
    rcx = v3953;

    // 0x141eb77d1: shr rcx, 0x3c
    rcx = t54;

    // 0x141eb77d5: mov rbx, r10
    rbx = v3953;

    // 0x141eb77d8: shr rbx, 0x20
    rbx = t55;

    // 0x141eb77dc: shr rbx, cl
    rbx = t56;

    // 0x141eb77df: xor rbx, r10
    rbx = t57;

    // 0x141eb77e2: imul rbx, rsi
    rbx = t58;

    // 0x141eb77e6: xor rbx, rax
    rbx = t59;

    // 0x141eb77f3: xor rcx, rbx
    rcx = t60;

    // 0x141eb77f8: or rcx, r9
    rcx = t61;

    // 0x141eb77fb: sete sil
    rsi = t62;

    // 0x141eb7809: mov r10, r15
    r10 = v2833;

    // 0x141eb780c: xor r10, r9
    r10 = t63;

    // 0x141eb780f: imul r10, r9
    r10 = t64;

    // 0x141eb7813: mov rcx, r10
    rcx = v4036;

    // 0x141eb7816: shr rcx, 0x3c
    rcx = t65;

    // 0x141eb781a: mov rbx, r10
    rbx = v4036;

    // 0x141eb781d: shr rbx, 0x20
    rbx = t66;

    // 0x141eb7821: shr rbx, cl
    rbx = t67;

    // 0x141eb7824: xor rbx, r10
    rbx = t68;

    // 0x141eb7827: imul rbx, r9
    rbx = t69;

    // 0x141eb782b: xor rbx, rax
    rbx = t70;

    // 0x141eb783e: sete r9b
    r9 = t71;

    // 0x141eb7842: and r9d, esi
    r9 = t72;

    // 0x141eb784f: mov rsi, rdi
    rsi = v3561;

    // 0x141eb7852: xor rsi, rax
    rsi = v4110;

    // 0x141eb7859: mov rcx, rsi
    rcx = v4121;

    // 0x141eb7860: mov r10, rsi
    r10 = v4121;

    // 0x141eb7890: or rax, r8
    rax = v3811;

    // 0x141eb7893: or r9, rdx
    r9 = v4103;

    // 0x141eb7896: or r9, rax
    r9 = v4200;

    // 0x141eb7899: imul r11, r9
    r11 = t73;

    // 0x141eb78a4: mov rdx, r15
    rdx = v2833;

    // 0x141eb78a7: sub rax, r15
    rax = t74;

    // 0x141eb78aa: sub rax, r11
    rax = t75;

    // 0x141eb78ad: add r11, r15
    r11 = t76;

    // 0x141eb78be: lea eax, [rdx + rcx]
    rax = t77;

    // 0x141eb78c1: and eax, 0x3ffffff
    rax = t78;

    // 0x141eb78c6: mov r10, rdx
    r10 = v4220;

    // 0x141eb78d0: shr r10, 0x1a
    r10 = t79;

    // 0x141eb78d8: setb bl
    rbx = t80;

    // 0x141eb78db: add r10d, ebx
    r10 = t81;

    // 0x141eb78de: mov rcx, r10
    rcx = v4303;

    // 0x141eb78e1: shl rcx, 0x1a
    rcx = t82;

    // 0x141eb78e5: or rax, rcx
    rax = t83;

    // 0x141eb78e8: mov rcx, rdx
    rcx = v4220;

    // 0x141eb78eb: shr rcx, 0x34
    rcx = t84;

    // 0x141eb78f9: sete r11b
    r11 = t85;

    // 0x141eb78fd: and r11d, ebx
    r11 = t86;

    // 0x141eb7900: add r11d, ecx
    r11 = t87;

    // 0x141eb790d: and rbx, rax
    rbx = t88;

    // 0x141eb7910: shl r11, 0x34
    r11 = t89;

    // 0x141eb7914: or rbx, r11
    rbx = t90;

    // 0x141eb7924: mov rsi, rax
    rsi = v4423;

    // 0x141eb7931: mov r8, qword ptr [rbp - 0x58]
    r8 = v2835;

    // 0x141eb7938: mov r10, qword ptr [rbp - 0x20]
    r10 = v2905;

    // 0x141eb793c: mov rax, r10
    rax = v4438;

    // 0x141eb7957: mov r11, qword ptr [rbp - 0x18]
    r11 = v2831;

    // 0x141eb795e: add r14, rcx
    r14 = v4477;

    // 0x141eb7985: add rdx, rcx
    rdx = v4520;

    // 0x141eb79ad: xor rdi, r11
    rdi = v4559;

    // 0x141eb79b4: mov rcx, rdi
    rcx = v4568;

    // 0x141eb79bb: mov r8, rdi
    r8 = v4568;

    // 0x141eb79d2: or rsi, r9
    rsi = t91;

    // 0x141eb79f4: mov r11, r15
    r11 = v4250;

    // 0x141eb79f7: xor r11, r12
    r11 = v4655;

    // 0x141eb79fe: mov rcx, r11
    rcx = v4666;

    // 0x141eb7a05: mov r9, r11
    r9 = v4666;

    // 0x141eb7a19: mov rdi, r15
    rdi = v4250;

    // 0x141eb7a1c: xor rdi, r10
    rdi = v4695;

    // 0x141eb7a23: mov rcx, rdi
    rcx = v4706;

    // 0x141eb7a2a: mov rax, rdi
    rax = v4706;

    // 0x141eb7a5c: mov r9, r15
    r9 = v4250;

    // 0x141eb7a5f: xor r9, rdi
    r9 = v4773;

    // 0x141eb7a66: mov rcx, r9
    rcx = v4784;

    // 0x141eb7a6d: mov r11, r9
    r11 = v4784;

    // 0x141eb7a8e: mov r9, qword ptr [rbp - 0x10]
    r9 = t92;

    // 0x141eb7a92: imul r9, qword ptr [rbp - 0x20]
    r9 = t93;

    // 0x141eb7a9e: sub rdi, rbx
    rdi = t94;

    // 0x141eb7aa1: sub rdi, r9
    rdi = t95;

    // 0x141eb7aa4: mov r11, r9
    r11 = v4842;

    // 0x141eb7aa7: mov r12, qword ptr [rbp - 0x28]
    r12 = v2890;

    // 0x141eb7ab5: lea rcx, [r11 + rbx]
    rcx = t96;

    // 0x141eb7ae6: mov r10, r15
    r10 = v4250;

    // 0x141eb7ae9: xor r10, rdi
    r10 = v4918;

    // 0x141eb7af0: mov rcx, r10
    rcx = v4929;

    // 0x141eb7af7: mov r11, r10
    r11 = v4929;

    // 0x141eb7b31: mov r9, rcx
    r9 = v5003;

    // 0x141eb7b42: xor r15, rdx
    r15 = v5023;

    // 0x141eb7b49: mov rcx, r15
    rcx = v5032;

    // 0x141eb7b50: mov rdi, r15
    rdi = v5032;

    // 0x141eb7b6b: add rsi, r8
    rsi = v4616;

    // 0x141eb7b6e: mov rax, rdi
    rax = v5072;

    // 0x141eb7b8b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3481;

    // 0x141eb7b8f: mov rdx, rbx
    rdx = v5120;

    // 0x141eb7b92: xor rdx, rax
    rdx = t97;

    // 0x141eb7b95: imul rdx, rax
    rdx = t98;

    // 0x141eb7b99: mov rcx, rdx
    rcx = v5131;

    // 0x141eb7b9c: shr rcx, 0x3c
    rcx = t99;

    // 0x141eb7ba0: mov rdi, rdx
    rdi = v5131;

    // 0x141eb7ba3: shr rdi, 0x20
    rdi = t100;

    // 0x141eb7ba7: shr rdi, cl
    rdi = t101;

    // 0x141eb7bae: add r15, rsi
    r15 = v5090;

    // 0x141eb7bb1: xor rdi, rdx
    rdi = t102;

    // 0x141eb7bb4: imul rdi, rax
    rdi = t103;

    // 0x141eb7bc2: mov rsi, rbx
    rsi = v5120;

    // 0x141eb7bc5: xor rsi, rdx
    rsi = t104;

    // 0x141eb7bc8: imul rsi, rdx
    rsi = t105;

    // 0x141eb7bcc: mov rcx, rsi
    rcx = v5194;

    // 0x141eb7bcf: shr rcx, 0x3c
    rcx = t106;

    // 0x141eb7bd3: mov rax, rsi
    rax = v5194;

    // 0x141eb7bd6: shr rax, 0x20
    rax = t107;

    // 0x141eb7bda: shr rax, cl
    rax = t108;

    // 0x141eb7bdd: xor rax, rsi
    rax = t109;

    // 0x141eb7be0: imul rax, rdx
    rax = t110;

    // 0x141eb7be4: xor rdi, rax
    rdi = t111;

    // 0x141eb7bf1: mov r8, rbx
    r8 = v5120;

    // 0x141eb7bf4: xor r8, rsi
    r8 = t112;

    // 0x141eb7bf7: imul r8, rsi
    r8 = t113;

    // 0x141eb7bfb: mov rcx, r8
    rcx = v5252;

    // 0x141eb7bfe: shr rcx, 0x3c
    rcx = t114;

    // 0x141eb7c02: mov rdx, r8
    rdx = v5252;

    // 0x141eb7c05: shr rdx, 0x20
    rdx = t115;

    // 0x141eb7c09: shr rdx, cl
    rdx = t116;

    // 0x141eb7c16: xor rcx, rdi
    rcx = t117;

    // 0x141eb7c19: mov r9, rcx
    r9 = v5283;

    // 0x141eb7c23: xor rdx, r8
    rdx = t118;

    // 0x141eb7c26: imul rdx, rsi
    rdx = t119;

    // 0x141eb7c2a: xor rdx, rax
    rdx = t120;

    // 0x141eb7c37: mov rdi, rbx
    rdi = v5120;

    // 0x141eb7c3a: xor rdi, rsi
    rdi = t121;

    // 0x141eb7c3d: imul rdi, rsi
    rdi = t122;

    // 0x141eb7c41: mov rcx, rdi
    rcx = v5332;

    // 0x141eb7c44: shr rcx, 0x3c
    rcx = t123;

    // 0x141eb7c48: mov r10, rdi
    r10 = v5332;

    // 0x141eb7c4b: shr r10, 0x20
    r10 = t124;

    // 0x141eb7c4f: shr r10, cl
    r10 = t125;

    // 0x141eb7c5c: xor rcx, rdx
    rcx = t126;

    // 0x141eb7c5f: mov rdx, rcx
    rdx = v5363;

    // 0x141eb7c69: xor r10, rdi
    r10 = t127;

    // 0x141eb7c6c: imul r10, rsi
    r10 = t128;

    // 0x141eb7c70: xor r10, rax
    r10 = t129;

    // 0x141eb7c7d: xor r11, r10
    r11 = t130;

    // 0x141eb7c80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2835;

    // 0x141eb7c86: mov rsi, r12
    rsi = v4866;

    // 0x141eb7ca0: mov rcx, rdx
    rcx = v5370;

    // 0x141eb7ca3: or rcx, r9
    rcx = t131;

    // 0x141eb7ca6: or rcx, r11
    rcx = t132;

    // 0x141eb7caf: sete r9b
    r9 = t133;

    // 0x141eb7cc0: imul rcx, qword ptr [rbp - 0x70]
    rcx = v5475;

    // 0x141eb7cd2: mov rdx, rbx
    rdx = v5120;

    // 0x141eb7cd5: imul rsi, rbx
    rsi = v5120;

    // 0x141eb7cea: xor rdx, rsi
    rdx = t134;

    // 0x141eb7ced: imul rdx, rsi
    rdx = t135;

    // 0x141eb7cf1: mov rcx, rdx
    rcx = v5517;

    // 0x141eb7cf4: shr rcx, 0x3c
    rcx = t136;

    // 0x141eb7cf8: mov r8, rdx
    r8 = v5517;

    // 0x141eb7cfb: shr r8, 0x20
    r8 = t137;

    // 0x141eb7cff: shr r8, cl
    r8 = t138;

    // 0x141eb7d02: xor r8, rdx
    r8 = t139;

    // 0x141eb7d05: imul r8, rsi
    r8 = t140;

    // 0x141eb7d09: xor r8, rax
    r8 = t141;

    // 0x141eb7d10: mov rax, r8
    rax = v5557;

    // 0x141eb7d13: sub rax, r15
    rax = t142;

    // 0x141eb7d16: sub rax, r13
    rax = v5577;

    // 0x141eb7d23: add rsi, rax
    rsi = t143;

    // 0x141eb7d30: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4220;

    // 0x141eb7d37: mov r12, rbx
    r12 = v5605;

    // 0x141eb7d3a: xor r12, rax
    r12 = t144;

    // 0x141eb7d3d: imul r12, rax
    r12 = t145;

    // 0x141eb7d41: mov rcx, r12
    rcx = v5616;

    // 0x141eb7d44: shr rcx, 0x3c
    rcx = t146;

    // 0x141eb7d48: mov r10, r12
    r10 = v5616;

    // 0x141eb7d4b: shr r10, 0x20
    r10 = t147;

    // 0x141eb7d4f: shr r10, cl
    r10 = t148;

    // 0x141eb7d52: xor r10, r12
    r10 = t149;

    // 0x141eb7d55: imul r10, rax
    r10 = t150;

    // 0x141eb7d59: xor r10, qword ptr [rbp - 0x38]
    r10 = t151;

    // 0x141eb7d69: add rax, r15
    rax = v5164;

    // 0x141eb7d6c: mov rcx, r10
    rcx = v5656;

    // 0x141eb7d6f: sub rcx, r15
    rcx = t152;

    // 0x141eb7d72: sub rcx, r13
    rcx = v5690;

    // 0x141eb7d75: sub rcx, rsi
    rcx = v5698;

    // 0x141eb7d92: sub rcx, rsi
    rcx = v5706;

    // 0x141eb7d9f: add r15, rcx
    r15 = t153;

    // 0x141eb7da6: add rax, rsi
    rax = v5759;

    // 0x141eb7db6: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3293;

    // 0x141eb7dc1: add r13, r15
    r13 = v5777;

    // 0x141eb7dd5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4888;

    // 0x141eb7ddc: sub rax, rdi
    rax = v5812;

    // 0x141eb7dec: imul rsi, qword ptr [rbp - 0x20]
    rsi = t154;

    // 0x141eb7df1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3455;

    // 0x141eb7df5: sub rcx, rdi
    rcx = v5843;

    // 0x141eb7df8: lea rax, [rsi + rdi]
    rax = v5839;

    // 0x141eb7dfc: sub rcx, rsi
    rcx = t155;

    // 0x141eb7dff: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3442;

    // 0x141eb7e06: sub rdi, rbx
    rdi = t156;

    // 0x141eb7e09: or r9, r8
    r9 = v5724;

    // 0x141eb7e0c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5416;

    // 0x141eb7e10: mov rsi, r8
    rsi = v5880;

    // 0x141eb7e13: or rsi, r14
    rsi = v5785;

    // 0x141eb7e16: or rsi, r9
    rsi = v5873;

    // 0x141eb7e19: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5003;

    // 0x141eb7e1d: or rsi, rdx
    rsi = v5898;

    // 0x141eb7e28: add rcx, rax
    rcx = v5853;

    // 0x141eb7e2f: mov rax, qword ptr [rbp - 0xd0]
    rax = v4180;

    // 0x141eb7e3c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3809;

    // 0x141eb7e45: mov rax, qword ptr [rbp - 0xf0]
    rax = v3494;

    // 0x141eb7e4c: mov rsi, rax
    rsi = v5952;

    // 0x141eb7e5a: or r15, rsi
    r15 = v5956;

    // 0x141eb7e5d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3064;

    // 0x141eb7e68: mov r12, rax
    r12 = v5952;

    // 0x141eb7e6b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3533;

    // 0x141eb7e76: add rax, rsi
    rax = v5994;

    // 0x141eb7e87: sub r12, r15
    r12 = v5992;

    // 0x141eb7e8a: mov rax, r12
    rax = v6022;

    // 0x141eb7e91: sub rsi, r15
    rsi = v6018;

    // 0x141eb7e94: add r15, rax
    r15 = v6032;

    // 0x141eb7e97: sub rsi, rax
    rsi = v6036;

    // 0x141eb7e9a: sub r12, rax
    r12 = v6022;

    // 0x141eb7e9d: mov rax, rsi
    rax = v6052;

    // 0x141eb7ea4: add r15, rax
    r15 = v6070;

    // 0x141eb7ea7: sub r12, rax
    r12 = v6060;

    // 0x141eb7eaa: sub rsi, rax
    rsi = v6052;

    // 0x141eb7eb1: add r15, r12
    r15 = v6098;

    // 0x141eb7eb4: sub rsi, r12
    rsi = v6090;

    // 0x141eb7ebb: add rsi, r15
    rsi = v6102;

    // 0x141eb7ec1: mov rdx, r8
    rdx = v5880;

    // 0x141eb7eca: or r11, qword ptr [rbp - 0x98]
    r11 = t157;

    // 0x141eb7ed1: add rdi, rbx
    rdi = v5605;

    // 0x141eb7ed4: or r11, qword ptr [rbp - 0xa0]
    r11 = t158;

    // 0x141eb7edb: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x141eb7eeb: mov r8, qword ptr [rbp - 0x100]
    r8 = v3399;

    // 0x141eb7ef7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5915;

    // 0x141eb7f00: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5493;

    // 0x141eb7f17: setne sil
    rsi = t159;

    // 0x141eb7f1b: or sil, byte ptr [rbp - 1]
    rsi = t160;

    // 0x141eb7f1f: movzx esi, sil
    rsi = t161;

    // 0x141eb7f28: mov r11, r14
    r11 = v5785;

    // 0x141eb7f35: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3507;

    // 0x141eb7f3c: imul rax, rdi
    rax = t162;

    // 0x141eb7f44: add rax, rdi
    rax = v6268;

    // 0x141eb7f4f: mov rax, qword ptr [rbp - 0x118]
    rax = v3414;

    // 0x141eb7f68: imul rax, qword ptr [rbp - 0x70]
    rax = v6310;

    // 0x141eb7f7a: imul rsi, rbx
    rsi = v5605;

    // 0x141eb7f86: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3520;

    // 0x141eb7f8d: mov rsi, rdi
    rsi = v6341;

    // 0x141eb7f90: mov rax, qword ptr [rbp - 0x68]
    rax = v3546;

    // 0x141eb7f94: sub rdi, rax
    rdi = t163;

    // 0x141eb7f9c: add rdi, rax
    rdi = v6345;

    // 0x141eb7f9f: mov r8, rdi
    r8 = v6359;

    // 0x141eb7fb0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4903;

    // 0x141eb7fb7: sub rsi, rcx
    rsi = v6343;

    // 0x141eb7fc4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5003;

    // 0x141eb7fde: sub rdi, rcx
    rdi = v6371;

    // 0x141eb7fe1: sub rdi, rbx
    rdi = v6403;

    // 0x141eb7fe4: mov rax, rdi
    rax = v6411;

    // 0x141eb7feb: sub rsi, rax
    rsi = v6377;

    // 0x141eb7fee: sub rsi, rbx
    rsi = v6425;

    // 0x141eb7ff5: add rbx, rcx
    rbx = v6375;

    // 0x141eb7ff8: sub rdi, rax
    rdi = v6411;

    // 0x141eb7ffb: add rbx, rax
    rbx = v6421;

    // 0x141eb7ffe: sub rdi, rsi
    rdi = v6453;

    // 0x141eb8001: add rbx, rsi
    rbx = v6441;

    // 0x141eb8008: add rbx, rdi
    rbx = v6485;

    // 0x141eb801d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5072;

    // 0x141eb802b: add rax, rcx
    rax = v6510;

    // 0x141eb802e: mov r13, qword ptr [rbp - 0x78]
    r13 = v3429;

    // 0x141eb8036: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3533;

    // 0x141eb804a: mov r14, qword ptr [rbp - 0x28]
    r14 = v5468;

    // 0x141eb8052: mov r9, rsi
    r9 = v6534;

    // 0x141eb8058: sub r9, rdi
    r9 = v6564;

    // 0x141eb8068: sub r10, rax
    r10 = t164;

    // 0x141eb806b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5724;

    // 0x141eb8073: sub r10, rdi
    r10 = v6590;

    // 0x141eb8076: sub r10, rbx
    r10 = v6604;

    // 0x141eb8083: add rax, r10
    rax = t165;

    // 0x141eb8086: add rdi, rsi
    rdi = v6534;

    // 0x141eb8089: add rdi, rbx
    rdi = v6630;

    // 0x141eb809d: add rdx, rax
    rdx = v6648;

    // 0x141eb80b2: mov rdx, r13
    rdx = v6532;

    // 0x141eb80b8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3546;

    // 0x141eb80d0: add rsi, rdi
    rsi = v6691;

    // 0x141eb80db: add rax, qword ptr [rbp - 0x30]
    rax = t166;

    // 0x141eb80f1: lea rdx, [r15 + rax]
    rdx = v6753;

    // 0x141eb80fa: sub r15, rdx
    r15 = v6395;

    // 0x141eb8107: add rsi, r15
    rsi = v6769;

    // 0x141eb810e: sub r15, rsi
    r15 = v6761;

    // 0x141eb811b: add rdi, r15
    rdi = v6791;

    // 0x141eb8122: sub r15, rdi
    r15 = v6783;

    // 0x141eb8125: add r15, rax
    r15 = v6753;

    // 0x141eb812c: add r8, qword ptr [rbp - 0x80]
    r8 = v3468;

    // 0x141eb8130: add r8, rdx
    r8 = v6825;

    // 0x141eb8133: add r8, rsi
    r8 = v6833;

    // 0x141eb8136: add r8, rdi
    r8 = v6841;

    // 0x141eb8139: add r8, r15
    r8 = v6849;

    // 0x141eb8154: pop rbp
    rbp = v2057;

    // 0x14046f132: mov rsp, r12
    rsp = v6163;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6148;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6187;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6200;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6213;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6122;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6278;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6297;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6326;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6489;

    // 0x1401e3398: mov rbp, rcx
    rbp = v6909;

    // 0x1401e33a5: mov r10, rdx
    r10 = v6965;

    // 0x1401e33ac: mov r9, r10
    r9 = v7097;

    // 0x1401e33b3: mov rcx, r10
    rcx = v7097;

    // 0x1401e3563: pop rbx
    rbx = v6959;

    // 0x1401e3564: pop rbp
    rbp = v6951;

    // 0x1401e3565: pop rdi
    rdi = v6961;

    // 0x1401e3566: pop rsi
    rsi = v6929;

    // 0x1401e3567: pop r12
    r12 = v6919;

    // 0x1401e3569: pop r13
    r13 = v6943;

    // 0x1401e356b: pop r14
    r14 = v6921;

    // 0x1401e356d: pop r15
    r15 = v6945;

    // 0x14038d0ae: pop rax
    rax = v7093;

    // 0x14038d0c9: pop rax
    rax = v7391;

    // 0x14038d18b: pop rbx
    rbx = v7144;

    // 0x14038d18c: pop rax
    rax = v7438;

    // 0x1412ad94a: mov rax, qword ptr [r12]
    rax = v7787;

    // 0x14178db7b: mov rbp, rsp
    rbp = v7880;

    // 0x14178db85: mov rax, qword ptr [r12]
    rax = v7820;

    // 0x14178db90: mov rax, qword ptr [r12 + 8]
    rax = v7126;

    // 0x14178db99: mov rax, qword ptr [r12 + 0x30]
    rax = v6915;

    // 0x14178dba5: mov r11, qword ptr [r12 + 0xa8]
    r11 = v7425;

    // 0x14178dbad: mov r13, qword ptr [r12 + 0x198]
    r13 = v7841;

    // 0x14178dbf0: mov rcx, r14
    rcx = v7989;

    // 0x14178dc03: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7156;

    // 0x14178dc13: add rax, rdx
    rax = v8034;

    // 0x14178dc16: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7162;

    // 0x14178dc22: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7153;

    // 0x14178dc31: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v7500;

    // 0x14178dc40: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7119;

    // 0x14178dc4f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7516;

    // 0x14178dc5b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7165;

    // 0x14178dc6a: mov rcx, qword ptr [r12 + 0x128]
    rcx = v7097;

    // 0x14178dc79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7513;

    // 0x14178dc88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7150;

    // 0x14178dc97: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6965;

    // 0x14178dcc7: mov rcx, r14
    rcx = v7989;

    // 0x14178dce5: add rax, rdx
    rax = v8239;

    // 0x14178dd07: mov rcx, r14
    rcx = v7989;

    // 0x14178dd21: add rax, rdx
    rax = v8303;

    // 0x14178dd3d: mov rdx, r10
    rdx = v8321;

    // 0x14178dd40: xor rdx, rax
    rdx = v8323;

    // 0x14178dd47: mov rcx, rdx
    rcx = v8334;

    // 0x14178dd4e: mov rsi, rdx
    rsi = v8334;

    // 0x14178dd62: mov r8, r10
    r8 = v8321;

    // 0x14178dd65: xor r8, rdi
    r8 = v8363;

    // 0x14178dd6c: mov rcx, r8
    rcx = v8374;

    // 0x14178dd73: mov r9, r8
    r9 = v8374;

    // 0x14178ddb2: mov r15, r9
    r15 = v8421;

    // 0x14178ddd8: mov r8, r10
    r8 = v8321;

    // 0x14178dddf: xor r8, rsi
    r8 = v8492;

    // 0x14178dde6: mov rcx, r8
    rcx = v8514;

    // 0x14178dded: mov r9, r8
    r9 = v8514;

    // 0x14178ddf4: shr r9, cl
    r9 = v8529;

    // 0x14178de21: or rcx, rdi
    rcx = v8472;

    // 0x14178de32: xor r10, rdi
    r10 = v8617;

    // 0x14178de39: mov rcx, r10
    rcx = v8626;

    // 0x14178de40: mov r9, r10
    r9 = v8626;

    // 0x14178de7b: mov r9, rbx
    r9 = v8436;

    // 0x14178de82: imul rcx, r15
    rcx = v8716;

    // 0x14178de90: mov r10, r11
    r10 = v7941;

    // 0x14178de99: mov r11, qword ptr [rbp - 8]
    r11 = v7985;

    // 0x14178deaa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8257;

    // 0x14178deae: mov rsi, rbx
    rsi = v8790;

    // 0x14178debb: add rax, rdx
    rax = v8759;

    // 0x14178def1: imul rcx, r15
    rcx = v8852;

    // 0x14178df0c: add r8, rax
    r8 = v8904;

    // 0x14178df16: mov rdx, rax
    rdx = v8924;

    // 0x14178df19: or rdx, rcx
    rdx = v8926;

    // 0x14178df1f: add rdx, rax
    rdx = v8937;

    // 0x14178df29: add rax, rcx
    rax = v8926;

    // 0x14178df4c: or rax, rsi
    rax = v9011;

    // 0x14178df60: mov rcx, r10
    rcx = v8749;

    // 0x14178df97: mov rcx, r13
    rcx = v7943;

    // 0x14178dfc5: mov rax, r9
    rax = v8714;

    // 0x14178dfd9: mov rsi, rcx
    rsi = v9154;

    // 0x14178dfdc: mov r9, rcx
    r9 = v9154;

    // 0x14178dfe6: mov rcx, rsi
    rcx = v9169;

    // 0x14178dfed: mov r14, rsi
    r14 = v9169;

    // 0x14178e015: mov rdx, r9
    rdx = v9160;

    // 0x14178e018: mov r11, r9
    r11 = v9160;

    // 0x14178e022: mov rcx, rdx
    rcx = v9232;

    // 0x14178e029: mov rsi, rdx
    rsi = v9232;

    // 0x14178e054: mov rax, r11
    rax = v9223;

    // 0x14178e065: mov rcx, rax
    rcx = v9310;

    // 0x14178e06c: mov rsi, rax
    rsi = v9310;

    // 0x14178e095: imul rdi, r15
    rdi = v9067;

    // 0x14178e0b5: imul r13, r15
    r13 = v9127;

    // 0x14178e0cc: mov rax, r11
    rax = v9223;

    // 0x14178e0d6: mov rcx, rax
    rcx = v9455;

    // 0x14178e0dd: mov r9, rax
    r9 = v9455;

    // 0x14178e0f1: mov r11, qword ptr [rbp - 0x38]
    r11 = v9018;

    // 0x14178e134: add rax, r10
    rax = v9566;

    // 0x14178e141: mov r14, qword ptr [rbp - 8]
    r14 = v7985;

    // 0x14178e155: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7943;

    // 0x14178e177: sub rdx, rax
    rdx = v9641;

    // 0x14178e191: add rbx, rax
    rbx = v9675;

    // 0x14178e198: add rbx, rcx
    rbx = v9683;

    // 0x14178e1b3: mov r13, rdi
    r13 = v9609;

    // 0x14178e1c6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8714;

    // 0x14178e1e5: mov r9, rcx
    r9 = v9749;

    // 0x14178e1f2: mov r8, r15
    r8 = v9705;

    // 0x14178e1f5: xor r8, rsi
    r8 = v9759;

    // 0x14178e1fc: mov rcx, r8
    rcx = v9770;

    // 0x14178e203: mov r12, r8
    r12 = v9770;

    // 0x14178e22b: mov r9, r15
    r9 = v9705;

    // 0x14178e22e: xor r9, r8
    r9 = v9820;

    // 0x14178e235: mov rcx, r9
    rcx = v9831;

    // 0x14178e23c: mov rsi, r9
    rsi = v9831;

    // 0x14178e25a: mov r9, r15
    r9 = v9705;

    // 0x14178e25d: xor r9, r8
    r9 = v9878;

    // 0x14178e264: mov rcx, r9
    rcx = v9889;

    // 0x14178e26b: mov r10, r9
    r10 = v9889;

    // 0x14178e29d: mov r12, qword ptr [rbp - 0x40]
    r12 = v8707;

    // 0x14178e2a1: imul rdi, r12
    rdi = v9730;

    // 0x14178e2af: or r9, rcx
    r9 = v9920;

    // 0x14178e2c0: mov r10, r15
    r10 = v9705;

    // 0x14178e2c3: xor r10, r9
    r10 = v9999;

    // 0x14178e2ca: mov rcx, r10
    rcx = v10010;

    // 0x14178e2d1: mov r14, r10
    r14 = v10010;

    // 0x14178e304: imul r11, rcx
    r11 = v9801;

    // 0x14178e30e: sub rdx, rbx
    rdx = v10109;

    // 0x14178e325: add rdi, rbx
    rdi = v10135;

    // 0x14178e328: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9619;

    // 0x14178e330: add rdi, rax
    rdi = v10143;

    // 0x14178e375: add rcx, rdx
    rcx = v10211;

    // 0x14178e38d: sub r8, r15
    r8 = v10244;

    // 0x14178e3a2: sub rcx, r15
    rcx = v10267;

    // 0x14178e3ac: sub rcx, r8
    rcx = v10269;

    // 0x14178e3b2: imul rcx, rax
    rcx = v10288;

    // 0x14178e3b6: mov rsi, rcx
    rsi = v10298;

    // 0x14178e3c3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8321;

    // 0x14178e3c7: xor rdi, rax
    rdi = v10304;

    // 0x14178e3ce: mov rcx, rdi
    rcx = v10315;

    // 0x14178e3d5: mov rdx, rdi
    rdx = v10315;

    // 0x14178e3df: add r8, r15
    r8 = v9705;

    // 0x14178e3e2: mov r14d, dword ptr [rsi + r8]
    r14 = t167;

    // 0x14178e3ed: mov r9, rdx
    r9 = v10362;

    // 0x14178e3fa: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8182;

    // 0x14178e401: mov rdi, r8
    rdi = v10370;

    // 0x14178e404: xor rdi, rdx
    rdi = v10368;

    // 0x14178e40b: mov rcx, rdi
    rcx = v10381;

    // 0x14178e412: mov rax, rdi
    rax = v10381;

    // 0x14178e420: mov rbx, r9
    rbx = v10410;

    // 0x14178e43b: mov rdi, r8
    rdi = v10370;

    // 0x14178e43e: mov rsi, r8
    rsi = v10370;

    // 0x14178e441: xor rdi, rdx
    rdi = v10441;

    // 0x14178e448: mov rcx, rdi
    rcx = v10454;

    // 0x14178e44f: mov r8, rdi
    r8 = v10454;

    // 0x14178e47a: mov r9, rsi
    r9 = v10445;

    // 0x14178e47d: xor r9, r8
    r9 = v10510;

    // 0x14178e484: mov rcx, r9
    rcx = v10521;

    // 0x14178e48b: mov rdi, r9
    rdi = v10521;

    // 0x14178e4a9: mov r9, rsi
    r9 = v10445;

    // 0x14178e4ac: xor r9, r8
    r9 = v10568;

    // 0x14178e4b3: mov rcx, r9
    rcx = v10579;

    // 0x14178e4ba: mov r10, r9
    r10 = v10579;

    // 0x14178e4d4: mov rsi, rcx
    rsi = v10617;

    // 0x14178e51c: mov rsi, rcx
    rsi = v10705;

    // 0x14178e52d: mov rdi, r14
    rdi = v10353;

    // 0x14178e530: xor rdi, r8
    rdi = t168;

    // 0x14178e533: imul rdi, r8
    rdi = t169;

    // 0x14178e537: mov rcx, rdi
    rcx = v10736;

    // 0x14178e53a: shr rcx, 0x3c
    rcx = t170;

    // 0x14178e53e: mov rdx, rdi
    rdx = v10736;

    // 0x14178e541: shr rdx, 0x20
    rdx = t171;

    // 0x14178e545: shr rdx, cl
    rdx = t172;

    // 0x14178e548: xor rdx, rdi
    rdx = t173;

    // 0x14178e555: mov r10, r14
    r10 = v10353;

    // 0x14178e558: xor r10, r9
    r10 = t174;

    // 0x14178e55b: imul r10, r9
    r10 = t175;

    // 0x14178e55f: mov rcx, r10
    rcx = v10783;

    // 0x14178e562: shr rcx, 0x3c
    rcx = t176;

    // 0x14178e566: mov rdi, r10
    rdi = v10783;

    // 0x14178e569: shr rdi, 0x20
    rdi = t177;

    // 0x14178e56d: shr rdi, cl
    rdi = t178;

    // 0x14178e570: imul rdx, r8
    rdx = t179;

    // 0x14178e574: xor rdi, r10
    rdi = t180;

    // 0x14178e577: imul rdi, r9
    rdi = t181;

    // 0x14178e57b: xor rdx, rdi
    rdx = t182;

    // 0x14178e588: mov r9, r14
    r9 = v10353;

    // 0x14178e58b: mov r15, r14
    r15 = v10353;

    // 0x14178e58e: xor r9, r8
    r9 = t183;

    // 0x14178e591: imul r9, r8
    r9 = t184;

    // 0x14178e595: mov rcx, r9
    rcx = v10847;

    // 0x14178e598: shr rcx, 0x3c
    rcx = t185;

    // 0x14178e59c: mov r10, r9
    r10 = v10847;

    // 0x14178e59f: shr r10, 0x20
    r10 = t186;

    // 0x14178e5a3: shr r10, cl
    r10 = t187;

    // 0x14178e5b0: xor rcx, rdx
    rcx = t188;

    // 0x14178e5b3: xor r10, r9
    r10 = t189;

    // 0x14178e5b6: imul r10, r8
    r10 = t190;

    // 0x14178e5ba: xor r10, rdi
    r10 = t191;

    // 0x14178e5c7: xor r8, r10
    r8 = t192;

    // 0x14178e5ca: imul rax, rsi
    rax = v10657;

    // 0x14178e5d1: mov r14, r13
    r14 = v9709;

    // 0x14178e5d4: mov r13, qword ptr [rbp - 8]
    r13 = v7985;

    // 0x14178e5f0: or r8, rcx
    r8 = t193;

    // 0x14178e5f3: sete bl
    rbx = t194;

    // 0x14178e600: mov r9, r15
    r9 = v10838;

    // 0x14178e60a: xor r9, r8
    r9 = t195;

    // 0x14178e60d: imul r9, r8
    r9 = t196;

    // 0x14178e611: mov rcx, r9
    rcx = v10985;

    // 0x14178e614: shr rcx, 0x3c
    rcx = t197;

    // 0x14178e618: mov r10, r9
    r10 = v10985;

    // 0x14178e61b: shr r10, 0x20
    r10 = t198;

    // 0x14178e61f: shr r10, cl
    r10 = t199;

    // 0x14178e622: xor r10, r9
    r10 = t200;

    // 0x14178e625: imul r10, r8
    r10 = t201;

    // 0x14178e62f: xor r10, rdi
    r10 = t202;

    // 0x14178e642: sete r9b
    r9 = t203;

    // 0x14178e646: mov rsi, r9
    rsi = v11058;

    // 0x14178e653: mov r10, r15
    r10 = v10838;

    // 0x14178e656: xor r10, r9
    r10 = t204;

    // 0x14178e659: imul r10, r9
    r10 = t205;

    // 0x14178e65d: mov rcx, r10
    rcx = v11073;

    // 0x14178e660: shr rcx, 0x3c
    rcx = t206;

    // 0x14178e664: mov r11, r10
    r11 = v11073;

    // 0x14178e667: shr r11, 0x20
    r11 = t207;

    // 0x14178e66b: shr r11, cl
    r11 = t208;

    // 0x14178e674: mov rbx, rsi
    rbx = v11104;

    // 0x14178e67b: xor r11, r10
    r11 = t209;

    // 0x14178e67e: imul r11, r9
    r11 = t210;

    // 0x14178e682: xor r11, rdi
    r11 = t211;

    // 0x14178e68c: add rdx, rax
    rdx = v10912;

    // 0x14178e68f: mov rdi, r11
    rdi = v11135;

    // 0x14178e692: sub rdi, rdx
    rdi = t212;

    // 0x14178e69f: mov r12, qword ptr [rbp - 0x30]
    r12 = v8017;

    // 0x14178e6a3: mov r10, r12
    r10 = v11173;

    // 0x14178e6a6: xor r10, r9
    r10 = t213;

    // 0x14178e6a9: imul r10, r9
    r10 = t214;

    // 0x14178e6ad: mov rcx, r10
    rcx = v11184;

    // 0x14178e6b0: shr rcx, 0x3c
    rcx = t215;

    // 0x14178e6b4: mov r8, r10
    r8 = v11184;

    // 0x14178e6b7: shr r8, 0x20
    r8 = t216;

    // 0x14178e6bb: shr r8, cl
    r8 = t217;

    // 0x14178e6c8: add rsi, rdi
    rsi = t218;

    // 0x14178e6cb: xor r8, r10
    r8 = t219;

    // 0x14178e6ce: imul r8, r9
    r8 = t220;

    // 0x14178e6dc: mov r10, r12
    r10 = v11173;

    // 0x14178e6df: xor r10, r9
    r10 = t221;

    // 0x14178e6e2: imul r10, r9
    r10 = t222;

    // 0x14178e6e6: mov rcx, r10
    rcx = v11245;

    // 0x14178e6e9: shr rcx, 0x3c
    rcx = t223;

    // 0x14178e6ed: mov rdi, r10
    rdi = v11245;

    // 0x14178e6f0: shr rdi, 0x20
    rdi = t224;

    // 0x14178e6f4: shr rdi, cl
    rdi = t225;

    // 0x14178e6f7: xor rdi, r10
    rdi = t226;

    // 0x14178e6fa: imul rdi, r9
    rdi = t227;

    // 0x14178e6fe: xor r8, rdi
    r8 = t228;

    // 0x14178e70b: mov r10, r12
    r10 = v11173;

    // 0x14178e70e: xor r10, r9
    r10 = t229;

    // 0x14178e711: imul r10, r9
    r10 = t230;

    // 0x14178e715: mov rcx, r10
    rcx = v11303;

    // 0x14178e718: shr rcx, 0x3c
    rcx = t231;

    // 0x14178e71c: mov r11, r10
    r11 = v11303;

    // 0x14178e71f: shr r11, 0x20
    r11 = t232;

    // 0x14178e723: shr r11, cl
    r11 = t233;

    // 0x14178e730: xor rcx, r8
    rcx = t234;

    // 0x14178e733: xor r11, r10
    r11 = t235;

    // 0x14178e736: imul r11, r9
    r11 = t236;

    // 0x14178e73a: xor r11, rdi
    r11 = t237;

    // 0x14178e747: xor r8, r11
    r8 = t238;

    // 0x14178e74a: or r8, rcx
    r8 = t239;

    // 0x14178e757: mov r10, r12
    r10 = v11173;

    // 0x14178e75a: xor r10, r9
    r10 = t240;

    // 0x14178e75d: imul r10, r9
    r10 = t241;

    // 0x14178e761: mov rcx, r10
    rcx = v11386;

    // 0x14178e764: shr rcx, 0x3c
    rcx = t242;

    // 0x14178e768: mov r11, r10
    r11 = v11386;

    // 0x14178e76b: shr r11, 0x20
    r11 = t243;

    // 0x14178e76f: shr r11, cl
    r11 = t244;

    // 0x14178e772: xor r11, r10
    r11 = t245;

    // 0x14178e775: imul r11, r9
    r11 = t246;

    // 0x14178e779: xor r11, rdi
    r11 = t247;

    // 0x14178e786: xor rcx, r11
    rcx = t248;

    // 0x14178e790: or rcx, r8
    rcx = t249;

    // 0x14178e793: sete r9b
    r9 = t250;

    // 0x14178e7a1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9223;

    // 0x14178e7af: mov rcx, r8
    rcx = v11473;

    // 0x14178e7b6: mov r10, r8
    r10 = v11473;

    // 0x14178e7c0: or r9d, dword ptr [rbp - 0x20]
    r9 = t251;

    // 0x14178e7c7: mov rax, r9
    rax = v11510;

    // 0x14178e7e0: add rsi, rdx
    rsi = v11153;

    // 0x14178e7e3: mov r8, r10
    r8 = v11541;

    // 0x14178e7f3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9705;

    // 0x14178e7fa: mov r10, r12
    r10 = v11579;

    // 0x14178e7fd: xor r10, r9
    r10 = v11577;

    // 0x14178e804: mov rcx, r10
    rcx = v11590;

    // 0x14178e80b: mov rdi, r10
    rdi = v11590;

    // 0x14178e833: mov r10, r12
    r10 = v11579;

    // 0x14178e836: xor r10, r8
    r10 = v11640;

    // 0x14178e83d: mov rcx, r10
    rcx = v11651;

    // 0x14178e844: mov r9, r10
    r9 = v11651;

    // 0x14178e862: mov r10, r12
    r10 = v11579;

    // 0x14178e865: xor r10, r8
    r10 = v11698;

    // 0x14178e86c: mov rcx, r10
    rcx = v11709;

    // 0x14178e873: mov r11, r10
    r11 = v11709;

    // 0x14178e8a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v9619;

    // 0x14178e8ac: mov r13, r14
    r13 = v10918;

    // 0x14178e8b2: lea rdi, [rsi + rdx]
    rdi = v11559;

    // 0x14178e8de: mov r11, r12
    r11 = v11579;

    // 0x14178e8e1: xor r11, r10
    r11 = v11829;

    // 0x14178e8e8: mov rcx, r11
    rcx = v11840;

    // 0x14178e8ef: mov r14, r11
    r14 = v11840;

    // 0x14178e924: mov r11, r12
    r11 = v11579;

    // 0x14178e927: xor r11, rax
    r11 = v11913;

    // 0x14178e92e: mov rcx, r11
    rcx = v11924;

    // 0x14178e935: mov r14, r11
    r14 = v11924;

    // 0x14178e945: mov rbx, r10
    rbx = v11955;

    // 0x14178e959: sub r14, rdx
    r14 = v11993;

    // 0x14178e95c: sub r14, r8
    r14 = v12001;

    // 0x14178e96c: mov r14, qword ptr [rbp - 0x10]
    r14 = v10071;

    // 0x14178e981: mov r11, r12
    r11 = v11579;

    // 0x14178e984: xor r11, r10
    r11 = v12047;

    // 0x14178e98b: mov rcx, r11
    rcx = v12058;

    // 0x14178e992: mov rax, r11
    rax = v12058;

    // 0x14178e9ab: mov rcx, rax
    rcx = v12098;

    // 0x14178e9b1: sub rcx, rdx
    rcx = v12118;

    // 0x14178e9b8: sub rcx, r8
    rcx = v12126;

    // 0x14178e9bb: sub rcx, r9
    rcx = v12138;

    // 0x14178e9d2: add rdi, r8
    rdi = v12164;

    // 0x14178e9d5: add rdi, r9
    rdi = v12172;

    // 0x14178e9e9: add rcx, rax
    rcx = v12190;

    // 0x14178e9f0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7915;

    // 0x14178e9f4: sub rdx, r12
    rdx = v12221;

    // 0x14178e9f7: mov rax, qword ptr [rbp - 0x60]
    rax = v10705;

    // 0x14178e9ff: mov rdi, rdx
    rdi = v12223;

    // 0x14178ea17: sub rdx, rcx
    rdx = v12241;

    // 0x14178ea2c: add rax, rsi
    rax = v12279;

    // 0x14178ea2f: sub rdi, rax
    rdi = v12237;

    // 0x14178ea32: mov rax, qword ptr [rbp - 0x40]
    rax = v11104;

    // 0x14178ea36: or rax, qword ptr [rbp - 8]
    rax = v11510;

    // 0x14178ea42: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8063;

    // 0x14178ea49: mov eax, edx
    rax = t252;

    // 0x14178ea4b: mov r12, qword ptr [rbp - 0x30]
    r12 = v8017;

    // 0x14178ea4f: and eax, r12d
    rax = t253;

    // 0x14178ea52: add eax, eax
    rax = t254;

    // 0x14178ea54: lea r15d, [rdx + r12]
    r15 = t255;

    // 0x14178ea58: mov rdi, r12
    rdi = v12328;

    // 0x14178ea5b: mov r12, rdx
    r12 = v12323;

    // 0x14178ea5e: mov r14d, r15d
    r14 = t255;

    // 0x14178ea61: sub r15d, eax
    r15 = t256;

    // 0x14178ea64: mov rbx, rdi
    rbx = v12350;

    // 0x14178ea67: mov rax, rdi
    rax = v12350;

    // 0x14178ea6a: shr rax, 0x1c
    rax = t257;

    // 0x14178ea6e: mov rdi, rdx
    rdi = v12323;

    // 0x14178ea71: shr rdi, 0x1c
    rdi = t258;

    // 0x14178ea75: and edi, eax
    rdi = t259;

    // 0x14178ea7d: mov eax, ebx
    rax = t260;

    // 0x14178ea7f: and eax, r11d
    rax = t261;

    // 0x14178ea82: and r14d, r11d
    r14 = t262;

    // 0x14178ea85: and r15d, r11d
    r15 = t263;

    // 0x14178ea88: shr rbx, 0x1d
    rbx = t264;

    // 0x14178ea8c: mov r10, rdx
    r10 = v12323;

    // 0x14178ea8f: shr r10, 0x1d
    r10 = t265;

    // 0x14178ea93: lea edx, [r10 + rbx]
    rdx = t266;

    // 0x14178ea97: and ebx, r11d
    rbx = t267;

    // 0x14178eaa0: seta r8b
    r8 = t268;

    // 0x14178eaaa: seta r9b
    r9 = t269;

    // 0x14178eaae: add edx, r8d
    rdx = t270;

    // 0x14178eab1: mov r13d, edx
    r13 = t270;

    // 0x14178eab4: and r13d, r11d
    r13 = t271;

    // 0x14178eab7: sub edx, edi
    rdx = t272;

    // 0x14178eab9: sub edx, r9d
    rdx = t273;

    // 0x14178eabc: and r11d, edx
    r11 = t274;

    // 0x14178eabf: shl rdx, 0x1d
    rdx = t275;

    // 0x14178eac3: or r15, rdx
    r15 = t276;

    // 0x14178eac6: mov rcx, r12
    rcx = v12352;

    // 0x14178eac9: shr rcx, 0x39
    rcx = t277;

    // 0x14178eacd: mov rax, qword ptr [rbp - 0x30]
    rax = v8017;

    // 0x14178ead1: mov rdx, rax
    rdx = v12551;

    // 0x14178ead4: shr rdx, 0x39
    rdx = t278;

    // 0x14178ead8: and ecx, edx
    rcx = t279;

    // 0x14178eada: mov rdx, r12
    rdx = v12352;

    // 0x14178eadd: shr rdx, 0x3a
    rdx = t280;

    // 0x14178eae1: mov r14, rax
    r14 = v12551;

    // 0x14178eae4: mov r12, rax
    r12 = v12551;

    // 0x14178eae7: shr r14, 0x3a
    r14 = t281;

    // 0x14178eaee: seta bl
    rbx = t282;

    // 0x14178eaf1: add r10d, r8d
    r10 = t283;

    // 0x14178eafb: sete r10b
    r10 = t284;

    // 0x14178eaff: and r8b, r10b
    r8 = t285;

    // 0x14178eb02: or r8b, bl
    r8 = t286;

    // 0x14178eb08: seta bl
    rbx = t287;

    // 0x14178eb0b: add edi, r9d
    rdi = t288;

    // 0x14178eb0e: neg edi
    rdi = t289;

    // 0x14178eb16: sete dil
    rdi = t290;

    // 0x14178eb1a: and r9b, dil
    r9 = t291;

    // 0x14178eb1d: or r9b, bl
    r9 = t292;

    // 0x14178eb20: add r9b, cl
    r9 = t293;

    // 0x14178eb23: add r14b, dl
    r14 = t294;

    // 0x14178eb26: add r14b, r8b
    r14 = t295;

    // 0x14178eb29: sub r14b, r9b
    r14 = t296;

    // 0x14178eb36: and rdi, r15
    rdi = t297;

    // 0x14178eb39: movzx eax, r14b
    rax = t298;

    // 0x14178eb3d: shl rax, 0x3a
    rax = t299;

    // 0x14178eb41: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12248;

    // 0x14178eb45: sub rdi, rcx
    rdi = v12717;

    // 0x14178eb48: add rdi, rax
    rdi = t300;

    // 0x14178eb5a: sub rdi, rsi
    rdi = v12745;

    // 0x14178eb5d: sub rax, rcx
    rax = v12755;

    // 0x14178eb60: sub rax, rsi
    rax = v12767;

    // 0x14178eb63: add rsi, rcx
    rsi = v12735;

    // 0x14178eb66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12308;

    // 0x14178eb6a: sub rdi, rcx
    rdi = v12759;

    // 0x14178eb6d: sub rax, rcx
    rax = v12775;

    // 0x14178eb70: add rsi, rcx
    rsi = v12791;

    // 0x14178eb73: mov r15, qword ptr [rbp - 0x48]
    r15 = v11803;

    // 0x14178eb7b: sub rax, rdi
    rax = v12801;

    // 0x14178eb7e: add rsi, rdi
    rsi = v12819;

    // 0x14178eb81: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11955;

    // 0x14178eb85: or rdx, qword ptr [rbp - 0x10]
    rdx = v12029;

    // 0x14178eb8d: mov r10, rdx
    r10 = v12841;

    // 0x14178eb90: add rsi, rax
    rsi = v12848;

    // 0x14178eb93: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7783;

    // 0x14178eb9a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12202;

    // 0x14178ebaf: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7928;

    // 0x14178ebb6: imul rax, rcx
    rax = t301;

    // 0x14178ebba: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8182;

    // 0x14178ebc1: sub rcx, r14
    rcx = v12890;

    // 0x14178ebc4: mov r9, qword ptr [rbp - 0x40]
    r9 = v11104;

    // 0x14178ebc8: mov rdx, r9
    rdx = v12906;

    // 0x14178ebcb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10922;

    // 0x14178ebcf: or rdx, rsi
    rdx = v12910;

    // 0x14178ebd6: mov r8, qword ptr [rbp - 0x60]
    r8 = v10705;

    // 0x14178ebda: or rdx, r8
    rdx = v12930;

    // 0x14178ebe4: mov rdi, qword ptr [rbp - 8]
    rdi = v11510;

    // 0x14178ebe8: or rdx, rdi
    rdx = v12932;

    // 0x14178ebeb: imul rdx, rcx
    rdx = v12898;

    // 0x14178ebef: mov r11, r10
    r11 = v12852;

    // 0x14178ebf6: or r11, r15
    r11 = v12817;

    // 0x14178ebfd: sub rax, r14
    rax = v12892;

    // 0x14178ec00: sub rax, rdx
    rax = t302;

    // 0x14178ec03: add rdx, r14
    rdx = v12959;

    // 0x14178ec0a: add rax, rdx
    rax = v13010;

    // 0x14178ec11: mov rax, rsi
    rax = v12910;

    // 0x14178ec14: mov r14, rsi
    r14 = v12910;

    // 0x14178ec17: or rax, r15
    rax = v12817;

    // 0x14178ec27: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10681;

    // 0x14178ec30: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8588;

    // 0x14178ec37: or r11, qword ptr [rbp - 0x140]
    r11 = v8479;

    // 0x14178ec3e: or r11, qword ptr [rbp - 0x130]
    r11 = v8690;

    // 0x14178ec45: or r11, rdx
    r11 = v13071;

    // 0x14178ec48: or rax, rdi
    rax = v12950;

    // 0x14178ec4b: or rax, r10
    rax = v12852;

    // 0x14178ec4e: or r11, rax
    r11 = v13108;

    // 0x14178ec51: or r11, r9
    r11 = v12906;

    // 0x14178ec73: add rdx, rcx
    rdx = v13146;

    // 0x14178ec76: imul rdx, r12
    rdx = t303;

    // 0x14178ec7e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8141;

    // 0x14178ec85: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8050;

    // 0x14178ec8c: sub rcx, rdx
    rcx = t304;

    // 0x14178ec8f: or rax, r9
    rax = v12906;

    // 0x14178ec92: mov r12, r9
    r12 = v12906;

    // 0x14178ec99: add rcx, rdx
    rcx = v13171;

    // 0x14178ec9c: mov r15, rbx
    r15 = v12862;

    // 0x14178eca3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8063;

    // 0x14178ecaa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8257;

    // 0x14178ecae: sub rcx, rdx
    rcx = v13217;

    // 0x14178ecb5: add rcx, rdx
    rcx = v13219;

    // 0x14178ecd0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v8089;

    // 0x14178ece7: mov rsi, rax
    rsi = v13183;

    // 0x14178ecea: mov r9, r8
    r9 = v12930;

    // 0x14178eced: or rsi, r8
    rsi = v12930;

    // 0x14178ed01: add rdx, rsi
    rdx = v13292;

    // 0x14178ed0b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10838;

    // 0x14178ed12: mov ecx, edx
    rcx = t167;

    // 0x14178ed14: shr edx, 0x1d
    rdx = t305;

    // 0x14178ed17: mov rsi, rdx
    rsi = v13330;

    // 0x14178ed24: imul rdx, rsi
    rdx = t306;

    // 0x14178ed28: mov r11, qword ptr [rbp - 0x70]
    r11 = v8102;

    // 0x14178ed2c: mov rsi, r11
    rsi = v13345;

    // 0x14178ed2f: mov r10, qword ptr [rbp - 0x138]
    r10 = v8794;

    // 0x14178ed36: sub rsi, r10
    rsi = v13347;

    // 0x14178ed39: mov rdi, r8
    rdi = v12930;

    // 0x14178ed3c: imul rdi, rsi
    rdi = v13351;

    // 0x14178ed40: add r10, rdi
    r10 = v13361;

    // 0x14178ed43: and ecx, 0x1fffffff
    rcx = t307;

    // 0x14178ed49: imul rcx, rcx, 0x128
    rcx = t308;

    // 0x14178ed50: add rdx, rcx
    rdx = t309;

    // 0x14178ed59: seta r8b
    r8 = t310;

    // 0x14178ed5d: shl r8, 0x3a
    r8 = t311;

    // 0x14178ed61: or r8, rdx
    r8 = t312;

    // 0x14178ed6e: imul r13, r8
    r13 = t313;

    // 0x14178ed72: sub r13, r10
    r13 = t314;

    // 0x14178ed79: mov r8, r14
    r8 = v13043;

    // 0x14178ed7c: add rdi, r13
    rdi = v13361;

    // 0x14178ed9a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10410;

    // 0x14178eda4: mov rdi, r8
    rdi = v13442;

    // 0x14178edab: add r14, rdx
    r14 = v13468;

    // 0x14178edae: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11135;

    // 0x14178edb5: sub rdx, r14
    rdx = t315;

    // 0x14178edc2: add r8, rdx
    r8 = t316;

    // 0x14178edc5: mov r11, r8
    r11 = v13504;

    // 0x14178edd2: imul rbx, r9
    rbx = v13514;

    // 0x14178edeb: mov rdx, r12
    rdx = v13190;

    // 0x14178edf6: sub rbx, r8
    rbx = v13516;

    // 0x14178ee15: sub rcx, rdx
    rcx = v13599;

    // 0x14178ee18: sub rcx, r13
    rcx = v13607;

    // 0x14178ee1b: add r13, r10
    r13 = v13365;

    // 0x14178ee1e: sub rsi, rdx
    rsi = v13452;

    // 0x14178ee21: add r13, rdx
    r13 = v13623;

    // 0x14178ee29: sub rsi, rcx
    rsi = v13631;

    // 0x14178ee2c: add r13, rcx
    r13 = v13639;

    // 0x14178ee34: add r13, rsi
    r13 = v13659;

    // 0x14178ee3e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8154;

    // 0x14178ee45: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9527;

    // 0x14178ee49: sub rcx, r12
    rcx = t317;

    // 0x14178ee4c: imul rcx, r9
    rcx = v13694;

    // 0x14178ee50: mov r8, rcx
    r8 = v13702;

    // 0x14178ee61: imul r11, r9
    r11 = v13719;

    // 0x14178ee65: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8182;

    // 0x14178ee7e: add rdx, rsi
    rdx = v13725;

    // 0x14178ee81: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8115;

    // 0x14178ee88: sub rdi, rsi
    rdi = v13745;

    // 0x14178ee99: add rsi, rdi
    rsi = v13747;

    // 0x14178eea0: add rsi, rdx
    rsi = v13737;

    // 0x14178eeb4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13122;

    // 0x14178eec9: add rcx, rax
    rcx = v13800;

    // 0x14178eedb: mov rax, qword ptr [rbp - 0xe0]
    rax = v8141;

    // 0x14178eee2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9705;

    // 0x14178eee9: sub rax, rdx
    rax = v13825;

    // 0x14178eef0: add rax, rdx
    rax = v13827;

    // 0x14178ef12: mov rcx, r12
    rcx = v13690;

    // 0x14178ef15: add rcx, r8
    rcx = t318;

    // 0x14178ef36: mov rax, qword ptr [rbp - 0x168]
    rax = v8167;

    // 0x14178ef41: lea r9, [rax + r13]
    r9 = v13900;

    // 0x14178ef45: add r8, r13
    r8 = v13900;

    // 0x14178ef48: add r13, rdx
    r13 = v13900;

    // 0x14178ef4b: sub rdx, rcx
    rdx = t319;

    // 0x14178ef58: mov r10, qword ptr [rbp - 0xe8]
    r10 = v9223;

    // 0x14178ef5f: mov rdi, r10
    rdi = v13944;

    // 0x14178ef69: mov rcx, rdi
    rcx = v13955;

    // 0x14178ef70: mov rsi, rdi
    rsi = v13955;

    // 0x14178ef90: mov rcx, r10
    rcx = v13997;

    // 0x14178ef97: mov rax, r10
    rax = v13997;

    // 0x14178efd7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13879;

    // 0x14178efde: sub rax, rsi
    rax = t320;

    // 0x14178efe1: sub rax, rdx
    rax = v14074;

    // 0x14178efee: add rcx, rax
    rcx = t321;

    // 0x14178eff1: lea rax, [rsi + rdx]
    rax = v14072;

    // 0x14178eff5: add rdx, qword ptr [rbp - 0x38]
    rdx = v13702;

    // 0x14178eff9: mov rsi, qword ptr [rbp - 8]
    rsi = v11510;

    // 0x14178f001: add rax, rcx
    rax = v14100;

    // 0x14178f004: add rdx, rcx
    rdx = v14102;

    // 0x14178f007: neg rdx
    rdx = t322;

    // 0x14178f00f: add rdx, rax
    rdx = v14116;

    // 0x14178f012: mov r12, qword ptr [rbp - 0xd0]
    r12 = v7783;

    // 0x14178f021: mov rax, qword ptr [rbp - 0x90]
    rax = v12932;

    // 0x14178f028: imul rax, r9
    rax = v13916;

    // 0x14178f033: mov rdx, rsi
    rdx = v14110;

    // 0x14178f039: sub r13, r8
    r13 = v14185;

    // 0x14178f03c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11803;

    // 0x14178f047: sub r9, r8
    r9 = v14207;

    // 0x14178f04a: sub r9, r13
    r9 = v14215;

    // 0x14178f055: add rax, r8
    rax = v14235;

    // 0x14178f058: add rax, r13
    rax = v14243;

    // 0x14178f05b: mov rcx, rax
    rcx = v14251;

    // 0x14178f06b: add rax, r9
    rax = v14231;

    // 0x14178f076: mov rax, qword ptr [rbp - 0x128]
    rax = v11541;

    // 0x14178f080: mov r8, qword ptr [rbp - 0x70]
    r8 = v13547;

    // 0x14178f084: sub rax, r8
    rax = v14292;

    // 0x14178f087: mov rcx, rax
    rcx = v14302;

    // 0x14178f09b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12098;

    // 0x14178f0a2: sub rcx, r8
    rcx = v14328;

    // 0x14178f0a5: sub rcx, rax
    rcx = v14336;

    // 0x14178f0a8: mov rsi, rcx
    rsi = v14344;

    // 0x14178f0bf: add r14, r8
    r14 = v14364;

    // 0x14178f0c2: add r14, rax
    r14 = v14372;

    // 0x14178f0d2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12029;

    // 0x14178f0da: add rax, rcx
    rax = v14390;

    // 0x14178f0e5: mov r8, qword ptr [rbp - 0x78]
    r8 = v13580;

    // 0x14178f0e9: sub rbx, r8
    rbx = v13562;

    // 0x14178f0fd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11955;

    // 0x14178f101: or rdx, rdi
    rdx = v14201;

    // 0x14178f104: sub rbx, rax
    rbx = v14425;

    // 0x14178f118: sub rbx, rcx
    rbx = v14456;

    // 0x14178f133: add r11, qword ptr [rbp - 0x30]
    r11 = v14500;

    // 0x14178f137: add r11, r8
    r11 = v14508;

    // 0x14178f13a: add r11, rax
    r11 = v14516;

    // 0x14178f13d: add r11, rcx
    r11 = v14524;

    // 0x14178f140: add r11, rdx
    r11 = v14532;

    // 0x14178f15b: pop rbp
    rbp = v7147;

    // 0x1414a9209: mov rbp, rsp
    rbp = v14579;

    // 0x1414a9213: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7425;

    // 0x1414a921b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v7500;

    // 0x1414a9223: mov r10, qword ptr [r12 + 0x198]
    r10 = v14404;

    // 0x1414a925e: mov rdi, rsi
    rdi = v14649;

    // 0x1414a9268: mov rax, rcx
    rax = v14653;

    // 0x1414a926e: mov rsi, rax
    rsi = v14657;

    // 0x1414a9281: imul r8, rdi
    r8 = v14677;

    // 0x1414a9285: mov rsi, rdi
    rsi = v14651;

    // 0x1414a92b2: mov r15, r11
    r15 = v14733;

    // 0x1414a92d3: mov rbx, r9
    rbx = v14601;

    // 0x1414a92d6: add rdi, r11
    rdi = v14776;

    // 0x1414a92f3: mov r8, rbx
    r8 = v14784;

    // 0x1414a930c: imul rcx, rsi
    rcx = v14840;

    // 0x1414a932d: add r9, r8
    r9 = v14890;

    // 0x1414a935e: mov rax, qword ptr [r12 + 0x88]
    rax = v13233;

    // 0x1414a9371: imul rcx, rsi
    rcx = v14945;

    // 0x1414a939d: add r11, r8
    r11 = v15034;

    // 0x1414a93d5: imul r8, rsi
    r8 = v15115;

    // 0x1414a93d9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v13671;

    // 0x1414a93e1: mov rcx, r9
    rcx = v15127;

    // 0x1414a9418: add rcx, r11
    rcx = v15194;

    // 0x1414a942c: mov r11, r9
    r11 = v15127;

    // 0x1414a9436: mov rcx, r11
    rcx = v15236;

    // 0x1414a943d: mov r8, r11
    r8 = v15236;

    // 0x1414a9451: mov r15, r9
    r15 = v15127;

    // 0x1414a945b: mov rcx, r15
    rcx = v15276;

    // 0x1414a9462: mov rbx, r15
    rbx = v15276;

    // 0x1414a9494: mov r11, r9
    r11 = v15127;

    // 0x1414a949e: mov rcx, r11
    rcx = v15355;

    // 0x1414a94a5: mov r14, r11
    r14 = v15355;

    // 0x1414a94d0: mov r14, r9
    r14 = v15127;

    // 0x1414a94da: mov rcx, r14
    rcx = v15422;

    // 0x1414a94e1: mov r15, r14
    r15 = v15422;

    // 0x1414a9516: mov r14, r9
    r14 = v15127;

    // 0x1414a9520: mov rcx, r14
    rcx = v15505;

    // 0x1414a9527: mov r15, r14
    r15 = v15505;

    // 0x1414a952e: shr r15, cl
    r15 = v15520;

    // 0x1414a954b: mov rcx, qword ptr [r12]
    rcx = v12864;

    // 0x1414a9553: mov rcx, qword ptr [r12 + 8]
    rcx = v12854;

    // 0x1414a955c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v13022;

    // 0x1414a9568: mov rcx, qword ptr [r12 + 0x48]
    rcx = v13156;

    // 0x1414a9571: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v13306;

    // 0x1414a9580: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7159;

    // 0x1414a958f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v13773;

    // 0x1414a959e: mov rcx, qword ptr [r12 + 0x108]
    rcx = v6947;

    // 0x1414a95ad: mov rcx, qword ptr [r12 + 0x128]
    rcx = v13810;

    // 0x1414a95bc: mov r8, qword ptr [r12 + 0x158]
    r8 = v14144;

    // 0x1414a95c4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14271;

    // 0x1414a95dd: mov rcx, qword ptr [rcx + rdx]
    rcx = v11541;

    // 0x1414a95e9: mov r13, r14
    r13 = v15716;

    // 0x1414a95f6: mov r15, r9
    r15 = v15127;

    // 0x1414a9600: mov rcx, r15
    rcx = v15731;

    // 0x1414a9607: mov r14, r15
    r14 = v15731;

    // 0x1414a962c: mov r15, r9
    r15 = v15127;

    // 0x1414a9636: mov rcx, r15
    rcx = v15800;

    // 0x1414a963d: mov rdx, r15
    rdx = v15800;

    // 0x1414a966f: mov r14, r9
    r14 = v15127;

    // 0x1414a9679: mov rcx, r14
    rcx = v15878;

    // 0x1414a9680: mov r15, r14
    r15 = v15878;

    // 0x1414a96ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v14689;

    // 0x1414a96c0: sub r11, r10
    r11 = v15960;

    // 0x1414a96ca: imul r11, rax
    r11 = v15962;

    // 0x1414a96e6: mov r12, r9
    r12 = v15127;

    // 0x1414a96f0: mov rcx, r12
    rcx = v16018;

    // 0x1414a96f7: mov r13, r12
    r13 = v16018;

    // 0x1414a973e: mov r8, rax
    r8 = v16111;

    // 0x1414a974f: mov rdi, r9
    rdi = v15127;

    // 0x1414a9759: mov rcx, rdi
    rcx = v16142;

    // 0x1414a9760: mov rax, rdi
    rax = v16142;

    // 0x1414a977b: add r11, r10
    r11 = v15983;

    // 0x1414a979f: sub r15, rsi
    r15 = v16232;

    // 0x1414a97ac: mov rdx, r9
    rdx = v15127;

    // 0x1414a97af: mov r8, r9
    r8 = v15127;

    // 0x1414a97b9: mov rcx, r8
    rcx = v16261;

    // 0x1414a97c0: mov rax, r8
    rax = v16261;

    // 0x1414a97eb: mov rbx, r9
    rbx = v15127;

    // 0x1414a97f5: mov rcx, rbx
    rcx = v16328;

    // 0x1414a97fc: mov r14, rbx
    r14 = v16328;

    // 0x1414a981d: mov r10, qword ptr [rbp - 0x18]
    r10 = v14742;

    // 0x1414a9843: mov r8, r9
    r8 = v15127;

    // 0x1414a984d: mov rcx, r8
    rcx = v16432;

    // 0x1414a9854: mov r14, r8
    r14 = v16432;

    // 0x1414a9889: mov r14, r9
    r14 = v15127;

    // 0x1414a9893: mov rcx, r14
    rcx = v16516;

    // 0x1414a989a: mov rdi, r14
    rdi = v16516;

    // 0x1414a98b7: sub rdi, rsi
    rdi = v16572;

    // 0x1414a98ba: sub rdi, r15
    rdi = v16580;

    // 0x1414a98c7: mov r14, r9
    r14 = v15127;

    // 0x1414a98d1: mov rcx, r14
    rcx = v16607;

    // 0x1414a98d8: mov rax, r14
    rax = v16607;

    // 0x1414a9900: mov r8, r9
    r8 = v15127;

    // 0x1414a990a: mov rcx, r8
    rcx = v16668;

    // 0x1414a9911: mov r14, r8
    r14 = v16668;

    // 0x1414a993c: mov r14, r9
    r14 = v15127;

    // 0x1414a9946: mov rcx, r14
    rcx = v16735;

    // 0x1414a994d: mov r12, r14
    r12 = v16735;

    // 0x1414a998a: mov r14, r9
    r14 = v15127;

    // 0x1414a999b: mov rcx, r14
    rcx = v16837;

    // 0x1414a99a2: mov r12, r14
    r12 = v16837;

    // 0x1414a99cd: mov r14, r8
    r14 = v16908;

    // 0x1414a99e1: mov rcx, rdx
    rcx = v16921;

    // 0x1414a99e8: mov r10, rdx
    r10 = v16921;

    // 0x1414a9a07: mov rax, r10
    rax = v16970;

    // 0x1414a9a0d: sub rax, rsi
    rax = v16990;

    // 0x1414a9a10: sub rax, r15
    rax = v16998;

    // 0x1414a9a13: sub rax, rbx
    rax = v17006;

    // 0x1414a9a27: add r11, rsi
    r11 = v17032;

    // 0x1414a9a2a: add r11, r15
    r11 = v17040;

    // 0x1414a9a2d: add r11, rbx
    r11 = v17048;

    // 0x1414a9a41: add rax, rcx
    rax = v17066;

    // 0x1414a9a48: mov rsi, qword ptr [rbp - 8]
    rsi = v14605;

    // 0x1414a9a54: mov r9, qword ptr [rbp - 0x38]
    r9 = v15703;

    // 0x1414a9a58: mov rax, r9
    rax = v17116;

    // 0x1414a9a5e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14953;

    // 0x1414a9a65: mov rcx, rdx
    rcx = v17127;

    // 0x1414a9a6b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16111;

    // 0x1414a9a6f: or rdi, qword ptr [rbp - 0x58]
    rdi = v15970;

    // 0x1414a9a73: imul rcx, rdi
    rcx = v17131;

    // 0x1414a9a77: mov rbx, rdi
    rbx = v17141;

    // 0x1414a9a7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15582;

    // 0x1414a9a8b: or r13, qword ptr [rbp - 0x50]
    r13 = v16395;

    // 0x1414a9a8f: mov rcx, r13
    rcx = v17191;

    // 0x1414a9a96: or rcx, r14
    rcx = v16952;

    // 0x1414a9a9d: mov r11, rcx
    r11 = v17211;

    // 0x1414a9aa7: add rdi, rax
    rdi = v17175;

    // 0x1414a9abb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14784;

    // 0x1414a9abf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v15634;

    // 0x1414a9ac6: sub rcx, rdi
    rcx = t323;

    // 0x1414a9ac9: add rcx, rax
    rcx = t324;

    // 0x1414a9ad6: add rax, rcx
    rax = t325;

    // 0x1414a9ad9: imul rax, rbx
    rax = v17285;

    // 0x1414a9add: add rax, rdi
    rax = t326;

    // 0x1414a9aea: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v15595;

    // 0x1414a9af1: imul r8, rcx
    r8 = t327;

    // 0x1414a9af5: sub rcx, rax
    rcx = t328;

    // 0x1414a9afc: sub r8, rax
    r8 = t329;

    // 0x1414a9aff: add rax, rcx
    rax = v17297;

    // 0x1414a9b02: sub r8, rcx
    r8 = v17325;

    // 0x1414a9b09: mov rbx, r14
    rbx = v16952;

    // 0x1414a9b10: add r8, rax
    r8 = v17333;

    // 0x1414a9b13: mov r10, qword ptr [rbp - 0xa0]
    r10 = v16087;

    // 0x1414a9b21: mov rax, rsi
    rax = v17097;

    // 0x1414a9b2b: mov rdi, rax
    rdi = v17389;

    // 0x1414a9b3f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14898;

    // 0x1414a9b5a: or r11, rax
    r11 = v17438;

    // 0x1414a9b79: add rcx, rax
    rcx = v17475;

    // 0x1414a9b7c: mov r10, rcx
    r10 = v17477;

    // 0x1414a9b91: add r14, rdx
    r14 = v17127;

    // 0x1414a9b94: mov rdi, r9
    rdi = v17116;

    // 0x1414a9b99: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15608;

    // 0x1414a9b9d: or eax, ecx
    rax = t330;

    // 0x1414a9b9f: lea r15d, [r9 + rcx]
    r15 = t331;

    // 0x1414a9ba3: mov esi, r15d
    rsi = t331;

    // 0x1414a9ba6: sub r15d, eax
    r15 = t332;

    // 0x1414a9ba9: imul r10, rcx
    r10 = t333;

    // 0x1414a9bba: and esi, edx
    rsi = t334;

    // 0x1414a9bbc: and r15d, edx
    r15 = t335;

    // 0x1414a9bbf: mov rax, rcx
    rax = v17509;

    // 0x1414a9bc2: shr rax, 0x19
    rax = t336;

    // 0x1414a9bc6: mov r10, r9
    r10 = v17116;

    // 0x1414a9bc9: mov r12, r9
    r12 = v17116;

    // 0x1414a9bd6: lea r11d, [r10 + rax]
    r11 = t337;

    // 0x1414a9bda: or r10d, eax
    r10 = t338;

    // 0x1414a9be1: seta dil
    rdi = t339;

    // 0x1414a9bea: seta bl
    rbx = t340;

    // 0x1414a9bed: add r11d, edi
    r11 = t341;

    // 0x1414a9bf0: mov esi, r11d
    rsi = t341;

    // 0x1414a9bf3: and esi, edx
    rsi = t342;

    // 0x1414a9bf5: sub r11d, r10d
    r11 = t343;

    // 0x1414a9bf8: sub r11d, ebx
    r11 = t344;

    // 0x1414a9bfb: and edx, r11d
    rdx = t345;

    // 0x1414a9bfe: shl r11, 0x19
    r11 = t346;

    // 0x1414a9c02: or r15, r11
    r15 = t347;

    // 0x1414a9c05: shr rcx, 0x32
    rcx = t348;

    // 0x1414a9c18: or r11d, ecx
    r11 = t349;

    // 0x1414a9c20: seta cl
    rcx = t350;

    // 0x1414a9c2d: mov r13, qword ptr [rbp - 0x108]
    r13 = v15057;

    // 0x1414a9c34: mov r12, qword ptr [rbp - 0xf0]
    r12 = v15206;

    // 0x1414a9c3f: add eax, edi
    rax = t351;

    // 0x1414a9c49: sete r9b
    r9 = t352;

    // 0x1414a9c4d: and r9d, edi
    r9 = t353;

    // 0x1414a9c50: or r9d, ecx
    r9 = t354;

    // 0x1414a9c57: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14152;

    // 0x1414a9c5e: mov r12, qword ptr [rbp - 0x70]
    r12 = v17078;

    // 0x1414a9c65: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17235;

    // 0x1414a9c71: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17533;

    // 0x1414a9c80: mov r14, rcx
    r14 = v17844;

    // 0x1414a9c83: seta al
    rax = t355;

    // 0x1414a9c86: add r10d, ebx
    r10 = t356;

    // 0x1414a9c89: neg r10d
    r10 = t357;

    // 0x1414a9c95: sete cl
    rcx = t358;

    // 0x1414a9c98: and ecx, ebx
    rcx = t359;

    // 0x1414a9c9a: or ecx, eax
    rcx = t360;

    // 0x1414a9c9c: add ecx, r11d
    rcx = t361;

    // 0x1414a9c9f: mov rax, qword ptr [rbp - 0x38]
    rax = v17726;

    // 0x1414a9ca3: add eax, dword ptr [rbp - 0x48]
    rax = t362;

    // 0x1414a9ca6: add eax, r9d
    rax = t363;

    // 0x1414a9ca9: sub eax, ecx
    rax = t364;

    // 0x1414a9cb5: and rcx, r15
    rcx = t365;

    // 0x1414a9cb8: shl rax, 0x32
    rax = t366;

    // 0x1414a9cbc: or rcx, rax
    rcx = t367;

    // 0x1414a9cc9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v15647;

    // 0x1414a9cd6: sub rdx, rcx
    rdx = t368;

    // 0x1414a9cd9: imul rdx, qword ptr [rbp - 0x80]
    rdx = v18032;

    // 0x1414a9cde: add rdx, rcx
    rdx = t369;

    // 0x1414a9ceb: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v15621;

    // 0x1414a9cf6: sub rsi, rdx
    rsi = t370;

    // 0x1414a9cf9: mov r11, qword ptr [rbp - 0x78]
    r11 = v17191;

    // 0x1414a9d01: sub rcx, rdx
    rcx = t370;

    // 0x1414a9d04: add rdx, rsi
    rdx = v18044;

    // 0x1414a9d07: sub rcx, rsi
    rcx = v18074;

    // 0x1414a9d0a: mov r10, qword ptr [rbp - 0x68]
    r10 = v16952;

    // 0x1414a9d12: add rcx, rdx
    rcx = v18082;

    // 0x1414a9d2f: add rdi, rax
    rdi = v18026;

    // 0x1414a9d3c: mov r9, qword ptr [rbp - 0x98]
    r9 = v15127;

    // 0x1414a9d43: mov rsi, r9
    rsi = v18143;

    // 0x1414a9d4d: mov rcx, rsi
    rcx = v18154;

    // 0x1414a9d54: mov rdx, rsi
    rdx = v18154;

    // 0x1414a9d76: mov rcx, r9
    rcx = v18203;

    // 0x1414a9d7d: mov r8, r9
    r8 = v18203;

    // 0x1414a9db3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v15660;

    // 0x1414a9dba: sub rax, rsi
    rax = v18263;

    // 0x1414a9dca: mov r9, qword ptr [rbp - 0x90]
    r9 = v16547;

    // 0x1414a9dd5: sub rcx, rsi
    rcx = v18272;

    // 0x1414a9ddc: sub rcx, rdx
    rcx = v18302;

    // 0x1414a9df0: add rdx, rax
    rdx = v18310;

    // 0x1414a9dfa: mov rdi, r11
    rdi = v18068;

    // 0x1414a9dfd: or rdi, qword ptr [rbp - 0x30]
    rdi = v17438;

    // 0x1414a9e0f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v15673;

    // 0x1414a9e2c: add rdx, rcx
    rdx = v18368;

    // 0x1414a9e41: add rdi, rcx
    rdi = v18392;

    // 0x1414a9e48: add rdi, rdx
    rdi = v18382;

    // 0x1414a9e52: mov rax, qword ptr [rbp - 0x118]
    rax = v15688;

    // 0x1414a9e59: mov rcx, qword ptr [rbp - 8]
    rcx = v17409;

    // 0x1414a9e5d: sub rax, rcx
    rax = v18431;

    // 0x1414a9e68: add rax, rcx
    rax = v18433;

    // 0x1414a9e7c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v16182;

    // 0x1414a9e86: mov r8, qword ptr [rbp - 0x50]
    r8 = v16395;

    // 0x1414a9e8e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16970;

    // 0x1414a9e95: sub rcx, rax
    rcx = v18486;

    // 0x1414a9e98: mov rsi, rcx
    rsi = v18494;

    // 0x1414a9eac: add rdx, rax
    rdx = v18514;

    // 0x1414a9ec0: add rax, rcx
    rax = v18532;

    // 0x1414a9ed4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v15760;

    // 0x1414a9ef7: add rcx, rdx
    rcx = v18577;

    // 0x1414a9efa: imul rcx, qword ptr [rbp - 0x58]
    rcx = v18579;

    // 0x1414a9f14: sub rdx, rsi
    rdx = v18591;

    // 0x1414a9f28: sub rdx, rdi
    rdx = v18613;

    // 0x1414a9f3c: sub rdx, r8
    rdx = v18635;

    // 0x1414a9f50: add rax, qword ptr [rbp - 0x120]
    rax = v14603;

    // 0x1414a9f5a: add rax, rsi
    rax = v18687;

    // 0x1414a9f5d: add rax, rdi
    rax = v18695;

    // 0x1414a9f60: add rax, r8
    rax = v18703;

    // 0x1414a9f63: add rax, r9
    rax = v18711;

    // 0x1414a9f76: mov r12, r14
    r12 = v17907;

    // 0x1414a9f80: pop rbp
    rbp = v14574;

    // 0x140398065: mov rsp, r12
    rsp = v18745;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17859;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17366;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17883;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13196;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v17497;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18104;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13671;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7159;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18133;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v18334;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7147;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v18412;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13841;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14144;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18447;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v18805;

    // 0x14038d0c9: pop rax
    rax = v19073;

    // 0x14038d18b: pop rbx
    rbx = v18823;

    // 0x14038d18c: pop rax
    rax = v19120;

    // 0x1414e5a57: mov rax, qword ptr [r12]
    rax = v19469;

    // 0x14101fcb9: mov rbp, rsp
    rbp = v19575;

    // 0x14101fcbc: sub rsp, 0x158
    rsp = 0x7fff001fecc8;

    // 0x14101fcc3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v19107;

    // 0x14101fccf: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v19536;

    // 0x14101fcf3: mov rax, rdx
    rax = v19616;

    // 0x14101fcfd: mov r10, rdx
    r10 = v19616;

    // 0x14101fd58: mov rcx, r15
    rcx = v19711;

    // 0x14101fd5e: imul rcx, rdi
    rcx = v19745;

    // 0x14101fd82: mov rcx, r15
    rcx = v19711;

    // 0x14101fd88: imul rcx, rdi
    rcx = v19822;

    // 0x14101fdb3: mov rcx, r15
    rcx = v19711;

    // 0x14101fdb9: imul rcx, rdi
    rcx = v19899;

    // 0x14101fde4: mov rcx, r15
    rcx = v19711;

    // 0x14101fdea: imul rcx, rdi
    rcx = v19976;

    // 0x14101fe14: imul r15, rdi
    r15 = v20051;

    // 0x14101fe48: mov rax, r12
    rax = v19465;

    // 0x14101fe58: mov rdx, rax
    rdx = v20145;

    // 0x14101fe62: mov rcx, qword ptr [rax + 0x158]
    rcx = v18825;

    // 0x14101fe77: mov rax, r11
    rax = v20182;

    // 0x14101fe7a: sub rax, rcx
    rax = t371;

    // 0x14101fe7d: sub rax, r12
    rax = t372;

    // 0x14101fe80: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v19198;

    // 0x14101fe9b: mov r13, rdi
    r13 = v20215;

    // 0x14101fea5: mov rcx, r13
    rcx = v20228;

    // 0x14101feac: mov rdx, r13
    rdx = v20228;

    // 0x14101fec0: add r8, rax
    r8 = t373;

    // 0x14101fed4: mov rsi, rdi
    rsi = v20215;

    // 0x14101fede: mov rcx, rsi
    rcx = v20289;

    // 0x14101fee5: mov r13, rsi
    r13 = v20289;

    // 0x14101ff10: mov rax, rdi
    rax = v20215;

    // 0x14101ff1e: mov rcx, rax
    rcx = v20367;

    // 0x14101ff25: mov r13, rax
    r13 = v20367;

    // 0x14101ff66: mov rcx, rdi
    rcx = v20459;

    // 0x14101ff6d: mov r13, rdi
    r13 = v20459;

    // 0x14101ff98: add r12, qword ptr [rbp - 0x110]
    r12 = t374;

    // 0x14101ff9f: sub r12, rbx
    r12 = t375;

    // 0x14101ffa2: sub r12, r15
    r12 = t376;

    // 0x14101ffaf: add rax, r12
    rax = t377;

    // 0x14101ffb6: mov rdi, rcx
    rdi = v20520;

    // 0x14101ffb9: add rax, r8
    rax = v20553;

    // 0x14101ffc0: mov r12, qword ptr [rbp - 0x18]
    r12 = v20132;

    // 0x14101ffc8: add rcx, rax
    rcx = v20575;

    // 0x14101ffdc: mov rsi, qword ptr [rbp - 8]
    rsi = v19610;

    // 0x14101ffe7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20051;

    // 0x14101ffee: sub rcx, rax
    rcx = v20625;

    // 0x14101fffe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v19616;

    // 0x14102001c: mov rax, qword ptr [rbp - 0x98]
    rax = v20145;

    // 0x141020023: mov rdx, qword ptr [rax]
    rdx = v19502;

    // 0x14102002d: mov rdx, qword ptr [rax + 8]
    rdx = v18773;

    // 0x141020035: mov rdx, qword ptr [rax + 0x30]
    rdx = v18779;

    // 0x141020040: mov rdx, qword ptr [rax + 0x50]
    rdx = v18785;

    // 0x14102004b: mov rdx, qword ptr [rax + 0x88]
    rdx = v18793;

    // 0x141020059: mov rdx, qword ptr [rax + 0xc0]
    rdx = v19182;

    // 0x141020067: mov rdx, qword ptr [rax + 0xe8]
    rdx = v18803;

    // 0x141020075: mov rdx, qword ptr [rax + 0x100]
    rdx = v18809;

    // 0x141020083: mov rdx, qword ptr [rax + 0x150]
    rdx = v19195;

    // 0x14102008e: mov rdx, qword ptr [rax + 0x170]
    rdx = v18829;

    // 0x14102009c: mov rax, qword ptr [rax + 0x198]
    rax = v19521;

    // 0x1410200a7: mov rax, qword ptr [rbp - 0x40]
    rax = v19724;

    // 0x1410200ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v19753;

    // 0x1410200c7: mov r15, rsi
    r15 = v20611;

    // 0x1410200ca: mov r13, qword ptr [rbp - 0x78]
    r13 = v19597;

    // 0x1410200d1: mov rcx, r11
    rcx = v20880;

    // 0x1410200eb: mov r9, r14
    r9 = v20908;

    // 0x1410200f1: mov rcx, r9
    rcx = v20912;

    // 0x1410200f4: imul rcx, qword ptr [rbp - 0x58]
    rcx = v20920;

    // 0x14102010f: mov rbx, rdi
    rbx = v20565;

    // 0x141020116: add rsi, rdx
    rsi = v20952;

    // 0x141020124: add rax, rsi
    rax = v20974;

    // 0x14102012e: sub r9, rsi
    r9 = v20976;

    // 0x14102015a: mov rsi, r14
    rsi = v20908;

    // 0x141020167: sub rcx, rdx
    rcx = v21072;

    // 0x14102016d: mov r12, r13
    r12 = v20878;

    // 0x141020170: add rax, rdx
    rax = v21088;

    // 0x141020173: mov rdi, qword ptr [rbp - 0x48]
    rdi = v20102;

    // 0x14102017e: or rdi, r8
    rdi = v21106;

    // 0x141020181: imul rcx, rdi
    rcx = v21080;

    // 0x141020192: mov r10, qword ptr [rbp - 0x90]
    r10 = v20734;

    // 0x141020199: and rcx, r10
    rcx = t378;

    // 0x14102019c: add rcx, rcx
    rcx = t379;

    // 0x1410201a9: add rsi, r10
    rsi = t380;

    // 0x1410201ac: mov rdx, rsi
    rdx = v21159;

    // 0x1410201af: sub rsi, rcx
    rsi = t381;

    // 0x1410201b2: mov r14, rsi
    r14 = v21169;

    // 0x1410201b9: mov r13, r15
    r13 = v20876;

    // 0x1410201cf: and rdx, r8
    rdx = t382;

    // 0x1410201d2: mov r15, r10
    r15 = v21140;

    // 0x1410201d5: shr r15, 0x28
    r15 = t383;

    // 0x1410201d9: mov rsi, r10
    rsi = v21140;

    // 0x1410201dc: shr rsi, 0x27
    rsi = t384;

    // 0x1410201e0: and esi, 0x2a74eb
    rsi = t385;

    // 0x1410201f3: adc r15d, 0
    r15 = t386;

    // 0x1410201f7: and r14, r8
    r14 = t387;

    // 0x141020201: sbb r15d, esi
    r15 = t388;

    // 0x141020204: mov rsi, r15
    rsi = v21283;

    // 0x141020230: sub rdx, r11
    rdx = v21331;

    // 0x141020233: imul rdx, rdi
    rdx = v21343;

    // 0x14102023a: add r15, r11
    r15 = v21355;

    // 0x141020261: lea edx, [rsi + 0x153a75]
    rdx = t389;

    // 0x14102026b: shl rdx, 0x28
    rdx = t390;

    // 0x14102026f: or rdx, r14
    rdx = t391;

    // 0x141020272: shr rdx, cl
    rdx = t392;

    // 0x141020275: mov r13, rdx
    r13 = v21434;

    // 0x141020289: mov r10, qword ptr [rbp - 0x108]
    r10 = v20202;

    // 0x141020290: mov r8, r10
    r8 = v21456;

    // 0x14102029a: mov rcx, r8
    rcx = v21467;

    // 0x1410202a1: mov rdx, r8
    rdx = v21467;

    // 0x1410202b8: mov r14, r10
    r14 = v21456;

    // 0x1410202bb: mov r11, r10
    r11 = v21456;

    // 0x1410202c5: mov rcx, r14
    rcx = v21516;

    // 0x1410202cc: mov r10, r14
    r10 = v21516;

    // 0x1410202ee: mov r14, r11
    r14 = v21507;

    // 0x1410202f8: mov rcx, r14
    rcx = v21578;

    // 0x1410202ff: mov r12, r14
    r12 = v21578;

    // 0x141020337: mov r14, r11
    r14 = v21507;

    // 0x141020341: mov rcx, r14
    rcx = v21655;

    // 0x141020348: mov r12, r14
    r12 = v21655;

    // 0x14102036f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19802;

    // 0x141020373: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v19830;

    // 0x14102037a: mov rcx, qword ptr [rsi + rcx]
    rcx = v20838;

    // 0x141020385: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v19879;

    // 0x14102038c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v19907;

    // 0x141020393: mov rcx, qword ptr [rsi + rcx]
    rcx = v20838;

    // 0x14102039e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v19956;

    // 0x1410203a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19984;

    // 0x1410203a9: mov rcx, qword ptr [rsi + rcx]
    rcx = v20838;

    // 0x1410203b4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20583;

    // 0x1410203b8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v20641;

    // 0x1410203bc: mov rcx, qword ptr [rsi + rcx]
    rcx = v20838;

    // 0x1410203c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v20988;

    // 0x1410203ce: mov rcx, qword ptr [r9 + rcx]
    rcx = v20838;

    // 0x1410203e4: mov r9, r11
    r9 = v21507;

    // 0x1410203ee: mov rcx, r9
    rcx = v21821;

    // 0x1410203f5: mov r14, r9
    r14 = v21821;

    // 0x141020433: mov r10, rax
    r10 = v21902;

    // 0x141020440: mov r11, qword ptr [rbp - 0x68]
    r11 = v20708;

    // 0x141020444: mov rsi, r11
    rsi = v21910;

    // 0x141020447: xor rsi, rdx
    rsi = v21908;

    // 0x14102044e: mov rcx, rsi
    rcx = v21921;

    // 0x141020455: mov rax, rsi
    rax = v21921;

    // 0x14102046c: mov r9, r11
    r9 = v21910;

    // 0x14102046f: xor r9, r8
    r9 = v21957;

    // 0x141020476: mov rcx, r9
    rcx = v21968;

    // 0x14102047d: mov rsi, r9
    rsi = v21968;

    // 0x14102049f: mov r8, r11
    r8 = v21910;

    // 0x1410204a2: xor r8, rdx
    r8 = v22019;

    // 0x1410204a9: mov rcx, r8
    rcx = v22030;

    // 0x1410204b0: mov r9, r8
    r9 = v22030;

    // 0x1410204eb: mov rsi, r11
    rsi = v21910;

    // 0x1410204ee: mov rbx, r11
    rbx = v21910;

    // 0x1410204f1: xor rsi, rdx
    rsi = v22102;

    // 0x1410204f8: mov rcx, rsi
    rcx = v22115;

    // 0x1410204ff: mov r9, rsi
    r9 = v22115;

    // 0x141020520: mov r14, qword ptr [rbp - 0x58]
    r14 = v19709;

    // 0x141020527: mov r11, qword ptr [rbp - 8]
    r11 = v19610;

    // 0x141020538: mov r9, r10
    r9 = v21906;

    // 0x141020542: sub rdx, r10
    rdx = v22184;

    // 0x14102054d: imul rdx, rsi
    rdx = v22199;

    // 0x14102055a: mov r10, rsi
    r10 = v22238;

    // 0x141020567: mov r8, rbx
    r8 = v22106;

    // 0x14102056a: xor r8, rsi
    r8 = v22242;

    // 0x141020571: mov rcx, r8
    rcx = v22253;

    // 0x141020578: mov r13, r8
    r13 = v22253;

    // 0x1410205a1: add rdx, r9
    rdx = v22220;

    // 0x1410205a4: mov rax, r13
    rax = v22324;

    // 0x1410205bb: add r8, rdx
    r8 = v22331;

    // 0x1410205c8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v20215;

    // 0x1410205d3: mov rcx, rdx
    rcx = v22382;

    // 0x1410205da: mov rsi, rdx
    rsi = v22382;

    // 0x1410205f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v20565;

    // 0x1410205fd: mov rax, qword ptr [rbp - 0x18]
    rax = v20132;

    // 0x14102060f: mov rbx, r11
    rbx = v22175;

    // 0x14102062a: mov rcx, rsi
    rcx = v22422;

    // 0x141020630: sub rcx, r9
    rcx = v22502;

    // 0x14102064a: mov r12, qword ptr [rbp - 0x60]
    r12 = v20825;

    // 0x14102064e: mov r11, r12
    r11 = v22530;

    // 0x141020658: mov rcx, r11
    rcx = v22541;

    // 0x14102065f: mov rsi, r11
    rsi = v22541;

    // 0x141020676: mov r15, r12
    r15 = v22530;

    // 0x141020680: mov rcx, r15
    rcx = v22588;

    // 0x141020687: mov r11, r15
    r11 = v22588;

    // 0x1410206a9: mov r14, r12
    r14 = v22530;

    // 0x1410206b3: mov rcx, r14
    rcx = v22650;

    // 0x1410206ba: mov r15, r14
    r15 = v22650;

    // 0x1410206ef: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v20621;

    // 0x1410206fd: add rdx, r8
    rdx = v22363;

    // 0x14102072d: mov r15, r12
    r15 = v22530;

    // 0x141020730: mov rax, r12
    rax = v22530;

    // 0x14102073a: mov rcx, r15
    rcx = v22796;

    // 0x141020741: mov r12, r15
    r12 = v22796;

    // 0x141020773: mov r12, r14
    r12 = v22859;

    // 0x141020787: mov rcx, rax
    rcx = v22877;

    // 0x14102078e: mov r15, rax
    r15 = v22877;

    // 0x1410207a5: sub r15, r9
    r15 = v22924;

    // 0x1410207a8: sub r15, r10
    r15 = v22932;

    // 0x1410207ab: sub r15, rdi
    r15 = v22940;

    // 0x1410207bb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v20695;

    // 0x1410207c5: add rdx, rdi
    rdx = v22968;

    // 0x1410207d9: add rdx, rax
    rdx = v22990;

    // 0x1410207dc: mov r11, rdx
    r11 = v22998;

    // 0x1410207f0: mov r9, qword ptr [rbp - 8]
    r9 = v19610;

    // 0x1410207f7: mov rdx, rax
    rdx = v23023;

    // 0x141020801: mov rax, qword ptr [rbp - 0xf0]
    rax = v20760;

    // 0x141020832: mov rcx, qword ptr [rbp - 0x28]
    rcx = v22207;

    // 0x141020836: imul rdx, rcx
    rdx = v23084;

    // 0x141020851: mov r10, qword ptr [rbp - 0x10]
    r10 = v22483;

    // 0x141020855: mov rax, r10
    rax = v23135;

    // 0x141020858: or rax, rcx
    rax = v23100;

    // 0x14102085b: mov r14, qword ptr [rbp - 0x20]
    r14 = v22295;

    // 0x14102085f: or rax, r14
    rax = v23139;

    // 0x14102086d: or r14, rcx
    r14 = v23100;

    // 0x14102087e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v20708;

    // 0x141020886: mov rsi, r14
    rsi = v23170;

    // 0x141020897: mov r8, rsi
    r8 = v23189;

    // 0x14102089e: add r8, rdx
    r8 = v23183;

    // 0x1410208ad: add rcx, rsi
    rcx = v23209;

    // 0x1410208b0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v21780;

    // 0x1410208b7: add rcx, r15
    rcx = v23227;

    // 0x1410208be: add r8, rcx
    r8 = v23237;

    // 0x1410208c1: sub rsi, rcx
    rsi = v23209;

    // 0x1410208c4: or r12, qword ptr [rbp - 0x18]
    r12 = v22750;

    // 0x1410208da: add rcx, rsi
    rcx = v23249;

    // 0x1410208dd: add rbx, rsi
    rbx = v23249;

    // 0x1410208e0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v22444;

    // 0x1410208eb: add r8, rcx
    r8 = v23292;

    // 0x1410208ee: sub rbx, rcx
    rbx = v23282;

    // 0x1410208f5: add rbx, r8
    rbx = v23296;

    // 0x1410208f8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v20145;

    // 0x141020906: mov r11, rcx
    r11 = v23324;

    // 0x141020913: mov rdx, r9
    rdx = v23021;

    // 0x141020945: or r8, qword ptr [rbp - 0x48]
    r8 = v20102;

    // 0x141020949: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v20721;

    // 0x141020950: mov rdi, qword ptr [rbp - 0x70]
    rdi = v21795;

    // 0x141020954: sub rdx, rdi
    rdx = t393;

    // 0x141020957: mov rbx, r12
    rbx = v23257;

    // 0x14102095e: or rbx, r8
    rbx = v23412;

    // 0x141020961: mov r10, r8
    r10 = v23412;

    // 0x141020964: or rbx, rsi
    rbx = v23444;

    // 0x14102096b: mov r9, rsi
    r9 = v23290;

    // 0x14102096e: imul rdx, rbx
    rdx = v23423;

    // 0x141020972: add rdx, rdi
    rdx = t394;

    // 0x141020975: mov rbx, rdi
    rbx = v23421;

    // 0x14102097c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v20734;

    // 0x141020983: sub rsi, r15
    rsi = t395;

    // 0x141020986: mov rdx, rsi
    rdx = v23500;

    // 0x141020989: imul rdx, r14
    rdx = v23508;

    // 0x14102098d: mov rdi, qword ptr [rbp - 0x138]
    rdi = v21434;

    // 0x141020994: sub rdi, r15
    rdi = t396;

    // 0x141020997: lea r8, [rdx + r15]
    r8 = t397;

    // 0x14102099b: sub rdi, rdx
    rdi = t398;

    // 0x14102099e: sub rsi, rdx
    rsi = t399;

    // 0x1410209a1: mov r15, qword ptr [rbp - 0x10]
    r15 = v22483;

    // 0x1410209a9: add r8, rdi
    r8 = v23524;

    // 0x1410209b3: sub rsi, rdi
    rsi = v23534;

    // 0x1410209bd: mov rdx, r12
    rdx = v23257;

    // 0x1410209c0: or rdx, rax
    rdx = v23148;

    // 0x1410209c7: mov r8, qword ptr [rbp - 0x78]
    r8 = v19597;

    // 0x1410209cb: imul rax, r8
    rax = v23606;

    // 0x1410209cf: mov r12, rax
    r12 = v23608;

    // 0x1410209ee: add r11, rax
    r11 = 0x6a52b6eccda354b0;

    // 0x1410209ff: add r8, rax
    r8 = 0x0;

    // 0x141020a02: mov rax, qword ptr [rbp - 0xe8]
    rax = v20786;

    // 0x141020a0c: or r10, r9
    r10 = v23451;

    // 0x141020a0f: imul r10, rax
    r10 = v23650;

    // 0x141020a17: mov rdx, qword ptr [rbp - 0x50]
    rdx = v20799;

    // 0x141020a25: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v21729;

    // 0x141020a2f: mov rax, r14
    rax = v23170;

    // 0x141020a32: mov rsi, r14
    rsi = v23170;

    // 0x141020a35: imul rax, rdx
    rax = v23699;

    // 0x141020a39: mov r14, rdx
    r14 = v23699;

    // 0x141020a3f: sub rcx, rbx
    rcx = v23374;

    // 0x141020a59: mov r13, qword ptr [rbp - 0x80]
    r13 = v20215;

    // 0x141020a5d: mov r9, r13
    r9 = v23745;

    // 0x141020a67: mov rcx, r9
    rcx = v23756;

    // 0x141020a6e: mov r10, r9
    r10 = v23756;

    // 0x141020a89: mov r9, r13
    r9 = v23745;

    // 0x141020a93: mov rcx, r9
    rcx = v23807;

    // 0x141020a96: mov r13, r9
    r13 = v23807;

    // 0x141020ac9: mov r10, r15
    r10 = v23542;

    // 0x141020ad0: sub rdi, rbx
    rdi = v23865;

    // 0x141020ad3: sub rdi, rdx
    rdi = v23875;

    // 0x141020ae0: add r15, rdi
    r15 = 0xf46540306bac413;

    // 0x141020aeb: add rdx, rax
    rdx = v23711;

    // 0x141020af5: mov rax, qword ptr [rbp - 0x30]
    rax = v21407;

    // 0x141020af9: or eax, 0xfff
    rax = t400;

    // 0x141020afe: neg eax
    rax = t401;

    // 0x141020b00: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21283;

    // 0x141020b04: add ecx, eax
    rcx = t402;

    // 0x141020b06: add ecx, 0x154a74
    rcx = t403;

    // 0x141020b0c: movabs r14, 0xd873de47160a0632
    r14 = 0xd873de47160a0632;

    // 0x141020b1a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v20812;

    // 0x141020b25: add rdi, qword ptr [rbp - 0x40]
    rdi = v21256;

    // 0x141020b29: shl rcx, 0x28
    rcx = t404;

    // 0x141020b2d: add rdi, rcx
    rdi = t405;

    // 0x141020b30: mov rdx, rsi
    rdx = v23709;

    // 0x141020b3a: mov rcx, rsi
    rcx = v23709;

    // 0x141020b41: movabs rax, 0x278c21b8e9f5f9ce
    rax = 0x278c21b8e9f5f9ce;

    // 0x141020b4b: mov rbx, rcx
    rbx = v24028;

    // 0x141020b4e: imul rcx, rax
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404567d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423cf6ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423cf6ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423cf6cc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1423cf6de: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1423cf6f3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141eb73d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eb73fa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141eb7415: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe636188d015ace5b;

    // 0x141eb742d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe636188d015ace5c;

    // 0x141eb743b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x141eb7442: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2905;

    // 0x141eb74cf: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3064;

    // 0x141eb74e7: cmp r10, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x141eb751b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t491;
    *(uint8_t*)0x7fff001fedfe = t492;
    *(uint8_t*)0x7fff001fedfd = t493;
    *(uint8_t*)0x7fff001fedfc = t494;
    *(uint8_t*)0x7fff001fedfb = t495;
    *(uint8_t*)0x7fff001fedfa = t496;
    *(uint8_t*)0x7fff001fedf9 = t497;
    *(uint64_t*)0x7fff001fedf8 = v3110;

    // 0x141eb752c: cmp r9, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x141eb756d: cmp r9, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x141eb7580: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3293;

    // 0x141eb7593: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3329;

    // 0x141eb75ae: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3349;

    // 0x141eb75e0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t500;
    *(uint8_t*)0x7fff001fed36 = t501;
    *(uint8_t*)0x7fff001fed35 = t502;
    *(uint8_t*)0x7fff001fed34 = t503;
    *(uint8_t*)0x7fff001fed33 = t504;
    *(uint8_t*)0x7fff001fed32 = t505;
    *(uint8_t*)0x7fff001fed31 = t506;
    *(uint64_t*)0x7fff001fed30 = v3399;

    // 0x141eb75f0: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3414;

    // 0x141eb75fb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3429;

    // 0x141eb7604: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t507;
    *(uint8_t*)0x7fff001fed56 = t508;
    *(uint8_t*)0x7fff001fed55 = t509;
    *(uint8_t*)0x7fff001fed54 = t510;
    *(uint8_t*)0x7fff001fed53 = t511;
    *(uint8_t*)0x7fff001fed52 = t512;
    *(uint8_t*)0x7fff001fed51 = t513;
    *(uint64_t*)0x7fff001fed50 = v3442;

    // 0x141eb7610: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3455;

    // 0x141eb761c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3468;

    // 0x141eb7628: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t514;
    *(uint8_t*)0x7fff001fee06 = t515;
    *(uint8_t*)0x7fff001fee05 = t516;
    *(uint8_t*)0x7fff001fee04 = t517;
    *(uint8_t*)0x7fff001fee03 = t518;
    *(uint8_t*)0x7fff001fee02 = t519;
    *(uint8_t*)0x7fff001fee01 = t520;
    *(uint64_t*)0x7fff001fee00 = v3481;

    // 0x141eb7634: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3494;

    // 0x141eb7643: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t521;
    *(uint8_t*)0x7fff001fed2e = t522;
    *(uint8_t*)0x7fff001fed2d = t523;
    *(uint8_t*)0x7fff001fed2c = t524;
    *(uint8_t*)0x7fff001fed2b = t525;
    *(uint8_t*)0x7fff001fed2a = t526;
    *(uint8_t*)0x7fff001fed29 = t527;
    *(uint64_t*)0x7fff001fed28 = v3507;

    // 0x141eb7652: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t528;
    *(uint8_t*)0x7fff001fed16 = t529;
    *(uint8_t*)0x7fff001fed15 = t530;
    *(uint8_t*)0x7fff001fed14 = t531;
    *(uint8_t*)0x7fff001fed13 = t532;
    *(uint8_t*)0x7fff001fed12 = t533;
    *(uint8_t*)0x7fff001fed11 = t534;
    *(uint64_t*)0x7fff001fed10 = v3520;

    // 0x141eb7661: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3533;

    // 0x141eb766d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3546;

    // 0x141eb76be: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141eb76e4: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3676;

    // 0x141eb76fa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eb7700: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3721;

    // 0x141eb7742: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eb774b: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3809;

    // 0x141eb783b: cmp rbx, rax
    *(bytes<0>*)<sym> = t535;

    // 0x141eb7842: and r9d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x141eb787e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eb7889: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4180;

    // 0x141eb78be: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t537;

    // 0x141eb78c1: and eax, 0x3ffffff
    *(bytes<0>*)<sym> = t538;

    // 0x141eb78c9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t539;
    *(uint8_t*)0x7fff001fed7e = t540;
    *(uint8_t*)0x7fff001fed7d = t541;
    *(uint8_t*)0x7fff001fed7c = t542;
    *(uint8_t*)0x7fff001fed7b = t543;
    *(uint8_t*)0x7fff001fed7a = t544;
    *(uint8_t*)0x7fff001fed79 = t545;
    *(uint64_t*)0x7fff001fed78 = v4220;

    // 0x141eb78d6: cmp eax, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x141eb78db: add r10d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x141eb78f2: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t548;

    // 0x141eb78fd: and r11d, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141eb7900: add r11d, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x141eb7917: sub qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = t92;

    // 0x141eb791d: test r15b, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141eb794f: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x141eb79d5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v4623;

    // 0x141eb7abc: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4888;

    // 0x141eb7ad1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4903;

    // 0x141eb7b0b: mov qword ptr [rcx + rdx], r13
    *(uint64_t*)0x7fff001ff008 = v4597;

    // 0x141eb7b23: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6900e3572c2a5cf3;

    // 0x141eb7b34: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5003;

    // 0x141eb7b64: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5072;

    // 0x141eb7c1c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t565;
    *(uint8_t*)0x7fff001fed9e = t566;
    *(uint8_t*)0x7fff001fed9d = t567;
    *(uint8_t*)0x7fff001fed9c = t568;
    *(uint8_t*)0x7fff001fed9b = t569;
    *(uint8_t*)0x7fff001fed9a = t570;
    *(uint8_t*)0x7fff001fed99 = t571;
    *(uint64_t*)0x7fff001fed98 = v5283;

    // 0x141eb7c62: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t572;
    *(uint8_t*)0x7fff001fed96 = t573;
    *(uint8_t*)0x7fff001fed95 = t574;
    *(uint8_t*)0x7fff001fed94 = t575;
    *(uint8_t*)0x7fff001fed93 = t576;
    *(uint8_t*)0x7fff001fed92 = t577;
    *(uint8_t*)0x7fff001fed91 = t578;
    *(uint64_t*)0x7fff001fed90 = v5363;

    // 0x141eb7c8b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5416;

    // 0x141eb7cd9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t579;
    *(uint8_t*)0x7fff001feda6 = t580;
    *(uint8_t*)0x7fff001feda5 = t581;
    *(uint8_t*)0x7fff001feda4 = t582;
    *(uint8_t*)0x7fff001feda3 = t583;
    *(uint8_t*)0x7fff001feda2 = t584;
    *(uint8_t*)0x7fff001feda1 = t585;
    *(uint64_t*)0x7fff001feda0 = v5493;

    // 0x141eb7d0c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v5557;

    // 0x141eb7d5d: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5468;

    // 0x141eb7d8e: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5724;

    // 0x141eb7dc4: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v5791;

    // 0x141eb7e2b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t593;
    *(uint8_t*)0x7fff001fedee = t594;
    *(uint8_t*)0x7fff001feded = t595;
    *(uint8_t*)0x7fff001fedec = t596;
    *(uint8_t*)0x7fff001fedeb = t597;
    *(uint8_t*)0x7fff001fedea = t598;
    *(uint8_t*)0x7fff001fede9 = t599;
    *(uint64_t*)0x7fff001fede8 = v5915;

    // 0x141eb7e64: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5974;

    // 0x141eb7ee2: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v5791;

    // 0x141eb7ee6: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v6148;

    // 0x141eb7ef2: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v6187;

    // 0x141eb7efb: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t614;
    *(uint8_t*)0x7fff001fee8e = t615;
    *(uint8_t*)0x7fff001fee8d = t616;
    *(uint8_t*)0x7fff001fee8c = t617;
    *(uint8_t*)0x7fff001fee8b = t618;
    *(uint8_t*)0x7fff001fee8a = t619;
    *(uint8_t*)0x7fff001fee89 = t620;
    *(uint64_t*)0x7fff001fee88 = v6200;

    // 0x141eb7f07: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v6213;

    // 0x141eb7f0f: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6122;

    // 0x141eb7f1f: movzx esi, sil
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x141eb7f47: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v6278;

    // 0x141eb7f56: mov qword ptr [r12 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v6297;

    // 0x141eb7f7e: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t637;
    *(uint8_t*)0x7fff001fef9e = t638;
    *(uint8_t*)0x7fff001fef9d = t639;
    *(uint8_t*)0x7fff001fef9c = t640;
    *(uint8_t*)0x7fff001fef9b = t641;
    *(uint8_t*)0x7fff001fef9a = t642;
    *(uint8_t*)0x7fff001fef99 = t643;
    *(uint64_t*)0x7fff001fef98 = v6326;

    // 0x141eb800b: mov qword ptr [r12 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v6489;

    // 0x141eb80a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6660;

    // 0x141eb80d3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6715;

    // 0x141eb80df: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t644;
    *(uint8_t*)0x7fff001feff6 = t645;
    *(uint8_t*)0x7fff001feff5 = t646;
    *(uint8_t*)0x7fff001feff4 = t647;
    *(uint8_t*)0x7fff001feff3 = t648;
    *(uint8_t*)0x7fff001feff2 = t649;
    *(uint8_t*)0x7fff001feff1 = t650;
    *(uint64_t*)0x7fff001feff0 = v6734;

    // 0x1401e3388: push r15
    *(uint8_t*)0x7fff001feff7 = t651;
    *(uint8_t*)0x7fff001feff6 = t652;
    *(uint8_t*)0x7fff001feff5 = t653;
    *(uint8_t*)0x7fff001feff4 = t654;
    *(uint8_t*)0x7fff001feff3 = t655;
    *(uint8_t*)0x7fff001feff2 = t656;
    *(uint8_t*)0x7fff001feff1 = t657;
    *(uint64_t*)0x7fff001feff0 = v6945;

    // 0x1401e338a: push r14
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v6921;

    // 0x1401e338c: push r13
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v6943;

    // 0x1401e338e: push r12
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v6919;

    // 0x1401e3390: push rsi
    *(uint8_t*)0x7fff001fefd7 = t679;
    *(uint8_t*)0x7fff001fefd6 = t680;
    *(uint8_t*)0x7fff001fefd5 = t681;
    *(uint8_t*)0x7fff001fefd4 = t682;
    *(uint8_t*)0x7fff001fefd3 = t683;
    *(uint8_t*)0x7fff001fefd2 = t684;
    *(uint8_t*)0x7fff001fefd1 = t685;
    *(uint64_t*)0x7fff001fefd0 = v6929;

    // 0x1401e3391: push rdi
    *(uint8_t*)0x7fff001fefcf = t686;
    *(uint8_t*)0x7fff001fefce = t687;
    *(uint8_t*)0x7fff001fefcd = t688;
    *(uint8_t*)0x7fff001fefcc = t689;
    *(uint8_t*)0x7fff001fefcb = t690;
    *(uint8_t*)0x7fff001fefca = t691;
    *(uint8_t*)0x7fff001fefc9 = t692;
    *(uint64_t*)0x7fff001fefc8 = v6961;

    // 0x1401e3392: push rbp
    *(uint8_t*)0x7fff001fefc7 = t693;
    *(uint8_t*)0x7fff001fefc6 = t694;
    *(uint8_t*)0x7fff001fefc5 = t695;
    *(uint8_t*)0x7fff001fefc4 = t696;
    *(uint8_t*)0x7fff001fefc3 = t697;
    *(uint8_t*)0x7fff001fefc2 = t698;
    *(uint8_t*)0x7fff001fefc1 = t699;
    *(uint64_t*)0x7fff001fefc0 = v6951;

    // 0x1401e3393: push rbx
    *(uint8_t*)0x7fff001fefbf = t700;
    *(uint8_t*)0x7fff001fefbe = t701;
    *(uint8_t*)0x7fff001fefbd = t702;
    *(uint8_t*)0x7fff001fefbc = t703;
    *(uint8_t*)0x7fff001fefbb = t704;
    *(uint8_t*)0x7fff001fefba = t705;
    *(uint8_t*)0x7fff001fefb9 = t706;
    *(uint64_t*)0x7fff001fefb8 = v6959;

    // 0x1401e33c1: test rbp, rbp
    *(bytes<0>*)<sym> = v7091;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7126;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t707;
    *(uint8_t*)0x7fff001fee76 = t708;
    *(uint8_t*)0x7fff001fee75 = t709;
    *(uint8_t*)0x7fff001fee74 = t710;
    *(uint8_t*)0x7fff001fee73 = t711;
    *(uint8_t*)0x7fff001fee72 = t712;
    *(uint8_t*)0x7fff001fee71 = t713;
    *(uint64_t*)0x7fff001fee70 = v6915;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = t714;
    *(uint8_t*)0x7fff001fee8e = t715;
    *(uint8_t*)0x7fff001fee8d = t716;
    *(uint8_t*)0x7fff001fee8c = t717;
    *(uint8_t*)0x7fff001fee8b = t718;
    *(uint8_t*)0x7fff001fee8a = t719;
    *(uint8_t*)0x7fff001fee89 = t720;
    *(uint64_t*)0x7fff001fee88 = v7156;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t721;
    *(uint8_t*)0x7fff001fee96 = t722;
    *(uint8_t*)0x7fff001fee95 = t723;
    *(uint8_t*)0x7fff001fee94 = t724;
    *(uint8_t*)0x7fff001fee93 = t725;
    *(uint8_t*)0x7fff001fee92 = t726;
    *(uint8_t*)0x7fff001fee91 = t727;
    *(uint64_t*)0x7fff001fee90 = v7162;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t728;
    *(uint8_t*)0x7fff001feece = t729;
    *(uint8_t*)0x7fff001feecd = t730;
    *(uint8_t*)0x7fff001feecc = t731;
    *(uint8_t*)0x7fff001feecb = t732;
    *(uint8_t*)0x7fff001feeca = t733;
    *(uint8_t*)0x7fff001feec9 = t734;
    *(uint64_t*)0x7fff001feec8 = v7153;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7093;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v7377;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v7391;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7425;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v7438;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t735;
    *(uint8_t*)0x7fff001fee26 = t736;
    *(uint8_t*)0x7fff001fee25 = t737;
    *(uint8_t*)0x7fff001fee24 = t738;
    *(uint8_t*)0x7fff001fee23 = t739;
    *(uint8_t*)0x7fff001fee22 = t740;
    *(uint8_t*)0x7fff001fee21 = t741;
    *(uint64_t*)0x7fff001fee20 = v7144;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v7500;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v7119;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7516;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t742;
    *(uint8_t*)0x7fff001fef3e = t743;
    *(uint8_t*)0x7fff001fef3d = t744;
    *(uint8_t*)0x7fff001fef3c = t745;
    *(uint8_t*)0x7fff001fef3b = t746;
    *(uint8_t*)0x7fff001fef3a = t747;
    *(uint8_t*)0x7fff001fef39 = t748;
    *(uint64_t*)0x7fff001fef38 = v7159;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t749;
    *(uint8_t*)0x7fff001fef46 = t750;
    *(uint8_t*)0x7fff001fef45 = t751;
    *(uint8_t*)0x7fff001fef44 = t752;
    *(uint8_t*)0x7fff001fef43 = t753;
    *(uint8_t*)0x7fff001fef42 = t754;
    *(uint8_t*)0x7fff001fef41 = t755;
    *(uint64_t*)0x7fff001fef40 = v7165;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v6947;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t756;
    *(uint8_t*)0x7fff001fef66 = t757;
    *(uint8_t*)0x7fff001fef65 = t758;
    *(uint8_t*)0x7fff001fef64 = t759;
    *(uint8_t*)0x7fff001fef63 = t760;
    *(uint8_t*)0x7fff001fef62 = t761;
    *(uint8_t*)0x7fff001fef61 = t762;
    *(uint64_t*)0x7fff001fef60 = v7147;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7097;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t763;
    *(uint8_t*)0x7fff001fef96 = t764;
    *(uint8_t*)0x7fff001fef95 = t765;
    *(uint8_t*)0x7fff001fef94 = t766;
    *(uint8_t*)0x7fff001fef93 = t767;
    *(uint8_t*)0x7fff001fef92 = t768;
    *(uint8_t*)0x7fff001fef91 = t769;
    *(uint64_t*)0x7fff001fef90 = v7513;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t770;
    *(uint8_t*)0x7fff001fef9e = t771;
    *(uint8_t*)0x7fff001fef9d = t772;
    *(uint8_t*)0x7fff001fef9c = t773;
    *(uint8_t*)0x7fff001fef9b = t774;
    *(uint8_t*)0x7fff001fef9a = t775;
    *(uint8_t*)0x7fff001fef99 = t776;
    *(uint64_t*)0x7fff001fef98 = v7150;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v6965;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046f15d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7787;

    // 0x1412ad95b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7820;

    // 0x1412ad96c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7841;

    // 0x14178db7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t756;
    *(uint8_t*)0x7fff001fee36 = t757;
    *(uint8_t*)0x7fff001fee35 = t758;
    *(uint8_t*)0x7fff001fee34 = t759;
    *(uint8_t*)0x7fff001fee33 = t760;
    *(uint8_t*)0x7fff001fee32 = t761;
    *(uint8_t*)0x7fff001fee31 = t762;
    *(uint64_t*)0x7fff001fee30 = v7147;

    // 0x14178db89: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7902;

    // 0x14178db95: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7915;

    // 0x14178db9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t777;
    *(uint8_t*)0x7fff001feda6 = t778;
    *(uint8_t*)0x7fff001feda5 = t779;
    *(uint8_t*)0x7fff001feda4 = t780;
    *(uint8_t*)0x7fff001feda3 = t781;
    *(uint8_t*)0x7fff001feda2 = t782;
    *(uint8_t*)0x7fff001feda1 = t783;
    *(uint64_t*)0x7fff001feda0 = v7928;

    // 0x14178dbcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc777814f144c9af7;

    // 0x14178dbdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc777814f144c9af8;

    // 0x14178dc08: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t784;
    *(uint8_t*)0x7fff001fee06 = t785;
    *(uint8_t*)0x7fff001fee05 = t786;
    *(uint8_t*)0x7fff001fee04 = t787;
    *(uint8_t*)0x7fff001fee03 = t788;
    *(uint8_t*)0x7fff001fee02 = t789;
    *(uint8_t*)0x7fff001fee01 = t790;
    *(uint64_t*)0x7fff001fee00 = v8017;

    // 0x14178dc1b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t791;
    *(uint8_t*)0x7fff001fecee = t792;
    *(uint8_t*)0x7fff001feced = t793;
    *(uint8_t*)0x7fff001fecec = t794;
    *(uint8_t*)0x7fff001feceb = t795;
    *(uint8_t*)0x7fff001fecea = t796;
    *(uint8_t*)0x7fff001fece9 = t797;
    *(uint64_t*)0x7fff001fece8 = v8050;

    // 0x14178dc2a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t798;
    *(uint8_t*)0x7fff001fed5e = t799;
    *(uint8_t*)0x7fff001fed5d = t800;
    *(uint8_t*)0x7fff001fed5c = t801;
    *(uint8_t*)0x7fff001fed5b = t802;
    *(uint8_t*)0x7fff001fed5a = t803;
    *(uint8_t*)0x7fff001fed59 = t804;
    *(uint64_t*)0x7fff001fed58 = v8063;

    // 0x14178dc39: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8076;

    // 0x14178dc48: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v8089;

    // 0x14178dc57: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8102;

    // 0x14178dc63: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t805;
    *(uint8_t*)0x7fff001fecde = t806;
    *(uint8_t*)0x7fff001fecdd = t807;
    *(uint8_t*)0x7fff001fecdc = t808;
    *(uint8_t*)0x7fff001fecdb = t809;
    *(uint8_t*)0x7fff001fecda = t810;
    *(uint8_t*)0x7fff001fecd9 = t811;
    *(uint64_t*)0x7fff001fecd8 = v8115;

    // 0x14178dc72: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8128;

    // 0x14178dc81: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t812;
    *(uint8_t*)0x7fff001fed56 = t813;
    *(uint8_t*)0x7fff001fed55 = t814;
    *(uint8_t*)0x7fff001fed54 = t815;
    *(uint8_t*)0x7fff001fed53 = t816;
    *(uint8_t*)0x7fff001fed52 = t817;
    *(uint8_t*)0x7fff001fed51 = t818;
    *(uint64_t*)0x7fff001fed50 = v8141;

    // 0x14178dc90: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t819;
    *(uint8_t*)0x7fff001fed7e = t820;
    *(uint8_t*)0x7fff001fed7d = t821;
    *(uint8_t*)0x7fff001fed7c = t822;
    *(uint8_t*)0x7fff001fed7b = t823;
    *(uint8_t*)0x7fff001fed7a = t824;
    *(uint8_t*)0x7fff001fed79 = t825;
    *(uint64_t*)0x7fff001fed78 = v8154;

    // 0x14178dc9f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8167;

    // 0x14178dcb3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8182;

    // 0x14178dcda: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7985;

    // 0x14178dcf6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8257;

    // 0x14178ddc7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v8479;

    // 0x14178dddb: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v8321;

    // 0x14178de01: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v8461;

    // 0x14178de18: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v8588;

    // 0x14178de60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178de67: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v8690;

    // 0x14178de86: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7989;

    // 0x14178deb4: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v8794;

    // 0x14178dec8: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed70 = v8794;

    // 0x14178deea: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v8714;

    // 0x14178defe: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v8749;

    // 0x14178df2e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178df35: cmp rax, rdx
    *(bytes<0>*)<sym> = v8961;

    // 0x14178df4f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9018;

    // 0x14178df9a: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7943;

    // 0x14178dfa4: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v7783;

    // 0x14178e057: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v9223;

    // 0x14178e080: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v9215;

    // 0x14178e091: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8707;

    // 0x14178e0f5: mov qword ptr [rcx + r8], r11
    *(uint64_t*)0x7fff001fed70 = v9486;

    // 0x14178e10d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd8a6c8eea33bdd6;

    // 0x14178e114: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9527;

    // 0x14178e122: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9544;

    // 0x14178e15c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7650394d6363f69a;

    // 0x14178e163: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9619;

    // 0x14178e289: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9867;

    // 0x14178e2ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178e2fd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10071;

    // 0x14178e382: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001fed70 = v10223;

    // 0x14178e3a5: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v9705;

    // 0x14178e3e2: mov r14d, dword ptr [rsi + r8]
    *(bytes<0>*)<sym> = t826;

    // 0x14178e423: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v10410;

    // 0x14178e4d7: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v10617;

    // 0x14178e507: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v10681;

    // 0x14178e51f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10705;

    // 0x14178e5db: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10922;

    // 0x14178e603: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t827;
    *(uint8_t*)0x7fff001fed2e = t828;
    *(uint8_t*)0x7fff001fed2d = t829;
    *(uint8_t*)0x7fff001fed2c = t830;
    *(uint8_t*)0x7fff001fed2b = t504;
    *(uint8_t*)0x7fff001fed2a = t505;
    *(uint8_t*)0x7fff001fed29 = t506;
    *(uint64_t*)0x7fff001fed28 = v10838;

    // 0x14178e63f: cmp r10, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x14178e677: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11104;

    // 0x14178e685: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t832;
    *(uint8_t*)0x7fff001fed16 = t833;
    *(uint8_t*)0x7fff001fed15 = t834;
    *(uint8_t*)0x7fff001fed14 = t835;
    *(uint8_t*)0x7fff001fed13 = t836;
    *(uint8_t*)0x7fff001fed12 = t837;
    *(uint8_t*)0x7fff001fed11 = t838;
    *(uint64_t*)0x7fff001fed10 = v11135;

    // 0x14178e7c0: or r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t839;

    // 0x14178e7ca: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v11510;

    // 0x14178e7d9: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v11541;

    // 0x14178e8c6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11803;

    // 0x14178e913: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf614b83dd3f6812f;

    // 0x14178e948: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v11955;

    // 0x14178e973: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v12029;

    // 0x14178e9a7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12098;

    // 0x14178e9ec: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12202;

    // 0x14178ea13: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v12248;

    // 0x14178ea3e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v12308;

    // 0x14178ea49: mov eax, edx
    *(bytes<0>*)<sym> = t840;

    // 0x14178ea4f: and eax, r12d
    *(bytes<0>*)<sym> = t841;

    // 0x14178ea52: add eax, eax
    *(bytes<0>*)<sym> = t842;

    // 0x14178ea54: lea r15d, [rdx + r12]
    *(bytes<0>*)<sym> = t843;

    // 0x14178ea61: sub r15d, eax
    *(bytes<0>*)<sym> = t844;

    // 0x14178ea75: and edi, eax
    *(bytes<0>*)<sym> = t845;

    // 0x14178ea7d: mov eax, ebx
    *(bytes<0>*)<sym> = t846;

    // 0x14178ea7f: and eax, r11d
    *(bytes<0>*)<sym> = t847;

    // 0x14178ea82: and r14d, r11d
    *(bytes<0>*)<sym> = t848;

    // 0x14178ea85: and r15d, r11d
    *(bytes<0>*)<sym> = t849;

    // 0x14178ea93: lea edx, [r10 + rbx]
    *(bytes<0>*)<sym> = t850;

    // 0x14178ea97: and ebx, r11d
    *(bytes<0>*)<sym> = t851;

    // 0x14178ea9d: cmp eax, r14d
    *(bytes<0>*)<sym> = t852;

    // 0x14178eaa7: cmp r15d, r14d
    *(bytes<0>*)<sym> = t853;

    // 0x14178eaae: add edx, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x14178eab4: and r13d, r11d
    *(bytes<0>*)<sym> = t855;

    // 0x14178eab7: sub edx, edi
    *(bytes<0>*)<sym> = t856;

    // 0x14178eab9: sub edx, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x14178eabc: and r11d, edx
    *(bytes<0>*)<sym> = t858;

    // 0x14178ead8: and ecx, edx
    *(bytes<0>*)<sym> = t859;

    // 0x14178eaeb: cmp ebx, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x14178eaf1: add r10d, r8d
    *(bytes<0>*)<sym> = t861;

    // 0x14178eaf4: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t862;

    // 0x14178eb05: cmp r11d, r13d
    *(bytes<0>*)<sym> = t863;

    // 0x14178eb0b: add edi, r9d
    *(bytes<0>*)<sym> = t864;

    // 0x14178eb0e: neg edi
    *(bytes<0>*)<sym> = t865;

    // 0x14178eb10: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t866;

    // 0x14178eb39: movzx eax, r14b
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x14178eb9e: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee40 = v12864;

    // 0x14178eba1: mov qword ptr [rbx + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v12854;

    // 0x14178ebd2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12912;

    // 0x14178ebdd: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v12932;

    // 0x14178ebf2: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v12852;

    // 0x14178ebf9: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v12976;

    // 0x14178ec0d: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t869;
    *(uint8_t*)0x7fff001fee76 = t870;
    *(uint8_t*)0x7fff001fee75 = t871;
    *(uint8_t*)0x7fff001fee74 = t872;
    *(uint8_t*)0x7fff001fee73 = t873;
    *(uint8_t*)0x7fff001fee72 = t874;
    *(uint8_t*)0x7fff001fee71 = t875;
    *(uint64_t*)0x7fff001fee70 = v13022;

    // 0x14178ec1c: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v10617;

    // 0x14178ec54: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v13122;

    // 0x14178ec7a: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t876;
    *(uint8_t*)0x7fff001fee8e = t877;
    *(uint8_t*)0x7fff001fee8d = t878;
    *(uint8_t*)0x7fff001fee8c = t879;
    *(uint8_t*)0x7fff001fee8b = t880;
    *(uint8_t*)0x7fff001fee8a = t881;
    *(uint8_t*)0x7fff001fee89 = t882;
    *(uint64_t*)0x7fff001fee88 = v13156;

    // 0x14178ec9f: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t883;
    *(uint8_t*)0x7fff001fee96 = t884;
    *(uint8_t*)0x7fff001fee95 = t885;
    *(uint8_t*)0x7fff001fee94 = t886;
    *(uint8_t*)0x7fff001fee93 = t887;
    *(uint8_t*)0x7fff001fee92 = t888;
    *(uint8_t*)0x7fff001fee91 = t889;
    *(uint64_t*)0x7fff001fee90 = v13196;

    // 0x14178ecb8: mov qword ptr [rbx + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v13233;

    // 0x14178ed04: mov qword ptr [rbx + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v13306;

    // 0x14178ed14: shr edx, 0x1d
    *(bytes<0>*)<sym> = t890;

    // 0x14178ed43: and ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t891;

    // 0x14178ed56: cmp rcx, rdx
    *(bytes<0>*)<sym> = t892;

    // 0x14178ede7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v13530;

    // 0x14178edf2: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v13547;

    // 0x14178ee0a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v13580;

    // 0x14178ee37: mov qword ptr [r15 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v13671;

    // 0x14178ee53: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t893;
    *(uint8_t*)0x7fff001fedfe = t894;
    *(uint8_t*)0x7fff001fedfd = t895;
    *(uint8_t*)0x7fff001fedfc = t896;
    *(uint8_t*)0x7fff001fedfb = t897;
    *(uint8_t*)0x7fff001fedfa = t898;
    *(uint8_t*)0x7fff001fedf9 = t899;
    *(uint64_t*)0x7fff001fedf8 = v13702;

    // 0x14178eea3: mov qword ptr [r15 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v13773;

    // 0x14178eed4: mov qword ptr [r15 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v13810;

    // 0x14178eef3: mov qword ptr [r15 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v13841;

    // 0x14178ef18: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t900;
    *(uint8_t*)0x7fff001fed7e = t901;
    *(uint8_t*)0x7fff001fed7d = t902;
    *(uint8_t*)0x7fff001fed7c = t903;
    *(uint8_t*)0x7fff001fed7b = t904;
    *(uint8_t*)0x7fff001fed7a = t905;
    *(uint8_t*)0x7fff001fed79 = t906;
    *(uint64_t*)0x7fff001fed78 = v13879;

    // 0x14178f019: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t907;
    *(uint8_t*)0x7fff001fef9e = t908;
    *(uint8_t*)0x7fff001fef9d = t909;
    *(uint8_t*)0x7fff001fef9c = t910;
    *(uint8_t*)0x7fff001fef9b = t911;
    *(uint8_t*)0x7fff001fef9a = t912;
    *(uint8_t*)0x7fff001fef99 = t913;
    *(uint64_t*)0x7fff001fef98 = v14144;

    // 0x14178f06e: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v14271;

    // 0x14178f0dd: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14404;

    // 0x1414a9208: push rbp
    *(uint8_t*)0x7fff001fee37 = t914;
    *(uint8_t*)0x7fff001fee36 = t915;
    *(uint8_t*)0x7fff001fee35 = t916;
    *(uint8_t*)0x7fff001fee34 = t917;
    *(uint8_t*)0x7fff001fee33 = t918;
    *(uint8_t*)0x7fff001fee32 = t919;
    *(uint8_t*)0x7fff001fee31 = t920;
    *(uint64_t*)0x7fff001fee30 = v14574;

    // 0x1414a9242: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f3de25506a9a92b;

    // 0x1414a9257: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f3de25506a9a92c;

    // 0x1414a92a8: cmp r10, r8
    *(bytes<0>*)<sym> = 0xd890d854d2355c4e;

    // 0x1414a9330: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14898;

    // 0x1414a9366: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v14953;

    // 0x1414a936d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v14689;

    // 0x1414a9375: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v14784;

    // 0x1414a9395: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v14742;

    // 0x1414a93a0: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v15057;

    // 0x1414a93b1: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v14605;

    // 0x1414a93e4: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v14603;

    // 0x1414a941b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v15206;

    // 0x1414a9548: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb6e5739558d5666;

    // 0x1414a954f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15569;

    // 0x1414a9558: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15582;

    // 0x1414a9561: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t921;
    *(uint8_t*)0x7fff001fed76 = t922;
    *(uint8_t*)0x7fff001fed75 = t923;
    *(uint8_t*)0x7fff001fed74 = t924;
    *(uint8_t*)0x7fff001fed73 = t925;
    *(uint8_t*)0x7fff001fed72 = t926;
    *(uint8_t*)0x7fff001fed71 = t927;
    *(uint64_t*)0x7fff001fed70 = v15595;

    // 0x1414a956d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t928;
    *(uint8_t*)0x7fff001fedee = t929;
    *(uint8_t*)0x7fff001feded = t930;
    *(uint8_t*)0x7fff001fedec = t931;
    *(uint8_t*)0x7fff001fedeb = t932;
    *(uint8_t*)0x7fff001fedea = t933;
    *(uint8_t*)0x7fff001fede9 = t934;
    *(uint64_t*)0x7fff001fede8 = v15608;

    // 0x1414a9579: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v15621;

    // 0x1414a9588: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t935;
    *(uint8_t*)0x7fff001fed7e = t936;
    *(uint8_t*)0x7fff001fed7d = t937;
    *(uint8_t*)0x7fff001fed7c = t938;
    *(uint8_t*)0x7fff001fed7b = t939;
    *(uint8_t*)0x7fff001fed7a = t940;
    *(uint8_t*)0x7fff001fed79 = t941;
    *(uint64_t*)0x7fff001fed78 = v15634;

    // 0x1414a9597: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v15647;

    // 0x1414a95a6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v15660;

    // 0x1414a95b5: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v15673;

    // 0x1414a95cc: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v15688;

    // 0x1414a95e1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15703;

    // 0x1414a9614: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v15760;

    // 0x1414a965e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v15849;

    // 0x1414a96a1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v15927;

    // 0x1414a96c6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15970;

    // 0x1414a96df: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v14152;

    // 0x1414a970b: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = t942;
    *(uint8_t*)0x7fff001ff026 = t943;
    *(uint8_t*)0x7fff001ff025 = t944;
    *(uint8_t*)0x7fff001ff024 = t945;
    *(uint8_t*)0x7fff001ff023 = t946;
    *(uint8_t*)0x7fff001ff022 = t947;
    *(uint8_t*)0x7fff001ff021 = t948;
    *(uint64_t*)0x7fff001ff020 = v15686;

    // 0x1414a9729: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v16087;

    // 0x1414a9741: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16111;

    // 0x1414a9774: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v16182;

    // 0x1414a982b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v16395;

    // 0x1414a9878: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x691470bafe4c965c;

    // 0x1414a9972: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v16547;

    // 0x1414a998d: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v15127;

    // 0x1414a99c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa439c34d364f812d;

    // 0x1414a9a03: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v16970;

    // 0x1414a9a44: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v17078;

    // 0x1414a9a7a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v17141;

    // 0x1414a9a92: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v17191;

    // 0x1414a9aa0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v17211;

    // 0x1414a9aaa: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v17235;

    // 0x1414a9b0c: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v16952;

    // 0x1414a9b47: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v17409;

    // 0x1414a9b56: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17438;

    // 0x1414a9b5d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v17451;

    // 0x1414a9b9d: or eax, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x1414a9b9f: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t950;

    // 0x1414a9ba6: sub r15d, eax
    *(bytes<0>*)<sym> = t951;

    // 0x1414a9bad: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t952;
    *(uint8_t*)0x7fff001fee16 = t953;
    *(uint8_t*)0x7fff001fee15 = t954;
    *(uint8_t*)0x7fff001fee14 = t955;
    *(uint8_t*)0x7fff001fee13 = t956;
    *(uint8_t*)0x7fff001fee12 = t957;
    *(uint8_t*)0x7fff001fee11 = t958;
    *(uint64_t*)0x7fff001fee10 = v17533;

    // 0x1414a9bba: and esi, edx
    *(bytes<0>*)<sym> = t959;

    // 0x1414a9bbc: and r15d, edx
    *(bytes<0>*)<sym> = t960;

    // 0x1414a9bd6: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t961;

    // 0x1414a9bda: or r10d, eax
    *(bytes<0>*)<sym> = t962;

    // 0x1414a9bdf: cmp ebx, esi
    *(bytes<0>*)<sym> = t963;

    // 0x1414a9be7: cmp r15d, esi
    *(bytes<0>*)<sym> = t964;

    // 0x1414a9bed: add r11d, edi
    *(bytes<0>*)<sym> = t965;

    // 0x1414a9bf3: and esi, edx
    *(bytes<0>*)<sym> = t966;

    // 0x1414a9bf5: sub r11d, r10d
    *(bytes<0>*)<sym> = t967;

    // 0x1414a9bf8: sub r11d, ebx
    *(bytes<0>*)<sym> = t968;

    // 0x1414a9bfb: and edx, r11d
    *(bytes<0>*)<sym> = t969;

    // 0x1414a9c09: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t970;
    *(uint8_t*)0x7fff001fedee = t971;
    *(uint8_t*)0x7fff001feded = t972;
    *(uint8_t*)0x7fff001fedec = t973;
    *(uint8_t*)0x7fff001fedeb = t974;
    *(uint8_t*)0x7fff001fedea = t975;
    *(uint8_t*)0x7fff001fede9 = t976;
    *(uint64_t*)0x7fff001fede8 = v17708;

    // 0x1414a9c11: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v17726;

    // 0x1414a9c18: or r11d, ecx
    *(bytes<0>*)<sym> = t977;

    // 0x1414a9c1d: cmp r9d, esi
    *(bytes<0>*)<sym> = t978;

    // 0x1414a9c3b: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x37;
    *(uint64_t*)0x7fff001ff008 = v17775;

    // 0x1414a9c3f: add eax, edi
    *(bytes<0>*)<sym> = t979;

    // 0x1414a9c44: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t980;

    // 0x1414a9c4d: and r9d, edi
    *(bytes<0>*)<sym> = t981;

    // 0x1414a9c50: or r9d, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x1414a9c55: cmp edx, esi
    *(bytes<0>*)<sym> = t983;

    // 0x1414a9c62: mov qword ptr [rcx], r12
    *(uint64_t*)0x7fff001fee40 = v17846;

    // 0x1414a9c69: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v17859;

    // 0x1414a9c6d: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t984;
    *(uint8_t*)0x7fff001fee76 = t985;
    *(uint8_t*)0x7fff001fee75 = t986;
    *(uint8_t*)0x7fff001fee74 = t987;
    *(uint8_t*)0x7fff001fee73 = t988;
    *(uint8_t*)0x7fff001fee72 = t989;
    *(uint8_t*)0x7fff001fee71 = t990;
    *(uint64_t*)0x7fff001fee70 = v17366;

    // 0x1414a9c75: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t991;
    *(uint8_t*)0x7fff001fee8e = t992;
    *(uint8_t*)0x7fff001fee8d = t993;
    *(uint8_t*)0x7fff001fee8c = t994;
    *(uint8_t*)0x7fff001fee8b = t995;
    *(uint8_t*)0x7fff001fee8a = t996;
    *(uint8_t*)0x7fff001fee89 = t997;
    *(uint64_t*)0x7fff001fee88 = v17883;

    // 0x1414a9c79: mov qword ptr [rcx + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v17497;

    // 0x1414a9c86: add r10d, ebx
    *(bytes<0>*)<sym> = t998;

    // 0x1414a9c89: neg r10d
    *(bytes<0>*)<sym> = t999;

    // 0x1414a9c8e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t1000;

    // 0x1414a9c98: and ecx, ebx
    *(bytes<0>*)<sym> = t1001;

    // 0x1414a9c9a: or ecx, eax
    *(bytes<0>*)<sym> = t1002;

    // 0x1414a9c9c: add ecx, r11d
    *(bytes<0>*)<sym> = t1003;

    // 0x1414a9ca3: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1004;

    // 0x1414a9ca6: add eax, r9d
    *(bytes<0>*)<sym> = t1005;

    // 0x1414a9ca9: sub eax, ecx
    *(bytes<0>*)<sym> = t1006;

    // 0x1414a9d15: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1007;
    *(uint8_t*)0x7fff001fef2e = t1008;
    *(uint8_t*)0x7fff001fef2d = t1009;
    *(uint8_t*)0x7fff001fef2c = t1010;
    *(uint8_t*)0x7fff001fef2b = t1011;
    *(uint8_t*)0x7fff001fef2a = t1012;
    *(uint8_t*)0x7fff001fef29 = t1013;
    *(uint64_t*)0x7fff001fef28 = v18104;

    // 0x1414a9d5e: mov qword ptr [r14 + 0x100], rdi
    *(uint64_t*)0x7fff001fef40 = v18133;

    // 0x1414a9df3: mov qword ptr [r14 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v18334;

    // 0x1414a9e4b: mov qword ptr [r14 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v18412;

    // 0x1414a9e6b: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v18447;

    // 0x1414a9ec3: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v18544;

    // 0x140398075: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x140398079;

    // 0x1404074a2: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x40;
    *(uint8_t*)0x7fff001fee31 = 0x74;
    *(uint64_t*)0x7fff001fee30 = 0x1404074a7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v18773;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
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

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t1014;
    *(uint8_t*)0x7fff001fee6e = t1015;
    *(uint8_t*)0x7fff001fee6d = t1016;
    *(uint8_t*)0x7fff001fee6c = t1017;
    *(uint8_t*)0x7fff001fee6b = t1018;
    *(uint8_t*)0x7fff001fee6a = t1019;
    *(uint8_t*)0x7fff001fee69 = t1020;
    *(uint64_t*)0x7fff001fee68 = v18779;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = t1021;
    *(uint8_t*)0x7fff001fee86 = t1022;
    *(uint8_t*)0x7fff001fee85 = t1023;
    *(uint8_t*)0x7fff001fee84 = t1024;
    *(uint8_t*)0x7fff001fee83 = t1025;
    *(uint8_t*)0x7fff001fee82 = t1026;
    *(uint8_t*)0x7fff001fee81 = t1027;
    *(uint64_t*)0x7fff001fee80 = v18783;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t1028;
    *(uint8_t*)0x7fff001fee8e = t1029;
    *(uint8_t*)0x7fff001fee8d = t1030;
    *(uint8_t*)0x7fff001fee8c = t1031;
    *(uint8_t*)0x7fff001fee8b = t1032;
    *(uint8_t*)0x7fff001fee8a = t1033;
    *(uint8_t*)0x7fff001fee89 = t1034;
    *(uint64_t*)0x7fff001fee88 = v18785;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v18793;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v18805;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v19059;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v19073;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v19107;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd0;
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v19120;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee18 = v18823;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v19182;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t1035;
    *(uint8_t*)0x7fff001fef26 = t1036;
    *(uint8_t*)0x7fff001fef25 = t1037;
    *(uint8_t*)0x7fff001fef24 = t1038;
    *(uint8_t*)0x7fff001fef23 = t1039;
    *(uint8_t*)0x7fff001fef22 = t1040;
    *(uint8_t*)0x7fff001fef21 = t1041;
    *(uint64_t*)0x7fff001fef20 = v18803;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef2f = 0xff;
    *(uint8_t*)0x7fff001fef2e = 0x51;
    *(uint8_t*)0x7fff001fef2d = 0xaf;
    *(uint8_t*)0x7fff001fef2c = 0xd7;
    *(uint8_t*)0x7fff001fef2b = 0xed;
    *(uint8_t*)0x7fff001fef2a = 0x55;
    *(uint8_t*)0x7fff001fef29 = 0x8c;
    *(uint64_t*)0x7fff001fef28 = v19198;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t1042;
    *(uint8_t*)0x7fff001fef36 = t1043;
    *(uint8_t*)0x7fff001fef35 = t1044;
    *(uint8_t*)0x7fff001fef34 = t1045;
    *(uint8_t*)0x7fff001fef33 = t1046;
    *(uint8_t*)0x7fff001fef32 = t1047;
    *(uint8_t*)0x7fff001fef31 = t1048;
    *(uint64_t*)0x7fff001fef30 = v18807;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v18809;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v18811;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t1049;
    *(uint8_t*)0x7fff001fef5e = t1050;
    *(uint8_t*)0x7fff001fef5d = t1051;
    *(uint8_t*)0x7fff001fef5c = t1052;
    *(uint8_t*)0x7fff001fef5b = t1053;
    *(uint8_t*)0x7fff001fef5a = t1054;
    *(uint8_t*)0x7fff001fef59 = t1055;
    *(uint64_t*)0x7fff001fef58 = v18815;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18817;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v19195;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t1056;
    *(uint8_t*)0x7fff001fef96 = t1057;
    *(uint8_t*)0x7fff001fef95 = t1058;
    *(uint8_t*)0x7fff001fef94 = t1059;
    *(uint8_t*)0x7fff001fef93 = t1060;
    *(uint8_t*)0x7fff001fef92 = t1061;
    *(uint8_t*)0x7fff001fef91 = t1062;
    *(uint64_t*)0x7fff001fef90 = v18825;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v18829;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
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

    // 0x1404074b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v19469;

    // 0x1414e5a68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v19502;

    // 0x1414e5a76: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x32;
    *(uint8_t*)0x7fff001fefd6 = 0xf1;
    *(uint8_t*)0x7fff001fefd5 = 0x3a;
    *(uint8_t*)0x7fff001fefd4 = 0x25;
    *(uint8_t*)0x7fff001fefd3 = 0x5d;
    *(uint8_t*)0x7fff001fefd2 = 0x79;
    *(uint8_t*)0x7fff001fefd1 = 0x69;
    *(uint64_t*)0x7fff001fefd0 = v19521;

    // 0x1414e5a8b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0x8c;
    *(uint8_t*)0x7fff001fefdc = 0xbd;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0xbb;
    *(uint8_t*)0x7fff001fefd9 = 0xe1;
    *(uint64_t*)0x7fff001fefd8 = v19536;

    // 0x14101fcb8: push rbp
    *(uint8_t*)0x7fff001fee27 = t1049;
    *(uint8_t*)0x7fff001fee26 = t1050;
    *(uint8_t*)0x7fff001fee25 = t1051;
    *(uint8_t*)0x7fff001fee24 = t1052;
    *(uint8_t*)0x7fff001fee23 = t1053;
    *(uint8_t*)0x7fff001fee22 = t1054;
    *(uint8_t*)0x7fff001fee21 = t1055;
    *(uint64_t*)0x7fff001fee20 = v18815;

    // 0x14101fccb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v19597;

    // 0x14101fd00: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed0f = 0x8e;
    *(uint8_t*)0x7fff001fed0e = 0xd8;
    *(uint8_t*)0x7fff001fed0d = 0xe4;
    *(uint8_t*)0x7fff001fed0c = 0xf;
    *(uint8_t*)0x7fff001fed0b = 0x4f;
    *(uint8_t*)0x7fff001fed0a = 0x90;
    *(uint8_t*)0x7fff001fed09 = 0xb5;
    *(uint64_t*)0x7fff001fed08 = v19616;

    // 0x14101fd0e: cmp rcx, 0x58
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fd2c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1fa70e3a4cd36a30;

    // 0x14101fd54: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fede0 = v19724;

    // 0x14101fd62: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fede8 = v19753;

    // 0x14101fd6d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x14101fd7e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedb0 = v19802;

    // 0x14101fd8c: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v19830;

    // 0x14101fd9a: cmp rcx, 0x68
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fdac: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed50 = v19879;

    // 0x14101fdbd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed58 = v19907;

    // 0x14101fdcb: cmp rcx, 0x70
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fddd: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed68 = v19956;

    // 0x14101fdee: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v19984;

    // 0x14101fdf2: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedc8 = v19709;

    // 0x14101fdfd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x78;

    // 0x14101fe10: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee10 = v20051;

    // 0x14101fe24: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee18 = v19610;

    // 0x14101fe28: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdc10f60bc71b2137;

    // 0x14101fe2e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fedd8 = v20102;

    // 0x14101fe3e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdc10f60bc71b2138;

    // 0x14101fe44: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee08 = v20132;

    // 0x14101fe5b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v20145;

    // 0x14101fe69: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed17 = t1063;
    *(uint8_t*)0x7fff001fed16 = t1064;
    *(uint8_t*)0x7fff001fed15 = t1065;
    *(uint8_t*)0x7fff001fed14 = t1066;
    *(uint8_t*)0x7fff001fed13 = t1067;
    *(uint8_t*)0x7fff001fed12 = t1068;
    *(uint8_t*)0x7fff001fed11 = t1069;
    *(uint64_t*)0x7fff001fed10 = v20169;

    // 0x14101fe87: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0x51;
    *(uint8_t*)0x7fff001fed1d = 0xaf;
    *(uint8_t*)0x7fff001fed1c = 0xd7;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x55;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v20202;

    // 0x14101ff13: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001feda0 = v20215;

    // 0x14101ff39: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed70 = v20274;

    // 0x14101ff8b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5b70bc688891eba4;

    // 0x14101ffcb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee00 = v20583;

    // 0x14101ffe0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x642283092a9a9fa6;

    // 0x14101fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee10 = v20641;

    // 0x141020015: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x141020026: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed27 = 0x60;
    *(uint8_t*)0x7fff001fed26 = 0x13;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0x38;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0x40;
    *(uint64_t*)0x7fff001fed20 = v20695;

    // 0x141020031: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedb8 = v20708;

    // 0x141020039: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed47 = t1070;
    *(uint8_t*)0x7fff001fed46 = t1071;
    *(uint8_t*)0x7fff001fed45 = t1072;
    *(uint8_t*)0x7fff001fed44 = t1073;
    *(uint8_t*)0x7fff001fed43 = t1074;
    *(uint8_t*)0x7fff001fed42 = t1075;
    *(uint8_t*)0x7fff001fed41 = t1076;
    *(uint64_t*)0x7fff001fed40 = v20721;

    // 0x141020044: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fed97 = t1077;
    *(uint8_t*)0x7fff001fed96 = t1078;
    *(uint8_t*)0x7fff001fed95 = t1079;
    *(uint8_t*)0x7fff001fed94 = t1080;
    *(uint8_t*)0x7fff001fed93 = t1081;
    *(uint8_t*)0x7fff001fed92 = t1082;
    *(uint8_t*)0x7fff001fed91 = t1083;
    *(uint64_t*)0x7fff001fed90 = v20734;

    // 0x141020052: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v20747;

    // 0x141020060: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v20760;

    // 0x14102006e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecdf = t1084;
    *(uint8_t*)0x7fff001fecde = t1085;
    *(uint8_t*)0x7fff001fecdd = t1086;
    *(uint8_t*)0x7fff001fecdc = t1087;
    *(uint8_t*)0x7fff001fecdb = t1088;
    *(uint8_t*)0x7fff001fecda = t1089;
    *(uint8_t*)0x7fff001fecd9 = t1090;
    *(uint64_t*)0x7fff001fecd8 = v20773;

    // 0x14102007c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20786;

    // 0x14102008a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fedd0 = v20799;

    // 0x141020095: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v20812;

    // 0x1410200a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedc7 = 0x32;
    *(uint8_t*)0x7fff001fedc6 = 0xf1;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0x25;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x79;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v20825;

    // 0x1410200af: mov qword ptr [rdx + r14], rax
    *(uint64_t*)0x7fff001fecd0 = v20838;

    // 0x141020127: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed80 = v20988;

    // 0x141020153: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001fed98 = v20565;

    // 0x141020160: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fedf0 = v21053;

    // 0x141020177: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed78 = v20621;

    // 0x1410201e0: and esi, 0x2a74eb
    *(bytes<0>*)<sym> = t1091;

    // 0x1410201f0: cmp rdx, r10
    *(bytes<0>*)<sym> = t1092;

    // 0x1410201f3: adc r15d, 0
    *(bytes<0>*)<sym> = t1093;

    // 0x1410201fa: cmp rdx, r14
    *(bytes<0>*)<sym> = t1094;

    // 0x1410201fd: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fede7 = t1095;
    *(uint8_t*)0x7fff001fede6 = t1096;
    *(uint8_t*)0x7fff001fede5 = t1097;
    *(uint8_t*)0x7fff001fede4 = t1098;
    *(uint8_t*)0x7fff001fede3 = t1099;
    *(uint8_t*)0x7fff001fede2 = t1100;
    *(uint8_t*)0x7fff001fede1 = t1101;
    *(uint64_t*)0x7fff001fede0 = v21256;

    // 0x141020201: sbb r15d, esi
    *(bytes<0>*)<sym> = t1102;

    // 0x141020207: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedef = t1103;
    *(uint8_t*)0x7fff001fedee = t1104;
    *(uint8_t*)0x7fff001feded = t1105;
    *(uint8_t*)0x7fff001fedec = t1106;
    *(uint8_t*)0x7fff001fedeb = t1107;
    *(uint8_t*)0x7fff001fedea = t1108;
    *(uint8_t*)0x7fff001fede9 = t1109;
    *(uint64_t*)0x7fff001fede8 = v21283;

    // 0x141020261: lea edx, [rsi + 0x153a75]
    *(bytes<0>*)<sym> = t1110;

    // 0x141020267: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fedf7 = t1111;
    *(uint8_t*)0x7fff001fedf6 = t1112;
    *(uint8_t*)0x7fff001fedf5 = t1113;
    *(uint8_t*)0x7fff001fedf4 = t1114;
    *(uint8_t*)0x7fff001fedf3 = t1115;
    *(uint8_t*)0x7fff001fedf2 = t1116;
    *(uint8_t*)0x7fff001fedf1 = t1117;
    *(uint64_t*)0x7fff001fedf0 = v21407;

    // 0x141020278: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecef = t1118;
    *(uint8_t*)0x7fff001fecee = t1119;
    *(uint8_t*)0x7fff001feced = t1120;
    *(uint8_t*)0x7fff001fecec = t1121;
    *(uint8_t*)0x7fff001feceb = t1122;
    *(uint8_t*)0x7fff001fecea = t1123;
    *(uint8_t*)0x7fff001fece9 = t1124;
    *(uint64_t*)0x7fff001fece8 = v21434;

    // 0x14102037e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0x9;
    *(uint8_t*)0x7fff001fed65 = 0x62;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xfb;
    *(uint8_t*)0x7fff001fed62 = 0xfa;
    *(uint8_t*)0x7fff001fed61 = 0x54;
    *(uint64_t*)0x7fff001fed60 = v21729;

    // 0x141020397: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x17;
    *(uint8_t*)0x7fff001fed4e = 0x9;
    *(uint8_t*)0x7fff001fed4d = 0x62;
    *(uint8_t*)0x7fff001fed4c = 0xd1;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0xfa;
    *(uint8_t*)0x7fff001fed49 = 0x54;
    *(uint64_t*)0x7fff001fed48 = v21746;

    // 0x1410203ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x17;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0x62;
    *(uint8_t*)0x7fff001fed54 = 0xd1;
    *(uint8_t*)0x7fff001fed53 = 0xfb;
    *(uint8_t*)0x7fff001fed52 = 0xfa;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v21763;

    // 0x1410203c0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x9;
    *(uint8_t*)0x7fff001fed6d = 0x62;
    *(uint8_t*)0x7fff001fed6c = 0xd1;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0xfa;
    *(uint8_t*)0x7fff001fed69 = 0x54;
    *(uint64_t*)0x7fff001fed68 = v21780;

    // 0x1410203d2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x17;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0x62;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xfb;
    *(uint8_t*)0x7fff001fedb2 = 0xfa;
    *(uint8_t*)0x7fff001fedb1 = 0x54;
    *(uint64_t*)0x7fff001fedb0 = v21795;

    // 0x141020409: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecd7 = t1125;
    *(uint8_t*)0x7fff001fecd6 = t1126;
    *(uint8_t*)0x7fff001fecd5 = t1127;
    *(uint8_t*)0x7fff001fecd4 = t1128;
    *(uint8_t*)0x7fff001fecd3 = t1129;
    *(uint8_t*)0x7fff001fecd2 = t1130;
    *(uint8_t*)0x7fff001fecd1 = t1131;
    *(uint64_t*)0x7fff001fecd0 = v21441;

    // 0x141020421: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2577aa7187377f20;

    // 0x14102053b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21906;

    // 0x141020549: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fedf8 = v22207;

    // 0x14102058c: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x56;
    *(uint8_t*)0x7fff001fecd6 = 0x4;
    *(uint8_t*)0x7fff001fecd5 = 0x2;
    *(uint8_t*)0x7fff001fecd4 = 0x47;
    *(uint8_t*)0x7fff001fecd3 = 0xa8;
    *(uint8_t*)0x7fff001fecd2 = 0x85;
    *(uint8_t*)0x7fff001fecd1 = 0xf1;
    *(uint64_t*)0x7fff001fecd0 = v21398;

    // 0x141020593: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee00 = v22295;

    // 0x1410205f2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fedcf = 0x15;
    *(uint8_t*)0x7fff001fedce = 0xb1;
    *(uint8_t*)0x7fff001fedcd = 0xd7;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0xd4;
    *(uint8_t*)0x7fff001fedca = 0xb3;
    *(uint8_t*)0x7fff001fedc9 = 0x88;
    *(uint64_t*)0x7fff001fedc8 = v22422;

    // 0x141020603: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22444;

    // 0x141020622: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22483;

    // 0x141020711: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee08 = v22750;

    // 0x14102075f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe8aac98d6df64fc4;

    // 0x1410207df: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fecff = 0x59;
    *(uint8_t*)0x7fff001fecfe = 0x98;
    *(uint8_t*)0x7fff001fecfd = 0x8c;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x29;
    *(uint8_t*)0x7fff001fecfa = 0xe4;
    *(uint8_t*)0x7fff001fecf9 = 0x6e;
    *(uint64_t*)0x7fff001fecf8 = v22998;

    // 0x1410207fa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed7f = 0x94;
    *(uint8_t*)0x7fff001fed7e = 0x31;
    *(uint8_t*)0x7fff001fed7d = 0xc0;
    *(uint8_t*)0x7fff001fed7c = 0xee;
    *(uint8_t*)0x7fff001fed7b = 0x78;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0xd5;
    *(uint64_t*)0x7fff001fed78 = v23023;

    // 0x141020818: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x46;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v23055;

    // 0x14102083a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x2a;
    *(uint8_t*)0x7fff001fed86 = 0xdd;
    *(uint8_t*)0x7fff001fed85 = 0xac;
    *(uint8_t*)0x7fff001fed84 = 0xcb;
    *(uint8_t*)0x7fff001fed83 = 0x44;
    *(uint8_t*)0x7fff001fed82 = 0x3d;
    *(uint8_t*)0x7fff001fed81 = 0x3a;
    *(uint64_t*)0x7fff001fed80 = v23102;

    // 0x141020866: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23155;

    // 0x1410208ff: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee3f = 0x59;
    *(uint8_t*)0x7fff001fee3e = 0x98;
    *(uint8_t*)0x7fff001fee3d = 0x8c;
    *(uint8_t*)0x7fff001fee3c = 0x61;
    *(uint8_t*)0x7fff001fee3b = 0x29;
    *(uint8_t*)0x7fff001fee3a = 0xe4;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = v23006;

    // 0x141020902: mov qword ptr [rcx + 8], rbx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v23316;

    // 0x141020919: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xf7;
    *(uint8_t*)0x7fff001fedbd = 0x68;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x6d;
    *(uint8_t*)0x7fff001fedba = 0x82;
    *(uint8_t*)0x7fff001fedb9 = 0x9d;
    *(uint64_t*)0x7fff001fedb8 = v23354;

    // 0x141020937: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x75;
    *(uint8_t*)0x7fff001fee0d = 0x13;
    *(uint8_t*)0x7fff001fee0c = 0x7;
    *(uint8_t*)0x7fff001fee0b = 0xb0;
    *(uint8_t*)0x7fff001fee0a = 0x5b;
    *(uint8_t*)0x7fff001fee09 = 0x58;
    *(uint64_t*)0x7fff001fee08 = v23383;

    // 0x14102095a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23257;

    // 0x141020967: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23453;

    // 0x141020978: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee6f = t1132;
    *(uint8_t*)0x7fff001fee6e = t1133;
    *(uint8_t*)0x7fff001fee6d = t1134;
    *(uint8_t*)0x7fff001fee6c = t1135;
    *(uint8_t*)0x7fff001fee6b = t1136;
    *(uint8_t*)0x7fff001fee6a = t1137;
    *(uint8_t*)0x7fff001fee69 = t1138;
    *(uint64_t*)0x7fff001fee68 = v23477;

    // 0x1410209ac: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed47 = t1139;
    *(uint8_t*)0x7fff001fed46 = t1140;
    *(uint8_t*)0x7fff001fed45 = t1141;
    *(uint8_t*)0x7fff001fed44 = t1142;
    *(uint8_t*)0x7fff001fed43 = t1143;
    *(uint8_t*)0x7fff001fed42 = t1144;
    *(uint8_t*)0x7fff001fed41 = t1145;
    *(uint64_t*)0x7fff001fed40 = v23548;

    // 0x1410209b6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fed97 = t1146;
    *(uint8_t*)0x7fff001fed96 = t1147;
    *(uint8_t*)0x7fff001fed95 = t1148;
    *(uint8_t*)0x7fff001fed94 = t1149;
    *(uint8_t*)0x7fff001fed93 = t1150;
    *(uint8_t*)0x7fff001fed92 = t1151;
    *(uint8_t*)0x7fff001fed91 = t1152;
    *(uint64_t*)0x7fff001fed90 = v23567;

    // 0x1410209c3: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23588;

    // 0x141020a13: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001feddf = 0xe8;
    *(uint8_t*)0x7fff001fedde = 0xf6;
    *(uint8_t*)0x7fff001feddd = 0x9d;
    *(uint8_t*)0x7fff001feddc = 0x2e;
    *(uint8_t*)0x7fff001feddb = 0x4;
    *(uint8_t*)0x7fff001fedda = 0x5;
    *(uint8_t*)0x7fff001fedd9 = 0xab;
    *(uint64_t*)0x7fff001fedd8 = v23665;

    // 0x141020a21: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23682;

    // 0x141020ae7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v23901;

    // 0x141020af1: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23922;

    // 0x141020af9: or eax, 0xfff
    *(bytes<0>*)<sym> = t1153;

    // 0x141020afe: neg eax
    *(bytes<0>*)<sym> = t1154;

    // 0x141020b04: add ecx, eax
    *(bytes<0>*)<sym> = t1155;

    // 0x141020b06: add ecx, 0x154a74
    *(bytes<0>*)<sym> = t1156;

    // 0x141020b33: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23709;
```
