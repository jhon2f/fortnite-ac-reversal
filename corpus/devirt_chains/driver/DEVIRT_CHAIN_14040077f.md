# Devirtualized pseudocode — chain driver_14040077f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040077f` |
| seed | `0xac835986470dc955` |
| insns_emulated | `4000` |
| expected_insns | `2890` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141642fc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3326 |
| raw mem_writes | 5438 |
| stmts after lifting | 8764 |
| constant-only writes before fold | 5246 |
| constant-only writes after fold  | 5246 |
| byte-stores coalesced | 590 |
| stmts killed by DCE | 4375 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x54f7cf199ceac997
   rcx = 0x7
   rdx = 0x419829c87fb6c500
   r12 = 0xcc78506c8e0925d9
   r13 = 0x0
   rsp = 0x7fff001fecf0
   rip = 0x141642fc5
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v2882 * v2792)
    t4 = (v2901 ^ v2899)
    t5 = (v2916 * v2899)
    t6 = (v2927 >> 0x3c)
    t7 = (v2936 >> 0x20)
    t8 = (v2938 >> (zext<64>(extract<7:0>(v2929)) & 0x3f))
    t9 = zext<?>(v2952)
   t10 = zext<?>(v2960)
   t11 = (v2967 ^ v2965)
   t12 = (v2969 * v2965)
   t13 = (v2980 >> 0x3c)
   t14 = (v2989 >> 0x20)
   t15 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
   t16 = zext<?>(v3005)
   t17 = zext<?>(v3013)
   t18 = zext<?>(v3031)
   t19 = concat(extract<63:8>(v3039), (extract<7:0>(v3031) ^ 0xe5))
   t20 = concat(extract<63:8>(v3039), ((extract<7:0>(v3031) ^ 0xe5) + 0x30))
   t21 = zext<?>(v3056)
   t22 = zext<?>(v3074)
   t23 = concat(extract<63:8>(v3032), (extract<7:0>(v3031) ^ 0xad))
   t24 = concat(extract<63:8>(v3032), ((extract<7:0>(v3031) ^ 0xad) + 0x72))
   t25 = zext<?>(v3097)
   t26 = zext<?>(v3107)
   t27 = zext<?>(v3110)
   t28 = zext<?>(v3118)
   t29 = zext<?>(v3137)
   t30 = concat(extract<63:8>(v3138), 0x1)
   t31 = (v3153 * v3119)
   t32 = (v3269 - v3219)
   t33 = (v3271 + v3262)
   t34 = (v3287 + v3279)
   t35 = (v3359 - v3219)
   t36 = (v3422 - v3415)
   t37 = (v3432 + v3424)
   t38 = (v3415 + v3219)
   t39 = (v3361 - v3501)
   t40 = (v3516 + v3508)
   t41 = (v3501 + v3219)
   t42 = (v3757 * v2792)
   t43 = zext<?>(v3763)
   t44 = zext<?>(v3766)
   t45 = (v3803 >> 0x19)
   t46 = concat(0x0, (((~(v3821) & ~(v3825)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3829)
   t48 = (v3832 << 0x19)
   t49 = (v3767 | v3842)
   t50 = zext<?>(v3856)
   t51 = (v3871 >> 0x32)
   t52 = zext<?>(v3880)
   t53 = concat(0x0, (((~(v3909) & ~(v3913)) == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3933)
   t56 = zext<?>(v3941)
   t57 = zext<?>(v3949)
   t58 = (v3950 << 0x32)
   t59 = (v3849 & v3965)
   t60 = (v3967 - v3974)
   t61 = (v3976 + v3958)
   t62 = zext<?>(v4102)
   t63 = zext<?>(v4105)
   t64 = concat(0x0, (((~(v4153) & ~(v4157)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4161)
   t66 = zext<?>(v4178)
   t67 = (v4170 << 0x19)
   t68 = (v4106 | v4186)
   t69 = zext<?>(v4209)
   t70 = concat(0x0, (((~(v4227) & ~(v4231)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4251)
   t73 = zext<?>(v4259)
   t74 = zext<?>(v4267)
   t75 = (v4193 & v3965)
   t76 = (v4268 << 0x32)
   t77 = (v4276 - v4085)
   t78 = (v4290 + v4283)
   t79 = zext<?>(v4349)
   t80 = zext<?>(v4357)
   t81 = zext<?>(v4365)
   t82 = zext<?>(v4397)
   t83 = zext<?>(v4407)
   t84 = zext<?>(v4468)
   t85 = zext<?>(v4492)
   t86 = zext<?>(v4500)
   t87 = zext<?>(v4508)
   t88 = zext<?>(v4527)
   t89 = concat(extract<63:8>(v4408), 0x0)
   t90 = concat(extract<63:8>(v4469), 0x0)
   t91 = concat(extract<63:8>(v4493), 0x1)
   t92 = concat(extract<63:8>(v4528), extract<7:0>(v4527))
   t93 = zext<?>(v4665)
   t94 = zext<?>(v4668)
   t95 = zext<?>(v4676)
   t96 = zext<?>(v4684)
   t97 = (v4748 ^ v4744)
   t98 = (v4750 * v4744)
   t99 = (v4761 >> 0x3c)
  t100 = (v4770 >> 0x20)
  t101 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
  t102 = (v4788 ^ v4786)
  t103 = (v4792 * v4786)
  t104 = (v4803 >> 0x3c)
  t105 = (v4812 >> 0x20)
  t106 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
  t107 = (v4828 ^ v4757)
  t108 = (v4830 * v4744)
  t109 = (v4821 ^ v4799)
  t110 = (v4841 * v4786)
  t111 = (v4848 ^ v4837)
  t112 = (v4859 ^ v4852)
  t113 = (v4872 ^ v4868)
  t114 = (v4874 * v4868)
  t115 = (v4885 >> 0x3c)
  t116 = (v4894 >> 0x20)
  t117 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
  t118 = (v4903 ^ v4881)
  t119 = (v4910 * v4868)
  t120 = (v4917 ^ v4837)
  t121 = (v4928 ^ v4921)
  t122 = (v4930 | v4861)
  t123 = concat(0x0, ((v4959 == 1) ? 0x1 : 0x0))
  t124 = (v4976 ^ v4974)
  t125 = (v4978 * v4974)
  t126 = (v4989 >> 0x3c)
  t127 = (v4998 >> 0x20)
  t128 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
  t129 = (v5007 ^ v4985)
  t130 = (v5021 * v4974)
  t131 = (v5028 ^ v4837)
  t132 = (v5039 ^ v5032)
  t133 = concat(0x0, ((v5053 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5068)
  t135 = (v4736 * v5069)
  t136 = (v5076 + v4939)
  t137 = (v5096 * v3234)
  t138 = (v5137 * v5069)
  t139 = (v5145 + v4939)
  t140 = (v6461 ^ v6459)
  t141 = (v6463 * v6459)
  t142 = (v6474 >> 0x3c)
  t143 = (v6483 >> 0x20)
  t144 = (v6487 >> (zext<64>(extract<7:0>(v6476)) & 0x3f))
  t145 = (v6494 ^ v6485)
  t146 = (v6511 * v6459)
  t147 = (v6518 ^ v4837)
  t148 = (v6568 - v5955)
  t149 = (v6602 + v6594)
  t150 = (v7152 & v7148)
  t151 = (v7161 | v7154)
  t152 = (v7170 * v7163)
  t153 = (v7176 * v7163)
  t154 = (v7178 + v7150)
  t155 = (v7220 - v7222)
  t156 = (v7234 + v7226)
  t157 = (v7172 + v7222)
  t158 = (v7178 - v7222)
  t159 = (v7268 + v7252)
  t160 = (v7291 + v7283)
  t161 = (v7301 * v7150)
  t162 = (v7303 + v7252)
  t163 = zext<?>(v7376)
  t164 = (v7384 + v7345)
  t165 = zext<?>(v7394)
  t166 = zext<?>(v7421)
  t167 = zext<?>(v7429)
  t168 = zext<?>(v7456)
  t169 = zext<?>(v7500)
  t170 = zext<?>(v7508)
  t171 = (v7511 * v7509)
  t172 = (v7517 * v7509)
  t173 = (v7513 - v7523)
  t174 = (v7537 * v7523)
  t175 = (v7519 - v7523)
  t176 = (v8098 * v3119)
  t177 = (v8104 | v4954)
  t178 = concat(extract<63:8>(v8106), ((v8111 == 0) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v8106), (((v8111 == 0) ? 0x1 : 0x0) | 0x1))
  t180 = zext<?>(v8123)
  t181 = (v8126 * v3159)
  t182 = (v8133 + v8100)
  t183 = concat(extract<63:8>(v8212), 0x1)
  t184 = (v8347 - v8325)
  t185 = (v8365 + v8357)
  t186 = (v8610 * v8608)
  t187 = (v8962 - v9003)
  t188 = (v9893 ^ v9891)
  t189 = (v9895 * v9891)
  t190 = (v9906 >> 0x3c)
  t191 = (v9915 >> 0x20)
  t192 = (v9917 >> (zext<64>(extract<7:0>(v9908)) & 0x3f))
  t193 = (v9924 ^ v9902)
  t194 = (v9940 ^ v9938)
  t195 = (v9942 * v9938)
  t196 = (v9953 >> 0x3c)
  t197 = (v9962 >> 0x20)
  t198 = (v9964 >> (zext<64>(extract<7:0>(v9955)) & 0x3f))
  t199 = (v9931 * v9891)
  t200 = (v9971 ^ v9949)
  t201 = (v9982 * v9938)
  t202 = (v9989 ^ v9978)
  t203 = (v10002 ^ v10000)
  t204 = (v10004 * v10000)
  t205 = (v10015 >> 0x3c)
  t206 = (v10024 >> 0x20)
  t207 = (v10026 >> (zext<64>(extract<7:0>(v10017)) & 0x3f))
  t208 = (v10040 + v9993)
  t209 = (v10033 ^ v10011)
  t210 = (v10050 * v10000)
  t211 = (v10057 ^ v9978)
  t212 = (v10068 ^ v10061)
  t213 = (v10079 ^ v10077)
  t214 = (v10092 * v10077)
  t215 = (v10103 >> 0x3c)
  t216 = (v10112 >> 0x20)
  t217 = (v10114 >> (zext<64>(extract<7:0>(v10105)) & 0x3f))
  t218 = (v10121 ^ v10099)
  t219 = (v10128 * v10077)
  t220 = (v10135 ^ v9978)
  t221 = (v10146 ^ v10139)
  t222 = (v10148 | v10070)
  t223 = concat(0x0, ((v10167 == 1) ? 0x1 : 0x0))
  t224 = (v10173 ^ v10171)
  t225 = (v10175 * v10171)
  t226 = (v10186 >> 0x3c)
  t227 = (v10195 >> 0x20)
  t228 = (v10197 >> (zext<64>(extract<7:0>(v10188)) & 0x3f))
  t229 = (v10204 ^ v10182)
  t230 = (v10211 * v10171)
  t231 = (v10218 ^ v9978)
  t232 = concat(0x0, ((v10244 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v10248)
  t234 = (v10249 * v10042)
  t235 = (v10504 - v10256)
  t236 = (v10506 + 0x27638)
  t237 = (v10732 + v10256)
  t238 = (v10256 + v10522)
  t239 = (v10761 - v10753)
  t240 = (v10771 + v10763)
  t241 = (v10785 ^ v10781)
  t242 = (v10787 * v10781)
  t243 = (v10798 >> 0x3c)
  t244 = (v10807 >> 0x20)
  t245 = (v10809 >> (zext<64>(extract<7:0>(v10800)) & 0x3f))
  t246 = (v10825 ^ v10823)
  t247 = (v10829 * v10823)
  t248 = (v10840 >> 0x3c)
  t249 = (v10849 >> 0x20)
  t250 = (v10851 >> (zext<64>(extract<7:0>(v10842)) & 0x3f))
  t251 = (v10816 ^ v10794)
  t252 = (v10865 * v10781)
  t253 = (v10858 ^ v10836)
  t254 = (v10876 * v10823)
  t255 = (v10883 ^ v10872)
  t256 = (v10894 ^ v10887)
  t257 = (v10918 ^ v10916)
  t258 = (v10920 * v10916)
  t259 = (v10931 >> 0x3c)
  t260 = (v10940 >> 0x20)
  t261 = (v10942 >> (zext<64>(extract<7:0>(v10933)) & 0x3f))
  t262 = (v10949 ^ v10927)
  t263 = (v10956 * v10916)
  t264 = (v10963 ^ v10872)
  t265 = (v10974 ^ v10967)
  t266 = concat(extract<63:8>(v10783), 0x0)
  t267 = zext<?>(v11011)
  t268 = concat(extract<63:8>(v11012), 0x0)
  t269 = (v11029 - v11021)
  t270 = (v11056 | v10976)
  t271 = concat(extract<63:8>(v10903), ((v11063 == 1) ? 0x1 : 0x0))
  t272 = (v11071 ^ v11067)
  t273 = (v11073 * v11067)
  t274 = (v11084 >> 0x3c)
  t275 = (v11093 >> 0x20)
  t276 = (v11095 >> (zext<64>(extract<7:0>(v11086)) & 0x3f))
  t277 = (v11102 ^ v11080)
  t278 = (v11109 * v11067)
  t279 = concat(extract<63:8>(v10903), 0x0)
  t280 = (v11116 ^ v10872)
  t281 = (v11134 ^ v11127)
  t282 = concat(0x0, ((v11148 == 1) ? 0x1 : 0x0))
  t283 = (v11165 ^ v11163)
  t284 = (v11167 * v11163)
  t285 = (v11178 >> 0x3c)
  t286 = (v11187 >> 0x20)
  t287 = (v11189 >> (zext<64>(extract<7:0>(v11180)) & 0x3f))
  t288 = (v11196 ^ v11174)
  t289 = (v11212 * v11163)
  t290 = (v11219 ^ v10872)
  t291 = (v11223 - v11021)
  t292 = (v11246 + v11238)
  t293 = (v11315 - v11021)
  t294 = (v11679 - v11021)
  t295 = (v11718 + v11710)
  t296 = (v10522 + v10734)
  t297 = (v11760 + v11752)
  t298 = (v11806 - v11808)
  t299 = (v11810 - v11799)
  t300 = (v11826 + v11818)
  t301 = (v12016 - v12018)
  t302 = (v12042 | v10976)
  t303 = (v12044 | v10896)
  t304 = concat(0x86f5b8fb409850, ((v12084 == 0) ? 0x1 : 0x0))
  t305 = concat(0x86f5b8fb409850, (((v12084 == 0) ? 0x1 : 0x0) | 0x1))
  t306 = concat(0x86f5b8fb409850, ((((v12084 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f))
  t307 = (v12148 - v9474)
  t308 = (v12185 + v12139)
  t309 = (v12201 + v12193)
  t310 = (v12255 ^ v9489)
  t311 = (v12287 - v12280)
  t312 = (v12314 - v12280)
  t313 = (v12337 + v12329)
  t314 = zext<?>(v12489)
  t315 = (v12492 * (v8962 - v12051))
  t316 = (v12499 + v9515)
  t317 = (v12554 - v12280)
  t318 = (v12720 + v10734)
  t319 = (v12775 + v11774)
  t320 = zext<?>(v13675)
  t321 = zext<?>(v13752)
  t322 = zext<?>(v13905)
  t323 = zext<?>(v14134)
  t324 = zext<?>(v14173)
  t325 = zext<?>(v14250)
  t326 = zext<?>(v14289)
  t327 = zext<?>(v14366)
  t328 = zext<?>(v14405)
  t329 = zext<?>(v14444)
  t330 = concat(extract<63:8>(v12831), 0x1)
  t331 = (v14794 ^ v14792)
  t332 = (v14982 ^ v14622)
  t333 = (v15189 ^ v14622)
  t334 = (v15396 ^ v14622)
  t335 = (v15603 ^ v14622)
  t336 = (v15810 ^ v14622)
  t337 = (v16017 ^ v14622)
  t338 = (v16224 ^ v14622)
  t339 = (v16431 ^ v14622)
  t340 = (v16638 ^ v14622)
  t341 = (v16845 ^ v14622)
  t342 = (v17052 ^ v14622)
  t343 = (v17259 ^ v14622)
  t344 = (v17466 ^ v14622)
  t345 = (v17673 ^ v14622)
  t346 = (v17880 ^ v14622)
  t347 = (v18087 ^ v14622)
  t348 = (v18294 ^ v14622)
  t349 = (v18501 ^ v14622)
  t350 = (v18686 ^ v18674)
  t351 = zext<?>(v18953)
  t352 = zext<?>(v19074)
  t353 = zext<?>(v19105)
  t354 = zext<?>(v19286)
  t355 = zext<?>(v19467)
  t356 = zext<?>(v19588)
  t357 = (v20605 - v20599)
  t358 = concat(extract<63:8>(v20208), 0x0)
  t359 = zext<?>(v20856)
  t360 = zext<?>(v20874)
  t361 = zext<?>(v20897)
  t362 = zext<?>(v20909)
  t363 = zext<?>(v20917)
  t364 = zext<?>(v20936)
  t365 = concat(extract<63:8>(v20937), 0x0)
  t366 = (v20952 * v20918)
  t367 = (v20954 + v19841)
  t368 = (v21068 - v21018)
  t369 = (v21070 + v21061)
  t370 = (v21086 + v21078)
  t371 = (v21158 - v21018)
  t372 = (v21168 - v21154)
  t373 = (v21154 + v21018)
  t374 = (v21221 - v21214)
  t375 = (v21231 + v21223)
  t376 = (v21214 + v21018)
  t377 = (v21245 + v21241)
  t378 = (v21160 - v21300)
  t379 = (v21315 + v21307)
  t380 = (v21300 + v21018)
  t381 = (v21340 + v21325)
  t382 = zext<?>(v22095)
  t383 = zext<?>(v22103)
  t384 = zext<?>(v22110)
  t385 = zext<?>(v22119)
  t386 = zext<?>(v22136)
  t387 = zext<?>(v22144)
  t388 = zext<?>(v22152)
  t389 = zext<?>(v22184)
  t390 = zext<?>(v22192)
  t391 = zext<?>(v22195)
  t392 = zext<?>(v22205)
  t393 = concat(0x0, (((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0))
  t394 = concat(0x0, (((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v22247)
  t396 = zext<?>(v22258)
  t397 = zext<?>(v22266)
  t398 = zext<?>(v22275)
  t399 = zext<?>(v22284)
  t400 = zext<?>(v22292)
  t401 = zext<?>(v22300)
  t402 = zext<?>(v22319)
  t403 = zext<?>(v22327)
  t404 = concat(extract<63:8>(v22196), (((~(v22337) & ~(v22341)) == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v22345)
  t406 = concat(extract<63:8>(v22346), ((v22359 == 1) ? 0x1 : 0x0))
  t407 = concat(0x0, ((((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0) & ((v22359 == 1) ? 0x1 : 0x0)))
  t408 = concat(0x0, (((((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0) & ((v22359 == 1) ? 0x1 : 0x0)) | (((~(v22337) & ~(v22341)) == 1) ? 0x1 : 0x0)))
  t409 = concat(extract<63:8>(v22259), (((~(v22379) & ~(v22383)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v22387)
  t411 = zext<?>(v22396)
  t412 = concat(extract<63:8>(v22285), ((v22410 == 1) ? 0x1 : 0x0))
  t413 = concat(0x0, ((((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0) & ((v22410 == 1) ? 0x1 : 0x0)))
  t414 = concat(0x0, (((((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0) & ((v22410 == 1) ? 0x1 : 0x0)) | (((~(v22379) & ~(v22383)) == 1) ? 0x1 : 0x0)))
  t415 = concat(0x0, ((((((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0) & ((v22410 == 1) ? 0x1 : 0x0)) | (((~(v22379) & ~(v22383)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22327)))
  t416 = concat(extract<63:8>(v22320), (extract<7:0>(v22319) + 0x8))
  t417 = concat(extract<63:8>(v22320), ((extract<7:0>(v22319) + 0x8) + (((((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0) & ((v22359 == 1) ? 0x1 : 0x0)) | (((~(v22337) & ~(v22341)) == 1) ? 0x1 : 0x0))))
  t418 = concat(extract<63:8>(v22320), (((extract<7:0>(v22319) + 0x8) + (((((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0) & ((v22359 == 1) ? 0x1 : 0x0)) | (((~(v22337) & ~(v22341)) == 1) ? 0x1 : 0x0))) - ((((((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0) & ((v22410 == 1) ? 0x1 : 0x0)) | (((~(v22379) & ~(v22383)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22327))))
  t419 = zext<?>(v22461)
  t420 = zext<?>(v22464)
  t421 = zext<?>(v22472)
  t422 = zext<?>(v22480)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2792)
  t508 = extract<55:48>(v2792)
  t509 = extract<47:40>(v2792)
  t510 = extract<39:32>(v2792)
  t511 = extract<31:24>(v2792)
  t512 = extract<23:16>(v2792)
  t513 = extract<15:8>(v2792)
  t514 = extract<63:56>(v2884)
  t515 = extract<55:48>(v2884)
  t516 = extract<47:40>(v2884)
  t517 = extract<39:32>(v2884)
  t518 = extract<31:24>(v2884)
  t519 = extract<23:16>(v2884)
  t520 = extract<15:8>(v2884)
  t521 = (extract<31:0>(v2923) ^ extract<31:0>(v2945))
  t522 = (0xeacd949b * v2952)
  t523 = (extract<31:0>(v2976) ^ extract<31:0>(v2998))
  t524 = (0x1a6545cb * v3005)
  t525 = extract<63:56>(v3018)
  t526 = extract<55:48>(v3018)
  t527 = extract<47:40>(v3018)
  t528 = extract<39:32>(v3018)
  t529 = extract<31:24>(v3018)
  t530 = extract<23:16>(v3018)
  t531 = extract<15:8>(v3018)
  t532 = (v3013 ^ v2960)
  t533 = (extract<31:0>(v3018) * 0x5f593aad)
  t534 = extract<63:56>(v3057)
  t535 = extract<55:48>(v3057)
  t536 = extract<47:40>(v3057)
  t537 = extract<39:32>(v3057)
  t538 = extract<31:24>(v3056)
  t539 = extract<23:16>(v3056)
  t540 = extract<15:8>(v3056)
  t541 = (v3056 << (zext<32>(((extract<7:0>(v3031) ^ 0xe5) + 0x30)) & 0x1f))
  t542 = (v3074 ^ v3056)
  t543 = extract<31:0>(v3089)
  t544 = (v3097 >> (zext<32>(((extract<7:0>(v3031) ^ 0xad) + 0x72)) & 0x1f))
  t545 = (v3110 ^ v3097)
  t546 = extract<63:56>(v3119)
  t547 = extract<55:48>(v3119)
  t548 = extract<47:40>(v3119)
  t549 = extract<39:32>(v3119)
  t550 = extract<31:24>(v3118)
  t551 = extract<23:16>(v3118)
  t552 = extract<15:8>(v3118)
  t553 = extract<31:0>(v2876)
  t554 = extract<63:56>(v3159)
  t555 = extract<55:48>(v3159)
  t556 = extract<47:40>(v3159)
  t557 = extract<39:32>(v3159)
  t558 = extract<31:24>(v3159)
  t559 = extract<23:16>(v3159)
  t560 = extract<15:8>(v3159)
  t561 = extract<63:56>(v3221)
  t562 = extract<55:48>(v3221)
  t563 = extract<47:40>(v3221)
  t564 = extract<39:32>(v3221)
  t565 = extract<31:24>(v3221)
  t566 = extract<23:16>(v3221)
  t567 = extract<15:8>(v3221)
  t568 = extract<63:56>(v3234)
  t569 = extract<55:48>(v3234)
  t570 = extract<47:40>(v3234)
  t571 = extract<39:32>(v3234)
  t572 = extract<31:24>(v3234)
  t573 = extract<23:16>(v3234)
  t574 = extract<15:8>(v3234)
  t575 = extract<63:56>(v3219)
  t576 = extract<55:48>(v3219)
  t577 = extract<47:40>(v3219)
  t578 = extract<39:32>(v3219)
  t579 = extract<31:24>(v3219)
  t580 = extract<23:16>(v3219)
  t581 = extract<15:8>(v3219)
  t582 = extract<31:0>(v3759)
  t583 = (v3763 & 0x1ffffff)
  t584 = -(v3766)
  t585 = extract<31:0>((v3827 + v3805))
  t586 = (v3829 & 0x1ffffff)
  t587 = extract<31:0>(v3873)
  t588 = -(v3856)
  t589 = (extract<31:0>(v3931) & extract<31:0>(v3827))
  t590 = (v3933 | extract<31:0>(v3915))
  t591 = (v3941 + v3880)
  t592 = (v4102 & 0x1ffffff)
  t593 = -(v4105)
  t594 = (extract<31:0>(v3805) + extract<31:0>(v4159))
  t595 = (0x1ffffff & v4161)
  t596 = -(v4178)
  t597 = (v4161 & 0x1ffffff)
  t598 = (extract<31:0>(v4249) & extract<31:0>(v4159))
  t599 = (v4251 | extract<31:0>(v4233))
  t600 = (v4259 + v4209)
  t601 = (v3056 & 0xfff)
  t602 = (v3056 >> 0xc)
  t603 = (v4397 & 0xfff)
  t604 = (0xfff & v4397)
  t605 = (v4397 << 0xc)
  t606 = (v4500 | v4365)
  t607 = (v3056 >> 0x18)
  t608 = extract<7:0>(v4527)
  t609 = zext<?>(v4664)
  t610 = (v4665 << 0x18)
  t611 = (v4508 & 0xffffff)
  t612 = (v4676 | v4668)
  t613 = extract<63:56>(v4954)
  t614 = extract<55:48>(v4954)
  t615 = extract<47:40>(v4954)
  t616 = extract<39:32>(v4954)
  t617 = extract<31:24>(v4954)
  t618 = extract<23:16>(v4954)
  t619 = extract<15:8>(v4954)
  t620 = extract<31:24>(v4684)
  t621 = extract<23:16>(v4684)
  t622 = extract<15:8>(v4684)
  t623 = extract<63:56>(v5048)
  t624 = extract<55:48>(v5048)
  t625 = extract<47:40>(v5048)
  t626 = extract<39:32>(v5048)
  t627 = extract<31:24>(v5048)
  t628 = extract<23:16>(v5048)
  t629 = extract<15:8>(v5048)
  t630 = (extract<31:0>(v5066) & extract<31:0>(v4972))
  t631 = extract<63:56>(v5103)
  t632 = extract<55:48>(v5103)
  t633 = extract<47:40>(v5103)
  t634 = extract<39:32>(v5103)
  t635 = extract<31:24>(v5103)
  t636 = extract<23:16>(v5103)
  t637 = extract<15:8>(v5103)
  t638 = extract<63:56>(v6522)
  t639 = extract<55:48>(v6522)
  t640 = extract<47:40>(v6522)
  t641 = extract<39:32>(v6522)
  t642 = extract<31:24>(v6522)
  t643 = extract<23:16>(v6522)
  t644 = extract<15:8>(v6522)
  t645 = (v3056 << 0xf)
  t646 = (v7376 ^ v3056)
  t647 = (v7394 >> 0x1)
  t648 = (v7421 ^ v7394)
  t649 = (v7429 << 0x13)
  t650 = extract<63:56>(v7481)
  t651 = extract<55:48>(v7481)
  t652 = extract<47:40>(v7481)
  t653 = extract<39:32>(v7481)
  t654 = extract<31:24>(v7481)
  t655 = extract<23:16>(v7481)
  t656 = extract<15:8>(v7481)
  t657 = (v7456 ^ v7429)
  t658 = ~(v7500)
  t659 = (((v8111 == 0) ? 0x1 : 0x0) | 0x1)
  t660 = zext<?>(v8122)
  t661 = extract<63:56>(v8212)
  t662 = extract<55:48>(v8212)
  t663 = extract<47:40>(v8212)
  t664 = extract<39:32>(v8212)
  t665 = extract<31:24>(v8212)
  t666 = extract<23:16>(v8212)
  t667 = extract<15:8>(v8212)
  t668 = extract<63:56>(v7599)
  t669 = extract<55:48>(v7599)
  t670 = extract<47:40>(v7599)
  t671 = extract<39:32>(v7599)
  t672 = extract<31:24>(v7599)
  t673 = extract<23:16>(v7599)
  t674 = extract<15:8>(v7599)
  t675 = extract<63:56>(v8137)
  t676 = extract<55:48>(v8137)
  t677 = extract<47:40>(v8137)
  t678 = extract<39:32>(v8137)
  t679 = extract<31:24>(v8137)
  t680 = extract<23:16>(v8137)
  t681 = extract<15:8>(v8137)
  t682 = extract<63:56>(v8554)
  t683 = extract<55:48>(v8554)
  t684 = extract<47:40>(v8554)
  t685 = extract<39:32>(v8554)
  t686 = extract<31:24>(v8554)
  t687 = extract<23:16>(v8554)
  t688 = extract<15:8>(v8554)
  t689 = extract<63:56>(v8589)
  t690 = extract<55:48>(v8589)
  t691 = extract<47:40>(v8589)
  t692 = extract<39:32>(v8589)
  t693 = extract<31:24>(v8589)
  t694 = extract<23:16>(v8589)
  t695 = extract<15:8>(v8589)
  t696 = extract<63:56>(v8620)
  t697 = extract<55:48>(v8620)
  t698 = extract<47:40>(v8620)
  t699 = extract<39:32>(v8620)
  t700 = extract<31:24>(v8620)
  t701 = extract<23:16>(v8620)
  t702 = extract<15:8>(v8620)
  t703 = extract<63:56>(v8935)
  t704 = extract<55:48>(v8935)
  t705 = extract<47:40>(v8935)
  t706 = extract<39:32>(v8935)
  t707 = extract<31:24>(v8935)
  t708 = extract<23:16>(v8935)
  t709 = extract<15:8>(v8935)
  t710 = extract<63:56>(v8962)
  t711 = extract<55:48>(v8962)
  t712 = extract<47:40>(v8962)
  t713 = extract<39:32>(v8962)
  t714 = extract<31:24>(v8962)
  t715 = extract<23:16>(v8962)
  t716 = extract<15:8>(v8962)
  t717 = extract<63:56>(v9435)
  t718 = extract<55:48>(v9435)
  t719 = extract<47:40>(v9435)
  t720 = extract<39:32>(v9435)
  t721 = extract<31:24>(v9435)
  t722 = extract<23:16>(v9435)
  t723 = extract<15:8>(v9435)
  t724 = extract<63:56>(v9448)
  t725 = extract<55:48>(v9448)
  t726 = extract<47:40>(v9448)
  t727 = extract<39:32>(v9448)
  t728 = extract<31:24>(v9448)
  t729 = extract<23:16>(v9448)
  t730 = extract<15:8>(v9448)
  t731 = extract<63:56>(v9476)
  t732 = extract<55:48>(v9476)
  t733 = extract<47:40>(v9476)
  t734 = extract<39:32>(v9476)
  t735 = extract<31:24>(v9476)
  t736 = extract<23:16>(v9476)
  t737 = extract<15:8>(v9476)
  t738 = extract<63:56>(v9489)
  t739 = extract<55:48>(v9489)
  t740 = extract<47:40>(v9489)
  t741 = extract<39:32>(v9489)
  t742 = extract<31:24>(v9489)
  t743 = extract<23:16>(v9489)
  t744 = extract<15:8>(v9489)
  t745 = extract<63:56>(v9502)
  t746 = extract<55:48>(v9502)
  t747 = extract<47:40>(v9502)
  t748 = extract<39:32>(v9502)
  t749 = extract<31:24>(v9502)
  t750 = extract<23:16>(v9502)
  t751 = extract<15:8>(v9502)
  t752 = extract<63:56>(v9474)
  t753 = extract<55:48>(v9474)
  t754 = extract<47:40>(v9474)
  t755 = extract<39:32>(v9474)
  t756 = extract<31:24>(v9474)
  t757 = extract<23:16>(v9474)
  t758 = extract<15:8>(v9474)
  t759 = (v10222 - v10229)
  t760 = (extract<31:0>(v10246) & extract<31:0>(v10169))
  t761 = extract<63:56>(v10734)
  t762 = extract<55:48>(v10734)
  t763 = extract<47:40>(v10734)
  t764 = extract<39:32>(v10734)
  t765 = extract<31:24>(v10734)
  t766 = extract<23:16>(v10734)
  t767 = extract<15:8>(v10734)
  t768 = extract<63:56>(v10896)
  t769 = extract<55:48>(v10896)
  t770 = extract<47:40>(v10896)
  t771 = extract<39:32>(v10896)
  t772 = extract<31:24>(v10896)
  t773 = extract<23:16>(v10896)
  t774 = extract<15:8>(v10896)
  t775 = extract<63:56>(v10976)
  t776 = extract<55:48>(v10976)
  t777 = extract<47:40>(v10976)
  t778 = extract<39:32>(v10976)
  t779 = extract<31:24>(v10976)
  t780 = extract<23:16>(v10976)
  t781 = extract<15:8>(v10976)
  t782 = extract<31:0>(v11009)
  t783 = extract<63:56>(v11143)
  t784 = extract<55:48>(v11143)
  t785 = extract<47:40>(v11143)
  t786 = extract<39:32>(v11143)
  t787 = extract<31:24>(v11143)
  t788 = extract<23:16>(v11143)
  t789 = extract<15:8>(v11143)
  t790 = extract<63:56>(v11774)
  t791 = extract<55:48>(v11774)
  t792 = extract<47:40>(v11774)
  t793 = extract<39:32>(v11774)
  t794 = extract<31:24>(v11774)
  t795 = extract<23:16>(v11774)
  t796 = extract<15:8>(v11774)
  t797 = extract<63:56>((v8962 - v12051))
  t798 = extract<55:48>((v8962 - v12051))
  t799 = extract<47:40>((v8962 - v12051))
  t800 = extract<39:32>((v8962 - v12051))
  t801 = extract<31:24>((v8962 - v12051))
  t802 = extract<23:16>((v8962 - v12051))
  t803 = extract<15:8>((v8962 - v12051))
  t804 = (v8962 - v12051)
  t805 = extract<63:56>(v11782)
  t806 = extract<55:48>(v11782)
  t807 = extract<47:40>(v11782)
  t808 = extract<39:32>(v11782)
  t809 = extract<31:24>(v11782)
  t810 = extract<23:16>(v11782)
  t811 = extract<15:8>(v11782)
  t812 = extract<63:56>(v12040)
  t813 = extract<55:48>(v12040)
  t814 = extract<47:40>(v12040)
  t815 = extract<39:32>(v12040)
  t816 = extract<31:24>(v12040)
  t817 = extract<23:16>(v12040)
  t818 = extract<15:8>(v12040)
  t819 = ((((v12084 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f)
  t820 = zext<?>(v12488)
  t821 = extract<63:56>(v12503)
  t822 = extract<55:48>(v12503)
  t823 = extract<47:40>(v12503)
  t824 = extract<39:32>(v12503)
  t825 = extract<31:24>(v12503)
  t826 = extract<23:16>(v12503)
  t827 = extract<15:8>(v12503)
  t828 = extract<63:56>(v12524)
  t829 = extract<55:48>(v12524)
  t830 = extract<47:40>(v12524)
  t831 = extract<39:32>(v12524)
  t832 = extract<31:24>(v12524)
  t833 = extract<23:16>(v12524)
  t834 = extract<15:8>(v12524)
  t835 = extract<63:56>(v12568)
  t836 = extract<55:48>(v12568)
  t837 = extract<47:40>(v12568)
  t838 = extract<39:32>(v12568)
  t839 = extract<31:24>(v12568)
  t840 = extract<23:16>(v12568)
  t841 = extract<15:8>(v12568)
  t842 = extract<63:56>(v12599)
  t843 = extract<55:48>(v12599)
  t844 = extract<47:40>(v12599)
  t845 = extract<39:32>(v12599)
  t846 = extract<31:24>(v12599)
  t847 = extract<23:16>(v12599)
  t848 = extract<15:8>(v12599)
  t849 = extract<63:56>(v12722)
  t850 = extract<55:48>(v12722)
  t851 = extract<47:40>(v12722)
  t852 = extract<39:32>(v12722)
  t853 = extract<31:24>(v12722)
  t854 = extract<23:16>(v12722)
  t855 = extract<15:8>(v12722)
  t856 = extract<63:56>(v12825)
  t857 = extract<55:48>(v12825)
  t858 = extract<47:40>(v12825)
  t859 = extract<39:32>(v12825)
  t860 = extract<31:24>(v12825)
  t861 = extract<23:16>(v12825)
  t862 = extract<15:8>(v12825)
  t863 = extract<63:56>(v12831)
  t864 = extract<55:48>(v12831)
  t865 = extract<47:40>(v12831)
  t866 = extract<39:32>(v12831)
  t867 = extract<31:24>(v12831)
  t868 = extract<23:16>(v12831)
  t869 = extract<15:8>(v12831)
  t870 = extract<63:56>(v12839)
  t871 = extract<55:48>(v12839)
  t872 = extract<47:40>(v12839)
  t873 = extract<39:32>(v12839)
  t874 = extract<31:24>(v12839)
  t875 = extract<23:16>(v12839)
  t876 = extract<15:8>(v12839)
  t877 = extract<63:56>(v12869)
  t878 = extract<55:48>(v12869)
  t879 = extract<47:40>(v12869)
  t880 = extract<39:32>(v12869)
  t881 = extract<31:24>(v12869)
  t882 = extract<23:16>(v12869)
  t883 = extract<15:8>(v12869)
  t884 = extract<63:56>(v12849)
  t885 = extract<55:48>(v12849)
  t886 = extract<47:40>(v12849)
  t887 = extract<39:32>(v12849)
  t888 = extract<31:24>(v12849)
  t889 = extract<23:16>(v12849)
  t890 = extract<15:8>(v12849)
  t891 = extract<63:56>(v12853)
  t892 = extract<55:48>(v12853)
  t893 = extract<47:40>(v12853)
  t894 = extract<39:32>(v12853)
  t895 = extract<31:24>(v12853)
  t896 = extract<23:16>(v12853)
  t897 = extract<15:8>(v12853)
  t898 = extract<63:56>(v12855)
  t899 = extract<55:48>(v12855)
  t900 = extract<47:40>(v12855)
  t901 = extract<39:32>(v12855)
  t902 = extract<31:24>(v12855)
  t903 = extract<23:16>(v12855)
  t904 = extract<15:8>(v12855)
  t905 = extract<63:56>(v12861)
  t906 = extract<55:48>(v12861)
  t907 = extract<47:40>(v12861)
  t908 = extract<39:32>(v12861)
  t909 = extract<31:24>(v12861)
  t910 = extract<23:16>(v12861)
  t911 = extract<15:8>(v12861)
  t912 = extract<63:56>(v12863)
  t913 = extract<55:48>(v12863)
  t914 = extract<47:40>(v12863)
  t915 = extract<39:32>(v12863)
  t916 = extract<31:24>(v12863)
  t917 = extract<23:16>(v12863)
  t918 = extract<15:8>(v12863)
  t919 = extract<63:56>(v13241)
  t920 = extract<55:48>(v13241)
  t921 = extract<47:40>(v13241)
  t922 = extract<39:32>(v13241)
  t923 = extract<31:24>(v13241)
  t924 = extract<23:16>(v13241)
  t925 = extract<15:8>(v13241)
  t926 = extract<63:56>(v12871)
  t927 = extract<55:48>(v12871)
  t928 = extract<47:40>(v12871)
  t929 = extract<39:32>(v12871)
  t930 = extract<31:24>(v12871)
  t931 = extract<23:16>(v12871)
  t932 = extract<15:8>(v12871)
  t933 = extract<63:56>(v12875)
  t934 = extract<55:48>(v12875)
  t935 = extract<47:40>(v12875)
  t936 = extract<39:32>(v12875)
  t937 = extract<31:24>(v12875)
  t938 = extract<23:16>(v12875)
  t939 = extract<15:8>(v12875)
  t940 = concat(v12962, v12963, v12964, v12965, v12966, v12967, v12968, v12969, v12943, v12944, v12945, v12946, v12947, v12948, v12949, v12950)
  t941 = concat(v13003, v13004, v13005, v13006, v13007, v13008, v13009, v13010, v12992, v12993, v12994, v12995, v12996, v12997, v12998, v12999)
  t942 = concat(v13109, v13110, v13111, v13112, v13113, v13114, v13115, v13116, v13071, v13072, v13073, v13074, v13075, v13076, v13077, v13078)
  t943 = concat(v13299, v13300, v13301, v13302, v13303, v13304, v13305, v13306, v13288, v13289, v13290, v13291, v13292, v13293, v13294, v13295)
  t944 = concat(v13321, v13322, v13323, v13324, v13325, v13326, v13327, v13328, v13310, v13311, v13312, v13313, v13314, v13315, v13316, v13317)
  t945 = concat(v13362, v13363, v13364, v13365, v13366, v13367, v13368, v13369, v13343, v13344, v13345, v13346, v13347, v13348, v13349, v13350)
  t946 = concat(v13392, v13393, v13394, v13395, v13396, v13397, v13398, v13399, v13373, v13374, v13375, v13376, v13377, v13378, v13379, v13380)
  t947 = concat(v13422, v13423, v13424, v13425, v13426, v13427, v13428, v13429, v13403, v13404, v13405, v13406, v13407, v13408, v13409, v13410)
  t948 = concat(v13452, v13453, v13454, v13455, v13456, v13457, v13458, v13459, v13433, v13434, v13435, v13436, v13437, v13438, v13439, v13440)
  t949 = concat(v13463, v13464, v13465, v13466, v13467, v13468, v13469, v13470, v13444, v13445, v13446, v13447, v13448, v13449, v13450, v13451)
  t950 = extract<63:56>(v14616)
  t951 = extract<55:48>(v14616)
  t952 = extract<47:40>(v14616)
  t953 = extract<39:32>(v14616)
  t954 = extract<31:24>(v14616)
  t955 = extract<23:16>(v14616)
  t956 = extract<15:8>(v14616)
  t957 = extract<63:56>(v14606)
  t958 = extract<55:48>(v14606)
  t959 = extract<47:40>(v14606)
  t960 = extract<39:32>(v14606)
  t961 = extract<31:24>(v14606)
  t962 = extract<23:16>(v14606)
  t963 = extract<15:8>(v14606)
  t964 = extract<63:56>(v14608)
  t965 = extract<55:48>(v14608)
  t966 = extract<47:40>(v14608)
  t967 = extract<39:32>(v14608)
  t968 = extract<31:24>(v14608)
  t969 = extract<23:16>(v14608)
  t970 = extract<15:8>(v14608)
  t971 = extract<63:56>(v14620)
  t972 = extract<55:48>(v14620)
  t973 = extract<47:40>(v14620)
  t974 = extract<39:32>(v14620)
  t975 = extract<31:24>(v14620)
  t976 = extract<23:16>(v14620)
  t977 = extract<15:8>(v14620)
  t978 = extract<63:56>(v14618)
  t979 = extract<55:48>(v14618)
  t980 = extract<47:40>(v14618)
  t981 = extract<39:32>(v14618)
  t982 = extract<31:24>(v14618)
  t983 = extract<23:16>(v14618)
  t984 = extract<15:8>(v14618)
  t985 = extract<63:56>(v14773)
  t986 = extract<55:48>(v14773)
  t987 = extract<47:40>(v14773)
  t988 = extract<39:32>(v14773)
  t989 = extract<31:24>(v14773)
  t990 = extract<23:16>(v14773)
  t991 = extract<15:8>(v14773)
  t992 = extract<63:56>(v14622)
  t993 = extract<55:48>(v14622)
  t994 = extract<47:40>(v14622)
  t995 = extract<39:32>(v14622)
  t996 = extract<31:24>(v14622)
  t997 = extract<23:16>(v14622)
  t998 = extract<15:8>(v14622)
  t999 = extract<63:56>(v14743)
  t1000 = extract<55:48>(v14743)
  t1001 = extract<47:40>(v14743)
  t1002 = extract<39:32>(v14743)
  t1003 = extract<31:24>(v14743)
  t1004 = extract<23:16>(v14743)
  t1005 = extract<15:8>(v14743)
  t1006 = extract<63:56>(v14945)
  t1007 = extract<55:48>(v14945)
  t1008 = extract<47:40>(v14945)
  t1009 = extract<39:32>(v14945)
  t1010 = extract<31:24>(v14945)
  t1011 = extract<23:16>(v14945)
  t1012 = extract<15:8>(v14945)
  t1013 = extract<63:56>(v15056)
  t1014 = extract<55:48>(v15056)
  t1015 = extract<47:40>(v15056)
  t1016 = extract<39:32>(v15056)
  t1017 = extract<31:24>(v15056)
  t1018 = extract<23:16>(v15056)
  t1019 = extract<15:8>(v15056)
  t1020 = extract<63:56>(v15020)
  t1021 = extract<55:48>(v15020)
  t1022 = extract<47:40>(v15020)
  t1023 = extract<39:32>(v15020)
  t1024 = extract<31:24>(v15020)
  t1025 = extract<23:16>(v15020)
  t1026 = extract<15:8>(v15020)
  t1027 = extract<63:56>(v15152)
  t1028 = extract<55:48>(v15152)
  t1029 = extract<47:40>(v15152)
  t1030 = extract<39:32>(v15152)
  t1031 = extract<31:24>(v15152)
  t1032 = extract<23:16>(v15152)
  t1033 = extract<15:8>(v15152)
  t1034 = extract<63:56>(v15263)
  t1035 = extract<55:48>(v15263)
  t1036 = extract<47:40>(v15263)
  t1037 = extract<39:32>(v15263)
  t1038 = extract<31:24>(v15263)
  t1039 = extract<23:16>(v15263)
  t1040 = extract<15:8>(v15263)
  t1041 = extract<63:56>(v15227)
  t1042 = extract<55:48>(v15227)
  t1043 = extract<47:40>(v15227)
  t1044 = extract<39:32>(v15227)
  t1045 = extract<31:24>(v15227)
  t1046 = extract<23:16>(v15227)
  t1047 = extract<15:8>(v15227)
  t1048 = extract<63:56>(v15359)
  t1049 = extract<55:48>(v15359)
  t1050 = extract<47:40>(v15359)
  t1051 = extract<39:32>(v15359)
  t1052 = extract<31:24>(v15359)
  t1053 = extract<23:16>(v15359)
  t1054 = extract<15:8>(v15359)
  t1055 = extract<63:56>(v15470)
  t1056 = extract<55:48>(v15470)
  t1057 = extract<47:40>(v15470)
  t1058 = extract<39:32>(v15470)
  t1059 = extract<31:24>(v15470)
  t1060 = extract<23:16>(v15470)
  t1061 = extract<15:8>(v15470)
  t1062 = extract<63:56>(v15434)
  t1063 = extract<55:48>(v15434)
  t1064 = extract<47:40>(v15434)
  t1065 = extract<39:32>(v15434)
  t1066 = extract<31:24>(v15434)
  t1067 = extract<23:16>(v15434)
  t1068 = extract<15:8>(v15434)
  t1069 = extract<63:56>(v15566)
  t1070 = extract<55:48>(v15566)
  t1071 = extract<47:40>(v15566)
  t1072 = extract<39:32>(v15566)
  t1073 = extract<31:24>(v15566)
  t1074 = extract<23:16>(v15566)
  t1075 = extract<15:8>(v15566)
  t1076 = extract<63:56>(v15677)
  t1077 = extract<55:48>(v15677)
  t1078 = extract<47:40>(v15677)
  t1079 = extract<39:32>(v15677)
  t1080 = extract<31:24>(v15677)
  t1081 = extract<23:16>(v15677)
  t1082 = extract<15:8>(v15677)
  t1083 = extract<63:56>(v15641)
  t1084 = extract<55:48>(v15641)
  t1085 = extract<47:40>(v15641)
  t1086 = extract<39:32>(v15641)
  t1087 = extract<31:24>(v15641)
  t1088 = extract<23:16>(v15641)
  t1089 = extract<15:8>(v15641)
  t1090 = extract<63:56>(v15773)
  t1091 = extract<55:48>(v15773)
  t1092 = extract<47:40>(v15773)
  t1093 = extract<39:32>(v15773)
  t1094 = extract<31:24>(v15773)
  t1095 = extract<23:16>(v15773)
  t1096 = extract<15:8>(v15773)
  t1097 = extract<63:56>(v15884)
  t1098 = extract<55:48>(v15884)
  t1099 = extract<47:40>(v15884)
  t1100 = extract<39:32>(v15884)
  t1101 = extract<31:24>(v15884)
  t1102 = extract<23:16>(v15884)
  t1103 = extract<15:8>(v15884)
  t1104 = extract<63:56>(v15848)
  t1105 = extract<55:48>(v15848)
  t1106 = extract<47:40>(v15848)
  t1107 = extract<39:32>(v15848)
  t1108 = extract<31:24>(v15848)
  t1109 = extract<23:16>(v15848)
  t1110 = extract<15:8>(v15848)
  t1111 = extract<63:56>(v15980)
  t1112 = extract<55:48>(v15980)
  t1113 = extract<47:40>(v15980)
  t1114 = extract<39:32>(v15980)
  t1115 = extract<31:24>(v15980)
  t1116 = extract<23:16>(v15980)
  t1117 = extract<15:8>(v15980)
  t1118 = extract<63:56>(v16091)
  t1119 = extract<55:48>(v16091)
  t1120 = extract<47:40>(v16091)
  t1121 = extract<39:32>(v16091)
  t1122 = extract<31:24>(v16091)
  t1123 = extract<23:16>(v16091)
  t1124 = extract<15:8>(v16091)
  t1125 = extract<63:56>(v16055)
  t1126 = extract<55:48>(v16055)
  t1127 = extract<47:40>(v16055)
  t1128 = extract<39:32>(v16055)
  t1129 = extract<31:24>(v16055)
  t1130 = extract<23:16>(v16055)
  t1131 = extract<15:8>(v16055)
  t1132 = extract<63:56>(v16187)
  t1133 = extract<55:48>(v16187)
  t1134 = extract<47:40>(v16187)
  t1135 = extract<39:32>(v16187)
  t1136 = extract<31:24>(v16187)
  t1137 = extract<23:16>(v16187)
  t1138 = extract<15:8>(v16187)
  t1139 = extract<63:56>(v16298)
  t1140 = extract<55:48>(v16298)
  t1141 = extract<47:40>(v16298)
  t1142 = extract<39:32>(v16298)
  t1143 = extract<31:24>(v16298)
  t1144 = extract<23:16>(v16298)
  t1145 = extract<15:8>(v16298)
  t1146 = extract<63:56>(v16262)
  t1147 = extract<55:48>(v16262)
  t1148 = extract<47:40>(v16262)
  t1149 = extract<39:32>(v16262)
  t1150 = extract<31:24>(v16262)
  t1151 = extract<23:16>(v16262)
  t1152 = extract<15:8>(v16262)
  t1153 = extract<63:56>(v16394)
  t1154 = extract<55:48>(v16394)
  t1155 = extract<47:40>(v16394)
  t1156 = extract<39:32>(v16394)
  t1157 = extract<31:24>(v16394)
  t1158 = extract<23:16>(v16394)
  t1159 = extract<15:8>(v16394)
  t1160 = extract<63:56>(v16505)
  t1161 = extract<55:48>(v16505)
  t1162 = extract<47:40>(v16505)
  t1163 = extract<39:32>(v16505)
  t1164 = extract<31:24>(v16505)
  t1165 = extract<23:16>(v16505)
  t1166 = extract<15:8>(v16505)
  t1167 = extract<63:56>(v16469)
  t1168 = extract<55:48>(v16469)
  t1169 = extract<47:40>(v16469)
  t1170 = extract<39:32>(v16469)
  t1171 = extract<31:24>(v16469)
  t1172 = extract<23:16>(v16469)
  t1173 = extract<15:8>(v16469)
  t1174 = extract<63:56>(v16601)
  t1175 = extract<55:48>(v16601)
  t1176 = extract<47:40>(v16601)
  t1177 = extract<39:32>(v16601)
  t1178 = extract<31:24>(v16601)
  t1179 = extract<23:16>(v16601)
  t1180 = extract<15:8>(v16601)
  t1181 = extract<63:56>(v16712)
  t1182 = extract<55:48>(v16712)
  t1183 = extract<47:40>(v16712)
  t1184 = extract<39:32>(v16712)
  t1185 = extract<31:24>(v16712)
  t1186 = extract<23:16>(v16712)
  t1187 = extract<15:8>(v16712)
  t1188 = extract<63:56>(v16676)
  t1189 = extract<55:48>(v16676)
  t1190 = extract<47:40>(v16676)
  t1191 = extract<39:32>(v16676)
  t1192 = extract<31:24>(v16676)
  t1193 = extract<23:16>(v16676)
  t1194 = extract<15:8>(v16676)
  t1195 = extract<63:56>(v16808)
  t1196 = extract<55:48>(v16808)
  t1197 = extract<47:40>(v16808)
  t1198 = extract<39:32>(v16808)
  t1199 = extract<31:24>(v16808)
  t1200 = extract<23:16>(v16808)
  t1201 = extract<15:8>(v16808)
  t1202 = extract<63:56>(v16919)
  t1203 = extract<55:48>(v16919)
  t1204 = extract<47:40>(v16919)
  t1205 = extract<39:32>(v16919)
  t1206 = extract<31:24>(v16919)
  t1207 = extract<23:16>(v16919)
  t1208 = extract<15:8>(v16919)
  t1209 = extract<63:56>(v16883)
  t1210 = extract<55:48>(v16883)
  t1211 = extract<47:40>(v16883)
  t1212 = extract<39:32>(v16883)
  t1213 = extract<31:24>(v16883)
  t1214 = extract<23:16>(v16883)
  t1215 = extract<15:8>(v16883)
  t1216 = extract<63:56>(v17015)
  t1217 = extract<55:48>(v17015)
  t1218 = extract<47:40>(v17015)
  t1219 = extract<39:32>(v17015)
  t1220 = extract<31:24>(v17015)
  t1221 = extract<23:16>(v17015)
  t1222 = extract<15:8>(v17015)
  t1223 = extract<63:56>(v17126)
  t1224 = extract<55:48>(v17126)
  t1225 = extract<47:40>(v17126)
  t1226 = extract<39:32>(v17126)
  t1227 = extract<31:24>(v17126)
  t1228 = extract<23:16>(v17126)
  t1229 = extract<15:8>(v17126)
  t1230 = extract<63:56>(v17090)
  t1231 = extract<55:48>(v17090)
  t1232 = extract<47:40>(v17090)
  t1233 = extract<39:32>(v17090)
  t1234 = extract<31:24>(v17090)
  t1235 = extract<23:16>(v17090)
  t1236 = extract<15:8>(v17090)
  t1237 = extract<63:56>(v17222)
  t1238 = extract<55:48>(v17222)
  t1239 = extract<47:40>(v17222)
  t1240 = extract<39:32>(v17222)
  t1241 = extract<31:24>(v17222)
  t1242 = extract<23:16>(v17222)
  t1243 = extract<15:8>(v17222)
  t1244 = extract<63:56>(v17333)
  t1245 = extract<55:48>(v17333)
  t1246 = extract<47:40>(v17333)
  t1247 = extract<39:32>(v17333)
  t1248 = extract<31:24>(v17333)
  t1249 = extract<23:16>(v17333)
  t1250 = extract<15:8>(v17333)
  t1251 = extract<63:56>(v17297)
  t1252 = extract<55:48>(v17297)
  t1253 = extract<47:40>(v17297)
  t1254 = extract<39:32>(v17297)
  t1255 = extract<31:24>(v17297)
  t1256 = extract<23:16>(v17297)
  t1257 = extract<15:8>(v17297)
  t1258 = extract<63:56>(v17429)
  t1259 = extract<55:48>(v17429)
  t1260 = extract<47:40>(v17429)
  t1261 = extract<39:32>(v17429)
  t1262 = extract<31:24>(v17429)
  t1263 = extract<23:16>(v17429)
  t1264 = extract<15:8>(v17429)
  t1265 = extract<63:56>(v17540)
  t1266 = extract<55:48>(v17540)
  t1267 = extract<47:40>(v17540)
  t1268 = extract<39:32>(v17540)
  t1269 = extract<31:24>(v17540)
  t1270 = extract<23:16>(v17540)
  t1271 = extract<15:8>(v17540)
  t1272 = extract<63:56>(v17504)
  t1273 = extract<55:48>(v17504)
  t1274 = extract<47:40>(v17504)
  t1275 = extract<39:32>(v17504)
  t1276 = extract<31:24>(v17504)
  t1277 = extract<23:16>(v17504)
  t1278 = extract<15:8>(v17504)
  t1279 = extract<63:56>(v17636)
  t1280 = extract<55:48>(v17636)
  t1281 = extract<47:40>(v17636)
  t1282 = extract<39:32>(v17636)
  t1283 = extract<31:24>(v17636)
  t1284 = extract<23:16>(v17636)
  t1285 = extract<15:8>(v17636)
  t1286 = extract<63:56>(v17747)
  t1287 = extract<55:48>(v17747)
  t1288 = extract<47:40>(v17747)
  t1289 = extract<39:32>(v17747)
  t1290 = extract<31:24>(v17747)
  t1291 = extract<23:16>(v17747)
  t1292 = extract<15:8>(v17747)
  t1293 = extract<63:56>(v17711)
  t1294 = extract<55:48>(v17711)
  t1295 = extract<47:40>(v17711)
  t1296 = extract<39:32>(v17711)
  t1297 = extract<31:24>(v17711)
  t1298 = extract<23:16>(v17711)
  t1299 = extract<15:8>(v17711)
  t1300 = extract<63:56>(v17843)
  t1301 = extract<55:48>(v17843)
  t1302 = extract<47:40>(v17843)
  t1303 = extract<39:32>(v17843)
  t1304 = extract<31:24>(v17843)
  t1305 = extract<23:16>(v17843)
  t1306 = extract<15:8>(v17843)
  t1307 = extract<63:56>(v17954)
  t1308 = extract<55:48>(v17954)
  t1309 = extract<47:40>(v17954)
  t1310 = extract<39:32>(v17954)
  t1311 = extract<31:24>(v17954)
  t1312 = extract<23:16>(v17954)
  t1313 = extract<15:8>(v17954)
  t1314 = extract<63:56>(v17918)
  t1315 = extract<55:48>(v17918)
  t1316 = extract<47:40>(v17918)
  t1317 = extract<39:32>(v17918)
  t1318 = extract<31:24>(v17918)
  t1319 = extract<23:16>(v17918)
  t1320 = extract<15:8>(v17918)
  t1321 = extract<63:56>(v18050)
  t1322 = extract<55:48>(v18050)
  t1323 = extract<47:40>(v18050)
  t1324 = extract<39:32>(v18050)
  t1325 = extract<31:24>(v18050)
  t1326 = extract<23:16>(v18050)
  t1327 = extract<15:8>(v18050)
  t1328 = extract<63:56>(v18161)
  t1329 = extract<55:48>(v18161)
  t1330 = extract<47:40>(v18161)
  t1331 = extract<39:32>(v18161)
  t1332 = extract<31:24>(v18161)
  t1333 = extract<23:16>(v18161)
  t1334 = extract<15:8>(v18161)
  t1335 = extract<63:56>(v18125)
  t1336 = extract<55:48>(v18125)
  t1337 = extract<47:40>(v18125)
  t1338 = extract<39:32>(v18125)
  t1339 = extract<31:24>(v18125)
  t1340 = extract<23:16>(v18125)
  t1341 = extract<15:8>(v18125)
  t1342 = extract<63:56>(v18257)
  t1343 = extract<55:48>(v18257)
  t1344 = extract<47:40>(v18257)
  t1345 = extract<39:32>(v18257)
  t1346 = extract<31:24>(v18257)
  t1347 = extract<23:16>(v18257)
  t1348 = extract<15:8>(v18257)
  t1349 = extract<63:56>(v18368)
  t1350 = extract<55:48>(v18368)
  t1351 = extract<47:40>(v18368)
  t1352 = extract<39:32>(v18368)
  t1353 = extract<31:24>(v18368)
  t1354 = extract<23:16>(v18368)
  t1355 = extract<15:8>(v18368)
  t1356 = extract<63:56>(v18332)
  t1357 = extract<55:48>(v18332)
  t1358 = extract<47:40>(v18332)
  t1359 = extract<39:32>(v18332)
  t1360 = extract<31:24>(v18332)
  t1361 = extract<23:16>(v18332)
  t1362 = extract<15:8>(v18332)
  t1363 = extract<63:56>(v18464)
  t1364 = extract<55:48>(v18464)
  t1365 = extract<47:40>(v18464)
  t1366 = extract<39:32>(v18464)
  t1367 = extract<31:24>(v18464)
  t1368 = extract<23:16>(v18464)
  t1369 = extract<15:8>(v18464)
  t1370 = extract<63:56>(v18573)
  t1371 = extract<55:48>(v18573)
  t1372 = extract<47:40>(v18573)
  t1373 = extract<39:32>(v18573)
  t1374 = extract<31:24>(v18573)
  t1375 = extract<23:16>(v18573)
  t1376 = extract<15:8>(v18573)
  t1377 = extract<63:56>(v18712)
  t1378 = extract<55:48>(v18712)
  t1379 = extract<47:40>(v18712)
  t1380 = extract<39:32>(v18712)
  t1381 = extract<31:24>(v18712)
  t1382 = extract<23:16>(v18712)
  t1383 = extract<15:8>(v18712)
  t1384 = extract<63:56>(v18725)
  t1385 = extract<55:48>(v18725)
  t1386 = extract<47:40>(v18725)
  t1387 = extract<39:32>(v18725)
  t1388 = extract<31:24>(v18725)
  t1389 = extract<23:16>(v18725)
  t1390 = extract<15:8>(v18725)
  t1391 = extract<63:56>(v18816)
  t1392 = extract<55:48>(v18816)
  t1393 = extract<47:40>(v18816)
  t1394 = extract<39:32>(v18816)
  t1395 = extract<31:24>(v18816)
  t1396 = extract<23:16>(v18816)
  t1397 = extract<15:8>(v18816)
  t1398 = extract<63:56>(v18814)
  t1399 = extract<55:48>(v18814)
  t1400 = extract<47:40>(v18814)
  t1401 = extract<39:32>(v18814)
  t1402 = extract<31:24>(v18814)
  t1403 = extract<23:16>(v18814)
  t1404 = extract<15:8>(v18814)
  t1405 = extract<63:56>(v18810)
  t1406 = extract<55:48>(v18810)
  t1407 = extract<47:40>(v18810)
  t1408 = extract<39:32>(v18810)
  t1409 = extract<31:24>(v18810)
  t1410 = extract<23:16>(v18810)
  t1411 = extract<15:8>(v18810)
  t1412 = extract<63:56>(v18812)
  t1413 = extract<55:48>(v18812)
  t1414 = extract<47:40>(v18812)
  t1415 = extract<39:32>(v18812)
  t1416 = extract<31:24>(v18812)
  t1417 = extract<23:16>(v18812)
  t1418 = extract<15:8>(v18812)
  t1419 = extract<63:56>(v18818)
  t1420 = extract<55:48>(v18818)
  t1421 = extract<47:40>(v18818)
  t1422 = extract<39:32>(v18818)
  t1423 = extract<31:24>(v18818)
  t1424 = extract<23:16>(v18818)
  t1425 = extract<15:8>(v18818)
  t1426 = concat(v18895, v18896, v18897, v18898, v18899, v18900, v18901, v18902, v18884, v18885, v18886, v18887, v18888, v18889, v18890, v18891)
  t1427 = concat(v14409, v14410, v14411, v14412, v14413, v14414, v14415, v14416, v18873, v18874, v18875, v18876, v18877, v18878, v18879, v18880)
  t1428 = concat(v18862, v18863, v18864, v18865, v18866, v18867, v18868, v18869, v14378, v14379, v14380, v14381, v14382, v14383, v14384, v14385)
  t1429 = concat(v14892, v14893, v14894, v14895, v14896, v14897, v14898, v14899, v14146, v14147, v14148, v14149, v14150, v14151, v14152, v14153)
  t1430 = concat(v13909, v13910, v13911, v13912, v13913, v13914, v13915, v13916, v18832, v18833, v18834, v18835, v18836, v18837, v18838, v18839)
  t1431 = concat(v18821, v18822, v18823, v18824, v18825, v18826, v18827, v18828, v13764, v13765, v13766, v13767, v13768, v13769, v13770, v13771)
  t1432 = extract<63:56>(v19759)
  t1433 = extract<55:48>(v19759)
  t1434 = extract<47:40>(v19759)
  t1435 = extract<39:32>(v19759)
  t1436 = extract<31:24>(v19759)
  t1437 = extract<23:16>(v19759)
  t1438 = extract<15:8>(v19759)
  t1439 = extract<63:56>(v19803)
  t1440 = extract<55:48>(v19803)
  t1441 = extract<47:40>(v19803)
  t1442 = extract<39:32>(v19803)
  t1443 = extract<31:24>(v19803)
  t1444 = extract<23:16>(v19803)
  t1445 = extract<15:8>(v19803)
  t1446 = extract<63:56>(v19809)
  t1447 = extract<55:48>(v19809)
  t1448 = extract<47:40>(v19809)
  t1449 = extract<39:32>(v19809)
  t1450 = extract<31:24>(v19809)
  t1451 = extract<23:16>(v19809)
  t1452 = extract<15:8>(v19809)
  t1453 = extract<63:56>(v19817)
  t1454 = extract<55:48>(v19817)
  t1455 = extract<47:40>(v19817)
  t1456 = extract<39:32>(v19817)
  t1457 = extract<31:24>(v19817)
  t1458 = extract<23:16>(v19817)
  t1459 = extract<15:8>(v19817)
  t1460 = extract<63:56>(v19847)
  t1461 = extract<55:48>(v19847)
  t1462 = extract<47:40>(v19847)
  t1463 = extract<39:32>(v19847)
  t1464 = extract<31:24>(v19847)
  t1465 = extract<23:16>(v19847)
  t1466 = extract<15:8>(v19847)
  t1467 = extract<63:56>(v19827)
  t1468 = extract<55:48>(v19827)
  t1469 = extract<47:40>(v19827)
  t1470 = extract<39:32>(v19827)
  t1471 = extract<31:24>(v19827)
  t1472 = extract<23:16>(v19827)
  t1473 = extract<15:8>(v19827)
  t1474 = extract<63:56>(v19831)
  t1475 = extract<55:48>(v19831)
  t1476 = extract<47:40>(v19831)
  t1477 = extract<39:32>(v19831)
  t1478 = extract<31:24>(v19831)
  t1479 = extract<23:16>(v19831)
  t1480 = extract<15:8>(v19831)
  t1481 = extract<63:56>(v19833)
  t1482 = extract<55:48>(v19833)
  t1483 = extract<47:40>(v19833)
  t1484 = extract<39:32>(v19833)
  t1485 = extract<31:24>(v19833)
  t1486 = extract<23:16>(v19833)
  t1487 = extract<15:8>(v19833)
  t1488 = extract<63:56>(v19839)
  t1489 = extract<55:48>(v19839)
  t1490 = extract<47:40>(v19839)
  t1491 = extract<39:32>(v19839)
  t1492 = extract<31:24>(v19839)
  t1493 = extract<23:16>(v19839)
  t1494 = extract<15:8>(v19839)
  t1495 = extract<63:56>(v19841)
  t1496 = extract<55:48>(v19841)
  t1497 = extract<47:40>(v19841)
  t1498 = extract<39:32>(v19841)
  t1499 = extract<31:24>(v19841)
  t1500 = extract<23:16>(v19841)
  t1501 = extract<15:8>(v19841)
  t1502 = extract<63:56>(v20208)
  t1503 = extract<55:48>(v20208)
  t1504 = extract<47:40>(v20208)
  t1505 = extract<39:32>(v20208)
  t1506 = extract<31:24>(v20208)
  t1507 = extract<23:16>(v20208)
  t1508 = extract<15:8>(v20208)
  t1509 = extract<63:56>(v19849)
  t1510 = extract<55:48>(v19849)
  t1511 = extract<47:40>(v19849)
  t1512 = extract<39:32>(v19849)
  t1513 = extract<31:24>(v19849)
  t1514 = extract<23:16>(v19849)
  t1515 = extract<15:8>(v19849)
  t1516 = extract<63:56>(v20819)
  t1517 = extract<55:48>(v20819)
  t1518 = extract<47:40>(v20819)
  t1519 = extract<39:32>(v20819)
  t1520 = extract<31:24>(v20819)
  t1521 = extract<23:16>(v20819)
  t1522 = extract<15:8>(v20819)
  t1523 = (extract<31:0>(v20819) * 0x5f593aad)
  t1524 = extract<63:56>(v20857)
  t1525 = extract<55:48>(v20857)
  t1526 = extract<47:40>(v20857)
  t1527 = extract<39:32>(v20857)
  t1528 = extract<31:24>(v20856)
  t1529 = extract<23:16>(v20856)
  t1530 = extract<15:8>(v20856)
  t1531 = (v20856 << 0xc)
  t1532 = (v20874 ^ v20856)
  t1533 = (v20897 >> 0x6)
  t1534 = (v20909 ^ v20897)
  t1535 = extract<63:56>(v20918)
  t1536 = extract<55:48>(v20918)
  t1537 = extract<47:40>(v20918)
  t1538 = extract<39:32>(v20918)
  t1539 = extract<31:24>(v20917)
  t1540 = extract<23:16>(v20917)
  t1541 = extract<15:8>(v20917)
  t1542 = extract<31:0>(v20681)
  t1543 = extract<63:56>(v20958)
  t1544 = extract<55:48>(v20958)
  t1545 = extract<47:40>(v20958)
  t1546 = extract<39:32>(v20958)
  t1547 = extract<31:24>(v20958)
  t1548 = extract<23:16>(v20958)
  t1549 = extract<15:8>(v20958)
  t1550 = extract<63:56>(v21020)
  t1551 = extract<55:48>(v21020)
  t1552 = extract<47:40>(v21020)
  t1553 = extract<39:32>(v21020)
  t1554 = extract<31:24>(v21020)
  t1555 = extract<23:16>(v21020)
  t1556 = extract<15:8>(v21020)
  t1557 = extract<63:56>(v21018)
  t1558 = extract<55:48>(v21018)
  t1559 = extract<47:40>(v21018)
  t1560 = extract<39:32>(v21018)
  t1561 = extract<31:24>(v21018)
  t1562 = extract<23:16>(v21018)
  t1563 = extract<15:8>(v21018)
  t1564 = (0x810d72a & v20856)
  t1565 = extract<31:0>((v21866 + v22093))
  t1566 = (v22103 - v22095)
  t1567 = (v22110 - v22095)
  t1568 = (v20856 & 0xfff)
  t1569 = (v22103 & 0xfff)
  t1570 = (v22119 & 0xfff)
  t1571 = (v20856 >> 0xc)
  t1572 = extract<31:0>((v22173 + v22185))
  t1573 = (v22184 & 0xfff)
  t1574 = (v22095 >> 0xb)
  t1575 = (extract<15:0>(v22136) - extract<15:0>(v22144))
  t1576 = (extract<15:0>(v22152) - extract<15:0>(v22144))
  t1577 = (v22192 + extract<31:0>(v22228))
  t1578 = (v22247 & 0xfff)
  t1579 = (v22247 - v22205)
  t1580 = (v22266 - extract<31:0>(v22245))
  t1581 = (0xfff & v22275)
  t1582 = (v22275 << 0xc)
  t1583 = (v22292 | v22152)
  t1584 = (v20856 >> 0x18)
  t1585 = (v22095 >> 0x17)
  t1586 = (extract<15:0>(v22195) - extract<15:0>(v22258))
  t1587 = (0x810d + extract<31:0>(v22228))
  t1588 = (v22345 & 0xfff)
  t1589 = (extract<15:0>(v22284) - extract<15:0>(v22258))
  t1590 = (v22205 + extract<31:0>(v22245))
  t1591 = -(v22387)
  t1592 = (v22396 & 0xfff)
  t1593 = (((extract<7:0>(v22319) + 0x8) + (((((~(v22222) & ~(v22226)) == 1) ? 0x1 : 0x0) & ((v22359 == 1) ? 0x1 : 0x0)) | (((~(v22337) & ~(v22341)) == 1) ? 0x1 : 0x0))) - ((((((~(v22239) & ~(v22243)) == 1) ? 0x1 : 0x0) & ((v22410 == 1) ? 0x1 : 0x0)) | (((~(v22379) & ~(v22383)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22327)))
  t1594 = zext<?>(v22460)
  t1595 = (v22461 << 0x18)
  t1596 = (v22300 & 0xffffff)
  t1597 = (v22472 | v22464)
  t1598 = extract<31:24>(v22480)
  t1599 = extract<23:16>(v22480)
  t1600 = extract<15:8>(v22480)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414a5a9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416424c8: mov rbp, rsp
    rbp = v2770;

    // 0x1416424d2: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1416424d7: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1416424df: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1416424eb: mov rsi, rax
    rsi = v2798;

    // 0x1416424ee: mov r15, rax
    r15 = v2798;

    // 0x1416424f1: sub rsi, rdx
    rsi = t1;

    // 0x141642519: mov r13, r8
    r13 = v2843;

    // 0x14164253d: setb bl
    rbx = t2;

    // 0x14164254d: imul rcx, r10
    rcx = t3;

    // 0x141642562: mov rax, rcx
    rax = v2884;

    // 0x141642565: mov r9, rcx
    r9 = v2884;

    // 0x14164256c: xor rax, rdi
    rax = t4;

    // 0x14164256f: imul rax, rdi
    rax = t5;

    // 0x141642573: mov rcx, rax
    rcx = v2923;

    // 0x141642576: shr rcx, 0x3c
    rcx = t6;

    // 0x14164257a: mov r8, rax
    r8 = v2923;

    // 0x14164257d: shr r8, 0x20
    r8 = t7;

    // 0x141642581: shr r8, cl
    r8 = t8;

    // 0x141642584: xor eax, r8d
    rax = t9;

    // 0x141642587: imul edi, eax
    rdi = t10;

    // 0x141642594: mov r8, r9
    r8 = v2903;

    // 0x141642597: xor r8, rax
    r8 = t11;

    // 0x14164259a: imul r8, rax
    r8 = t12;

    // 0x14164259e: mov rcx, r8
    rcx = v2976;

    // 0x1416425a1: shr rcx, 0x3c
    rcx = t13;

    // 0x1416425a5: mov r9, r8
    r9 = v2976;

    // 0x1416425a8: shr r9, 0x20
    r9 = t14;

    // 0x1416425ac: shr r9, cl
    r9 = t15;

    // 0x1416425af: xor r8d, r9d
    r8 = t16;

    // 0x1416425b2: imul eax, r8d
    rax = t17;

    // 0x1416425b6: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1416425c2: xor eax, edi
    rax = t18;

    // 0x1416425c4: mov ecx, eax
    rcx = t18;

    // 0x1416425c6: xor cl, 0xe5
    rcx = t19;

    // 0x1416425c9: add cl, 0x30
    rcx = t20;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    r8 = t21;

    // 0x1416425d7: mov edi, r8d
    rdi = t21;

    // 0x1416425da: shl edi, cl
    rdi = t22;

    // 0x1416425dc: xor al, 0xad
    rax = t23;

    // 0x1416425de: add al, 0x72
    rax = t24;

    // 0x1416425e0: xor edi, r8d
    rdi = t25;

    // 0x1416425e3: mov r8d, edi
    r8 = t25;

    // 0x1416425e6: mov ecx, eax
    rcx = t26;

    // 0x1416425e8: shr r8d, cl
    r8 = t27;

    // 0x1416425eb: xor r8d, edi
    r8 = t28;

    // 0x1416425f5: mov eax, ebx
    rax = t29;

    // 0x1416425f7: or al, r13b
    rax = t30;

    // 0x1416425fd: imul rsi, rcx
    rsi = v2804;

    // 0x14164260b: imul rax, r8
    rax = t31;

    // 0x14164260f: add rax, qword ptr [r12 + 0x128]
    rax = v3155;

    // 0x14164261e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141642626: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14164262e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14164263d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141642649: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141642651: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141642660: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141642687: mov rsi, r9
    rsi = v3191;

    // 0x14164268a: sub rsi, r8
    rsi = t32;

    // 0x14164268d: add rsi, rax
    rsi = t33;

    // 0x14164269a: add rdx, rsi
    rdx = t34;

    // 0x1416426d8: add rsi, rdi
    rsi = v3343;

    // 0x1416426df: mov rax, r15
    rax = v2802;

    // 0x1416426e2: sub rax, r8
    rax = t35;

    // 0x1416426e5: mov rdi, rax
    rdi = v3361;

    // 0x1416426e8: sub rdi, rdx
    rdi = v3369;

    // 0x1416426eb: add rdx, r8
    rdx = v3219;

    // 0x141642707: mov rsi, rax
    rsi = v3361;

    // 0x14164270a: sub rsi, rdx
    rsi = t36;

    // 0x141642717: add rdi, rsi
    rdi = t37;

    // 0x14164271e: add rdx, r8
    rdx = t38;

    // 0x141642728: add rdx, rdi
    rdx = v3446;

    // 0x141642754: sub rax, rdx
    rax = t39;

    // 0x141642761: add rsi, rax
    rsi = t40;

    // 0x14164276c: add rdx, r8
    rdx = t41;

    // 0x14164276f: add rdx, rsi
    rdx = v3541;

    // 0x1416427a1: mov rdx, r15
    rdx = v2802;

    // 0x1416427b4: imul rsi, rcx
    rsi = v3621;

    // 0x1416427cd: mov rsi, r9
    rsi = v3191;

    // 0x141642804: sub rax, rcx
    rax = v3706;

    // 0x141642814: add rcx, r15
    rcx = v2802;

    // 0x141642833: imul rdi, r10
    rdi = t42;

    // 0x141642837: lea r10d, [r15 + rdi]
    r10 = t43;

    // 0x14164283b: and r10d, ecx
    r10 = t44;

    // 0x14164283e: mov r8, r15
    r8 = v3744;

    // 0x141642851: mov r13, rdi
    r13 = v3759;

    // 0x141642854: shr r13, 0x19
    r13 = t45;

    // 0x14164285e: seta r9b
    r9 = t46;

    // 0x141642862: lea ebx, [r9 + r13]
    rbx = t47;

    // 0x141642866: add r8d, ebx
    r8 = t47;

    // 0x141642869: mov r11d, r8d
    r11 = t47;

    // 0x14164286c: shl r8, 0x19
    r8 = t48;

    // 0x141642870: or r10, r8
    r10 = t49;

    // 0x141642873: and r11d, ecx
    r11 = t50;

    // 0x14164287a: mov r8, rdi
    r8 = v3759;

    // 0x14164287d: shr r8, 0x32
    r8 = t51;

    // 0x141642881: add r15d, r8d
    r15 = t52;

    // 0x141642891: seta r12b
    r12 = t53;

    // 0x14164289d: sete al
    rax = t54;

    // 0x1416428a0: and eax, r9d
    rax = t55;

    // 0x1416428a3: or eax, r12d
    rax = t56;

    // 0x1416428a6: add eax, r15d
    rax = t57;

    // 0x1416428a9: shl rax, 0x32
    rax = t58;

    // 0x1416428b7: and r10, r9
    r10 = t59;

    // 0x1416428be: sub r10, rbx
    r10 = t60;

    // 0x1416428c1: add r10, rax
    r10 = t61;

    // 0x1416428fa: sub rax, r11
    rax = v4039;

    // 0x14164290a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2845;

    // 0x141642916: add r11, rbx
    r11 = v3974;

    // 0x141642919: mov r12, rbx
    r12 = v3974;

    // 0x141642928: lea ebx, [rax + rdi]
    rbx = t62;

    // 0x14164292b: and ebx, ecx
    rbx = t63;

    // 0x14164292d: mov rdi, rax
    rdi = v4091;

    // 0x141642930: mov rdx, rax
    rdx = v4091;

    // 0x141642945: seta al
    rax = t64;

    // 0x141642948: add r13d, eax
    r13 = t65;

    // 0x14164294b: add edi, r13d
    rdi = t65;

    // 0x14164294e: and ecx, edi
    rcx = t66;

    // 0x141642950: shl rdi, 0x19
    rdi = t67;

    // 0x141642954: or rbx, rdi
    rbx = t68;

    // 0x141642957: mov rsi, rdx
    rsi = v4115;

    // 0x14164295e: add esi, r8d
    rsi = t69;

    // 0x141642966: seta dil
    rdi = t70;

    // 0x141642973: sete cl
    rcx = t71;

    // 0x141642976: and ecx, eax
    rcx = t72;

    // 0x141642978: or ecx, edi
    rcx = t73;

    // 0x14164297a: add ecx, esi
    rcx = t74;

    // 0x14164297c: and rbx, r9
    rbx = t75;

    // 0x14164297f: shl rcx, 0x32
    rcx = t76;

    // 0x141642983: sub rbx, r12
    rbx = t77;

    // 0x141642986: add rbx, rcx
    rbx = t78;

    // 0x141642989: mov rdx, r15
    rdx = v4075;

    // 0x14164298e: mov rax, qword ptr [rbp - 0x48]
    rax = v3057;

    // 0x141642994: lea r11d, [r15 + rax]
    r11 = t21;

    // 0x141642998: mov rdi, rax
    rdi = v4310;

    // 0x14164299b: mov eax, r11d
    rax = t21;

    // 0x14164299e: sub r11d, ecx
    r11 = t21;

    // 0x1416429a1: sub r11d, ecx
    r11 = t21;

    // 0x1416429ad: mov rdx, rdi
    rdx = v4321;

    // 0x1416429b0: and edi, esi
    rdi = t79;

    // 0x1416429b2: and eax, esi
    rax = t80;

    // 0x1416429b4: and r11d, esi
    r11 = t81;

    // 0x1416429b7: mov r14, r15
    r14 = v4075;

    // 0x1416429c2: mov r12d, edx
    r12 = t21;

    // 0x1416429c5: mov r13, rdx
    r13 = v4347;

    // 0x1416429c8: shr r12d, 0xc
    r12 = t82;

    // 0x1416429cc: lea edx, [r15 + r12]
    rdx = t82;

    // 0x1416429d0: and r12d, esi
    r12 = t83;

    // 0x1416429ef: add edx, r8d
    rdx = t82;

    // 0x1416429f2: mov eax, edx
    rax = t82;

    // 0x1416429f4: and eax, esi
    rax = t84;

    // 0x1416429f6: sub edx, r10d
    rdx = t82;

    // 0x1416429f9: sub edx, r9d
    rdx = t82;

    // 0x1416429fc: and esi, edx
    rsi = t85;

    // 0x1416429fe: shl edx, 0xc
    rdx = t86;

    // 0x141642a01: or edx, r11d
    rdx = t87;

    // 0x141642a0a: mov r11d, r13d
    r11 = t21;

    // 0x141642a0d: shr r11d, 0x18
    r11 = t88;

    // 0x141642a18: seta r12b
    r12 = t89;

    // 0x141642a33: seta al
    rax = t90;

    // 0x141642a43: sete sil
    rsi = t91;

    // 0x141642a50: add r11b, dil
    r11 = t92;

    // 0x141642a53: add r11b, r8b
    r11 = t92;

    // 0x141642a56: sub r11b, r9b
    r11 = t92;

    // 0x141642a59: movzx eax, r11b
    rax = t93;

    // 0x141642a5d: shl eax, 0x18
    rax = t94;

    // 0x141642a60: and edx, 0xffffff
    rdx = t95;

    // 0x141642a66: or edx, eax
    rdx = t96;

    // 0x141642a6f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3191;

    // 0x141642a84: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x141642aa5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2884;

    // 0x141642aa9: mov rdi, r12
    rdi = v4746;

    // 0x141642aac: xor rdi, rax
    rdi = t97;

    // 0x141642aaf: imul rdi, rax
    rdi = t98;

    // 0x141642ab3: mov rcx, rdi
    rcx = v4757;

    // 0x141642ab6: shr rcx, 0x3c
    rcx = t99;

    // 0x141642aba: mov r9, rdi
    r9 = v4757;

    // 0x141642abd: shr r9, 0x20
    r9 = t100;

    // 0x141642ac1: shr r9, cl
    r9 = t101;

    // 0x141642ace: mov r11, r12
    r11 = v4746;

    // 0x141642ad1: mov r14, r12
    r14 = v4746;

    // 0x141642ad4: xor r11, r10
    r11 = t102;

    // 0x141642ad7: imul r11, r10
    r11 = t103;

    // 0x141642adb: mov rcx, r11
    rcx = v4799;

    // 0x141642ade: shr rcx, 0x3c
    rcx = t104;

    // 0x141642ae2: mov r15, r11
    r15 = v4799;

    // 0x141642ae5: shr r15, 0x20
    r15 = t105;

    // 0x141642ae9: shr r15, cl
    r15 = t106;

    // 0x141642aec: mov r12, r9
    r12 = v4779;

    // 0x141642aef: xor r12, rdi
    r12 = t107;

    // 0x141642af2: imul r12, rax
    r12 = t108;

    // 0x141642af6: xor r15, r11
    r15 = t109;

    // 0x141642af9: imul r15, r10
    r15 = t110;

    // 0x141642afd: xor r15, r12
    r15 = t111;

    // 0x141642b0a: xor rdi, r15
    rdi = t112;

    // 0x141642b17: mov r9, r14
    r9 = v4790;

    // 0x141642b1a: mov r10, r14
    r10 = v4790;

    // 0x141642b1d: xor r10, rax
    r10 = t113;

    // 0x141642b20: imul r10, rax
    r10 = t114;

    // 0x141642b24: mov rcx, r10
    rcx = v4881;

    // 0x141642b27: shr rcx, 0x3c
    rcx = t115;

    // 0x141642b2b: mov r11, r10
    r11 = v4881;

    // 0x141642b2e: shr r11, 0x20
    r11 = t116;

    // 0x141642b32: shr r11, cl
    r11 = t117;

    // 0x141642b35: xor r11, r10
    r11 = t118;

    // 0x141642b38: imul r11, rax
    r11 = t119;

    // 0x141642b3c: xor r11, r12
    r11 = t120;

    // 0x141642b49: xor rcx, r11
    rcx = t121;

    // 0x141642b55: or rcx, rdi
    rcx = t122;

    // 0x141642b5f: sete al
    rax = t123;

    // 0x141642b6c: mov r10, r9
    r10 = v4870;

    // 0x141642b6f: xor r10, rdi
    r10 = t124;

    // 0x141642b72: imul r10, rdi
    r10 = t125;

    // 0x141642b76: mov rcx, r10
    rcx = v4985;

    // 0x141642b79: shr rcx, 0x3c
    rcx = t126;

    // 0x141642b7d: mov r11, r10
    r11 = v4985;

    // 0x141642b80: shr r11, 0x20
    r11 = t127;

    // 0x141642b84: shr r11, cl
    r11 = t128;

    // 0x141642b8b: xor r11, r10
    r11 = t129;

    // 0x141642b8e: imul r11, rdi
    r11 = t130;

    // 0x141642b92: xor r11, r12
    r11 = t131;

    // 0x141642ba2: xor rcx, r11
    rcx = t132;

    // 0x141642bac: sete r15b
    r15 = t133;

    // 0x141642bb0: and r15d, eax
    r15 = t134;

    // 0x141642bb3: imul r8, r15
    r8 = t135;

    // 0x141642bb7: add r8, rsi
    r8 = t136;

    // 0x141642bba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2845;

    // 0x141642bcf: imul rax, qword ptr [rbp - 0x90]
    rax = t137;

    // 0x141642bf9: imul rcx, r15
    rcx = t138;

    // 0x141642bfd: add rcx, rsi
    rcx = t139;

    // 0x141642c00: mov rdi, rcx
    rdi = v5149;

    // 0x141642c0d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3206;

    // 0x141642c11: mov rsi, r13
    rsi = v5161;

    // 0x141642c14: xor rsi, rax
    rsi = v5159;

    // 0x141642c1b: mov rcx, rsi
    rcx = v5172;

    // 0x141642c22: mov r11, rsi
    r11 = v5172;

    // 0x141642c36: mov r10, r13
    r10 = v5161;

    // 0x141642c39: xor r10, r8
    r10 = v5201;

    // 0x141642c40: mov rcx, r10
    rcx = v5212;

    // 0x141642c47: mov rdx, r10
    rdx = v5212;

    // 0x141642c69: mov r8, r13
    r8 = v5161;

    // 0x141642c6c: xor r8, rsi
    r8 = v5263;

    // 0x141642c73: mov rcx, r8
    rcx = v5274;

    // 0x141642c7a: mov rax, r8
    rax = v5274;

    // 0x141642c98: mov r8, r13
    r8 = v5161;

    // 0x141642c9b: xor r8, rsi
    r8 = v5321;

    // 0x141642ca2: mov rcx, r8
    rcx = v5332;

    // 0x141642ca9: mov r10, r8
    r10 = v5332;

    // 0x141642d21: mov r10, r13
    r10 = v5161;

    // 0x141642d24: xor r10, r8
    r10 = v5473;

    // 0x141642d2b: mov rcx, r10
    rcx = v5484;

    // 0x141642d32: mov r11, r10
    r11 = v5484;

    // 0x141642d5d: mov rdi, rcx
    rdi = v5545;

    // 0x141642d6e: mov r8, r13
    r8 = v5161;

    // 0x141642d71: xor r8, rsi
    r8 = v5565;

    // 0x141642d78: mov rcx, r8
    rcx = v5576;

    // 0x141642d7f: mov rdx, r8
    rdx = v5576;

    // 0x141642d96: mov r11, r13
    r11 = v5161;

    // 0x141642d99: xor r11, r10
    r11 = v5612;

    // 0x141642da0: mov rcx, r11
    rcx = v5623;

    // 0x141642da7: mov r8, r11
    r8 = v5623;

    // 0x141642dc9: mov r10, r13
    r10 = v5161;

    // 0x141642dcc: xor r10, rsi
    r10 = v5674;

    // 0x141642dd3: mov rcx, r10
    rcx = v5685;

    // 0x141642dda: mov r11, r10
    r11 = v5685;

    // 0x141642de1: shr r11, cl
    r11 = v5700;

    // 0x141642e0e: or r8, rcx
    r8 = v5716;

    // 0x141642e1f: mov r10, r13
    r10 = v5161;

    // 0x141642e22: xor r10, r8
    r10 = v5770;

    // 0x141642e29: mov rcx, r10
    rcx = v5781;

    // 0x141642e30: mov r11, r10
    r11 = v5781;

    // 0x141642e5b: mov r10, rcx
    r10 = v5842;

    // 0x141642e6c: mov r8, r13
    r8 = v5161;

    // 0x141642e6f: xor r8, rsi
    r8 = v5862;

    // 0x141642e76: mov rcx, r8
    rcx = v5873;

    // 0x141642e7d: mov r11, r8
    r11 = v5873;

    // 0x141642e98: mov rcx, r11
    rcx = v5913;

    // 0x141642e9b: sub rcx, rax
    rcx = v5931;

    // 0x141642eab: imul r13, r10
    r13 = v5943;

    // 0x141642eaf: add r13, rax
    r13 = v5951;

    // 0x141642ebc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4091;

    // 0x141642ec0: mov r8, rdi
    r8 = v5965;

    // 0x141642ec3: xor r8, rsi
    r8 = v5963;

    // 0x141642eca: mov rcx, r8
    rcx = v5976;

    // 0x141642ed1: mov rdx, r8
    rdx = v5976;

    // 0x141642ee5: mov r11, rdi
    r11 = v5965;

    // 0x141642ee8: xor r11, r10
    r11 = v6005;

    // 0x141642eef: mov rcx, r11
    rcx = v6016;

    // 0x141642ef6: mov rax, r11
    rax = v6016;

    // 0x141642f1e: mov r10, rcx
    r10 = v6076;

    // 0x141642f32: mov rsi, rdi
    rsi = v5965;

    // 0x141642f35: xor rsi, rdx
    rsi = v6096;

    // 0x141642f3c: mov rcx, rsi
    rcx = v6107;

    // 0x141642f43: mov r8, rsi
    r8 = v6107;

    // 0x141642f6b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x141642f71: mov r14, qword ptr [rbp - 0x28]
    r14 = v2864;

    // 0x141642f8d: mov rcx, r10
    rcx = v6083;

    // 0x141642fa0: mov r10, rdi
    r10 = v5965;

    // 0x141642fa3: xor r10, r8
    r10 = v6223;

    // 0x141642faa: mov rcx, r10
    rcx = v6234;

    // 0x141642fb1: mov r11, r10
    r11 = v6234;

    // 0x141642fe1: mov r10, rcx
    r10 = v6315;

    // 0x141642fee: xor rdi, rdx
    rdi = v6319;

    // 0x141642ff5: mov rcx, rdi
    rcx = v6328;

    // 0x141642ffc: mov rsi, rdi
    rsi = v6328;

    // 0x141643022: mov rax, rsi
    rax = v6388;

    // 0x141643028: sub rax, r9
    rax = v6408;

    // 0x14164303c: lea r8, [r9 + r13]
    r8 = v5955;

    // 0x141643047: add r8, rdx
    r8 = v6438;

    // 0x141643054: mov rax, qword ptr [rbp - 0x18]
    rax = v2884;

    // 0x141643058: xor rax, r10
    rax = t140;

    // 0x14164305b: imul rax, r10
    rax = t141;

    // 0x14164305f: mov rcx, rax
    rcx = v6470;

    // 0x141643062: shr rcx, 0x3c
    rcx = t142;

    // 0x141643066: mov rsi, rax
    rsi = v6470;

    // 0x141643069: mov r11, rax
    r11 = v6470;

    // 0x14164306c: shr rsi, 0x20
    rsi = t143;

    // 0x141643070: shr rsi, cl
    rsi = t144;

    // 0x141643080: xor rsi, r11
    rsi = t145;

    // 0x141643083: imul rsi, r10
    rsi = t146;

    // 0x141643087: xor rsi, r12
    rsi = t147;

    // 0x141643093: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2845;

    // 0x1416430a5: mov rcx, rsi
    rcx = v6522;

    // 0x1416430a8: sub rcx, r13
    rcx = t148;

    // 0x1416430ab: sub rcx, r9
    rcx = v6570;

    // 0x1416430ae: sub rcx, rax
    rcx = v6578;

    // 0x1416430b1: sub rcx, rdx
    rcx = v6586;

    // 0x1416430be: add r14, rcx
    r14 = t149;

    // 0x1416430cb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4075;

    // 0x1416430cf: mov r10, rsi
    r10 = v6614;

    // 0x1416430d2: xor r10, r11
    r10 = v6612;

    // 0x1416430d9: mov rcx, r10
    rcx = v6625;

    // 0x1416430e0: mov r8, r10
    r8 = v6625;

    // 0x1416430f4: mov r12, rsi
    r12 = v6614;

    // 0x1416430f7: xor r12, rbx
    r12 = v6654;

    // 0x1416430fe: mov rcx, r12
    rcx = v6665;

    // 0x141643105: mov r9, r12
    r9 = v6665;

    // 0x141643137: mov r11, rsi
    r11 = v6614;

    // 0x14164313a: xor r11, r8
    r11 = v6732;

    // 0x141643141: mov rcx, r11
    rcx = v6743;

    // 0x141643148: mov rbx, r11
    rbx = v6743;

    // 0x141643169: mov r12, rdi
    r12 = v6542;

    // 0x141643188: mov r11, rsi
    r11 = v6614;

    // 0x14164318b: xor r11, r10
    r11 = v6832;

    // 0x141643192: mov rcx, r11
    rcx = v6843;

    // 0x141643199: mov rbx, r11
    rbx = v6843;

    // 0x1416431a7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5397;

    // 0x1416431ae: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5414;

    // 0x1416431d9: mov r11, rdi
    r11 = v6931;

    // 0x1416431e6: xor rsi, rdi
    rsi = v6935;

    // 0x1416431ed: mov rcx, rsi
    rcx = v6944;

    // 0x1416431f4: mov r15, rsi
    r15 = v6944;

    // 0x14164320f: mov rcx, r15
    rcx = v6993;

    // 0x141643215: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6208;

    // 0x14164321c: sub rcx, rsi
    rcx = v7002;

    // 0x14164321f: sub rcx, rax
    rcx = v7012;

    // 0x141643222: sub rcx, rdx
    rcx = v7020;

    // 0x141643225: sub rcx, r14
    rcx = v7028;

    // 0x141643239: add r13, rsi
    r13 = v7054;

    // 0x14164323c: add r13, rdx
    r13 = v7062;

    // 0x14164323f: add r13, rax
    r13 = v7070;

    // 0x141643242: add r13, r14
    r13 = v7078;

    // 0x141643249: mov r14, r11
    r14 = v6975;

    // 0x141643259: add r13, rdi
    r13 = v7102;

    // 0x141643260: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x141643272: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x141643279: mov rcx, r8
    rcx = v7150;

    // 0x14164327c: and rcx, rbx
    rcx = t150;

    // 0x141643282: or rdx, rcx
    rdx = t151;

    // 0x14164328f: imul rax, rdx
    rax = t152;

    // 0x14164329d: imul rcx, rdx
    rcx = t153;

    // 0x1416432a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5545;

    // 0x1416432a5: or rdx, qword ptr [rbp - 0x70]
    rdx = v5842;

    // 0x1416432a9: mov rsi, rdx
    rsi = v7184;

    // 0x1416432ac: mov r13, rdx
    r13 = v7184;

    // 0x1416432b3: or rsi, qword ptr [rbp - 0x10]
    rsi = v7191;

    // 0x1416432b7: or rsi, qword ptr [rbp - 0x28]
    rsi = v7206;

    // 0x1416432bb: lea rdi, [rcx + r8]
    rdi = t154;

    // 0x1416432bf: imul rsi, rdi
    rsi = v7220;

    // 0x1416432c3: sub rdi, rsi
    rdi = t155;

    // 0x1416432d0: add rdx, rdi
    rdx = t156;

    // 0x1416432d3: add rax, rsi
    rax = t157;

    // 0x1416432d6: sub rcx, rsi
    rcx = t158;

    // 0x1416432d9: mov r10, qword ptr [rbp - 0x18]
    r10 = v6551;

    // 0x1416432ee: add rsi, rcx
    rsi = t159;

    // 0x1416432f1: sub rsi, rdx
    rsi = v7275;

    // 0x1416432fe: add rdi, rsi
    rdi = t160;

    // 0x14164330b: imul rsi, r8
    rsi = t161;

    // 0x14164330f: add rsi, rcx
    rsi = t162;

    // 0x141643312: add rax, rdx
    rax = v7244;

    // 0x141643315: sub rsi, rdx
    rsi = v7307;

    // 0x141643318: mov r11, qword ptr [rbp - 0x60]
    r11 = v6801;

    // 0x141643320: add rax, rdi
    rax = v7315;

    // 0x141643323: sub rsi, rdi
    rsi = v7323;

    // 0x141643326: mov rdi, r9
    rdi = v7129;

    // 0x141643331: mov r8, qword ptr [rbp - 0x48]
    r8 = v3057;

    // 0x141643335: mov edx, r8d
    rdx = t21;

    // 0x141643338: shl edx, cl
    rdx = t163;

    // 0x141643344: add r9, rsi
    r9 = t164;

    // 0x141643347: xor edx, r8d
    rdx = t165;

    // 0x141643352: mov esi, edx
    rsi = t165;

    // 0x141643354: shr esi, cl
    rsi = t166;

    // 0x141643356: xor esi, edx
    rsi = t167;

    // 0x141643360: mov edx, esi
    rdx = t167;

    // 0x141643362: shl edx, cl
    rdx = t168;

    // 0x141643364: mov rdi, r14
    rdi = v7098;

    // 0x14164336f: add r9, rax
    r9 = v7337;

    // 0x141643376: xor edx, esi
    rdx = t169;

    // 0x141643378: not edx
    rdx = t170;

    // 0x141643384: imul rax, rdx
    rax = t171;

    // 0x141643392: imul r14, rdx
    r14 = t172;

    // 0x141643396: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3018;

    // 0x14164339d: sub rax, rdx
    rax = t173;

    // 0x1416433ae: imul rcx, rdx
    rcx = t174;

    // 0x1416433b2: sub r14, rdx
    r14 = t175;

    // 0x1416433b5: add rdx, rax
    rdx = v7523;

    // 0x1416433b8: sub rcx, rax
    rcx = v7539;

    // 0x1416433bb: sub r14, rax
    r14 = v7543;

    // 0x1416433c2: add rdx, rcx
    rdx = v7551;

    // 0x1416433c5: sub r14, rcx
    r14 = v7567;

    // 0x1416433cc: add r14, rdx
    r14 = v7579;

    // 0x1416433dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v3206;

    // 0x1416433e5: mov r8, r13
    r8 = v7193;

    // 0x1416433ec: mov r13, r12
    r13 = v7611;

    // 0x1416433f9: mov r12, r8
    r12 = v7619;

    // 0x141643400: add r12, rcx
    r12 = v7613;

    // 0x141643411: mov r10, qword ptr [rbp - 0x110]
    r10 = v3247;

    // 0x141643418: mov rax, r10
    rax = v7647;

    // 0x14164341b: xor rax, r11
    rax = v7645;

    // 0x141643422: mov rcx, rax
    rcx = v7658;

    // 0x141643429: mov rsi, rax
    rsi = v7658;

    // 0x141643440: mov rdx, r10
    rdx = v7647;

    // 0x141643443: xor rdx, r9
    rdx = v7694;

    // 0x14164344a: mov rcx, rdx
    rcx = v7705;

    // 0x141643451: mov rax, rdx
    rax = v7705;

    // 0x141643473: mov r9, r10
    r9 = v7647;

    // 0x141643476: xor r9, rdx
    r9 = v7756;

    // 0x14164347d: mov rcx, r9
    rcx = v7767;

    // 0x141643484: mov r11, r9
    r11 = v7767;

    // 0x1416434b2: or rdx, rcx
    rdx = v7798;

    // 0x1416434bf: xor r10, rax
    r10 = v7839;

    // 0x1416434c6: mov rcx, r10
    rcx = v7848;

    // 0x1416434cd: mov r9, r10
    r9 = v7848;

    // 0x1416434ee: mov r9, qword ptr [rbp - 0x10]
    r9 = v6180;

    // 0x1416434f2: or r9, qword ptr [rbp - 0x28]
    r9 = v6359;

    // 0x1416434fe: add rax, r8
    rax = v7641;

    // 0x141643503: or rcx, rdx
    rcx = v7832;

    // 0x14164350d: add rbx, rax
    rbx = v7919;

    // 0x141643510: add rbx, rsi
    rbx = v7941;

    // 0x141643517: mov r10, r9
    r10 = v7906;

    // 0x14164351e: sub r8, rbx
    r8 = v7641;

    // 0x141643521: add rdi, r8
    rdi = v7976;

    // 0x141643524: mov r9, qword ptr [rbp - 0x18]
    r9 = v6551;

    // 0x14164352c: sub rax, rbx
    rax = v7919;

    // 0x14164352f: sub rax, rdi
    rax = v7998;

    // 0x14164353c: add rcx, rax
    rcx = v8014;

    // 0x14164354d: add rax, r8
    rax = v7976;

    // 0x141643550: add rbx, r12
    rbx = v7633;

    // 0x141643553: sub rax, rdi
    rax = v8030;

    // 0x141643556: add rbx, rdi
    rbx = v7994;

    // 0x141643559: mov r13, qword ptr [rbp - 0x60]
    r13 = v6801;

    // 0x141643561: sub rax, rcx
    rax = v8046;

    // 0x141643564: add rbx, rcx
    rbx = v8064;

    // 0x141643567: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7098;

    // 0x14164356f: add rbx, rax
    rbx = v8086;

    // 0x14164357c: imul rax, qword ptr [rbp - 0x118]
    rax = t176;

    // 0x141643584: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5048;

    // 0x14164358b: or rcx, qword ptr [rbp - 0xe8]
    rcx = t177;

    // 0x141643592: setne cl
    rcx = t178;

    // 0x141643595: or cl, byte ptr [rbp - 2]
    rcx = t179;

    // 0x141643598: movzx edx, cl
    rdx = t180;

    // 0x14164359b: or rdx, rsi
    rdx = v8124;

    // 0x14164359e: imul rdx, qword ptr [rbp - 0x120]
    rdx = t181;

    // 0x1416435a6: add rdx, rax
    rdx = t182;

    // 0x1416435a9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6297;

    // 0x1416435b7: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x1416435c0: mov rax, qword ptr [rbp - 0x80]
    rax = v3643;

    // 0x1416435da: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1416435e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7110;

    // 0x1416435e9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7481;

    // 0x141643607: setne cl
    rcx = t183;

    // 0x141643614: mov r11, qword ptr [rbp - 0x78]
    r11 = v3178;

    // 0x14164361b: mov r8, qword ptr [rbp - 0x50]
    r8 = v7184;

    // 0x14164361f: imul rsi, r8
    rsi = v8264;

    // 0x141643623: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4091;

    // 0x14164362d: mov rdi, rdx
    rdi = v8288;

    // 0x141643641: mov r14, r10
    r14 = v7970;

    // 0x141643648: add rdx, rsi
    rdx = v8274;

    // 0x14164365c: mov rax, qword ptr [rbp - 0xb0]
    rax = v6522;

    // 0x141643663: sub rax, rdx
    rax = t184;

    // 0x141643666: sub rax, rsi
    rax = v8349;

    // 0x141643673: add r9, rax
    r9 = t185;

    // 0x14164367d: sub r15, rsi
    r15 = v8379;

    // 0x141643680: sub r15, r9
    r15 = v8387;

    // 0x14164369a: imul r10, r8
    r10 = v8413;

    // 0x1416436af: sub r10, rdi
    r10 = v8415;

    // 0x1416436c7: mov r15, qword ptr [rbp - 0x18]
    r15 = v6551;

    // 0x1416436cf: sub r10, r8
    r10 = v8433;

    // 0x1416436df: mov rax, r13
    rax = v8062;

    // 0x1416436e6: sub r10, r14
    r10 = v8459;

    // 0x1416436f6: mov r10, qword ptr [rbp - 0x38]
    r10 = v7098;

    // 0x141643702: or r10, rax
    r10 = v8477;

    // 0x141643705: or cl, byte ptr [rbp - 1]
    rcx = t183;

    // 0x141643708: and cl, byte ptr [rbp - 0x40]
    rcx = t183;

    // 0x14164370e: or rax, r15
    rax = v8532;

    // 0x141643711: or rax, r10
    rax = v8534;

    // 0x141643714: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3219;

    // 0x14164371b: imul rcx, rax
    rcx = v8548;

    // 0x14164371f: add rcx, qword ptr [rbp - 0x80]
    rcx = v8550;

    // 0x14164372b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3221;

    // 0x141643732: mov r15, qword ptr [rbp - 0x128]
    r15 = v3744;

    // 0x141643739: sub rcx, r15
    rcx = v8573;

    // 0x14164373c: imul rcx, rax
    rcx = v8577;

    // 0x141643740: add rcx, r15
    rcx = v8585;

    // 0x14164374b: mov rax, qword ptr [rbp - 0x90]
    rax = v3234;

    // 0x14164375c: imul rcx, rax
    rcx = t186;

    // 0x141643764: add rcx, rax
    rcx = v8608;

    // 0x141643772: add rdx, rsi
    rdx = v8639;

    // 0x141643775: add rdx, r9
    rdx = v8647;

    // 0x141643785: add rax, rbx
    rax = v8665;

    // 0x141643790: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5429;

    // 0x141643797: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5913;

    // 0x1416437ae: imul rax, qword ptr [rbp - 0x70]
    rax = v8706;

    // 0x1416437ef: add rax, rdx
    rax = v8783;

    // 0x141643810: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3193;

    // 0x141643827: add rcx, rax
    rcx = v8836;

    // 0x14164383c: imul rax, qword ptr [rbp - 0x50]
    rax = v8863;

    // 0x141643844: add rax, rdi
    rax = v8869;

    // 0x141643847: add rax, r8
    rax = v8877;

    // 0x14164384a: add rax, r14
    rax = v8885;

    // 0x14164384d: add rax, r13
    rax = v8893;

    // 0x141643868: pop rbp
    rbp = v2057;

    // 0x141af85d9: mov rbp, rsp
    rbp = v8940;

    // 0x141af85e3: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141af85f2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141af85fe: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8090;

    // 0x141af860a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v8791;

    // 0x141af8619: sub r8, r9
    r8 = t187;

    // 0x141af866d: mov r10, rdx
    r10 = v9091;

    // 0x141af8670: xor r10, rsi
    r10 = v9093;

    // 0x141af8677: mov rcx, r10
    rcx = v9104;

    // 0x141af867e: mov rax, r10
    rax = v9104;

    // 0x141af8692: mov rbx, rdx
    rbx = v9091;

    // 0x141af8695: xor rbx, r11
    rbx = v9133;

    // 0x141af869c: mov rcx, rbx
    rcx = v9144;

    // 0x141af86a3: mov r14, rbx
    r14 = v9144;

    // 0x141af86e8: mov r11, rdx
    r11 = v9091;

    // 0x141af86f2: xor r11, r10
    r11 = v9235;

    // 0x141af86f9: mov rcx, r11
    rcx = v9257;

    // 0x141af8700: mov r14, r11
    r14 = v9257;

    // 0x141af8711: mov r13, rax
    r13 = v9180;

    // 0x141af873f: xor rdx, r10
    rdx = v9345;

    // 0x141af8746: mov rcx, rdx
    rcx = v9354;

    // 0x141af874d: mov rbx, rdx
    rbx = v9354;

    // 0x141af8772: mov rcx, qword ptr [r12]
    rcx = v8199;

    // 0x141af877d: mov rcx, qword ptr [r12 + 8]
    rcx = v8212;

    // 0x141af8786: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7599;

    // 0x141af8792: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141af87a1: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x141af87a9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v8554;

    // 0x141af87b5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v8589;

    // 0x141af87c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8620;

    // 0x141af87cd: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8673;

    // 0x141af87dc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8988;

    // 0x141af87f3: imul rdi, rcx
    rdi = v9083;

    // 0x141af8814: mov r12, qword ptr [rbp - 0x10]
    r12 = v9030;

    // 0x141af8892: mov rax, qword ptr [rbp - 0x18]
    rax = v8975;

    // 0x141af88c4: imul r8, rcx
    r8 = v9747;

    // 0x141af88d5: sub rdx, r9
    rdx = v9769;

    // 0x141af88de: add r11, r9
    r11 = v9793;

    // 0x141af88e1: mov rsi, r12
    rsi = v9585;

    // 0x141af88e8: add r11, rdx
    r11 = v9801;

    // 0x141af88f5: mov r12, r15
    r12 = v9001;

    // 0x141af892c: add r9, rdx
    r9 = v9871;

    // 0x141af8939: mov rdi, r10
    rdi = v9474;

    // 0x141af893c: xor rdi, rsi
    rdi = t188;

    // 0x141af893f: imul rdi, rsi
    rdi = t189;

    // 0x141af8943: mov rcx, rdi
    rcx = v9902;

    // 0x141af8946: shr rcx, 0x3c
    rcx = t190;

    // 0x141af894a: mov rdx, rdi
    rdx = v9902;

    // 0x141af894d: shr rdx, 0x20
    rdx = t191;

    // 0x141af8951: shr rdx, cl
    rdx = t192;

    // 0x141af8954: xor rdx, rdi
    rdx = t193;

    // 0x141af8961: mov rbx, r10
    rbx = v9474;

    // 0x141af8964: xor rbx, r8
    rbx = t194;

    // 0x141af8967: imul rbx, r8
    rbx = t195;

    // 0x141af896b: mov rcx, rbx
    rcx = v9949;

    // 0x141af896e: shr rcx, 0x3c
    rcx = t196;

    // 0x141af8972: mov rdi, rbx
    rdi = v9949;

    // 0x141af8975: shr rdi, 0x20
    rdi = t197;

    // 0x141af8979: shr rdi, cl
    rdi = t198;

    // 0x141af897c: imul rdx, rsi
    rdx = t199;

    // 0x141af8980: xor rdi, rbx
    rdi = t200;

    // 0x141af8983: imul rdi, r8
    rdi = t201;

    // 0x141af8987: xor rdi, rdx
    rdi = t202;

    // 0x141af8994: mov rbx, r10
    rbx = v9474;

    // 0x141af8997: xor rbx, r8
    rbx = t203;

    // 0x141af899a: imul rbx, r8
    rbx = t204;

    // 0x141af899e: mov rcx, rbx
    rcx = v10011;

    // 0x141af89a1: shr rcx, 0x3c
    rcx = t205;

    // 0x141af89a5: mov r14, rbx
    r14 = v10011;

    // 0x141af89a8: shr r14, 0x20
    r14 = t206;

    // 0x141af89ac: shr r14, cl
    r14 = t207;

    // 0x141af89b9: add rsi, rdi
    rsi = t208;

    // 0x141af89bc: xor r14, rbx
    r14 = t209;

    // 0x141af89bf: imul r14, r8
    r14 = t210;

    // 0x141af89c3: xor r14, rdx
    r14 = t211;

    // 0x141af89d0: xor r8, r14
    r8 = t212;

    // 0x141af89dd: mov rbx, r10
    rbx = v9474;

    // 0x141af89e4: xor rbx, rdi
    rbx = t213;

    // 0x141af89e7: imul rbx, rdi
    rbx = t214;

    // 0x141af89eb: mov rcx, rbx
    rcx = v10099;

    // 0x141af89ee: shr rcx, 0x3c
    rcx = t215;

    // 0x141af89f2: mov r14, rbx
    r14 = v10099;

    // 0x141af89f5: shr r14, 0x20
    r14 = t216;

    // 0x141af89f9: shr r14, cl
    r14 = t217;

    // 0x141af89fc: xor r14, rbx
    r14 = t218;

    // 0x141af89ff: imul r14, rdi
    r14 = t219;

    // 0x141af8a03: xor r14, rdx
    r14 = t220;

    // 0x141af8a10: xor rcx, r14
    rcx = t221;

    // 0x141af8a15: or rcx, r8
    rcx = t222;

    // 0x141af8a18: sete dil
    rdi = t223;

    // 0x141af8a26: mov rbx, r10
    rbx = v9474;

    // 0x141af8a29: xor rbx, r8
    rbx = t224;

    // 0x141af8a2c: imul rbx, r8
    rbx = t225;

    // 0x141af8a30: mov rcx, rbx
    rcx = v10182;

    // 0x141af8a33: shr rcx, 0x3c
    rcx = t226;

    // 0x141af8a37: mov r14, rbx
    r14 = v10182;

    // 0x141af8a3a: shr r14, 0x20
    r14 = t227;

    // 0x141af8a3e: shr r14, cl
    r14 = t228;

    // 0x141af8a41: xor r14, rbx
    r14 = t229;

    // 0x141af8a44: imul r14, r8
    r14 = t230;

    // 0x141af8a48: xor r14, rdx
    r14 = t231;

    // 0x141af8a5b: sete r10b
    r10 = t232;

    // 0x141af8a5f: and r10d, edi
    r10 = t233;

    // 0x141af8a62: imul r10, rsi
    r10 = t234;

    // 0x141af8a70: mov rax, qword ptr [rbp - 0x28]
    rax = v8988;

    // 0x141af8a74: mov rdi, rax
    rdi = v10262;

    // 0x141af8a77: xor rdi, rdx
    rdi = v10260;

    // 0x141af8a7e: mov rcx, rdi
    rcx = v10273;

    // 0x141af8a85: mov rsi, rdi
    rsi = v10273;

    // 0x141af8a99: mov r14, rax
    r14 = v10262;

    // 0x141af8a9c: xor r14, rbx
    r14 = v10302;

    // 0x141af8aa3: mov rcx, r14
    rcx = v10313;

    // 0x141af8aaa: mov r15, r14
    r15 = v10313;

    // 0x141af8ad2: mov r14, rcx
    r14 = v10373;

    // 0x141af8ae6: mov rdi, rax
    rdi = v10262;

    // 0x141af8ae9: xor rdi, rdx
    rdi = v10393;

    // 0x141af8af0: mov rcx, rdi
    rcx = v10404;

    // 0x141af8af7: mov rbx, rdi
    rbx = v10404;

    // 0x141af8b3d: sub r8, r10
    r8 = t235;

    // 0x141af8b40: add r8, 0x27638
    r8 = t236;

    // 0x141af8b47: imul r8, rcx
    r8 = v10514;

    // 0x141af8b4b: mov rcx, r14
    rcx = v10380;

    // 0x141af8b5e: mov rdx, rax
    rdx = v10262;

    // 0x141af8b61: mov r14, rax
    r14 = v10262;

    // 0x141af8b64: xor r14, rdi
    r14 = v10537;

    // 0x141af8b6b: mov rcx, r14
    rcx = v10550;

    // 0x141af8b72: mov r15, r14
    r15 = v10550;

    // 0x141af8bb9: mov r14, rcx
    r14 = v10643;

    // 0x141af8bca: mov rdi, rdx
    rdi = v10539;

    // 0x141af8bcd: xor rdi, rax
    rdi = v10663;

    // 0x141af8bd4: mov rcx, rdi
    rcx = v10674;

    // 0x141af8bdb: mov rdx, rdi
    rdx = v10674;

    // 0x141af8bf6: mov rax, qword ptr [rbp - 0x90]
    rax = v9422;

    // 0x141af8bfd: add rax, r10
    rax = t237;

    // 0x141af8c04: add r10, r8
    r10 = t238;

    // 0x141af8c07: mov rax, rdx
    rax = v10714;

    // 0x141af8c0a: sub rax, r10
    rax = t239;

    // 0x141af8c17: add r13, rax
    r13 = t240;

    // 0x141af8c24: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9476;

    // 0x141af8c28: mov rdi, rdx
    rdi = v10783;

    // 0x141af8c2b: xor rdi, rsi
    rdi = t241;

    // 0x141af8c2e: imul rdi, rsi
    rdi = t242;

    // 0x141af8c32: mov rcx, rdi
    rcx = v10794;

    // 0x141af8c35: shr rcx, 0x3c
    rcx = t243;

    // 0x141af8c39: mov rax, rdi
    rax = v10794;

    // 0x141af8c3c: shr rax, 0x20
    rax = t244;

    // 0x141af8c40: shr rax, cl
    rax = t245;

    // 0x141af8c4d: mov r11, rdx
    r11 = v10783;

    // 0x141af8c50: mov r15, rdx
    r15 = v10783;

    // 0x141af8c53: xor r11, r9
    r11 = t246;

    // 0x141af8c56: imul r11, r9
    r11 = t247;

    // 0x141af8c5a: mov rcx, r11
    rcx = v10836;

    // 0x141af8c5d: shr rcx, 0x3c
    rcx = t248;

    // 0x141af8c61: mov rbx, r11
    rbx = v10836;

    // 0x141af8c64: shr rbx, 0x20
    rbx = t249;

    // 0x141af8c68: shr rbx, cl
    rbx = t250;

    // 0x141af8c6b: xor rax, rdi
    rax = t251;

    // 0x141af8c6e: imul rax, rsi
    rax = t252;

    // 0x141af8c72: xor rbx, r11
    rbx = t253;

    // 0x141af8c75: imul rbx, r9
    rbx = t254;

    // 0x141af8c79: xor rbx, rax
    rbx = t255;

    // 0x141af8c86: xor rcx, rbx
    rcx = t256;

    // 0x141af8c89: mov rbx, rcx
    rbx = v10896;

    // 0x141af8c9d: mov rdi, rdx
    rdi = v10783;

    // 0x141af8ca0: xor rdi, rsi
    rdi = t257;

    // 0x141af8ca3: imul rdi, rsi
    rdi = t258;

    // 0x141af8ca7: mov rcx, rdi
    rcx = v10927;

    // 0x141af8caa: shr rcx, 0x3c
    rcx = t259;

    // 0x141af8cae: mov r9, rdi
    r9 = v10927;

    // 0x141af8cb1: shr r9, 0x20
    r9 = t260;

    // 0x141af8cb5: shr r9, cl
    r9 = t261;

    // 0x141af8cb8: xor r9, rdi
    r9 = t262;

    // 0x141af8cbb: imul r9, rsi
    r9 = t263;

    // 0x141af8cbf: xor r9, rax
    r9 = t264;

    // 0x141af8ccc: xor rsi, r9
    rsi = t265;

    // 0x141af8ce1: mov dl, byte ptr [rbp - 0x30]
    rdx = t266;

    // 0x141af8ce4: mov ecx, edx
    rcx = t267;

    // 0x141af8ce6: and cl, r12b
    rcx = t268;

    // 0x141af8ce9: add r10, r13
    r10 = v10753;

    // 0x141af8cf6: sub r11, r10
    r11 = t269;

    // 0x141af8d07: mov rcx, rbx
    rcx = v10903;

    // 0x141af8d0a: or rcx, rsi
    rcx = t270;

    // 0x141af8d0d: sete bl
    rbx = t271;

    // 0x141af8d1a: mov r9, r15
    r9 = v10827;

    // 0x141af8d1d: mov rdi, r15
    rdi = v10827;

    // 0x141af8d20: xor rdi, rsi
    rdi = t272;

    // 0x141af8d23: imul rdi, rsi
    rdi = t273;

    // 0x141af8d27: mov rcx, rdi
    rcx = v11080;

    // 0x141af8d2a: shr rcx, 0x3c
    rcx = t274;

    // 0x141af8d2e: mov r14, rdi
    r14 = v11080;

    // 0x141af8d31: shr r14, 0x20
    r14 = t275;

    // 0x141af8d35: shr r14, cl
    r14 = t276;

    // 0x141af8d38: xor r14, rdi
    r14 = t277;

    // 0x141af8d3b: imul r14, rsi
    r14 = t278;

    // 0x141af8d3f: and bl, dl
    rbx = t279;

    // 0x141af8d41: xor r14, rax
    r14 = t280;

    // 0x141af8d51: xor rcx, r14
    rcx = t281;

    // 0x141af8d58: sete r15b
    r15 = t282;

    // 0x141af8d66: mov rdi, r9
    rdi = v11069;

    // 0x141af8d69: xor rdi, rsi
    rdi = t283;

    // 0x141af8d6c: imul rdi, rsi
    rdi = t284;

    // 0x141af8d70: mov rcx, rdi
    rcx = v11174;

    // 0x141af8d73: shr rcx, 0x3c
    rcx = t285;

    // 0x141af8d77: mov r14, rdi
    r14 = v11174;

    // 0x141af8d7a: shr r14, 0x20
    r14 = t286;

    // 0x141af8d7e: shr r14, cl
    r14 = t287;

    // 0x141af8d87: xor r14, rdi
    r14 = t288;

    // 0x141af8d8a: imul r14, rsi
    r14 = t289;

    // 0x141af8d8e: xor r14, rax
    r14 = t290;

    // 0x141af8d91: sub r14, r10
    r14 = t291;

    // 0x141af8d94: sub r14, r11
    r14 = v11230;

    // 0x141af8da1: add r9, r14
    r9 = t292;

    // 0x141af8dae: mov r12, qword ptr [rbp - 0x28]
    r12 = v8988;

    // 0x141af8db2: mov rbx, r12
    rbx = v11258;

    // 0x141af8db5: xor rbx, rdi
    rbx = v11256;

    // 0x141af8dbc: mov rcx, rbx
    rcx = v11269;

    // 0x141af8dc3: mov r14, rbx
    r14 = v11269;

    // 0x141af8de6: sub rsi, r10
    rsi = t293;

    // 0x141af8de9: sub rsi, rax
    rsi = v11317;

    // 0x141af8dfd: mov r13, r12
    r13 = v11258;

    // 0x141af8e00: xor r13, rbx
    r13 = v11344;

    // 0x141af8e07: mov rcx, r13
    rcx = v11355;

    // 0x141af8e0e: mov rdi, r13
    rdi = v11355;

    // 0x141af8e15: shr rdi, cl
    rdi = v11370;

    // 0x141af8e39: mov rax, r12
    rax = v11258;

    // 0x141af8e3c: xor rax, r13
    rax = v11411;

    // 0x141af8e43: mov rcx, rax
    rcx = v11422;

    // 0x141af8e4a: mov r14, rax
    r14 = v11422;

    // 0x141af8e68: mov rax, r12
    rax = v11258;

    // 0x141af8e6b: xor rax, rdx
    rax = v11469;

    // 0x141af8e72: mov rcx, rax
    rcx = v11480;

    // 0x141af8e79: mov r13, rax
    r13 = v11480;

    // 0x141af8e80: shr r13, cl
    r13 = v11495;

    // 0x141af8eaa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9825;

    // 0x141af8eb3: mov r12, qword ptr [rbp - 0x10]
    r12 = v9030;

    // 0x141af8ee4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9091;

    // 0x141af8eeb: xor rdi, rax
    rdi = v11614;

    // 0x141af8ef2: mov rcx, rdi
    rcx = v11625;

    // 0x141af8ef9: mov rdx, rdi
    rdx = v11625;

    // 0x141af8f15: sub rdx, r10
    rdx = t294;

    // 0x141af8f18: sub rdx, r11
    rdx = v11686;

    // 0x141af8f1b: sub rdx, r9
    rdx = v11694;

    // 0x141af8f1e: sub rdx, rsi
    rdx = v11702;

    // 0x141af8f2b: add rax, rdx
    rax = t295;

    // 0x141af8f2e: add r8, qword ptr [rbp - 0x20]
    r8 = t296;

    // 0x141af8f32: add r8, qword ptr [rbp - 0xb8]
    r8 = v11728;

    // 0x141af8f39: add r8, qword ptr [rbp - 0xa8]
    r8 = v11736;

    // 0x141af8f40: add r8, rsi
    r8 = v11744;

    // 0x141af8f4d: add rcx, r8
    rcx = t297;

    // 0x141af8f54: add rcx, rax
    rcx = v11762;

    // 0x141af8f57: mov r12, rcx
    r12 = v11774;

    // 0x141af8f68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9825;

    // 0x141af8f6f: mov rax, qword ptr [rbp - 0x40]
    rax = v9435;

    // 0x141af8f73: mov r11, qword ptr [rbp - 0x18]
    r11 = v8975;

    // 0x141af8f77: sub rax, r11
    rax = t298;

    // 0x141af8f7a: sub rax, rsi
    rax = t299;

    // 0x141af8f87: add r9, rax
    r9 = t300;

    // 0x141af8f8a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10619;

    // 0x141af8fa6: mov r10, qword ptr [rbp - 0x100]
    r10 = v9672;

    // 0x141af8fbd: or r15, qword ptr [rbp - 0xc0]
    r15 = v11039;

    // 0x141af8fcd: mov rdx, r15
    rdx = v11887;

    // 0x141af8fd0: or rdx, r13
    rdx = v11574;

    // 0x141af8fd6: or rdx, rax
    rdx = v11928;

    // 0x141af8fea: mov r13, rdi
    r13 = v11797;

    // 0x141af8ff0: sub rax, r9
    rax = v11952;

    // 0x141af9003: add rsi, r9
    rsi = v11978;

    // 0x141af9017: add rax, rdi
    rax = v11996;

    // 0x141af901a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9476;

    // 0x141af901e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9448;

    // 0x141af9025: sub rsi, rdi
    rsi = t301;

    // 0x141af902c: add rsi, rdi
    rsi = v12018;

    // 0x141af902f: mov rdi, rsi
    rdi = v12032;

    // 0x141af9032: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11143;

    // 0x141af9036: or rcx, qword ptr [rbp - 0xc8]
    rcx = t302;

    // 0x141af903d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9515;

    // 0x141af9051: or rcx, qword ptr [rbp - 0xd0]
    rcx = t303;

    // 0x141af9058: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8197;

    // 0x141af9067: setne sil
    rsi = t304;

    // 0x141af906b: or sil, bl
    rsi = t305;

    // 0x141af906e: and sil, r8b
    rsi = t306;

    // 0x141af9088: mov rax, qword ptr [rbp - 0x118]
    rax = v9461;

    // 0x141af90a0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10491;

    // 0x141af90a7: imul r9, rcx
    r9 = v12169;

    // 0x141af90ae: sub rax, qword ptr [rbp - 0x78]
    rax = t307;

    // 0x141af90b2: add rax, r8
    rax = t308;

    // 0x141af90bf: add r8, rax
    r8 = t309;

    // 0x141af90cf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8988;

    // 0x141af90e3: mov rdi, r14
    rdi = v11661;

    // 0x141af90e6: or rdi, rdx
    rdi = v11930;

    // 0x141af90fa: mov r11, qword ptr [rbp - 0x40]
    r11 = v11849;

    // 0x141af90fe: or r11, r10
    r11 = v11867;

    // 0x141af9101: add rdi, r15
    rdi = v12255;

    // 0x141af9104: xor r15, qword ptr [rbp - 0x80]
    r15 = t310;

    // 0x141af9108: mov r10, qword ptr [rbp - 0x50]
    r10 = v9502;

    // 0x141af910c: sub r10, r15
    r10 = t311;

    // 0x141af9124: sub rax, r15
    rax = t312;

    // 0x141af9127: sub rax, r10
    rax = v12321;

    // 0x141af9134: add r13, rax
    r13 = t313;

    // 0x141af9137: mov rax, rcx
    rax = v12171;

    // 0x141af9144: imul rax, rcx
    rax = v12349;

    // 0x141af9148: mov r12, qword ptr [rbp - 0xb0]
    r12 = v11574;

    // 0x141af914f: mov rdx, r11
    rdx = v12265;

    // 0x141af9152: or rdx, r12
    rdx = v12355;

    // 0x141af9155: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10643;

    // 0x141af9159: or rdx, rcx
    rdx = v12366;

    // 0x141af915c: mov r11, qword ptr [rbp - 0x38]
    r11 = v11887;

    // 0x141af9160: or rdx, r11
    rdx = v12375;

    // 0x141af9174: sub rax, r10
    rax = v12351;

    // 0x141af9188: sub rax, rbx
    rax = v12398;

    // 0x141af919c: sub rax, r11
    rax = v12420;

    // 0x141af919f: mov rcx, rax
    rcx = v12442;

    // 0x141af91b3: or rdx, r14
    rdx = v11661;

    // 0x141af91be: or r14, r12
    r14 = v12355;

    // 0x141af91c1: movzx esi, sil
    rsi = t314;

    // 0x141af91c5: or r14, rsi
    r14 = v12490;

    // 0x141af91c8: imul r14, qword ptr [rbp - 0x98]
    r14 = t315;

    // 0x141af91d0: add r14, qword ptr [rbp - 0x88]
    r14 = t316;

    // 0x141af91d7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8197;

    // 0x141af91e2: add r8, qword ptr [rbp - 0x78]
    r8 = v9474;

    // 0x141af91f4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9489;

    // 0x141af91f8: sub rsi, r15
    rsi = t317;

    // 0x141af91ff: add rdx, r15
    rdx = v12280;

    // 0x141af9209: mov rdx, rcx
    rdx = v12511;

    // 0x141af920c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12297;

    // 0x141af9210: add rcx, r15
    rcx = v12280;

    // 0x141af9213: add r13, rcx
    r13 = v12591;

    // 0x141af922b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9422;

    // 0x141af924e: sub rdi, rsi
    rdi = v12629;

    // 0x141af9251: mov r8, rdi
    r8 = v12659;

    // 0x141af9265: add rsi, rcx
    rsi = v12620;

    // 0x141af9275: add rcx, rdi
    rcx = v12693;

    // 0x141af927f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12150;

    // 0x141af9283: add rcx, qword ptr [rbp - 0x20]
    rcx = t318;

    // 0x141af928e: add r9, r10
    r9 = v12177;

    // 0x141af9291: add r9, rbx
    r9 = v12741;

    // 0x141af9294: add r9, r11
    r9 = v12749;

    // 0x141af9297: add r9, rax
    r9 = v12757;

    // 0x141af92a7: add rax, qword ptr [rbp - 0x10]
    rax = t319;

    // 0x141af92ab: mov r12, rdx
    r12 = v12587;

    // 0x141af92b5: pop rbp
    rbp = v8935;

    // 0x1403b4b55: mov rsp, r12
    rsp = v12791;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12008;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12040;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12503;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12524;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12272;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8137;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8554;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12568;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12599;

    // 0x14038d2f8: pop rax
    rax = v12851;

    // 0x14038d313: pop rax
    rax = v13119;

    // 0x14038d3d5: pop rbx
    rbx = v12869;

    // 0x14038d3d6: pop rax
    rax = v13166;

    // 0x1401ffbe7: mov rax, qword ptr [r12 + 0xb8]
    rax = v13228;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13544;

    // 0x14038efcd: mov rsp, r12
    rsp = v13511;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t320;
    zmm0 = t321;
    zmm0 = t322;
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;

    // 0x14038f004: mov r12, rsp
    r12 = v13584;

    // 0x141dbc31b: mov rbp, rsp
    rbp = v14578;

    // 0x141dbc323: mov r10, qword ptr [r12 + 0x48]
    r10 = v12831;

    // 0x141dbc328: mov rdi, qword ptr [r12 + 0x80]
    rdi = v12839;

    // 0x141dbc349: mov r8, qword ptr [r12 + 0xf8]
    r8 = v12855;

    // 0x141dbc351: mov r9, qword ptr [r12 + 0x148]
    r9 = v13241;

    // 0x141dbc359: mov r11, qword ptr [r12 + 0x150]
    r11 = v12871;

    // 0x141dbc361: mov rsi, qword ptr [r12 + 0x168]
    rsi = v12875;

    // 0x141dbc3a3: sete r14b
    r14 = t330;

    // 0x141dbc3ab: mov r15, r9
    r15 = v14724;

    // 0x141dbc3ae: cmove r15, rdi
    r15 = v14737;

    // 0x141dbc3b2: cmove r8, rsi
    r8 = v14622;

    // 0x141dbc3c9: cmovne rbx, rdi
    rbx = v14737;

    // 0x141dbc3cd: cmovne r9, r10
    r9 = v14606;

    // 0x141dbc3e5: mov r15, rsi
    r15 = v14622;

    // 0x141dbc3e8: xor r15, r10
    r15 = t331;

    // 0x141dbc40c: cmovne r14, rbx
    r14 = v14830;

    // 0x141dbc410: cmovne r15, rcx
    r15 = v14604;

    // 0x141dbc450: cmove rax, rdi
    rax = v14815;

    // 0x141dbc458: pop rbp
    rbp = v12861;

    // 0x142a19aae: mov rbp, rsp
    rbp = v14950;

    // 0x142a19ab2: mov rcx, qword ptr [r12]
    rcx = v14834;

    // 0x142a19ab6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x142a19ac6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x142a19ace: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x142a19ad6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t332;

    // 0x142a19af1: mov r11, r8
    r11 = v14995;

    // 0x142a19af4: cmove r11, r10
    r11 = v15012;

    // 0x142a19afb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v14743;

    // 0x142a19b17: cmovne r9, r10
    r9 = v15012;

    // 0x142a19b1b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v14773;

    // 0x142a19b42: cmovne rsi, r10
    rsi = v15012;

    // 0x142a19b49: cmovne rdx, rcx
    rdx = v14976;

    // 0x142a19b5e: cmove rax, r11
    rax = v15079;

    // 0x142a19b66: pop rbp
    rbp = v14945;

    // 0x1401dd1be: mov rbp, rsp
    rbp = v15157;

    // 0x1401dd1c2: mov rcx, qword ptr [r12]
    rcx = v15107;

    // 0x1401dd1c6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x1401dd1d6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x1401dd1de: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1401dd1e6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t333;

    // 0x1401dd201: mov r11, r8
    r11 = v15202;

    // 0x1401dd204: cmove r11, r10
    r11 = v15219;

    // 0x1401dd20b: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15020;

    // 0x1401dd227: cmovne r9, r10
    r9 = v15219;

    // 0x1401dd22b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15056;

    // 0x1401dd252: cmovne rsi, r10
    rsi = v15219;

    // 0x1401dd259: cmovne rdx, rcx
    rdx = v15183;

    // 0x1401dd26e: cmove rax, r11
    rax = v15286;

    // 0x1401dd276: pop rbp
    rbp = v15152;

    // 0x1417f5b5a: mov rbp, rsp
    rbp = v15364;

    // 0x1417f5b5e: mov rcx, qword ptr [r12]
    rcx = v15314;

    // 0x1417f5b62: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x1417f5b72: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x1417f5b7a: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1417f5b82: xor rdx, qword ptr [r12 + 0x80]
    rdx = t334;

    // 0x1417f5b9d: mov r11, r8
    r11 = v15409;

    // 0x1417f5ba0: cmove r11, r10
    r11 = v15426;

    // 0x1417f5ba7: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15227;

    // 0x1417f5bc3: cmovne r9, r10
    r9 = v15426;

    // 0x1417f5bc7: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15263;

    // 0x1417f5bee: cmovne rsi, r10
    rsi = v15426;

    // 0x1417f5bf5: cmovne rdx, rcx
    rdx = v15390;

    // 0x1417f5c0a: cmove rax, r11
    rax = v15493;

    // 0x1417f5c12: pop rbp
    rbp = v15359;

    // 0x141ed6c7e: mov rbp, rsp
    rbp = v15571;

    // 0x141ed6c82: mov rcx, qword ptr [r12]
    rcx = v15521;

    // 0x141ed6c86: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x141ed6c96: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x141ed6c9e: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x141ed6ca6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t335;

    // 0x141ed6cc1: mov r11, r8
    r11 = v15616;

    // 0x141ed6cc4: cmove r11, r10
    r11 = v15633;

    // 0x141ed6ccb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15434;

    // 0x141ed6ce7: cmovne r9, r10
    r9 = v15633;

    // 0x141ed6ceb: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15470;

    // 0x141ed6d12: cmovne rsi, r10
    rsi = v15633;

    // 0x141ed6d19: cmovne rdx, rcx
    rdx = v15597;

    // 0x141ed6d2e: cmove rax, r11
    rax = v15700;

    // 0x141ed6d36: pop rbp
    rbp = v15566;

    // 0x1417864ba: mov rbp, rsp
    rbp = v15778;

    // 0x1417864be: mov rcx, qword ptr [r12]
    rcx = v15728;

    // 0x1417864c2: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x1417864d2: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x1417864da: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1417864e2: xor rdx, qword ptr [r12 + 0x80]
    rdx = t336;

    // 0x1417864fd: mov r11, r8
    r11 = v15823;

    // 0x141786500: cmove r11, r10
    r11 = v15840;

    // 0x141786507: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15641;

    // 0x141786523: cmovne r9, r10
    r9 = v15840;

    // 0x141786527: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15677;

    // 0x14178654e: cmovne rsi, r10
    rsi = v15840;

    // 0x141786555: cmovne rdx, rcx
    rdx = v15804;

    // 0x14178656a: cmove rax, r11
    rax = v15907;

    // 0x141786572: pop rbp
    rbp = v15773;

    // 0x1429ed1b8: mov rbp, rsp
    rbp = v15985;

    // 0x1429ed1bc: mov rcx, qword ptr [r12]
    rcx = v15935;

    // 0x1429ed1c0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x1429ed1d0: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x1429ed1d8: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1429ed1e0: xor rdx, qword ptr [r12 + 0x80]
    rdx = t337;

    // 0x1429ed1fb: mov r11, r8
    r11 = v16030;

    // 0x1429ed1fe: cmove r11, r10
    r11 = v16047;

    // 0x1429ed205: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15848;

    // 0x1429ed221: cmovne r9, r10
    r9 = v16047;

    // 0x1429ed225: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15884;

    // 0x1429ed24c: cmovne rsi, r10
    rsi = v16047;

    // 0x1429ed253: cmovne rdx, rcx
    rdx = v16011;

    // 0x1429ed268: cmove rax, r11
    rax = v16114;

    // 0x1429ed270: pop rbp
    rbp = v15980;

    // 0x142b49f3e: mov rbp, rsp
    rbp = v16192;

    // 0x142b49f42: mov rcx, qword ptr [r12]
    rcx = v16142;

    // 0x142b49f46: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x142b49f56: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x142b49f5e: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x142b49f66: xor rdx, qword ptr [r12 + 0x80]
    rdx = t338;

    // 0x142b49f8a: mov r11, r8
    r11 = v16237;

    // 0x142b49f8d: cmove r11, r10
    r11 = v16254;

    // 0x142b49f94: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16055;

    // 0x142b49fb0: cmovne r9, r10
    r9 = v16254;

    // 0x142b49fb4: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16091;

    // 0x142b49fdb: cmovne rsi, r10
    rsi = v16254;

    // 0x142b49fe2: cmovne rdx, rcx
    rdx = v16218;

    // 0x142b49ff7: cmove rax, r11
    rax = v16321;

    // 0x142b49fff: pop rbp
    rbp = v16187;

    // 0x140236ec4: mov rbp, rsp
    rbp = v16399;

    // 0x140236ec8: mov rcx, qword ptr [r12]
    rcx = v16349;

    // 0x140236ecc: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x140236edc: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x140236ee4: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x140236eec: xor rdx, qword ptr [r12 + 0x80]
    rdx = t339;

    // 0x140236f10: mov r11, r8
    r11 = v16444;

    // 0x140236f13: cmove r11, r10
    r11 = v16461;

    // 0x140236f1a: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16262;

    // 0x140236f36: cmovne r9, r10
    r9 = v16461;

    // 0x140236f3a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16298;

    // 0x140236f61: cmovne rsi, r10
    rsi = v16461;

    // 0x140236f68: cmovne rdx, rcx
    rdx = v16425;

    // 0x140236f7d: cmove rax, r11
    rax = v16528;

    // 0x140236f85: pop rbp
    rbp = v16394;

    // 0x1429a779e: mov rbp, rsp
    rbp = v16606;

    // 0x1429a77a2: mov rcx, qword ptr [r12]
    rcx = v16556;

    // 0x1429a77a6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x1429a77b6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x1429a77be: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1429a77c6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t340;

    // 0x1429a77ea: mov r11, r8
    r11 = v16651;

    // 0x1429a77ed: cmove r11, r10
    r11 = v16668;

    // 0x1429a77f4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16469;

    // 0x1429a7810: cmovne r9, r10
    r9 = v16668;

    // 0x1429a7814: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16505;

    // 0x1429a783b: cmovne rsi, r10
    rsi = v16668;

    // 0x1429a7842: cmovne rdx, rcx
    rdx = v16632;

    // 0x1429a7857: cmove rax, r11
    rax = v16735;

    // 0x1429a785f: pop rbp
    rbp = v16601;

    // 0x141077536: mov rbp, rsp
    rbp = v16813;

    // 0x14107753a: mov rcx, qword ptr [r12]
    rcx = v16763;

    // 0x14107753e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x14107754e: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x141077556: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x14107755e: xor rdx, qword ptr [r12 + 0x80]
    rdx = t341;

    // 0x141077582: mov r11, r8
    r11 = v16858;

    // 0x141077585: cmove r11, r10
    r11 = v16875;

    // 0x14107758c: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16676;

    // 0x1410775a8: cmovne r9, r10
    r9 = v16875;

    // 0x1410775ac: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16712;

    // 0x1410775d3: cmovne rsi, r10
    rsi = v16875;

    // 0x1410775da: cmovne rdx, rcx
    rdx = v16839;

    // 0x1410775ef: cmove rax, r11
    rax = v16942;

    // 0x1410775f7: pop rbp
    rbp = v16808;

    // 0x14018e73d: mov rbp, rsp
    rbp = v17020;

    // 0x14018e741: mov rcx, qword ptr [r12]
    rcx = v16970;

    // 0x14018e745: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x14018e755: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x14018e75d: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x14018e765: xor rdx, qword ptr [r12 + 0x80]
    rdx = t342;

    // 0x14018e789: mov r11, r8
    r11 = v17065;

    // 0x14018e78c: cmove r11, r10
    r11 = v17082;

    // 0x14018e793: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16883;

    // 0x14018e7af: cmovne r9, r10
    r9 = v17082;

    // 0x14018e7b3: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16919;

    // 0x14018e7da: cmovne rsi, r10
    rsi = v17082;

    // 0x14018e7e1: cmovne rdx, rcx
    rdx = v17046;

    // 0x14018e7f6: cmove rax, r11
    rax = v17149;

    // 0x14018e7fe: pop rbp
    rbp = v17015;

    // 0x14014e38e: mov rbp, rsp
    rbp = v17227;

    // 0x14014e392: mov rcx, qword ptr [r12]
    rcx = v17177;

    // 0x14014e396: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x14014e3a6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x14014e3ae: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x14014e3b6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t343;

    // 0x14014e3da: mov r11, r8
    r11 = v17272;

    // 0x14014e3dd: cmove r11, r10
    r11 = v17289;

    // 0x14014e3e4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17090;

    // 0x14014e400: cmovne r9, r10
    r9 = v17289;

    // 0x14014e404: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17126;

    // 0x14014e42b: cmovne rsi, r10
    rsi = v17289;

    // 0x14014e432: cmovne rdx, rcx
    rdx = v17253;

    // 0x14014e447: cmove rax, r11
    rax = v17356;

    // 0x14014e44f: pop rbp
    rbp = v17222;

    // 0x14011357c: mov rbp, rsp
    rbp = v17434;

    // 0x140113580: mov rcx, qword ptr [r12]
    rcx = v17384;

    // 0x140113584: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x140113594: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x14011359c: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x1401135a4: xor rdx, qword ptr [r12 + 0x80]
    rdx = t344;

    // 0x1401135c8: mov r11, r8
    r11 = v17479;

    // 0x1401135cb: cmove r11, r10
    r11 = v17496;

    // 0x1401135d2: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17297;

    // 0x1401135ee: cmovne r9, r10
    r9 = v17496;

    // 0x1401135f2: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17333;

    // 0x140113619: cmovne rsi, r10
    rsi = v17496;

    // 0x140113620: cmovne rdx, rcx
    rdx = v17460;

    // 0x140113635: cmove rax, r11
    rax = v17563;

    // 0x14011363d: pop rbp
    rbp = v17429;

    // 0x14013f4ec: mov rbp, rsp
    rbp = v17641;

    // 0x14013f4f0: mov rcx, qword ptr [r12]
    rcx = v17591;

    // 0x14013f4f4: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x14013f504: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x14013f50c: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x14013f514: xor rdx, qword ptr [r12 + 0x80]
    rdx = t345;

    // 0x14013f538: mov r11, r8
    r11 = v17686;

    // 0x14013f53b: cmove r11, r10
    r11 = v17703;

    // 0x14013f542: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17504;

    // 0x14013f55e: cmovne r9, r10
    r9 = v17703;

    // 0x14013f562: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17540;

    // 0x14013f589: cmovne rsi, r10
    rsi = v17703;

    // 0x14013f590: cmovne rdx, rcx
    rdx = v17667;

    // 0x14013f5a5: cmove rax, r11
    rax = v17770;

    // 0x14013f5ad: pop rbp
    rbp = v17636;

    // 0x142543a1e: mov rbp, rsp
    rbp = v17848;

    // 0x142543a22: mov rcx, qword ptr [r12]
    rcx = v17798;

    // 0x142543a26: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x142543a36: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x142543a3e: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x142543a46: xor rdx, qword ptr [r12 + 0x80]
    rdx = t346;

    // 0x142543a6a: mov r11, r8
    r11 = v17893;

    // 0x142543a6d: cmove r11, r10
    r11 = v17910;

    // 0x142543a74: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17711;

    // 0x142543a90: cmovne r9, r10
    r9 = v17910;

    // 0x142543a94: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17747;

    // 0x142543abb: cmovne rsi, r10
    rsi = v17910;

    // 0x142543ac2: cmovne rdx, rcx
    rdx = v17874;

    // 0x142543ad7: cmove rax, r11
    rax = v17977;

    // 0x142543adf: pop rbp
    rbp = v17843;

    // 0x142b1ce23: mov rbp, rsp
    rbp = v18055;

    // 0x142b1ce27: mov rcx, qword ptr [r12]
    rcx = v18005;

    // 0x142b1ce2b: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x142b1ce3b: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x142b1ce43: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x142b1ce4b: xor rdx, qword ptr [r12 + 0x80]
    rdx = t347;

    // 0x142b1ce6f: mov r11, r8
    r11 = v18100;

    // 0x142b1ce72: cmove r11, r10
    r11 = v18117;

    // 0x142b1ce79: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17918;

    // 0x142b1ce95: cmovne r9, r10
    r9 = v18117;

    // 0x142b1ce99: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17954;

    // 0x142b1cec0: cmovne rsi, r10
    rsi = v18117;

    // 0x142b1cec7: cmovne rdx, rcx
    rdx = v18081;

    // 0x142b1cedc: cmove rax, r11
    rax = v18184;

    // 0x142b1cee4: pop rbp
    rbp = v18050;

    // 0x141358b94: mov rbp, rsp
    rbp = v18262;

    // 0x141358b98: mov rcx, qword ptr [r12]
    rcx = v18212;

    // 0x141358b9c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x141358bac: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x141358bb4: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x141358bbc: xor rdx, qword ptr [r12 + 0x80]
    rdx = t348;

    // 0x141358be0: mov r11, r8
    r11 = v18307;

    // 0x141358be3: cmove r11, r10
    r11 = v18324;

    // 0x141358bea: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v18125;

    // 0x141358c06: cmovne r9, r10
    r9 = v18324;

    // 0x141358c0a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18161;

    // 0x141358c31: cmovne rsi, r10
    rsi = v18324;

    // 0x141358c38: cmovne rdx, rcx
    rdx = v18288;

    // 0x141358c4d: cmove rax, r11
    rax = v18391;

    // 0x141358c55: pop rbp
    rbp = v18257;

    // 0x14015a20f: mov rbp, rsp
    rbp = v18469;

    // 0x14015a213: mov rcx, qword ptr [r12]
    rcx = v18419;

    // 0x14015a217: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v14803;

    // 0x14015a227: mov rdx, qword ptr [r12 + 0x148]
    rdx = v14792;

    // 0x14015a22f: mov r9, qword ptr [r12 + 0x150]
    r9 = v14604;

    // 0x14015a237: xor rdx, qword ptr [r12 + 0x80]
    rdx = t349;

    // 0x14015a257: mov r11, r8
    r11 = v18514;

    // 0x14015a25a: cmove r11, r10
    r11 = v18525;

    // 0x14015a278: cmovne r9, r10
    r9 = v18525;

    // 0x14015a27c: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18368;

    // 0x14015a2a3: cmovne rsi, r10
    rsi = v18525;

    // 0x14015a2aa: cmovne rdx, rcx
    rdx = v18495;

    // 0x14015a2bf: cmove rax, r11
    rax = v18596;

    // 0x14015a2c7: pop rbp
    rbp = v18464;

    // 0x140ef9648: mov rcx, qword ptr [r12 + 0x80]
    rcx = v14622;

    // 0x140ef9668: mov rdi, qword ptr [r12 + 0x148]
    rdi = v14792;

    // 0x140ef9670: mov r8, qword ptr [r12 + 0x150]
    r8 = v14604;

    // 0x140ef9678: mov r9, rdi
    r9 = v18682;

    // 0x140ef967b: xor r9, rcx
    r9 = t350;

    // 0x140ef9690: cmove r8, qword ptr [r12 + 0x48]
    r8 = v18573;

    // 0x140ef969b: cmove r9, rcx
    r9 = v18674;

    // 0x140ef969f: cmovne rsi, r10
    rsi = v18680;

    // 0x140ef96a3: cmovne rdx, r10
    rdx = v18678;

    // 0x140ef96b7: cmove r10, rdi
    r10 = v18682;

    // 0x140ef96d5: cmove rdx, rcx
    rdx = v18777;

    // 0x141200e79: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v14803;

    // 0x141200e95: mov rdx, qword ptr [rcx + 0x60]
    rdx = v14618;

    // 0x141200e99: mov rsi, qword ptr [rcx + 0x68]
    rsi = v14620;

    // 0x141200e9d: mov rdi, qword ptr [rcx + 0x70]
    rdi = v14608;

    // 0x141200ea1: mov r8, qword ptr [rcx + 0x78]
    r8 = v14606;

    // 0x141200ea5: mov rcx, qword ptr [rcx + 0x80]
    rcx = v14616;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v18905;

    // 0x14038d534: mov rsp, r12
    rsp = v14559;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t351;
    zmm0 = t352;
    zmm0 = t353;
    zmm0 = t326;
    zmm0 = t325;
    zmm0 = t324;
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t320;

    // 0x14038d56b: mov r12, rsp
    r12 = v19731;

    // 0x1400102ba: mov rax, qword ptr [r12 + 0x190]
    rax = v18818;

    // 0x14047480c: mov rsp, r12
    rsp = v19740;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12825;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v18816;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v18814;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12849;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v12853;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v19759;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12861;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = v12863;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v18810;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v18812;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v19829;

    // 0x14038d0c9: pop rax
    rax = v20086;

    // 0x14038d18b: pop rbx
    rbx = v19847;

    // 0x14038d18c: pop rax
    rax = v20133;

    // 0x142511f17: mov rax, qword ptr [r12]
    rax = v20482;

    // 0x1416424c8: mov rbp, rsp
    rbp = v20575;

    // 0x1416424cb: sub rsp, 0x140
    rsp = 0x7fff001fecf0;

    // 0x1416424d2: mov r10, qword ptr [r12 + 8]
    r10 = v19797;

    // 0x1416424d7: mov rdx, qword ptr [r12 + 0x88]
    rdx = v19817;

    // 0x1416424df: mov r14, qword ptr [r12 + 0x198]
    r14 = v20536;

    // 0x1416424eb: mov rsi, rax
    rsi = v20603;

    // 0x1416424ee: mov r15, rax
    r15 = v20603;

    // 0x1416424f1: sub rsi, rdx
    rsi = t357;

    // 0x141642519: mov r13, r8
    r13 = v20648;

    // 0x14164253d: setb bl
    rbx = t358;

    // 0x141642562: mov rax, rcx
    rax = v20689;

    // 0x141642565: mov r9, rcx
    r9 = v20689;

    // 0x141642573: mov rcx, rax
    rcx = v20728;

    // 0x14164257a: mov r8, rax
    r8 = v20728;

    // 0x141642594: mov r8, r9
    r8 = v20708;

    // 0x14164259e: mov rcx, r8
    rcx = v20779;

    // 0x1416425a5: mov r9, r8
    r9 = v20779;

    // 0x1416425b6: mov r8, qword ptr [r12 + 0x30]
    r8 = v19803;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    r8 = t359;

    // 0x1416425d7: mov edi, r8d
    rdi = t359;

    // 0x1416425da: shl edi, cl
    rdi = t360;

    // 0x1416425e0: xor edi, r8d
    rdi = t361;

    // 0x1416425e3: mov r8d, edi
    r8 = t361;

    // 0x1416425e8: shr r8d, cl
    r8 = t362;

    // 0x1416425eb: xor r8d, edi
    r8 = t363;

    // 0x1416425f5: mov eax, ebx
    rax = t364;

    // 0x1416425f7: or al, r13b
    rax = t365;

    // 0x14164260b: imul rax, r8
    rax = t366;

    // 0x14164260f: add rax, qword ptr [r12 + 0x128]
    rax = t367;

    // 0x14164261e: mov rax, qword ptr [r12]
    rax = v20515;

    // 0x141642626: mov r9, qword ptr [r12 + 0xa8]
    r9 = v20120;

    // 0x14164262e: mov rax, qword ptr [r12 + 0xc0]
    rax = v20195;

    // 0x14164263d: mov rax, qword ptr [r12 + 0xf0]
    rax = v20211;

    // 0x141642649: mov r8, qword ptr [r12 + 0x150]
    r8 = v20208;

    // 0x141642651: mov rax, qword ptr [r12 + 0x158]
    rax = v19849;

    // 0x141642660: mov rax, qword ptr [r12 + 0x170]
    rax = v19853;

    // 0x141642687: mov rsi, r9
    rsi = v20990;

    // 0x14164268a: sub rsi, r8
    rsi = t368;

    // 0x14164268d: add rsi, rax
    rsi = t369;

    // 0x14164269a: add rdx, rsi
    rdx = t370;

    // 0x1416426d4: imul rdi, r11
    rdi = v21124;

    // 0x1416426db: imul rdx, r11
    rdx = v21088;

    // 0x1416426df: mov rax, r15
    rax = v20607;

    // 0x1416426e2: sub rax, r8
    rax = t371;

    // 0x1416426e5: mov rdi, rax
    rdi = v21160;

    // 0x1416426e8: sub rdi, rdx
    rdi = t372;

    // 0x1416426eb: add rdx, r8
    rdx = t373;

    // 0x141642707: mov rsi, rax
    rsi = v21160;

    // 0x14164270a: sub rsi, rdx
    rsi = t374;

    // 0x141642717: add rdi, rsi
    rdi = t375;

    // 0x14164271a: imul rdi, r11
    rdi = v21233;

    // 0x14164271e: add rdx, r8
    rdx = t376;

    // 0x141642728: add rdx, rdi
    rdx = t377;

    // 0x141642754: sub rax, rdx
    rax = t378;

    // 0x141642761: add rsi, rax
    rsi = t379;

    // 0x141642764: imul rsi, r11
    rsi = v21317;

    // 0x14164276c: add rdx, r8
    rdx = t380;

    // 0x14164276f: add rdx, rsi
    rdx = t381;

    // 0x1416427a1: mov rdx, r15
    rdx = v20607;

    // 0x1416427b8: add rsi, rax
    rsi = v21400;

    // 0x1416427cd: mov rsi, r9
    rsi = v20990;

    // 0x1416427f0: imul rcx, r11
    rcx = v21484;

    // 0x14164283e: mov r8, r15
    r8 = v21543;

    // 0x141642851: mov r13, rdi
    r13 = v21558;

    // 0x14164287a: mov r8, rdi
    r8 = v21558;

    // 0x1416428f5: imul r11, qword ptr [rbp - 0x28]
    r11 = v21813;

    // 0x14164290a: mov r14, qword ptr [rbp - 0x20]
    r14 = v20650;

    // 0x141642919: mov r12, rbx
    r12 = v21765;

    // 0x14164292d: mov rdi, rax
    rdi = v21882;

    // 0x141642930: mov rdx, rax
    rdx = v21882;

    // 0x141642957: mov rsi, rdx
    rsi = v21904;

    // 0x141642989: mov rdx, r15
    rdx = v21866;

    // 0x14164298e: mov rax, qword ptr [rbp - 0x48]
    rax = v20857;

    // 0x141642992: and ecx, eax
    rcx = t382;

    // 0x141642994: lea r11d, [r15 + rax]
    r11 = t383;

    // 0x141642998: mov rdi, rax
    rdi = v22093;

    // 0x14164299b: mov eax, r11d
    rax = t383;

    // 0x14164299e: sub r11d, ecx
    r11 = t384;

    // 0x1416429a1: sub r11d, ecx
    r11 = t385;

    // 0x1416429ad: mov rdx, rdi
    rdx = v22106;

    // 0x1416429b0: and edi, esi
    rdi = t386;

    // 0x1416429b2: and eax, esi
    rax = t387;

    // 0x1416429b4: and r11d, esi
    r11 = t388;

    // 0x1416429b7: mov r14, r15
    r14 = v21866;

    // 0x1416429c2: mov r12d, edx
    r12 = t359;

    // 0x1416429c5: mov r13, rdx
    r13 = v22134;

    // 0x1416429c8: shr r12d, 0xc
    r12 = t389;

    // 0x1416429cc: lea edx, [r15 + r12]
    rdx = t390;

    // 0x1416429d0: and r12d, esi
    r12 = t391;

    // 0x1416429d3: mov r10d, ecx
    r10 = t382;

    // 0x1416429d6: shr r10d, 0xb
    r10 = t392;

    // 0x1416429e0: seta r8b
    r8 = t393;

    // 0x1416429eb: seta r9b
    r9 = t394;

    // 0x1416429ef: add edx, r8d
    rdx = t395;

    // 0x1416429f2: mov eax, edx
    rax = t395;

    // 0x1416429f4: and eax, esi
    rax = t396;

    // 0x1416429f6: sub edx, r10d
    rdx = t397;

    // 0x1416429f9: sub edx, r9d
    rdx = t398;

    // 0x1416429fc: and esi, edx
    rsi = t399;

    // 0x1416429fe: shl edx, 0xc
    rdx = t400;

    // 0x141642a01: or edx, r11d
    rdx = t401;

    // 0x141642a0a: mov r11d, r13d
    r11 = t359;

    // 0x141642a0d: shr r11d, 0x18
    r11 = t402;

    // 0x141642a11: shr ecx, 0x17
    rcx = t403;

    // 0x141642a18: seta r12b
    r12 = t404;

    // 0x141642a1c: add r15d, r8d
    r15 = t405;

    // 0x141642a26: sete r15b
    r15 = t406;

    // 0x141642a2a: and r8b, r15b
    r8 = t407;

    // 0x141642a2d: or r8b, r12b
    r8 = t408;

    // 0x141642a33: seta al
    rax = t409;

    // 0x141642a36: add r10d, r9d
    r10 = t410;

    // 0x141642a39: neg r10d
    r10 = t411;

    // 0x141642a43: sete sil
    rsi = t412;

    // 0x141642a47: and r9b, sil
    r9 = t413;

    // 0x141642a4a: or r9b, al
    r9 = t414;

    // 0x141642a4d: add r9b, cl
    r9 = t415;

    // 0x141642a50: add r11b, dil
    r11 = t416;

    // 0x141642a53: add r11b, r8b
    r11 = t417;

    // 0x141642a56: sub r11b, r9b
    r11 = t418;

    // 0x141642a59: movzx eax, r11b
    rax = t419;

    // 0x141642a5d: shl eax, 0x18
    rax = t420;

    // 0x141642a60: and edx, 0xffffff
    rdx = t421;

    // 0x141642a66: or edx, eax
    rdx = t422;

    // 0x141642a6f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20990;

    // 0x141642a84: mov r13, qword ptr [rbp - 0x30]
    r13 = v20601;

    // 0x141642aa5: mov r12, qword ptr [rbp - 0x18]
    r12 = v20689;

    // 0x141642aa9: mov rdi, r12
    rdi = v22542;

    // 0x141642ab3: mov rcx, rdi
    rcx = v22553;

    // 0x141642aba: mov r9, rdi
    r9 = v22553;

    // 0x141642ac1: shr r9, cl
    r9 = v22568;

    // 0x141642ace: mov r11, r12
    r11 = v22542;

    // 0x141642ad1: mov r14, r12
    r14 = v22542;

    // 0x141642adb: mov rcx, r11
    rcx = v22595;

    // 0x141642ae2: mov r15, r11
    r15 = v22595;

    // 0x141642ae9: shr r15, cl
    r15 = v22610;

    // 0x141642aec: mov r12, r9
    r12 = v22575;

    // 0x141642af2: imul r12, rax
    r12 = 0xcc78506c8e0925d9;

    // 0x141642b17: mov r9, r14
    r9 = v22586;

    // 0x141642b1a: mov r10, r14
    r10 = v22586;

    // 0x141642b24: mov rcx, r10
    rcx = v22677;

    // 0x141642b2b: mov r11, r10
    r11 = v22677;

    // 0x141642b6c: mov r10, r9
    r10 = v22666;

    // 0x141642b76: mov rcx, r10
    rcx = v22781;

    // 0x141642b7d: mov r11, r10
    r11 = v22781;

    // 0x141642bb0: and r15d, eax
    r15 = 0x0;

    // 0x141642bb7: add r8, rsi
    r8 = v22735;

    // 0x141642bba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v20650;

    // 0x141642bfd: add rcx, rsi
    rcx = v22735;

    // 0x141642c00: mov rdi, rcx
    rdi = v22944;

    // 0x141642c0d: mov r13, qword ptr [rbp - 0x40]
    r13 = v21005;

    // 0x141642c11: mov rsi, r13
    rsi = v22956;

    // 0x141642c1b: mov rcx, rsi
    rcx = v22967;

    // 0x141642c22: mov r11, rsi
    r11 = v22967;

    // 0x141642c36: mov r10, r13
    r10 = v22956;

    // 0x141642c40: mov rcx, r10
    rcx = v23007;

    // 0x141642c47: mov rdx, r10
    rdx = v23007;

    // 0x141642c69: mov r8, r13
    r8 = v22956;

    // 0x141642c73: mov rcx, r8
    rcx = v23069;

    // 0x141642c7a: mov rax, r8
    rax = v23069;

    // 0x141642c98: mov r8, r13
    r8 = v22956;

    // 0x141642ca2: mov rcx, r8
    rcx = v23127;

    // 0x141642ca9: mov r10, r8
    r10 = v23127;

    // 0x141642d21: mov r10, r13
    r10 = v22956;

    // 0x141642d2b: mov rcx, r10
    rcx = v23279;

    // 0x141642d32: mov r11, r10
    r11 = v23279;

    // 0x141642d5d: mov rdi, rcx
    rdi = v23340;

    // 0x141642d6e: mov r8, r13
    r8 = v22956;

    // 0x141642d78: mov rcx, r8
    rcx = v23371;

    // 0x141642d7f: mov rdx, r8
    rdx = v23371;

    // 0x141642d96: mov r11, r13
    r11 = v22956;

    // 0x141642da0: mov rcx, r11
    rcx = v23418;

    // 0x141642da7: mov r8, r11
    r8 = v23418;

    // 0x141642dc9: mov r10, r13
    r10 = v22956;

    // 0x141642dd3: mov rcx, r10
    rcx = v23480;

    // 0x141642dda: mov r11, r10
    r11 = v23480;

    // 0x141642e1f: mov r10, r13
    r10 = v22956;

    // 0x141642e29: mov rcx, r10
    rcx = v23576;

    // 0x141642e30: mov r11, r10
    r11 = v23576;

    // 0x141642e5b: mov r10, rcx
    r10 = v23637;

    // 0x141642e6c: mov r8, r13
    r8 = v22956;

    // 0x141642e76: mov rcx, r8
    rcx = v23668;

    // 0x141642e7d: mov r11, r8
    r11 = v23668;

    // 0x141642e98: mov rcx, r11
    rcx = v23708;

    // 0x141642e9b: sub rcx, rax
    rcx = v23726;

    // 0x141642eaf: add r13, rax
    r13 = v23545;

    // 0x141642ebc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v21882;

    // 0x141642ec0: mov r8, rdi
    r8 = v23760;

    // 0x141642ec3: xor r8, rsi
    r8 = v23758;

    // 0x141642eca: mov rcx, r8
    rcx = v23771;

    // 0x141642ed1: mov rdx, r8
    rdx = v23771;

    // 0x141642ee5: mov r11, rdi
    r11 = v23760;

    // 0x141642ee8: xor r11, r10
    r11 = v23800;

    // 0x141642eef: mov rcx, r11
    rcx = v23811;

    // 0x141642ef6: mov rax, r11
    rax = v23811;

    // 0x141642f0a: imul rax, r10
    rax = 0x54f7cf199ceac997;

    // 0x141642f1e: mov r10, rcx
    r10 = v23871;

    // 0x141642f32: mov rsi, rdi
    rsi = v23760;

    // 0x141642f35: xor rsi, rdx
    rsi = v23891;

    // 0x141642f38: imul rsi, rdx
    rsi = 0x32bb7441bdd2f0f1;

    // 0x141642f3c: mov rcx, rsi
    rcx = v23902;

    // 0x141642f43: mov r8, rsi
    r8 = v23902;

    // 0x141642f6b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v20601;

    // 0x141642f71: mov r14, qword ptr [rbp - 0x28]
    r14 = v20669;

    // 0x141642f86: sub r9, r13
    r9 = v23993;

    // 0x141642f89: imul r9, rcx
    r9 = v23995;

    // 0x141642f8d: mov rcx, r10
    rcx = v23878;

    // 0x141642f93: sete dl
    rdx = 0x419829c87fb6c500;

    // 0x141642f96: movabs r8, 0xd159c4dcda315dc7
    r8 = 0xd159c4dcda315dc7;

    // 0x141642fa0: mov r10, rdi
    r10 = v23760;

    // 0x141642fa3: xor r10, r8
    r10 = v24018;

    // 0x141642fa6: imul r10, r8
    r10 = 0x78c80343f48830b1;

    // 0x141642faa: mov rcx, r10
    rcx = v24029;

    // 0x141642fad: shr rcx, 0x3c
    rcx = 0x7;

    // 0x141642fb1: mov r11, r10
    r11 = v24029;

    // 0x141642fbe: imul r11, r8
    r11 = 0x890cd10ad2f56941;

    // 0x141642fc2: and r14b, dl
    r14 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140400796: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414a5aad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414a5abe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416424c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416424fe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd80f1be2f2d36b21;

    // 0x141642512: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd80f1be2f2d36b22;

    // 0x141642529: cmp r14, rax
    *(bytes<0>*)<sym> = 0xee4fce015d89685c;

    // 0x14164253a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xee4fce015d89685b;

    // 0x141642551: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t507;
    *(uint8_t*)0x7fff001fed46 = t508;
    *(uint8_t*)0x7fff001fed45 = t509;
    *(uint8_t*)0x7fff001fed44 = t510;
    *(uint8_t*)0x7fff001fed43 = t511;
    *(uint8_t*)0x7fff001fed42 = t512;
    *(uint8_t*)0x7fff001fed41 = t513;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141642568: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t514;
    *(uint8_t*)0x7fff001fee1e = t515;
    *(uint8_t*)0x7fff001fee1d = t516;
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1b = t518;
    *(uint8_t*)0x7fff001fee1a = t519;
    *(uint8_t*)0x7fff001fee19 = t520;
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x141642584: xor eax, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141642587: imul edi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1416425af: xor r8d, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x1416425b2: imul eax, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x1416425bb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t525;
    *(uint8_t*)0x7fff001fed2e = t526;
    *(uint8_t*)0x7fff001fed2d = t527;
    *(uint8_t*)0x7fff001fed2c = t528;
    *(uint8_t*)0x7fff001fed2b = t529;
    *(uint8_t*)0x7fff001fed2a = t530;
    *(uint8_t*)0x7fff001fed29 = t531;
    *(uint64_t*)0x7fff001fed28 = v3018;

    // 0x1416425c2: xor eax, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    *(bytes<0>*)<sym> = t533;

    // 0x1416425d3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v3057;

    // 0x1416425da: shl edi, cl
    *(bytes<0>*)<sym> = t541;

    // 0x1416425e0: xor edi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x1416425e6: mov ecx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1416425e8: shr r8d, cl
    *(bytes<0>*)<sym> = t544;

    // 0x1416425eb: xor r8d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1416425ee: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t546;
    *(uint8_t*)0x7fff001fed1e = t547;
    *(uint8_t*)0x7fff001fed1d = t548;
    *(uint8_t*)0x7fff001fed1c = t549;
    *(uint8_t*)0x7fff001fed1b = t550;
    *(uint8_t*)0x7fff001fed1a = t551;
    *(uint8_t*)0x7fff001fed19 = t552;
    *(uint64_t*)0x7fff001fed18 = v3119;

    // 0x1416425f5: mov eax, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x141642617: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t554;
    *(uint8_t*)0x7fff001fed16 = t555;
    *(uint8_t*)0x7fff001fed15 = t556;
    *(uint8_t*)0x7fff001fed14 = t557;
    *(uint8_t*)0x7fff001fed13 = t558;
    *(uint8_t*)0x7fff001fed12 = t559;
    *(uint8_t*)0x7fff001fed11 = t560;
    *(uint64_t*)0x7fff001fed10 = v3159;

    // 0x141642622: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3178;

    // 0x141642636: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3193;

    // 0x141642645: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3206;

    // 0x141642659: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v3221;

    // 0x141642668: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t568;
    *(uint8_t*)0x7fff001feda6 = t569;
    *(uint8_t*)0x7fff001feda5 = t570;
    *(uint8_t*)0x7fff001feda4 = t571;
    *(uint8_t*)0x7fff001feda3 = t572;
    *(uint8_t*)0x7fff001feda2 = t573;
    *(uint8_t*)0x7fff001feda1 = t574;
    *(uint64_t*)0x7fff001feda0 = v3234;

    // 0x141642673: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3247;

    // 0x1416426f2: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2845;

    // 0x1416426f6: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3347;

    // 0x141642721: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t575;
    *(uint8_t*)0x7fff001fedae = t576;
    *(uint8_t*)0x7fff001fedad = t577;
    *(uint8_t*)0x7fff001fedac = t578;
    *(uint8_t*)0x7fff001fedab = t579;
    *(uint8_t*)0x7fff001fedaa = t580;
    *(uint8_t*)0x7fff001feda9 = t581;
    *(uint64_t*)0x7fff001feda8 = v3219;

    // 0x141642744: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint32_t*)0x8 = 0x0;

    // 0x141642768: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2864;

    // 0x141642789: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint16_t*)0xc = 0x0;

    // 0x14164279a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3191;

    // 0x1416427c9: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3643;

    // 0x141642837: lea r10d, [r15 + rdi]
    *(bytes<0>*)<sym> = t582;

    // 0x14164283b: and r10d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141642841: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v3744;

    // 0x14164285b: cmp ebx, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x141642862: lea ebx, [r9 + r13]
    *(bytes<0>*)<sym> = t585;

    // 0x141642873: and r11d, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x141642881: add r15d, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x141642884: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14164288e: cmp eax, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x141642897: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t586;

    // 0x1416428a0: and eax, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x1416428a3: or eax, r12d
    *(bytes<0>*)<sym> = t590;

    // 0x1416428a6: add eax, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x1416428ce: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x141642928: lea ebx, [rax + rdi]
    *(bytes<0>*)<sym> = t582;

    // 0x14164292b: and ebx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x141642933: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4091;

    // 0x141642943: cmp esi, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x141642948: add r13d, eax
    *(bytes<0>*)<sym> = t594;

    // 0x14164294e: and ecx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14164295e: add esi, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x141642963: cmp r10d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x14164296c: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t597;

    // 0x141642976: and ecx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x141642978: or ecx, edi
    *(bytes<0>*)<sym> = t599;

    // 0x14164297a: add ecx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x1416429b0: and edi, esi
    *(bytes<0>*)<sym> = t601;

    // 0x1416429b2: and eax, esi
    *(bytes<0>*)<sym> = t601;

    // 0x1416429b4: and r11d, esi
    *(bytes<0>*)<sym> = t601;

    // 0x1416429ba: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4075;

    // 0x1416429c8: shr r12d, 0xc
    *(bytes<0>*)<sym> = t602;

    // 0x1416429d0: and r12d, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1416429dd: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416429e7: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416429f4: and eax, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1416429fc: and esi, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1416429fe: shl edx, 0xc
    *(bytes<0>*)<sym> = t605;

    // 0x141642a01: or edx, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x141642a0d: shr r11d, 0x18
    *(bytes<0>*)<sym> = t607;

    // 0x141642a14: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642a1f: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642a30: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642a3c: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642a59: movzx eax, r11b
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x141642a5d: shl eax, 0x18
    *(bytes<0>*)<sym> = t610;

    // 0x141642a60: and edx, 0xffffff
    *(bytes<0>*)<sym> = t611;

    // 0x141642a66: or edx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141642a76: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4696;

    // 0x141642b58: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t613;
    *(uint8_t*)0x7fff001fed4e = t614;
    *(uint8_t*)0x7fff001fed4d = t615;
    *(uint8_t*)0x7fff001fed4c = t616;
    *(uint8_t*)0x7fff001fed4b = t617;
    *(uint8_t*)0x7fff001fed4a = t618;
    *(uint8_t*)0x7fff001fed49 = t619;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x141642b87: mov dword ptr [rbx + r14], edx
    *(uint8_t*)0x7fff001feddb = t620;
    *(uint8_t*)0x7fff001fedda = t621;
    *(uint8_t*)0x7fff001fedd9 = t622;
    *(uint32_t*)0x7fff001fedd8 = v4684;

    // 0x141642ba5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t623;
    *(uint8_t*)0x7fff001fed56 = t624;
    *(uint8_t*)0x7fff001fed55 = t625;
    *(uint8_t*)0x7fff001fed54 = t626;
    *(uint8_t*)0x7fff001fed53 = t627;
    *(uint8_t*)0x7fff001fed52 = t628;
    *(uint8_t*)0x7fff001fed51 = t629;
    *(uint64_t*)0x7fff001fed50 = v5048;

    // 0x141642bb0: and r15d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x141642bd7: mov qword ptr [r8 + r14], rax
    *(uint8_t*)0x7fff001feddf = t631;
    *(uint8_t*)0x7fff001fedde = t632;
    *(uint8_t*)0x7fff001feddd = t633;
    *(uint8_t*)0x7fff001feddc = t634;
    *(uint8_t*)0x7fff001feddb = t635;
    *(uint8_t*)0x7fff001fedda = t636;
    *(uint8_t*)0x7fff001fedd9 = t637;
    *(uint64_t*)0x7fff001fedd8 = v5103;

    // 0x141642cdb: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5397;

    // 0x141642cf0: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5414;

    // 0x141642cfa: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5429;

    // 0x141642d50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x295fed51df6ff27;

    // 0x141642d60: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5545;

    // 0x141642e4e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642e5e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5842;

    // 0x141642e91: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v5913;

    // 0x141642f21: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6076;

    // 0x141642f64: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6156;

    // 0x141642f78: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6180;

    // 0x141642fd7: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v6297;

    // 0x14164300d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6359;

    // 0x14164301b: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6388;

    // 0x141643040: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v6208;

    // 0x14164308a: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t638;
    *(uint8_t*)0x7fff001fed86 = t639;
    *(uint8_t*)0x7fff001fed85 = t640;
    *(uint8_t*)0x7fff001fed84 = t641;
    *(uint8_t*)0x7fff001fed83 = t642;
    *(uint8_t*)0x7fff001fed82 = t643;
    *(uint8_t*)0x7fff001fed81 = t644;
    *(uint64_t*)0x7fff001fed80 = v6522;

    // 0x14164309d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6551;

    // 0x14164316f: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6801;

    // 0x1416431b5: mov qword ptr [rdi + rcx], r15
    *(uint64_t*)0x7fff001fedd8 = v6876;

    // 0x1416431d2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb7d81f77d911e2ad;

    // 0x14164325c: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7110;

    // 0x1416432af: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7184;

    // 0x141643338: shl edx, cl
    *(bytes<0>*)<sym> = t645;

    // 0x141643347: xor edx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x141643354: shr esi, cl
    *(bytes<0>*)<sym> = t647;

    // 0x141643356: xor esi, edx
    *(bytes<0>*)<sym> = t648;

    // 0x141643362: shl edx, cl
    *(bytes<0>*)<sym> = t649;

    // 0x141643367: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7098;

    // 0x141643372: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t650;
    *(uint8_t*)0x7fff001fedee = t651;
    *(uint8_t*)0x7fff001feded = t652;
    *(uint8_t*)0x7fff001fedec = t653;
    *(uint8_t*)0x7fff001fedeb = t654;
    *(uint8_t*)0x7fff001fedea = t655;
    *(uint8_t*)0x7fff001fede9 = t656;
    *(uint64_t*)0x7fff001fede8 = v7481;

    // 0x141643376: xor edx, esi
    *(bytes<0>*)<sym> = t657;

    // 0x141643378: not edx
    *(bytes<0>*)<sym> = t658;

    // 0x141643598: movzx edx, cl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x1416435c4: sub qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t575;
    *(uint8_t*)0x7fff001fedae = t576;
    *(uint8_t*)0x7fff001fedad = t577;
    *(uint8_t*)0x7fff001fedac = t578;
    *(uint8_t*)0x7fff001fedab = t579;
    *(uint8_t*)0x7fff001fedaa = t580;
    *(uint8_t*)0x7fff001feda9 = t581;
    *(uint64_t*)0x7fff001feda8 = v3219;

    // 0x1416435e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8199;

    // 0x1416435ed: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v8212;

    // 0x1416435f2: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v7599;

    // 0x1416435f7: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v8090;

    // 0x1416435ff: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = t675;
    *(uint8_t*)0x7fff001fef6e = t676;
    *(uint8_t*)0x7fff001fef6d = t677;
    *(uint8_t*)0x7fff001fef6c = t678;
    *(uint8_t*)0x7fff001fef6b = t679;
    *(uint8_t*)0x7fff001fef6a = t680;
    *(uint8_t*)0x7fff001fef69 = t681;
    *(uint64_t*)0x7fff001fef68 = v8137;

    // 0x141643644: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7970;

    // 0x141643723: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t682;
    *(uint8_t*)0x7fff001fef96 = t683;
    *(uint8_t*)0x7fff001fef95 = t684;
    *(uint8_t*)0x7fff001fef94 = t685;
    *(uint8_t*)0x7fff001fef93 = t686;
    *(uint8_t*)0x7fff001fef92 = t687;
    *(uint8_t*)0x7fff001fef91 = t688;
    *(uint64_t*)0x7fff001fef90 = v8554;

    // 0x141643743: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t689;
    *(uint8_t*)0x7fff001fef9e = t690;
    *(uint8_t*)0x7fff001fef9d = t691;
    *(uint8_t*)0x7fff001fef9c = t692;
    *(uint8_t*)0x7fff001fef9b = t693;
    *(uint8_t*)0x7fff001fef9a = t694;
    *(uint8_t*)0x7fff001fef99 = t695;
    *(uint64_t*)0x7fff001fef98 = v8589;

    // 0x141643767: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t696;
    *(uint8_t*)0x7fff001fefb6 = t697;
    *(uint8_t*)0x7fff001fefb5 = t698;
    *(uint8_t*)0x7fff001fefb4 = t699;
    *(uint8_t*)0x7fff001fefb3 = t700;
    *(uint8_t*)0x7fff001fefb2 = t701;
    *(uint8_t*)0x7fff001fefb1 = t702;
    *(uint64_t*)0x7fff001fefb0 = v8620;

    // 0x141643788: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8673;

    // 0x1416437f2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8791;

    // 0x14164382a: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8844;

    // 0x141af85d8: push rbp
    *(uint8_t*)0x7fff001fee37 = t703;
    *(uint8_t*)0x7fff001fee36 = t704;
    *(uint8_t*)0x7fff001fee35 = t705;
    *(uint8_t*)0x7fff001fee34 = t706;
    *(uint8_t*)0x7fff001fee33 = t707;
    *(uint8_t*)0x7fff001fee32 = t708;
    *(uint8_t*)0x7fff001fee31 = t709;
    *(uint64_t*)0x7fff001fee30 = v8935;

    // 0x141af85eb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t710;
    *(uint8_t*)0x7fff001fed9e = t711;
    *(uint8_t*)0x7fff001fed9d = t712;
    *(uint8_t*)0x7fff001fed9c = t713;
    *(uint8_t*)0x7fff001fed9b = t714;
    *(uint8_t*)0x7fff001fed9a = t715;
    *(uint8_t*)0x7fff001fed99 = t716;
    *(uint64_t*)0x7fff001fed98 = v8962;

    // 0x141af85fa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8975;

    // 0x141af8606: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8988;

    // 0x141af8629: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa4fc7703e2c53d9e;

    // 0x141af8630: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9030;

    // 0x141af864b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9054;

    // 0x141af86d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af86eb: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v9091;

    // 0x141af8714: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9180;

    // 0x141af8725: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af876b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af876e: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v8197;

    // 0x141af8776: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9422;

    // 0x141af8782: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t717;
    *(uint8_t*)0x7fff001fedf6 = t718;
    *(uint8_t*)0x7fff001fedf5 = t719;
    *(uint8_t*)0x7fff001fedf4 = t720;
    *(uint8_t*)0x7fff001fedf3 = t721;
    *(uint8_t*)0x7fff001fedf2 = t722;
    *(uint8_t*)0x7fff001fedf1 = t723;
    *(uint64_t*)0x7fff001fedf0 = v9435;

    // 0x141af878b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t724;
    *(uint8_t*)0x7fff001fed26 = t725;
    *(uint8_t*)0x7fff001fed25 = t726;
    *(uint8_t*)0x7fff001fed24 = t727;
    *(uint8_t*)0x7fff001fed23 = t728;
    *(uint8_t*)0x7fff001fed22 = t729;
    *(uint8_t*)0x7fff001fed21 = t730;
    *(uint64_t*)0x7fff001fed20 = v9448;

    // 0x141af879a: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v9461;

    // 0x141af87b1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t731;
    *(uint8_t*)0x7fff001fedd6 = t732;
    *(uint8_t*)0x7fff001fedd5 = t733;
    *(uint8_t*)0x7fff001fedd4 = t734;
    *(uint8_t*)0x7fff001fedd3 = t735;
    *(uint8_t*)0x7fff001fedd2 = t736;
    *(uint8_t*)0x7fff001fedd1 = t737;
    *(uint64_t*)0x7fff001fedd0 = v9476;

    // 0x141af87bd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t738;
    *(uint8_t*)0x7fff001fedb6 = t739;
    *(uint8_t*)0x7fff001fedb5 = t740;
    *(uint8_t*)0x7fff001fedb4 = t741;
    *(uint8_t*)0x7fff001fedb3 = t742;
    *(uint8_t*)0x7fff001fedb2 = t743;
    *(uint8_t*)0x7fff001fedb1 = t744;
    *(uint64_t*)0x7fff001fedb0 = v9489;

    // 0x141af87c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t745;
    *(uint8_t*)0x7fff001fede6 = t746;
    *(uint8_t*)0x7fff001fede5 = t747;
    *(uint8_t*)0x7fff001fede4 = t748;
    *(uint8_t*)0x7fff001fede3 = t749;
    *(uint8_t*)0x7fff001fede2 = t750;
    *(uint8_t*)0x7fff001fede1 = t751;
    *(uint64_t*)0x7fff001fede0 = v9502;

    // 0x141af87d5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9515;

    // 0x141af87ec: mov dword ptr [rbp - 0x54], edx
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x141af8833: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf5c91bc746bcc3cd;

    // 0x141af8844: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf5c91bc746bcc3ce;

    // 0x141af885c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x30e8d0951570cf8;

    // 0x141af8863: mov qword ptr [rdi + r9], rbx
    *(uint64_t*)0x7fff001fed10 = v9577;

    // 0x141af8871: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x30e8d0951570cf7;

    // 0x141af887c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9672;

    // 0x141af89e0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t752;
    *(uint8_t*)0x7fff001fedbe = t753;
    *(uint8_t*)0x7fff001fedbd = t754;
    *(uint8_t*)0x7fff001fedbc = t755;
    *(uint8_t*)0x7fff001fedbb = t756;
    *(uint8_t*)0x7fff001fedba = t757;
    *(uint8_t*)0x7fff001fedb9 = t758;
    *(uint64_t*)0x7fff001fedb8 = v9474;

    // 0x141af8a58: cmp r14, rcx
    *(bytes<0>*)<sym> = t759;

    // 0x141af8a5f: and r10d, edi
    *(bytes<0>*)<sym> = t760;

    // 0x141af8ad5: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10373;

    // 0x141af8b18: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v10453;

    // 0x141af8b22: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v9825;

    // 0x141af8b2c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10491;

    // 0x141af8b86: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x17;
    *(uint8_t*)0x7fff001ff009 = 0x2a;
    *(uint64_t*)0x7fff001ff008 = v9883;

    // 0x141af8ba4: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v10619;

    // 0x141af8bbc: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10643;

    // 0x141af8bef: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v10714;

    // 0x141af8c00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t761;
    *(uint8_t*)0x7fff001fee16 = t762;
    *(uint8_t*)0x7fff001fee15 = t763;
    *(uint8_t*)0x7fff001fee14 = t764;
    *(uint8_t*)0x7fff001fee13 = t765;
    *(uint8_t*)0x7fff001fee12 = t766;
    *(uint8_t*)0x7fff001fee11 = t767;
    *(uint64_t*)0x7fff001fee10 = v10734;

    // 0x141af8c8c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t768;
    *(uint8_t*)0x7fff001fed66 = t769;
    *(uint8_t*)0x7fff001fed65 = t770;
    *(uint8_t*)0x7fff001fed64 = t771;
    *(uint8_t*)0x7fff001fed63 = t772;
    *(uint8_t*)0x7fff001fed62 = t773;
    *(uint8_t*)0x7fff001fed61 = t774;
    *(uint64_t*)0x7fff001fed60 = v10896;

    // 0x141af8ccf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t775;
    *(uint8_t*)0x7fff001fed6e = t776;
    *(uint8_t*)0x7fff001fed6d = t777;
    *(uint8_t*)0x7fff001fed6c = t778;
    *(uint8_t*)0x7fff001fed6b = t779;
    *(uint8_t*)0x7fff001fed6a = t780;
    *(uint8_t*)0x7fff001fed69 = t781;
    *(uint64_t*)0x7fff001fed68 = v10976;

    // 0x141af8cda: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10994;

    // 0x141af8ce4: mov ecx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x141af8cfc: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v11039;

    // 0x141af8d54: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t783;
    *(uint8_t*)0x7fff001fee06 = t784;
    *(uint8_t*)0x7fff001fee05 = t785;
    *(uint8_t*)0x7fff001fee04 = t786;
    *(uint8_t*)0x7fff001fee03 = t787;
    *(uint8_t*)0x7fff001fee02 = t788;
    *(uint8_t*)0x7fff001fee01 = t789;
    *(uint64_t*)0x7fff001fee00 = v11143;

    // 0x141af8dd5: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11302;

    // 0x141af8ec5: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11574;

    // 0x141af8f5a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t790;
    *(uint8_t*)0x7fff001fee26 = t791;
    *(uint8_t*)0x7fff001fee25 = t792;
    *(uint8_t*)0x7fff001fee24 = t793;
    *(uint8_t*)0x7fff001fee23 = t794;
    *(uint8_t*)0x7fff001fee22 = t795;
    *(uint8_t*)0x7fff001fee21 = t796;
    *(uint64_t*)0x7fff001fee20 = v11774;

    // 0x141af8fa2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11849;

    // 0x141af8fc4: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v11887;

    // 0x141af9044: sub qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t797;
    *(uint8_t*)0x7fff001fed9e = t798;
    *(uint8_t*)0x7fff001fed9d = t799;
    *(uint8_t*)0x7fff001fed9c = t800;
    *(uint8_t*)0x7fff001fed9b = t801;
    *(uint8_t*)0x7fff001fed9a = t802;
    *(uint8_t*)0x7fff001fed99 = t803;
    *(uint64_t*)0x7fff001fed98 = t804;

    // 0x141af905c: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t805;
    *(uint8_t*)0x7fff001fee46 = t806;
    *(uint8_t*)0x7fff001fee45 = t807;
    *(uint8_t*)0x7fff001fee44 = t808;
    *(uint8_t*)0x7fff001fee43 = t809;
    *(uint8_t*)0x7fff001fee42 = t810;
    *(uint8_t*)0x7fff001fee41 = t811;
    *(uint64_t*)0x7fff001fee40 = v11782;

    // 0x141af905f: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v12008;

    // 0x141af9063: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t812;
    *(uint8_t*)0x7fff001fee76 = t813;
    *(uint8_t*)0x7fff001fee75 = t814;
    *(uint8_t*)0x7fff001fee74 = t815;
    *(uint8_t*)0x7fff001fee73 = t816;
    *(uint8_t*)0x7fff001fee72 = t817;
    *(uint8_t*)0x7fff001fee71 = t818;
    *(uint64_t*)0x7fff001fee70 = v12040;

    // 0x141af9092: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12150;

    // 0x141af9113: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v12297;

    // 0x141af91c1: movzx esi, sil
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x141af91db: mov qword ptr [rcx + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t821;
    *(uint8_t*)0x7fff001feece = t822;
    *(uint8_t*)0x7fff001feecd = t823;
    *(uint8_t*)0x7fff001feecc = t824;
    *(uint8_t*)0x7fff001feecb = t825;
    *(uint8_t*)0x7fff001feeca = t826;
    *(uint8_t*)0x7fff001feec9 = t827;
    *(uint64_t*)0x7fff001feec8 = v12503;

    // 0x141af91e6: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t828;
    *(uint8_t*)0x7fff001fef2e = t829;
    *(uint8_t*)0x7fff001fef2d = t830;
    *(uint8_t*)0x7fff001fef2c = t831;
    *(uint8_t*)0x7fff001fef2b = t832;
    *(uint8_t*)0x7fff001fef2a = t833;
    *(uint8_t*)0x7fff001fef29 = t834;
    *(uint64_t*)0x7fff001fef28 = v12524;

    // 0x141af91ed: mov qword ptr [rcx + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v12272;

    // 0x141af9202: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t835;
    *(uint8_t*)0x7fff001fef9e = t836;
    *(uint8_t*)0x7fff001fef9d = t837;
    *(uint8_t*)0x7fff001fef9c = t838;
    *(uint8_t*)0x7fff001fef9b = t839;
    *(uint8_t*)0x7fff001fef9a = t840;
    *(uint8_t*)0x7fff001fef99 = t841;
    *(uint64_t*)0x7fff001fef98 = v12568;

    // 0x141af9216: mov qword ptr [rdx + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t842;
    *(uint8_t*)0x7fff001fefb6 = t843;
    *(uint8_t*)0x7fff001fefb5 = t844;
    *(uint8_t*)0x7fff001fefb4 = t845;
    *(uint8_t*)0x7fff001fefb3 = t846;
    *(uint8_t*)0x7fff001fefb2 = t847;
    *(uint8_t*)0x7fff001fefb1 = t848;
    *(uint64_t*)0x7fff001fefb0 = v12599;

    // 0x141af9278: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12701;

    // 0x141af9287: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t849;
    *(uint8_t*)0x7fff001fefe6 = t850;
    *(uint8_t*)0x7fff001fefe5 = t851;
    *(uint8_t*)0x7fff001fefe4 = t852;
    *(uint8_t*)0x7fff001fefe3 = t853;
    *(uint8_t*)0x7fff001fefe2 = t854;
    *(uint8_t*)0x7fff001fefe1 = t855;
    *(uint64_t*)0x7fff001fefe0 = v12722;

    // 0x1403b4b65: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4b69;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v12819;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t856;
    *(uint8_t*)0x7fff001fee66 = t857;
    *(uint8_t*)0x7fff001fee65 = t858;
    *(uint8_t*)0x7fff001fee64 = t859;
    *(uint8_t*)0x7fff001fee63 = t860;
    *(uint8_t*)0x7fff001fee62 = t861;
    *(uint8_t*)0x7fff001fee61 = t862;
    *(uint64_t*)0x7fff001fee60 = v12825;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v12829;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t863;
    *(uint8_t*)0x7fff001fee86 = t864;
    *(uint8_t*)0x7fff001fee85 = t865;
    *(uint8_t*)0x7fff001fee84 = t866;
    *(uint8_t*)0x7fff001fee83 = t867;
    *(uint8_t*)0x7fff001fee82 = t868;
    *(uint8_t*)0x7fff001fee81 = t869;
    *(uint64_t*)0x7fff001fee80 = v12831;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t870;
    *(uint8_t*)0x7fff001feebe = t871;
    *(uint8_t*)0x7fff001feebd = t872;
    *(uint8_t*)0x7fff001feebc = t873;
    *(uint8_t*)0x7fff001feebb = t874;
    *(uint8_t*)0x7fff001feeba = t875;
    *(uint8_t*)0x7fff001feeb9 = t876;
    *(uint64_t*)0x7fff001feeb8 = v12839;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12851;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v13105;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v13119;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v13153;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v13166;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t877;
    *(uint8_t*)0x7fff001fee1e = t878;
    *(uint8_t*)0x7fff001fee1d = t879;
    *(uint8_t*)0x7fff001fee1c = t880;
    *(uint8_t*)0x7fff001fee1b = t881;
    *(uint8_t*)0x7fff001fee1a = t882;
    *(uint8_t*)0x7fff001fee19 = t883;
    *(uint64_t*)0x7fff001fee18 = v12869;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v13228;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t884;
    *(uint8_t*)0x7fff001fef1e = t885;
    *(uint8_t*)0x7fff001fef1d = t886;
    *(uint8_t*)0x7fff001fef1c = t887;
    *(uint8_t*)0x7fff001fef1b = t888;
    *(uint8_t*)0x7fff001fef1a = t889;
    *(uint8_t*)0x7fff001fef19 = t890;
    *(uint64_t*)0x7fff001fef18 = v12849;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v13244;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t891;
    *(uint8_t*)0x7fff001fef2e = t892;
    *(uint8_t*)0x7fff001fef2d = t893;
    *(uint8_t*)0x7fff001fef2c = t894;
    *(uint8_t*)0x7fff001fef2b = t895;
    *(uint8_t*)0x7fff001fef2a = t896;
    *(uint8_t*)0x7fff001fef29 = t897;
    *(uint64_t*)0x7fff001fef28 = v12853;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t898;
    *(uint8_t*)0x7fff001fef36 = t899;
    *(uint8_t*)0x7fff001fef35 = t900;
    *(uint8_t*)0x7fff001fef34 = t901;
    *(uint8_t*)0x7fff001fef33 = t902;
    *(uint8_t*)0x7fff001fef32 = t903;
    *(uint8_t*)0x7fff001fef31 = t904;
    *(uint64_t*)0x7fff001fef30 = v12855;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v12857;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t905;
    *(uint8_t*)0x7fff001fef56 = t906;
    *(uint8_t*)0x7fff001fef55 = t907;
    *(uint8_t*)0x7fff001fef54 = t908;
    *(uint8_t*)0x7fff001fef53 = t909;
    *(uint8_t*)0x7fff001fef52 = t910;
    *(uint8_t*)0x7fff001fef51 = t911;
    *(uint64_t*)0x7fff001fef50 = v12861;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = t912;
    *(uint8_t*)0x7fff001fef5e = t913;
    *(uint8_t*)0x7fff001fef5d = t914;
    *(uint8_t*)0x7fff001fef5c = t915;
    *(uint8_t*)0x7fff001fef5b = t916;
    *(uint8_t*)0x7fff001fef5a = t917;
    *(uint8_t*)0x7fff001fef59 = t918;
    *(uint64_t*)0x7fff001fef58 = v12863;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t919;
    *(uint8_t*)0x7fff001fef86 = t920;
    *(uint8_t*)0x7fff001fef85 = t921;
    *(uint8_t*)0x7fff001fef84 = t922;
    *(uint8_t*)0x7fff001fef83 = t923;
    *(uint8_t*)0x7fff001fef82 = t924;
    *(uint8_t*)0x7fff001fef81 = t925;
    *(uint64_t*)0x7fff001fef80 = v13241;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t926;
    *(uint8_t*)0x7fff001fef8e = t927;
    *(uint8_t*)0x7fff001fef8d = t928;
    *(uint8_t*)0x7fff001fef8c = t929;
    *(uint8_t*)0x7fff001fef8b = t930;
    *(uint8_t*)0x7fff001fef8a = t931;
    *(uint8_t*)0x7fff001fef89 = t932;
    *(uint64_t*)0x7fff001fef88 = v12871;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t933;
    *(uint8_t*)0x7fff001fefa6 = t934;
    *(uint8_t*)0x7fff001fefa5 = t935;
    *(uint8_t*)0x7fff001fefa4 = t936;
    *(uint8_t*)0x7fff001fefa3 = t937;
    *(uint8_t*)0x7fff001fefa2 = t938;
    *(uint8_t*)0x7fff001fefa1 = t939;
    *(uint64_t*)0x7fff001fefa0 = v12875;

    // 0x1401ffbef: mov qword ptr [r12 + 0x190], 0xffffffffffffff78
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff78;

    // 0x1401ffc02: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13544;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13566;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001ff0a0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t940;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v12962;
    *(uint8_t*)0x7fff001fedde = v12963;
    *(uint8_t*)0x7fff001feddd = v12964;
    *(uint8_t*)0x7fff001feddc = v12965;
    *(uint8_t*)0x7fff001feddb = v12966;
    *(uint8_t*)0x7fff001fedda = v12967;
    *(uint8_t*)0x7fff001fedd9 = v12968;
    *(uint8_t*)0x7fff001fedd7 = v12943;
    *(uint8_t*)0x7fff001fedd6 = v12944;
    *(uint8_t*)0x7fff001fedd5 = v12945;
    *(uint8_t*)0x7fff001fedd4 = v12946;
    *(uint8_t*)0x7fff001fedd3 = v12947;
    *(uint8_t*)0x7fff001fedd2 = v12948;
    *(uint8_t*)0x7fff001fedd1 = v12949;
    *(uint128_t*)0x7fff001fedd0 = v13675;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t941;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v13003;
    *(uint8_t*)0x7fff001fedfe = v13004;
    *(uint8_t*)0x7fff001fedfd = v13005;
    *(uint8_t*)0x7fff001fedfc = v13006;
    *(uint8_t*)0x7fff001fedfb = v13007;
    *(uint8_t*)0x7fff001fedfa = v13008;
    *(uint8_t*)0x7fff001fedf9 = v13009;
    *(uint8_t*)0x7fff001fedf7 = v12992;
    *(uint8_t*)0x7fff001fedf6 = v12993;
    *(uint8_t*)0x7fff001fedf5 = v12994;
    *(uint8_t*)0x7fff001fedf4 = v12995;
    *(uint8_t*)0x7fff001fedf3 = v12996;
    *(uint8_t*)0x7fff001fedf2 = v12997;
    *(uint8_t*)0x7fff001fedf1 = v12998;
    *(uint128_t*)0x7fff001fedf0 = v13752;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t942;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v13109;
    *(uint8_t*)0x7fff001fee3e = v13110;
    *(uint8_t*)0x7fff001fee3d = v13111;
    *(uint8_t*)0x7fff001fee3c = v13112;
    *(uint8_t*)0x7fff001fee3b = v13113;
    *(uint8_t*)0x7fff001fee3a = v13114;
    *(uint8_t*)0x7fff001fee39 = v13115;
    *(uint8_t*)0x7fff001fee37 = v13071;
    *(uint8_t*)0x7fff001fee36 = v13072;
    *(uint8_t*)0x7fff001fee35 = v13073;
    *(uint8_t*)0x7fff001fee34 = v13074;
    *(uint8_t*)0x7fff001fee33 = v13075;
    *(uint8_t*)0x7fff001fee32 = v13076;
    *(uint8_t*)0x7fff001fee31 = v13077;
    *(uint128_t*)0x7fff001fee30 = v13905;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t943;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v13299;
    *(uint8_t*)0x7fff001fee9e = v13300;
    *(uint8_t*)0x7fff001fee9d = v13301;
    *(uint8_t*)0x7fff001fee9c = v13302;
    *(uint8_t*)0x7fff001fee9b = v13303;
    *(uint8_t*)0x7fff001fee9a = v13304;
    *(uint8_t*)0x7fff001fee99 = v13305;
    *(uint8_t*)0x7fff001fee97 = v13288;
    *(uint8_t*)0x7fff001fee96 = v13289;
    *(uint8_t*)0x7fff001fee95 = v13290;
    *(uint8_t*)0x7fff001fee94 = v13291;
    *(uint8_t*)0x7fff001fee93 = v13292;
    *(uint8_t*)0x7fff001fee92 = v13293;
    *(uint8_t*)0x7fff001fee91 = v13294;
    *(uint128_t*)0x7fff001fee90 = v14134;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t944;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v13321;
    *(uint8_t*)0x7fff001feeae = v13322;
    *(uint8_t*)0x7fff001feead = v13323;
    *(uint8_t*)0x7fff001feeac = v13324;
    *(uint8_t*)0x7fff001feeab = v13325;
    *(uint8_t*)0x7fff001feeaa = v13326;
    *(uint8_t*)0x7fff001feea9 = v13327;
    *(uint8_t*)0x7fff001feea7 = v13310;
    *(uint8_t*)0x7fff001feea6 = v13311;
    *(uint8_t*)0x7fff001feea5 = v13312;
    *(uint8_t*)0x7fff001feea4 = v13313;
    *(uint8_t*)0x7fff001feea3 = v13314;
    *(uint8_t*)0x7fff001feea2 = v13315;
    *(uint8_t*)0x7fff001feea1 = v13316;
    *(uint128_t*)0x7fff001feea0 = v14173;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t945;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v13362;
    *(uint8_t*)0x7fff001feece = v13363;
    *(uint8_t*)0x7fff001feecd = v13364;
    *(uint8_t*)0x7fff001feecc = v13365;
    *(uint8_t*)0x7fff001feecb = v13366;
    *(uint8_t*)0x7fff001feeca = v13367;
    *(uint8_t*)0x7fff001feec9 = v13368;
    *(uint8_t*)0x7fff001feec7 = v13343;
    *(uint8_t*)0x7fff001feec6 = v13344;
    *(uint8_t*)0x7fff001feec5 = v13345;
    *(uint8_t*)0x7fff001feec4 = v13346;
    *(uint8_t*)0x7fff001feec3 = v13347;
    *(uint8_t*)0x7fff001feec2 = v13348;
    *(uint8_t*)0x7fff001feec1 = v13349;
    *(uint128_t*)0x7fff001feec0 = v14250;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t946;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v13392;
    *(uint8_t*)0x7fff001feede = v13393;
    *(uint8_t*)0x7fff001feedd = v13394;
    *(uint8_t*)0x7fff001feedc = v13395;
    *(uint8_t*)0x7fff001feedb = v13396;
    *(uint8_t*)0x7fff001feeda = v13397;
    *(uint8_t*)0x7fff001feed9 = v13398;
    *(uint8_t*)0x7fff001feed7 = v13373;
    *(uint8_t*)0x7fff001feed6 = v13374;
    *(uint8_t*)0x7fff001feed5 = v13375;
    *(uint8_t*)0x7fff001feed4 = v13376;
    *(uint8_t*)0x7fff001feed3 = v13377;
    *(uint8_t*)0x7fff001feed2 = v13378;
    *(uint8_t*)0x7fff001feed1 = v13379;
    *(uint128_t*)0x7fff001feed0 = v14289;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t947;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v13422;
    *(uint8_t*)0x7fff001feefe = v13423;
    *(uint8_t*)0x7fff001feefd = v13424;
    *(uint8_t*)0x7fff001feefc = v13425;
    *(uint8_t*)0x7fff001feefb = v13426;
    *(uint8_t*)0x7fff001feefa = v13427;
    *(uint8_t*)0x7fff001feef9 = v13428;
    *(uint8_t*)0x7fff001feef7 = v13403;
    *(uint8_t*)0x7fff001feef6 = v13404;
    *(uint8_t*)0x7fff001feef5 = v13405;
    *(uint8_t*)0x7fff001feef4 = v13406;
    *(uint8_t*)0x7fff001feef3 = v13407;
    *(uint8_t*)0x7fff001feef2 = v13408;
    *(uint8_t*)0x7fff001feef1 = v13409;
    *(uint128_t*)0x7fff001feef0 = v14366;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t948;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v13452;
    *(uint8_t*)0x7fff001fef0e = v13453;
    *(uint8_t*)0x7fff001fef0d = v13454;
    *(uint8_t*)0x7fff001fef0c = v13455;
    *(uint8_t*)0x7fff001fef0b = v13456;
    *(uint8_t*)0x7fff001fef0a = v13457;
    *(uint8_t*)0x7fff001fef09 = v13458;
    *(uint8_t*)0x7fff001fef07 = v13433;
    *(uint8_t*)0x7fff001fef06 = v13434;
    *(uint8_t*)0x7fff001fef05 = v13435;
    *(uint8_t*)0x7fff001fef04 = v13436;
    *(uint8_t*)0x7fff001fef03 = v13437;
    *(uint8_t*)0x7fff001fef02 = v13438;
    *(uint8_t*)0x7fff001fef01 = v13439;
    *(uint128_t*)0x7fff001fef00 = v14405;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t949;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v13463;
    *(uint8_t*)0x7fff001fef1e = v13464;
    *(uint8_t*)0x7fff001fef1d = v13465;
    *(uint8_t*)0x7fff001fef1c = v13466;
    *(uint8_t*)0x7fff001fef1b = v13467;
    *(uint8_t*)0x7fff001fef1a = v13468;
    *(uint8_t*)0x7fff001fef19 = v13469;
    *(uint8_t*)0x7fff001fef17 = v13444;
    *(uint8_t*)0x7fff001fef16 = v13445;
    *(uint8_t*)0x7fff001fef15 = v13446;
    *(uint8_t*)0x7fff001fef14 = v13447;
    *(uint8_t*)0x7fff001fef13 = v13448;
    *(uint8_t*)0x7fff001fef12 = v13449;
    *(uint8_t*)0x7fff001fef11 = v13450;
    *(uint128_t*)0x7fff001fef10 = v14444;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc31a: push rbp
    *(uint8_t*)0x7fff001feda7 = t905;
    *(uint8_t*)0x7fff001feda6 = t906;
    *(uint8_t*)0x7fff001feda5 = t907;
    *(uint8_t*)0x7fff001feda4 = t908;
    *(uint8_t*)0x7fff001feda3 = t909;
    *(uint8_t*)0x7fff001feda2 = t910;
    *(uint8_t*)0x7fff001feda1 = t911;
    *(uint64_t*)0x7fff001feda0 = v12861;

    // 0x141dbc31e: push rax
    *(uint64_t*)0x7fff001fed98 = v13566;

    // 0x141dbc369: mov qword ptr [rdx - 8], r8
    *(uint8_t*)0x7fff001feff7 = t950;
    *(uint8_t*)0x7fff001feff6 = t951;
    *(uint8_t*)0x7fff001feff5 = t952;
    *(uint8_t*)0x7fff001feff4 = t953;
    *(uint8_t*)0x7fff001feff3 = t954;
    *(uint8_t*)0x7fff001feff2 = t955;
    *(uint8_t*)0x7fff001feff1 = t956;
    *(uint64_t*)0x7fff001feff0 = v14616;

    // 0x141dbc36d: mov qword ptr [rdx - 0x10], r10
    *(uint8_t*)0x7fff001fefef = t957;
    *(uint8_t*)0x7fff001fefee = t958;
    *(uint8_t*)0x7fff001fefed = t959;
    *(uint8_t*)0x7fff001fefec = t960;
    *(uint8_t*)0x7fff001fefeb = t961;
    *(uint8_t*)0x7fff001fefea = t962;
    *(uint8_t*)0x7fff001fefe9 = t963;
    *(uint64_t*)0x7fff001fefe8 = v14606;

    // 0x141dbc371: mov qword ptr [rdx - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t964;
    *(uint8_t*)0x7fff001fefe6 = t965;
    *(uint8_t*)0x7fff001fefe5 = t966;
    *(uint8_t*)0x7fff001fefe4 = t967;
    *(uint8_t*)0x7fff001fefe3 = t968;
    *(uint8_t*)0x7fff001fefe2 = t969;
    *(uint8_t*)0x7fff001fefe1 = t970;
    *(uint64_t*)0x7fff001fefe0 = v14608;

    // 0x141dbc375: mov qword ptr [rdx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t971;
    *(uint8_t*)0x7fff001fefde = t972;
    *(uint8_t*)0x7fff001fefdd = t973;
    *(uint8_t*)0x7fff001fefdc = t974;
    *(uint8_t*)0x7fff001fefdb = t975;
    *(uint8_t*)0x7fff001fefda = t976;
    *(uint8_t*)0x7fff001fefd9 = t977;
    *(uint64_t*)0x7fff001fefd8 = v14620;

    // 0x141dbc379: mov qword ptr [rdx - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t978;
    *(uint8_t*)0x7fff001fefd6 = t979;
    *(uint8_t*)0x7fff001fefd5 = t980;
    *(uint8_t*)0x7fff001fefd4 = t981;
    *(uint8_t*)0x7fff001fefd3 = t982;
    *(uint8_t*)0x7fff001fefd2 = t983;
    *(uint8_t*)0x7fff001fefd1 = t984;
    *(uint64_t*)0x7fff001fefd0 = v14618;

    // 0x141dbc37d: movups xmmword ptr [rdx - 0x38], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x141dbc38d: mov qword ptr [rax + 0x373f55], r11
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14698;

    // 0x141dbc3a0: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc3b6: cmp word ptr [r15], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc3c6: test r15b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc3d1: cmp word ptr [rbx], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc406: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc414: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fed98 = v14811;

    // 0x141dbc417: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fedb0 = v14834;

    // 0x141dbc41b: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fedff = t985;
    *(uint8_t*)0x7fff001fedfe = t986;
    *(uint8_t*)0x7fff001fedfd = t987;
    *(uint8_t*)0x7fff001fedfc = t988;
    *(uint8_t*)0x7fff001fedfb = t989;
    *(uint8_t*)0x7fff001fedfa = t990;
    *(uint8_t*)0x7fff001fedf9 = t991;
    *(uint64_t*)0x7fff001fedf8 = v14773;

    // 0x141dbc420: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001fee37 = t992;
    *(uint8_t*)0x7fff001fee36 = t993;
    *(uint8_t*)0x7fff001fee35 = t994;
    *(uint8_t*)0x7fff001fee34 = t995;
    *(uint8_t*)0x7fff001fee33 = t996;
    *(uint8_t*)0x7fff001fee32 = t997;
    *(uint8_t*)0x7fff001fee31 = t998;
    *(uint64_t*)0x7fff001fee30 = v14622;

    // 0x141dbc428: mov qword ptr [r12 + 0xa0], rdx
    *(uint64_t*)0x7fff001fee50 = v14803;

    // 0x141dbc430: mov qword ptr [r12 + 0xe8], r11
    *(uint64_t*)0x7fff001fee98 = v14698;

    // 0x141dbc438: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v14792;

    // 0x141dbc440: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef00 = v14604;

    // 0x141dbc448: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fef1f = t999;
    *(uint8_t*)0x7fff001fef1e = t1000;
    *(uint8_t*)0x7fff001fef1d = t1001;
    *(uint8_t*)0x7fff001fef1c = t1002;
    *(uint8_t*)0x7fff001fef1b = t1003;
    *(uint8_t*)0x7fff001fef1a = t1004;
    *(uint8_t*)0x7fff001fef19 = t1005;
    *(uint64_t*)0x7fff001fef18 = v14743;

    // 0x142a19aad: push rbp
    *(uint8_t*)0x7fff001feda7 = t1006;
    *(uint8_t*)0x7fff001feda6 = t1007;
    *(uint8_t*)0x7fff001feda5 = t1008;
    *(uint8_t*)0x7fff001feda4 = t1009;
    *(uint8_t*)0x7fff001feda3 = t1010;
    *(uint8_t*)0x7fff001feda2 = t1011;
    *(uint8_t*)0x7fff001feda1 = t1012;
    *(uint64_t*)0x7fff001feda0 = v14945;

    // 0x142a19ab1: push rax
    *(uint64_t*)0x7fff001fed98 = v14935;

    // 0x142a19aea: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a19b04: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b14: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b21: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b40: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b46: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15075;

    // 0x142a19b4d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15107;

    // 0x142a19b51: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1013;
    *(uint8_t*)0x7fff001fedfe = t1014;
    *(uint8_t*)0x7fff001fedfd = t1015;
    *(uint8_t*)0x7fff001fedfc = t1016;
    *(uint8_t*)0x7fff001fedfb = t1017;
    *(uint8_t*)0x7fff001fedfa = t1018;
    *(uint8_t*)0x7fff001fedf9 = t1019;
    *(uint64_t*)0x7fff001fedf8 = v15056;

    // 0x142a19b56: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1020;
    *(uint8_t*)0x7fff001fef1e = t1021;
    *(uint8_t*)0x7fff001fef1d = t1022;
    *(uint8_t*)0x7fff001fef1c = t1023;
    *(uint8_t*)0x7fff001fef1b = t1024;
    *(uint8_t*)0x7fff001fef1a = t1025;
    *(uint8_t*)0x7fff001fef19 = t1026;
    *(uint64_t*)0x7fff001fef18 = v15020;

    // 0x1401dd1bd: push rbp
    *(uint8_t*)0x7fff001feda7 = t1027;
    *(uint8_t*)0x7fff001feda6 = t1028;
    *(uint8_t*)0x7fff001feda5 = t1029;
    *(uint8_t*)0x7fff001feda4 = t1030;
    *(uint8_t*)0x7fff001feda3 = t1031;
    *(uint8_t*)0x7fff001feda2 = t1032;
    *(uint8_t*)0x7fff001feda1 = t1033;
    *(uint64_t*)0x7fff001feda0 = v15152;

    // 0x1401dd1c1: push rax
    *(uint64_t*)0x7fff001fed98 = v15142;

    // 0x1401dd1fa: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401dd214: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd224: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd231: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd250: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd256: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15282;

    // 0x1401dd25d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15314;

    // 0x1401dd261: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1034;
    *(uint8_t*)0x7fff001fedfe = t1035;
    *(uint8_t*)0x7fff001fedfd = t1036;
    *(uint8_t*)0x7fff001fedfc = t1037;
    *(uint8_t*)0x7fff001fedfb = t1038;
    *(uint8_t*)0x7fff001fedfa = t1039;
    *(uint8_t*)0x7fff001fedf9 = t1040;
    *(uint64_t*)0x7fff001fedf8 = v15263;

    // 0x1401dd266: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1041;
    *(uint8_t*)0x7fff001fef1e = t1042;
    *(uint8_t*)0x7fff001fef1d = t1043;
    *(uint8_t*)0x7fff001fef1c = t1044;
    *(uint8_t*)0x7fff001fef1b = t1045;
    *(uint8_t*)0x7fff001fef1a = t1046;
    *(uint8_t*)0x7fff001fef19 = t1047;
    *(uint64_t*)0x7fff001fef18 = v15227;

    // 0x1417f5b59: push rbp
    *(uint8_t*)0x7fff001feda7 = t1048;
    *(uint8_t*)0x7fff001feda6 = t1049;
    *(uint8_t*)0x7fff001feda5 = t1050;
    *(uint8_t*)0x7fff001feda4 = t1051;
    *(uint8_t*)0x7fff001feda3 = t1052;
    *(uint8_t*)0x7fff001feda2 = t1053;
    *(uint8_t*)0x7fff001feda1 = t1054;
    *(uint64_t*)0x7fff001feda0 = v15359;

    // 0x1417f5b5d: push rax
    *(uint64_t*)0x7fff001fed98 = v15349;

    // 0x1417f5b96: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f5bb0: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bc0: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bcd: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bec: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bf2: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15489;

    // 0x1417f5bf9: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15521;

    // 0x1417f5bfd: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1055;
    *(uint8_t*)0x7fff001fedfe = t1056;
    *(uint8_t*)0x7fff001fedfd = t1057;
    *(uint8_t*)0x7fff001fedfc = t1058;
    *(uint8_t*)0x7fff001fedfb = t1059;
    *(uint8_t*)0x7fff001fedfa = t1060;
    *(uint8_t*)0x7fff001fedf9 = t1061;
    *(uint64_t*)0x7fff001fedf8 = v15470;

    // 0x1417f5c02: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1062;
    *(uint8_t*)0x7fff001fef1e = t1063;
    *(uint8_t*)0x7fff001fef1d = t1064;
    *(uint8_t*)0x7fff001fef1c = t1065;
    *(uint8_t*)0x7fff001fef1b = t1066;
    *(uint8_t*)0x7fff001fef1a = t1067;
    *(uint8_t*)0x7fff001fef19 = t1068;
    *(uint64_t*)0x7fff001fef18 = v15434;

    // 0x141ed6c7d: push rbp
    *(uint8_t*)0x7fff001feda7 = t1069;
    *(uint8_t*)0x7fff001feda6 = t1070;
    *(uint8_t*)0x7fff001feda5 = t1071;
    *(uint8_t*)0x7fff001feda4 = t1072;
    *(uint8_t*)0x7fff001feda3 = t1073;
    *(uint8_t*)0x7fff001feda2 = t1074;
    *(uint8_t*)0x7fff001feda1 = t1075;
    *(uint64_t*)0x7fff001feda0 = v15566;

    // 0x141ed6c81: push rax
    *(uint64_t*)0x7fff001fed98 = v15556;

    // 0x141ed6cba: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed6cd4: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6ce4: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6cf1: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6d10: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6d16: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15696;

    // 0x141ed6d1d: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15728;

    // 0x141ed6d21: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1076;
    *(uint8_t*)0x7fff001fedfe = t1077;
    *(uint8_t*)0x7fff001fedfd = t1078;
    *(uint8_t*)0x7fff001fedfc = t1079;
    *(uint8_t*)0x7fff001fedfb = t1080;
    *(uint8_t*)0x7fff001fedfa = t1081;
    *(uint8_t*)0x7fff001fedf9 = t1082;
    *(uint64_t*)0x7fff001fedf8 = v15677;

    // 0x141ed6d26: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1083;
    *(uint8_t*)0x7fff001fef1e = t1084;
    *(uint8_t*)0x7fff001fef1d = t1085;
    *(uint8_t*)0x7fff001fef1c = t1086;
    *(uint8_t*)0x7fff001fef1b = t1087;
    *(uint8_t*)0x7fff001fef1a = t1088;
    *(uint8_t*)0x7fff001fef19 = t1089;
    *(uint64_t*)0x7fff001fef18 = v15641;

    // 0x1417864b9: push rbp
    *(uint8_t*)0x7fff001feda7 = t1090;
    *(uint8_t*)0x7fff001feda6 = t1091;
    *(uint8_t*)0x7fff001feda5 = t1092;
    *(uint8_t*)0x7fff001feda4 = t1093;
    *(uint8_t*)0x7fff001feda3 = t1094;
    *(uint8_t*)0x7fff001feda2 = t1095;
    *(uint8_t*)0x7fff001feda1 = t1096;
    *(uint64_t*)0x7fff001feda0 = v15773;

    // 0x1417864bd: push rax
    *(uint64_t*)0x7fff001fed98 = v15763;

    // 0x1417864f6: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141786510: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x141786520: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14178652d: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x14178654c: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141786552: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15903;

    // 0x141786559: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v15935;

    // 0x14178655d: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1097;
    *(uint8_t*)0x7fff001fedfe = t1098;
    *(uint8_t*)0x7fff001fedfd = t1099;
    *(uint8_t*)0x7fff001fedfc = t1100;
    *(uint8_t*)0x7fff001fedfb = t1101;
    *(uint8_t*)0x7fff001fedfa = t1102;
    *(uint8_t*)0x7fff001fedf9 = t1103;
    *(uint64_t*)0x7fff001fedf8 = v15884;

    // 0x141786562: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1104;
    *(uint8_t*)0x7fff001fef1e = t1105;
    *(uint8_t*)0x7fff001fef1d = t1106;
    *(uint8_t*)0x7fff001fef1c = t1107;
    *(uint8_t*)0x7fff001fef1b = t1108;
    *(uint8_t*)0x7fff001fef1a = t1109;
    *(uint8_t*)0x7fff001fef19 = t1110;
    *(uint64_t*)0x7fff001fef18 = v15848;

    // 0x1429ed1b7: push rbp
    *(uint8_t*)0x7fff001feda7 = t1111;
    *(uint8_t*)0x7fff001feda6 = t1112;
    *(uint8_t*)0x7fff001feda5 = t1113;
    *(uint8_t*)0x7fff001feda4 = t1114;
    *(uint8_t*)0x7fff001feda3 = t1115;
    *(uint8_t*)0x7fff001feda2 = t1116;
    *(uint8_t*)0x7fff001feda1 = t1117;
    *(uint64_t*)0x7fff001feda0 = v15980;

    // 0x1429ed1bb: push rax
    *(uint64_t*)0x7fff001fed98 = v15970;

    // 0x1429ed1f4: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ed20e: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed21e: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed22b: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed24a: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed250: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16110;

    // 0x1429ed257: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16142;

    // 0x1429ed25b: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1118;
    *(uint8_t*)0x7fff001fedfe = t1119;
    *(uint8_t*)0x7fff001fedfd = t1120;
    *(uint8_t*)0x7fff001fedfc = t1121;
    *(uint8_t*)0x7fff001fedfb = t1122;
    *(uint8_t*)0x7fff001fedfa = t1123;
    *(uint8_t*)0x7fff001fedf9 = t1124;
    *(uint64_t*)0x7fff001fedf8 = v16091;

    // 0x1429ed260: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1125;
    *(uint8_t*)0x7fff001fef1e = t1126;
    *(uint8_t*)0x7fff001fef1d = t1127;
    *(uint8_t*)0x7fff001fef1c = t1128;
    *(uint8_t*)0x7fff001fef1b = t1129;
    *(uint8_t*)0x7fff001fef1a = t1130;
    *(uint8_t*)0x7fff001fef19 = t1131;
    *(uint64_t*)0x7fff001fef18 = v16055;

    // 0x142b49f3d: push rbp
    *(uint8_t*)0x7fff001feda7 = t1132;
    *(uint8_t*)0x7fff001feda6 = t1133;
    *(uint8_t*)0x7fff001feda5 = t1134;
    *(uint8_t*)0x7fff001feda4 = t1135;
    *(uint8_t*)0x7fff001feda3 = t1136;
    *(uint8_t*)0x7fff001feda2 = t1137;
    *(uint8_t*)0x7fff001feda1 = t1138;
    *(uint64_t*)0x7fff001feda0 = v16187;

    // 0x142b49f41: push rax
    *(uint64_t*)0x7fff001fed98 = v16177;

    // 0x142b49f83: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b49f9d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fad: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fba: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fd9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fdf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16317;

    // 0x142b49fe6: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16349;

    // 0x142b49fea: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1139;
    *(uint8_t*)0x7fff001fedfe = t1140;
    *(uint8_t*)0x7fff001fedfd = t1141;
    *(uint8_t*)0x7fff001fedfc = t1142;
    *(uint8_t*)0x7fff001fedfb = t1143;
    *(uint8_t*)0x7fff001fedfa = t1144;
    *(uint8_t*)0x7fff001fedf9 = t1145;
    *(uint64_t*)0x7fff001fedf8 = v16298;

    // 0x142b49fef: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1146;
    *(uint8_t*)0x7fff001fef1e = t1147;
    *(uint8_t*)0x7fff001fef1d = t1148;
    *(uint8_t*)0x7fff001fef1c = t1149;
    *(uint8_t*)0x7fff001fef1b = t1150;
    *(uint8_t*)0x7fff001fef1a = t1151;
    *(uint8_t*)0x7fff001fef19 = t1152;
    *(uint64_t*)0x7fff001fef18 = v16262;

    // 0x140236ec3: push rbp
    *(uint8_t*)0x7fff001feda7 = t1153;
    *(uint8_t*)0x7fff001feda6 = t1154;
    *(uint8_t*)0x7fff001feda5 = t1155;
    *(uint8_t*)0x7fff001feda4 = t1156;
    *(uint8_t*)0x7fff001feda3 = t1157;
    *(uint8_t*)0x7fff001feda2 = t1158;
    *(uint8_t*)0x7fff001feda1 = t1159;
    *(uint64_t*)0x7fff001feda0 = v16394;

    // 0x140236ec7: push rax
    *(uint64_t*)0x7fff001fed98 = v16384;

    // 0x140236f09: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140236f23: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f33: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f40: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f5f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f65: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16524;

    // 0x140236f6c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16556;

    // 0x140236f70: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1160;
    *(uint8_t*)0x7fff001fedfe = t1161;
    *(uint8_t*)0x7fff001fedfd = t1162;
    *(uint8_t*)0x7fff001fedfc = t1163;
    *(uint8_t*)0x7fff001fedfb = t1164;
    *(uint8_t*)0x7fff001fedfa = t1165;
    *(uint8_t*)0x7fff001fedf9 = t1166;
    *(uint64_t*)0x7fff001fedf8 = v16505;

    // 0x140236f75: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1167;
    *(uint8_t*)0x7fff001fef1e = t1168;
    *(uint8_t*)0x7fff001fef1d = t1169;
    *(uint8_t*)0x7fff001fef1c = t1170;
    *(uint8_t*)0x7fff001fef1b = t1171;
    *(uint8_t*)0x7fff001fef1a = t1172;
    *(uint8_t*)0x7fff001fef19 = t1173;
    *(uint64_t*)0x7fff001fef18 = v16469;

    // 0x1429a779d: push rbp
    *(uint8_t*)0x7fff001feda7 = t1174;
    *(uint8_t*)0x7fff001feda6 = t1175;
    *(uint8_t*)0x7fff001feda5 = t1176;
    *(uint8_t*)0x7fff001feda4 = t1177;
    *(uint8_t*)0x7fff001feda3 = t1178;
    *(uint8_t*)0x7fff001feda2 = t1179;
    *(uint8_t*)0x7fff001feda1 = t1180;
    *(uint64_t*)0x7fff001feda0 = v16601;

    // 0x1429a77a1: push rax
    *(uint64_t*)0x7fff001fed98 = v16591;

    // 0x1429a77e3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a77fd: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a780d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a781a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a7839: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a783f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16731;

    // 0x1429a7846: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16763;

    // 0x1429a784a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1181;
    *(uint8_t*)0x7fff001fedfe = t1182;
    *(uint8_t*)0x7fff001fedfd = t1183;
    *(uint8_t*)0x7fff001fedfc = t1184;
    *(uint8_t*)0x7fff001fedfb = t1185;
    *(uint8_t*)0x7fff001fedfa = t1186;
    *(uint8_t*)0x7fff001fedf9 = t1187;
    *(uint64_t*)0x7fff001fedf8 = v16712;

    // 0x1429a784f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1188;
    *(uint8_t*)0x7fff001fef1e = t1189;
    *(uint8_t*)0x7fff001fef1d = t1190;
    *(uint8_t*)0x7fff001fef1c = t1191;
    *(uint8_t*)0x7fff001fef1b = t1192;
    *(uint8_t*)0x7fff001fef1a = t1193;
    *(uint8_t*)0x7fff001fef19 = t1194;
    *(uint64_t*)0x7fff001fef18 = v16676;

    // 0x141077535: push rbp
    *(uint8_t*)0x7fff001feda7 = t1195;
    *(uint8_t*)0x7fff001feda6 = t1196;
    *(uint8_t*)0x7fff001feda5 = t1197;
    *(uint8_t*)0x7fff001feda4 = t1198;
    *(uint8_t*)0x7fff001feda3 = t1199;
    *(uint8_t*)0x7fff001feda2 = t1200;
    *(uint8_t*)0x7fff001feda1 = t1201;
    *(uint64_t*)0x7fff001feda0 = v16808;

    // 0x141077539: push rax
    *(uint64_t*)0x7fff001fed98 = v16798;

    // 0x14107757b: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141077595: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775a5: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775b2: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775d1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775d7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16938;

    // 0x1410775de: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v16970;

    // 0x1410775e2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1202;
    *(uint8_t*)0x7fff001fedfe = t1203;
    *(uint8_t*)0x7fff001fedfd = t1204;
    *(uint8_t*)0x7fff001fedfc = t1205;
    *(uint8_t*)0x7fff001fedfb = t1206;
    *(uint8_t*)0x7fff001fedfa = t1207;
    *(uint8_t*)0x7fff001fedf9 = t1208;
    *(uint64_t*)0x7fff001fedf8 = v16919;

    // 0x1410775e7: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1209;
    *(uint8_t*)0x7fff001fef1e = t1210;
    *(uint8_t*)0x7fff001fef1d = t1211;
    *(uint8_t*)0x7fff001fef1c = t1212;
    *(uint8_t*)0x7fff001fef1b = t1213;
    *(uint8_t*)0x7fff001fef1a = t1214;
    *(uint8_t*)0x7fff001fef19 = t1215;
    *(uint64_t*)0x7fff001fef18 = v16883;

    // 0x14018e73c: push rbp
    *(uint8_t*)0x7fff001feda7 = t1216;
    *(uint8_t*)0x7fff001feda6 = t1217;
    *(uint8_t*)0x7fff001feda5 = t1218;
    *(uint8_t*)0x7fff001feda4 = t1219;
    *(uint8_t*)0x7fff001feda3 = t1220;
    *(uint8_t*)0x7fff001feda2 = t1221;
    *(uint8_t*)0x7fff001feda1 = t1222;
    *(uint64_t*)0x7fff001feda0 = v17015;

    // 0x14018e740: push rax
    *(uint64_t*)0x7fff001fed98 = v17005;

    // 0x14018e782: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14018e79c: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7ac: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7b9: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7d8: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7de: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17145;

    // 0x14018e7e5: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17177;

    // 0x14018e7e9: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1223;
    *(uint8_t*)0x7fff001fedfe = t1224;
    *(uint8_t*)0x7fff001fedfd = t1225;
    *(uint8_t*)0x7fff001fedfc = t1226;
    *(uint8_t*)0x7fff001fedfb = t1227;
    *(uint8_t*)0x7fff001fedfa = t1228;
    *(uint8_t*)0x7fff001fedf9 = t1229;
    *(uint64_t*)0x7fff001fedf8 = v17126;

    // 0x14018e7ee: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1230;
    *(uint8_t*)0x7fff001fef1e = t1231;
    *(uint8_t*)0x7fff001fef1d = t1232;
    *(uint8_t*)0x7fff001fef1c = t1233;
    *(uint8_t*)0x7fff001fef1b = t1234;
    *(uint8_t*)0x7fff001fef1a = t1235;
    *(uint8_t*)0x7fff001fef19 = t1236;
    *(uint64_t*)0x7fff001fef18 = v17090;

    // 0x14014e38d: push rbp
    *(uint8_t*)0x7fff001feda7 = t1237;
    *(uint8_t*)0x7fff001feda6 = t1238;
    *(uint8_t*)0x7fff001feda5 = t1239;
    *(uint8_t*)0x7fff001feda4 = t1240;
    *(uint8_t*)0x7fff001feda3 = t1241;
    *(uint8_t*)0x7fff001feda2 = t1242;
    *(uint8_t*)0x7fff001feda1 = t1243;
    *(uint64_t*)0x7fff001feda0 = v17222;

    // 0x14014e391: push rax
    *(uint64_t*)0x7fff001fed98 = v17212;

    // 0x14014e3d3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014e3ed: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e3fd: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e40a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e429: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e42f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17352;

    // 0x14014e436: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17384;

    // 0x14014e43a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1244;
    *(uint8_t*)0x7fff001fedfe = t1245;
    *(uint8_t*)0x7fff001fedfd = t1246;
    *(uint8_t*)0x7fff001fedfc = t1247;
    *(uint8_t*)0x7fff001fedfb = t1248;
    *(uint8_t*)0x7fff001fedfa = t1249;
    *(uint8_t*)0x7fff001fedf9 = t1250;
    *(uint64_t*)0x7fff001fedf8 = v17333;

    // 0x14014e43f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1251;
    *(uint8_t*)0x7fff001fef1e = t1252;
    *(uint8_t*)0x7fff001fef1d = t1253;
    *(uint8_t*)0x7fff001fef1c = t1254;
    *(uint8_t*)0x7fff001fef1b = t1255;
    *(uint8_t*)0x7fff001fef1a = t1256;
    *(uint8_t*)0x7fff001fef19 = t1257;
    *(uint64_t*)0x7fff001fef18 = v17297;

    // 0x14011357b: push rbp
    *(uint8_t*)0x7fff001feda7 = t1258;
    *(uint8_t*)0x7fff001feda6 = t1259;
    *(uint8_t*)0x7fff001feda5 = t1260;
    *(uint8_t*)0x7fff001feda4 = t1261;
    *(uint8_t*)0x7fff001feda3 = t1262;
    *(uint8_t*)0x7fff001feda2 = t1263;
    *(uint8_t*)0x7fff001feda1 = t1264;
    *(uint64_t*)0x7fff001feda0 = v17429;

    // 0x14011357f: push rax
    *(uint64_t*)0x7fff001fed98 = v17419;

    // 0x1401135c1: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401135db: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x1401135eb: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401135f8: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x140113617: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14011361d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17559;

    // 0x140113624: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17591;

    // 0x140113628: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1265;
    *(uint8_t*)0x7fff001fedfe = t1266;
    *(uint8_t*)0x7fff001fedfd = t1267;
    *(uint8_t*)0x7fff001fedfc = t1268;
    *(uint8_t*)0x7fff001fedfb = t1269;
    *(uint8_t*)0x7fff001fedfa = t1270;
    *(uint8_t*)0x7fff001fedf9 = t1271;
    *(uint64_t*)0x7fff001fedf8 = v17540;

    // 0x14011362d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1272;
    *(uint8_t*)0x7fff001fef1e = t1273;
    *(uint8_t*)0x7fff001fef1d = t1274;
    *(uint8_t*)0x7fff001fef1c = t1275;
    *(uint8_t*)0x7fff001fef1b = t1276;
    *(uint8_t*)0x7fff001fef1a = t1277;
    *(uint8_t*)0x7fff001fef19 = t1278;
    *(uint64_t*)0x7fff001fef18 = v17504;

    // 0x14013f4eb: push rbp
    *(uint8_t*)0x7fff001feda7 = t1279;
    *(uint8_t*)0x7fff001feda6 = t1280;
    *(uint8_t*)0x7fff001feda5 = t1281;
    *(uint8_t*)0x7fff001feda4 = t1282;
    *(uint8_t*)0x7fff001feda3 = t1283;
    *(uint8_t*)0x7fff001feda2 = t1284;
    *(uint8_t*)0x7fff001feda1 = t1285;
    *(uint64_t*)0x7fff001feda0 = v17636;

    // 0x14013f4ef: push rax
    *(uint64_t*)0x7fff001fed98 = v17626;

    // 0x14013f531: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013f54b: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f55b: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f568: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f587: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f58d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17766;

    // 0x14013f594: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v17798;

    // 0x14013f598: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1286;
    *(uint8_t*)0x7fff001fedfe = t1287;
    *(uint8_t*)0x7fff001fedfd = t1288;
    *(uint8_t*)0x7fff001fedfc = t1289;
    *(uint8_t*)0x7fff001fedfb = t1290;
    *(uint8_t*)0x7fff001fedfa = t1291;
    *(uint8_t*)0x7fff001fedf9 = t1292;
    *(uint64_t*)0x7fff001fedf8 = v17747;

    // 0x14013f59d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1293;
    *(uint8_t*)0x7fff001fef1e = t1294;
    *(uint8_t*)0x7fff001fef1d = t1295;
    *(uint8_t*)0x7fff001fef1c = t1296;
    *(uint8_t*)0x7fff001fef1b = t1297;
    *(uint8_t*)0x7fff001fef1a = t1298;
    *(uint8_t*)0x7fff001fef19 = t1299;
    *(uint64_t*)0x7fff001fef18 = v17711;

    // 0x142543a1d: push rbp
    *(uint8_t*)0x7fff001feda7 = t1300;
    *(uint8_t*)0x7fff001feda6 = t1301;
    *(uint8_t*)0x7fff001feda5 = t1302;
    *(uint8_t*)0x7fff001feda4 = t1303;
    *(uint8_t*)0x7fff001feda3 = t1304;
    *(uint8_t*)0x7fff001feda2 = t1305;
    *(uint8_t*)0x7fff001feda1 = t1306;
    *(uint64_t*)0x7fff001feda0 = v17843;

    // 0x142543a21: push rax
    *(uint64_t*)0x7fff001fed98 = v17833;

    // 0x142543a63: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142543a7d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543a8d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543a9a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543ab9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543abf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17973;

    // 0x142543ac6: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v18005;

    // 0x142543aca: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1307;
    *(uint8_t*)0x7fff001fedfe = t1308;
    *(uint8_t*)0x7fff001fedfd = t1309;
    *(uint8_t*)0x7fff001fedfc = t1310;
    *(uint8_t*)0x7fff001fedfb = t1311;
    *(uint8_t*)0x7fff001fedfa = t1312;
    *(uint8_t*)0x7fff001fedf9 = t1313;
    *(uint64_t*)0x7fff001fedf8 = v17954;

    // 0x142543acf: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1314;
    *(uint8_t*)0x7fff001fef1e = t1315;
    *(uint8_t*)0x7fff001fef1d = t1316;
    *(uint8_t*)0x7fff001fef1c = t1317;
    *(uint8_t*)0x7fff001fef1b = t1318;
    *(uint8_t*)0x7fff001fef1a = t1319;
    *(uint8_t*)0x7fff001fef19 = t1320;
    *(uint64_t*)0x7fff001fef18 = v17918;

    // 0x142b1ce22: push rbp
    *(uint8_t*)0x7fff001feda7 = t1321;
    *(uint8_t*)0x7fff001feda6 = t1322;
    *(uint8_t*)0x7fff001feda5 = t1323;
    *(uint8_t*)0x7fff001feda4 = t1324;
    *(uint8_t*)0x7fff001feda3 = t1325;
    *(uint8_t*)0x7fff001feda2 = t1326;
    *(uint8_t*)0x7fff001feda1 = t1327;
    *(uint64_t*)0x7fff001feda0 = v18050;

    // 0x142b1ce26: push rax
    *(uint64_t*)0x7fff001fed98 = v18040;

    // 0x142b1ce68: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b1ce82: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1ce92: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1ce9f: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1cebe: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1cec4: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18180;

    // 0x142b1cecb: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v18212;

    // 0x142b1cecf: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1328;
    *(uint8_t*)0x7fff001fedfe = t1329;
    *(uint8_t*)0x7fff001fedfd = t1330;
    *(uint8_t*)0x7fff001fedfc = t1331;
    *(uint8_t*)0x7fff001fedfb = t1332;
    *(uint8_t*)0x7fff001fedfa = t1333;
    *(uint8_t*)0x7fff001fedf9 = t1334;
    *(uint64_t*)0x7fff001fedf8 = v18161;

    // 0x142b1ced4: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1335;
    *(uint8_t*)0x7fff001fef1e = t1336;
    *(uint8_t*)0x7fff001fef1d = t1337;
    *(uint8_t*)0x7fff001fef1c = t1338;
    *(uint8_t*)0x7fff001fef1b = t1339;
    *(uint8_t*)0x7fff001fef1a = t1340;
    *(uint8_t*)0x7fff001fef19 = t1341;
    *(uint64_t*)0x7fff001fef18 = v18125;

    // 0x141358b93: push rbp
    *(uint8_t*)0x7fff001feda7 = t1342;
    *(uint8_t*)0x7fff001feda6 = t1343;
    *(uint8_t*)0x7fff001feda5 = t1344;
    *(uint8_t*)0x7fff001feda4 = t1345;
    *(uint8_t*)0x7fff001feda3 = t1346;
    *(uint8_t*)0x7fff001feda2 = t1347;
    *(uint8_t*)0x7fff001feda1 = t1348;
    *(uint64_t*)0x7fff001feda0 = v18257;

    // 0x141358b97: push rax
    *(uint64_t*)0x7fff001fed98 = v18247;

    // 0x141358bd9: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141358bf3: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c03: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c10: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c2f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c35: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18387;

    // 0x141358c3c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v18419;

    // 0x141358c40: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1349;
    *(uint8_t*)0x7fff001fedfe = t1350;
    *(uint8_t*)0x7fff001fedfd = t1351;
    *(uint8_t*)0x7fff001fedfc = t1352;
    *(uint8_t*)0x7fff001fedfb = t1353;
    *(uint8_t*)0x7fff001fedfa = t1354;
    *(uint8_t*)0x7fff001fedf9 = t1355;
    *(uint64_t*)0x7fff001fedf8 = v18368;

    // 0x141358c45: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1356;
    *(uint8_t*)0x7fff001fef1e = t1357;
    *(uint8_t*)0x7fff001fef1d = t1358;
    *(uint8_t*)0x7fff001fef1c = t1359;
    *(uint8_t*)0x7fff001fef1b = t1360;
    *(uint8_t*)0x7fff001fef1a = t1361;
    *(uint8_t*)0x7fff001fef19 = t1362;
    *(uint64_t*)0x7fff001fef18 = v18332;

    // 0x14015a20e: push rbp
    *(uint8_t*)0x7fff001feda7 = t1363;
    *(uint8_t*)0x7fff001feda6 = t1364;
    *(uint8_t*)0x7fff001feda5 = t1365;
    *(uint8_t*)0x7fff001feda4 = t1366;
    *(uint8_t*)0x7fff001feda3 = t1367;
    *(uint8_t*)0x7fff001feda2 = t1368;
    *(uint8_t*)0x7fff001feda1 = t1369;
    *(uint64_t*)0x7fff001feda0 = v18464;

    // 0x14015a212: push rax
    *(uint64_t*)0x7fff001fed98 = v18454;

    // 0x14015a24d: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015a265: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a275: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a282: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a2a1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a2a7: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0xd;
    *(uint64_t*)0x7fff001fed98 = v18592;

    // 0x14015a2ae: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fedb0 = v18624;

    // 0x14015a2b2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1370;
    *(uint8_t*)0x7fff001fedfe = t1371;
    *(uint8_t*)0x7fff001fedfd = t1372;
    *(uint8_t*)0x7fff001fedfc = t1373;
    *(uint8_t*)0x7fff001fedfb = t1374;
    *(uint8_t*)0x7fff001fedfa = t1375;
    *(uint8_t*)0x7fff001fedf9 = t1376;
    *(uint64_t*)0x7fff001fedf8 = v18573;

    // 0x14015a2b7: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fef18 = v18512;

    // 0x140ef9681: cmp dword ptr [r8 + 0x128], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef9696: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1377;
    *(uint8_t*)0x7fff001fedfe = t1378;
    *(uint8_t*)0x7fff001fedfd = t1379;
    *(uint8_t*)0x7fff001fedfc = t1380;
    *(uint8_t*)0x7fff001fedfb = t1381;
    *(uint8_t*)0x7fff001fedfa = t1382;
    *(uint8_t*)0x7fff001fedf9 = t1383;
    *(uint64_t*)0x7fff001fedf8 = v18712;

    // 0x140ef96a7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee37 = t1384;
    *(uint8_t*)0x7fff001fee36 = t1385;
    *(uint8_t*)0x7fff001fee35 = t1386;
    *(uint8_t*)0x7fff001fee34 = t1387;
    *(uint8_t*)0x7fff001fee33 = t1388;
    *(uint8_t*)0x7fff001fee32 = t1389;
    *(uint8_t*)0x7fff001fee31 = t1390;
    *(uint64_t*)0x7fff001fee30 = v18725;

    // 0x140ef96af: mov qword ptr [r12 + 0xd0], rdx
    *(uint64_t*)0x7fff001fee80 = v18729;

    // 0x140ef96bb: mov qword ptr [r12 + 0xd8], rsi
    *(uint64_t*)0x7fff001fee88 = v18727;

    // 0x140ef96c3: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v18753;

    // 0x141200e89: mov qword ptr [rcx + 0x48], 0
    *(uint64_t*)0x7fff001fefb8 = 0x0;

    // 0x141200eac: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1391;
    *(uint8_t*)0x7fff001fedfe = t1392;
    *(uint8_t*)0x7fff001fedfd = t1393;
    *(uint8_t*)0x7fff001fedfc = t1394;
    *(uint8_t*)0x7fff001fedfb = t1395;
    *(uint8_t*)0x7fff001fedfa = t1396;
    *(uint8_t*)0x7fff001fedf9 = t1397;
    *(uint64_t*)0x7fff001fedf8 = v18816;

    // 0x141200eb1: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fee37 = t1398;
    *(uint8_t*)0x7fff001fee36 = t1399;
    *(uint8_t*)0x7fff001fee35 = t1400;
    *(uint8_t*)0x7fff001fee34 = t1401;
    *(uint8_t*)0x7fff001fee33 = t1402;
    *(uint8_t*)0x7fff001fee32 = t1403;
    *(uint8_t*)0x7fff001fee31 = t1404;
    *(uint64_t*)0x7fff001fee30 = v18814;

    // 0x141200eb9: movups xmmword ptr [r12 + 0xd0], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x141200ec2: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001feeff = t1405;
    *(uint8_t*)0x7fff001feefe = t1406;
    *(uint8_t*)0x7fff001feefd = t1407;
    *(uint8_t*)0x7fff001feefc = t1408;
    *(uint8_t*)0x7fff001feefb = t1409;
    *(uint8_t*)0x7fff001feefa = t1410;
    *(uint8_t*)0x7fff001feef9 = t1411;
    *(uint64_t*)0x7fff001feef8 = v18810;

    // 0x141200eca: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef07 = t1412;
    *(uint8_t*)0x7fff001fef06 = t1413;
    *(uint8_t*)0x7fff001fef05 = t1414;
    *(uint8_t*)0x7fff001fef04 = t1415;
    *(uint8_t*)0x7fff001fef03 = t1416;
    *(uint8_t*)0x7fff001fef02 = t1417;
    *(uint8_t*)0x7fff001fef01 = t1418;
    *(uint64_t*)0x7fff001fef00 = v18812;

    // 0x141200ed2: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef47 = t1419;
    *(uint8_t*)0x7fff001fef46 = t1420;
    *(uint8_t*)0x7fff001fef45 = t1421;
    *(uint8_t*)0x7fff001fef44 = t1422;
    *(uint8_t*)0x7fff001fef43 = t1423;
    *(uint8_t*)0x7fff001fef42 = t1424;
    *(uint8_t*)0x7fff001fef41 = t1425;
    *(uint64_t*)0x7fff001fef40 = v18818;

    // 0x141200eed: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef50 = v18905;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v18927;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1426;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v18895;
    *(uint8_t*)0x7fff001fefd6 = v18896;
    *(uint8_t*)0x7fff001fefd5 = v18897;
    *(uint8_t*)0x7fff001fefd4 = v18898;
    *(uint8_t*)0x7fff001fefd3 = v18899;
    *(uint8_t*)0x7fff001fefd2 = v18900;
    *(uint8_t*)0x7fff001fefd1 = v18901;
    *(uint8_t*)0x7fff001fefcf = v18884;
    *(uint8_t*)0x7fff001fefce = v18885;
    *(uint8_t*)0x7fff001fefcd = v18886;
    *(uint8_t*)0x7fff001fefcc = v18887;
    *(uint8_t*)0x7fff001fefcb = v18888;
    *(uint8_t*)0x7fff001fefca = v18889;
    *(uint8_t*)0x7fff001fefc9 = v18890;
    *(uint128_t*)0x7fff001fefc8 = v18953;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1427;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v14409;
    *(uint8_t*)0x7fff001fef96 = v14410;
    *(uint8_t*)0x7fff001fef95 = v14411;
    *(uint8_t*)0x7fff001fef94 = v14412;
    *(uint8_t*)0x7fff001fef93 = v14413;
    *(uint8_t*)0x7fff001fef92 = v14414;
    *(uint8_t*)0x7fff001fef91 = v14415;
    *(uint8_t*)0x7fff001fef8f = v18873;
    *(uint8_t*)0x7fff001fef8e = v18874;
    *(uint8_t*)0x7fff001fef8d = v18875;
    *(uint8_t*)0x7fff001fef8c = v18876;
    *(uint8_t*)0x7fff001fef8b = v18877;
    *(uint8_t*)0x7fff001fef8a = v18878;
    *(uint8_t*)0x7fff001fef89 = v18879;
    *(uint128_t*)0x7fff001fef88 = v19074;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1428;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v18862;
    *(uint8_t*)0x7fff001fef86 = v18863;
    *(uint8_t*)0x7fff001fef85 = v18864;
    *(uint8_t*)0x7fff001fef84 = v18865;
    *(uint8_t*)0x7fff001fef83 = v18866;
    *(uint8_t*)0x7fff001fef82 = v18867;
    *(uint8_t*)0x7fff001fef81 = v18868;
    *(uint8_t*)0x7fff001fef7f = v14378;
    *(uint8_t*)0x7fff001fef7e = v14379;
    *(uint8_t*)0x7fff001fef7d = v14380;
    *(uint8_t*)0x7fff001fef7c = v14381;
    *(uint8_t*)0x7fff001fef7b = v14382;
    *(uint8_t*)0x7fff001fef7a = v14383;
    *(uint8_t*)0x7fff001fef79 = v14384;
    *(uint128_t*)0x7fff001fef78 = v19105;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = v13392;
    *(uint8_t*)0x7fff001fef66 = v13393;
    *(uint8_t*)0x7fff001fef65 = v13394;
    *(uint8_t*)0x7fff001fef64 = v13395;
    *(uint8_t*)0x7fff001fef63 = v13396;
    *(uint8_t*)0x7fff001fef62 = v13397;
    *(uint8_t*)0x7fff001fef61 = v13398;
    *(uint8_t*)0x7fff001fef5f = v13373;
    *(uint8_t*)0x7fff001fef5e = v13374;
    *(uint8_t*)0x7fff001fef5d = v13375;
    *(uint8_t*)0x7fff001fef5c = v13376;
    *(uint8_t*)0x7fff001fef5b = v13377;
    *(uint8_t*)0x7fff001fef5a = v13378;
    *(uint8_t*)0x7fff001fef59 = v13379;
    *(uint128_t*)0x7fff001fef58 = v14289;
    *(uint8_t*)0x7fff001fef57 = v13362;
    *(uint8_t*)0x7fff001fef56 = v13363;
    *(uint8_t*)0x7fff001fef55 = v13364;
    *(uint8_t*)0x7fff001fef54 = v13365;
    *(uint8_t*)0x7fff001fef53 = v13366;
    *(uint8_t*)0x7fff001fef52 = v13367;
    *(uint8_t*)0x7fff001fef51 = v13368;
    *(uint8_t*)0x7fff001fef4f = v13343;
    *(uint8_t*)0x7fff001fef4e = v13344;
    *(uint8_t*)0x7fff001fef4d = v13345;
    *(uint8_t*)0x7fff001fef4c = v13346;
    *(uint8_t*)0x7fff001fef4b = v13347;
    *(uint8_t*)0x7fff001fef4a = v13348;
    *(uint8_t*)0x7fff001fef49 = v13349;
    *(uint128_t*)0x7fff001fef48 = v14250;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v13321;
    *(uint8_t*)0x7fff001fef36 = v13322;
    *(uint8_t*)0x7fff001fef35 = v13323;
    *(uint8_t*)0x7fff001fef34 = v13324;
    *(uint8_t*)0x7fff001fef33 = v13325;
    *(uint8_t*)0x7fff001fef32 = v13326;
    *(uint8_t*)0x7fff001fef31 = v13327;
    *(uint8_t*)0x7fff001fef2f = v13310;
    *(uint8_t*)0x7fff001fef2e = v13311;
    *(uint8_t*)0x7fff001fef2d = v13312;
    *(uint8_t*)0x7fff001fef2c = v13313;
    *(uint8_t*)0x7fff001fef2b = v13314;
    *(uint8_t*)0x7fff001fef2a = v13315;
    *(uint8_t*)0x7fff001fef29 = v13316;
    *(uint128_t*)0x7fff001fef28 = v14173;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1429;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v14892;
    *(uint8_t*)0x7fff001fef26 = v14893;
    *(uint8_t*)0x7fff001fef25 = v14894;
    *(uint8_t*)0x7fff001fef24 = v14895;
    *(uint8_t*)0x7fff001fef23 = v14896;
    *(uint8_t*)0x7fff001fef22 = v14897;
    *(uint8_t*)0x7fff001fef21 = v14898;
    *(uint8_t*)0x7fff001fef1f = v14146;
    *(uint8_t*)0x7fff001fef1e = v14147;
    *(uint8_t*)0x7fff001fef1d = v14148;
    *(uint8_t*)0x7fff001fef1c = v14149;
    *(uint8_t*)0x7fff001fef1b = v14150;
    *(uint8_t*)0x7fff001fef1a = v14151;
    *(uint8_t*)0x7fff001fef19 = v14152;
    *(uint128_t*)0x7fff001fef18 = v19286;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1430;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v13909;
    *(uint8_t*)0x7fff001feec6 = v13910;
    *(uint8_t*)0x7fff001feec5 = v13911;
    *(uint8_t*)0x7fff001feec4 = v13912;
    *(uint8_t*)0x7fff001feec3 = v13913;
    *(uint8_t*)0x7fff001feec2 = v13914;
    *(uint8_t*)0x7fff001feec1 = v13915;
    *(uint8_t*)0x7fff001feebf = v18832;
    *(uint8_t*)0x7fff001feebe = v18833;
    *(uint8_t*)0x7fff001feebd = v18834;
    *(uint8_t*)0x7fff001feebc = v18835;
    *(uint8_t*)0x7fff001feebb = v18836;
    *(uint8_t*)0x7fff001feeba = v18837;
    *(uint8_t*)0x7fff001feeb9 = v18838;
    *(uint128_t*)0x7fff001feeb8 = v19467;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1431;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v18821;
    *(uint8_t*)0x7fff001fee86 = v18822;
    *(uint8_t*)0x7fff001fee85 = v18823;
    *(uint8_t*)0x7fff001fee84 = v18824;
    *(uint8_t*)0x7fff001fee83 = v18825;
    *(uint8_t*)0x7fff001fee82 = v18826;
    *(uint8_t*)0x7fff001fee81 = v18827;
    *(uint8_t*)0x7fff001fee7f = v13764;
    *(uint8_t*)0x7fff001fee7e = v13765;
    *(uint8_t*)0x7fff001fee7d = v13766;
    *(uint8_t*)0x7fff001fee7c = v13767;
    *(uint8_t*)0x7fff001fee7b = v13768;
    *(uint8_t*)0x7fff001fee7a = v13769;
    *(uint8_t*)0x7fff001fee79 = v13770;
    *(uint128_t*)0x7fff001fee78 = v19588;
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = v12962;
    *(uint8_t*)0x7fff001fee66 = v12963;
    *(uint8_t*)0x7fff001fee65 = v12964;
    *(uint8_t*)0x7fff001fee64 = v12965;
    *(uint8_t*)0x7fff001fee63 = v12966;
    *(uint8_t*)0x7fff001fee62 = v12967;
    *(uint8_t*)0x7fff001fee61 = v12968;
    *(uint8_t*)0x7fff001fee5f = v12943;
    *(uint8_t*)0x7fff001fee5e = v12944;
    *(uint8_t*)0x7fff001fee5d = v12945;
    *(uint8_t*)0x7fff001fee5c = v12946;
    *(uint8_t*)0x7fff001fee5b = v12947;
    *(uint8_t*)0x7fff001fee5a = v12948;
    *(uint8_t*)0x7fff001fee59 = v12949;
    *(uint128_t*)0x7fff001fee58 = v13675;
    *(uint128_t*)0x7fff001fee48 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x7fff001ff0a0;

    // 0x1400102c2: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t1432;
    *(uint8_t*)0x7fff001fef36 = t1433;
    *(uint8_t*)0x7fff001fef35 = t1434;
    *(uint8_t*)0x7fff001fef34 = t1435;
    *(uint8_t*)0x7fff001fef33 = t1436;
    *(uint8_t*)0x7fff001fef32 = t1437;
    *(uint8_t*)0x7fff001fef31 = t1438;
    *(uint64_t*)0x7fff001fef30 = v19759;

    // 0x1403b4b71: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4b76;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v19797;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t1439;
    *(uint8_t*)0x7fff001fee76 = t1440;
    *(uint8_t*)0x7fff001fee75 = t1441;
    *(uint8_t*)0x7fff001fee74 = t1442;
    *(uint8_t*)0x7fff001fee73 = t1443;
    *(uint8_t*)0x7fff001fee72 = t1444;
    *(uint8_t*)0x7fff001fee71 = t1445;
    *(uint64_t*)0x7fff001fee70 = v19803;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v19807;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1446;
    *(uint8_t*)0x7fff001fee96 = t1447;
    *(uint8_t*)0x7fff001fee95 = t1448;
    *(uint8_t*)0x7fff001fee94 = t1449;
    *(uint8_t*)0x7fff001fee93 = t1450;
    *(uint8_t*)0x7fff001fee92 = t1451;
    *(uint8_t*)0x7fff001fee91 = t1452;
    *(uint64_t*)0x7fff001fee90 = v19809;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1453;
    *(uint8_t*)0x7fff001feece = t1454;
    *(uint8_t*)0x7fff001feecd = t1455;
    *(uint8_t*)0x7fff001feecc = t1456;
    *(uint8_t*)0x7fff001feecb = t1457;
    *(uint8_t*)0x7fff001feeca = t1458;
    *(uint8_t*)0x7fff001feec9 = t1459;
    *(uint64_t*)0x7fff001feec8 = v19817;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19829;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v20072;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v20086;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20120;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xef;
    *(uint64_t*)0x7fff001fee28 = v20133;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1460;
    *(uint8_t*)0x7fff001fee26 = t1461;
    *(uint8_t*)0x7fff001fee25 = t1462;
    *(uint8_t*)0x7fff001fee24 = t1463;
    *(uint8_t*)0x7fff001fee23 = t1464;
    *(uint8_t*)0x7fff001fee22 = t1465;
    *(uint8_t*)0x7fff001fee21 = t1466;
    *(uint64_t*)0x7fff001fee20 = v19847;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v20195;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1467;
    *(uint8_t*)0x7fff001fef2e = t1468;
    *(uint8_t*)0x7fff001fef2d = t1469;
    *(uint8_t*)0x7fff001fef2c = t1470;
    *(uint8_t*)0x7fff001fef2b = t1471;
    *(uint8_t*)0x7fff001fef2a = t1472;
    *(uint8_t*)0x7fff001fef29 = t1473;
    *(uint64_t*)0x7fff001fef28 = v19827;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v20211;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1474;
    *(uint8_t*)0x7fff001fef3e = t1475;
    *(uint8_t*)0x7fff001fef3d = t1476;
    *(uint8_t*)0x7fff001fef3c = t1477;
    *(uint8_t*)0x7fff001fef3b = t1478;
    *(uint8_t*)0x7fff001fef3a = t1479;
    *(uint8_t*)0x7fff001fef39 = t1480;
    *(uint64_t*)0x7fff001fef38 = v19831;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1481;
    *(uint8_t*)0x7fff001fef46 = t1482;
    *(uint8_t*)0x7fff001fef45 = t1483;
    *(uint8_t*)0x7fff001fef44 = t1484;
    *(uint8_t*)0x7fff001fef43 = t1485;
    *(uint8_t*)0x7fff001fef42 = t1486;
    *(uint8_t*)0x7fff001fef41 = t1487;
    *(uint64_t*)0x7fff001fef40 = v19833;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19835;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1488;
    *(uint8_t*)0x7fff001fef66 = t1489;
    *(uint8_t*)0x7fff001fef65 = t1490;
    *(uint8_t*)0x7fff001fef64 = t1491;
    *(uint8_t*)0x7fff001fef63 = t1492;
    *(uint8_t*)0x7fff001fef62 = t1493;
    *(uint8_t*)0x7fff001fef61 = t1494;
    *(uint64_t*)0x7fff001fef60 = v19839;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t1495;
    *(uint8_t*)0x7fff001fef6e = t1496;
    *(uint8_t*)0x7fff001fef6d = t1497;
    *(uint8_t*)0x7fff001fef6c = t1498;
    *(uint8_t*)0x7fff001fef6b = t1499;
    *(uint8_t*)0x7fff001fef6a = t1500;
    *(uint8_t*)0x7fff001fef69 = t1501;
    *(uint64_t*)0x7fff001fef68 = v19841;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1502;
    *(uint8_t*)0x7fff001fef96 = t1503;
    *(uint8_t*)0x7fff001fef95 = t1504;
    *(uint8_t*)0x7fff001fef94 = t1505;
    *(uint8_t*)0x7fff001fef93 = t1506;
    *(uint8_t*)0x7fff001fef92 = t1507;
    *(uint8_t*)0x7fff001fef91 = t1508;
    *(uint64_t*)0x7fff001fef90 = v20208;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1509;
    *(uint8_t*)0x7fff001fef9e = t1510;
    *(uint8_t*)0x7fff001fef9d = t1511;
    *(uint8_t*)0x7fff001fef9c = t1512;
    *(uint8_t*)0x7fff001fef9b = t1513;
    *(uint8_t*)0x7fff001fef9a = t1514;
    *(uint8_t*)0x7fff001fef99 = t1515;
    *(uint64_t*)0x7fff001fef98 = v19849;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19853;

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

    // 0x1403b4b80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v20482;

    // 0x142511f28: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x6a;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0xac;
    *(uint8_t*)0x7fff001fee43 = 0xcd;
    *(uint8_t*)0x7fff001fee42 = 0x75;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v20515;

    // 0x142511f39: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x8d;
    *(uint8_t*)0x7fff001fefdd = 0x45;
    *(uint8_t*)0x7fff001fefdc = 0x3e;
    *(uint8_t*)0x7fff001fefdb = 0xdd;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0xb9;
    *(uint64_t*)0x7fff001fefd8 = v20536;

    // 0x1416424c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t1488;
    *(uint8_t*)0x7fff001fee36 = t1489;
    *(uint8_t*)0x7fff001fee35 = t1490;
    *(uint8_t*)0x7fff001fee34 = t1491;
    *(uint8_t*)0x7fff001fee33 = t1492;
    *(uint8_t*)0x7fff001fee32 = t1493;
    *(uint8_t*)0x7fff001fee31 = t1494;
    *(uint64_t*)0x7fff001fee30 = v19839;

    // 0x1416424fe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8040da1eae293eb;

    // 0x141642501: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141642512: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8040da1eae293ec;

    // 0x141642529: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe44bfc055989126;

    // 0x14164253a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe44bfc055989125;

    // 0x141642540: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141642551: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v20597;

    // 0x141642568: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x2;
    *(uint8_t*)0x7fff001fee1e = 0x6e;
    *(uint8_t*)0x7fff001fee1d = 0xac;
    *(uint8_t*)0x7fff001fee1c = 0x76;
    *(uint8_t*)0x7fff001fee1b = 0x2b;
    *(uint8_t*)0x7fff001fee1a = 0x12;
    *(uint8_t*)0x7fff001fee19 = 0xa3;
    *(uint64_t*)0x7fff001fee18 = v20689;

    // 0x1416425bb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t1516;
    *(uint8_t*)0x7fff001fed2e = t1517;
    *(uint8_t*)0x7fff001fed2d = t1518;
    *(uint8_t*)0x7fff001fed2c = t1519;
    *(uint8_t*)0x7fff001fed2b = t1520;
    *(uint8_t*)0x7fff001fed2a = t1521;
    *(uint8_t*)0x7fff001fed29 = t1522;
    *(uint64_t*)0x7fff001fed28 = v20819;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    *(bytes<0>*)<sym> = t1523;

    // 0x1416425d3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t1524;
    *(uint8_t*)0x7fff001fedee = t1525;
    *(uint8_t*)0x7fff001feded = t1526;
    *(uint8_t*)0x7fff001fedec = t1527;
    *(uint8_t*)0x7fff001fedeb = t1528;
    *(uint8_t*)0x7fff001fedea = t1529;
    *(uint8_t*)0x7fff001fede9 = t1530;
    *(uint64_t*)0x7fff001fede8 = v20857;

    // 0x1416425da: shl edi, cl
    *(bytes<0>*)<sym> = t1531;

    // 0x1416425e0: xor edi, r8d
    *(bytes<0>*)<sym> = t1532;

    // 0x1416425e8: shr r8d, cl
    *(bytes<0>*)<sym> = t1533;

    // 0x1416425eb: xor r8d, edi
    *(bytes<0>*)<sym> = t1534;

    // 0x1416425ee: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t1535;
    *(uint8_t*)0x7fff001fed1e = t1536;
    *(uint8_t*)0x7fff001fed1d = t1537;
    *(uint8_t*)0x7fff001fed1c = t1538;
    *(uint8_t*)0x7fff001fed1b = t1539;
    *(uint8_t*)0x7fff001fed1a = t1540;
    *(uint8_t*)0x7fff001fed19 = t1541;
    *(uint64_t*)0x7fff001fed18 = v20918;

    // 0x1416425f5: mov eax, ebx
    *(bytes<0>*)<sym> = t1542;

    // 0x141642617: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1543;
    *(uint8_t*)0x7fff001fed16 = t1544;
    *(uint8_t*)0x7fff001fed15 = t1545;
    *(uint8_t*)0x7fff001fed14 = t1546;
    *(uint8_t*)0x7fff001fed13 = t1547;
    *(uint8_t*)0x7fff001fed12 = t1548;
    *(uint8_t*)0x7fff001fed11 = t1549;
    *(uint64_t*)0x7fff001fed10 = v20958;

    // 0x141642622: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xe3;
    *(uint8_t*)0x7fff001fedbd = 0x25;
    *(uint8_t*)0x7fff001fedbc = 0xac;
    *(uint8_t*)0x7fff001fedbb = 0xcd;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v20977;

    // 0x141642636: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v20992;

    // 0x141642645: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v21005;

    // 0x141642659: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1550;
    *(uint8_t*)0x7fff001fed06 = t1551;
    *(uint8_t*)0x7fff001fed05 = t1552;
    *(uint8_t*)0x7fff001fed04 = t1553;
    *(uint8_t*)0x7fff001fed03 = t1554;
    *(uint8_t*)0x7fff001fed02 = t1555;
    *(uint8_t*)0x7fff001fed01 = t1556;
    *(uint64_t*)0x7fff001fed00 = v21020;

    // 0x141642668: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21033;

    // 0x141642673: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21046;

    // 0x1416426f2: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20650;

    // 0x1416426f6: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v21146;

    // 0x141642721: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t1557;
    *(uint8_t*)0x7fff001fedae = t1558;
    *(uint8_t*)0x7fff001fedad = t1559;
    *(uint8_t*)0x7fff001fedac = t1560;
    *(uint8_t*)0x7fff001fedab = t1561;
    *(uint8_t*)0x7fff001fedaa = t1562;
    *(uint8_t*)0x7fff001feda9 = t1563;
    *(uint64_t*)0x7fff001feda8 = v21018;

    // 0x141642768: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20669;

    // 0x141642789: mov word ptr [rsi + rdx], ax
    *(uint16_t*)0x7fff001fedd8 = 0xd72a;

    // 0x14164279a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v20990;

    // 0x1416427c9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21442;

    // 0x141642841: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21543;

    // 0x14164285b: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xffb57280;

    // 0x141642884: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v20478;

    // 0x14164288e: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xfea713aa;

    // 0x141642897: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x158ec56;

    // 0x1416428ce: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xce;
    *(uint8_t*)0x7fff001fee06 = 0x8d;
    *(uint8_t*)0x7fff001fee05 = 0x45;
    *(uint8_t*)0x7fff001fee04 = 0x3e;
    *(uint8_t*)0x7fff001fee03 = 0xdd;
    *(uint8_t*)0x7fff001fee02 = 0xb6;
    *(uint8_t*)0x7fff001fee01 = 0xb9;
    *(uint64_t*)0x7fff001fee00 = v20601;

    // 0x141642933: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21882;

    // 0x141642943: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffb57280;

    // 0x141642963: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfea713aa;

    // 0x14164296c: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x158ec56;

    // 0x141642992: and ecx, eax
    *(bytes<0>*)<sym> = t1564;

    // 0x141642994: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t1565;

    // 0x14164299e: sub r11d, ecx
    *(bytes<0>*)<sym> = t1566;

    // 0x1416429a1: sub r11d, ecx
    *(bytes<0>*)<sym> = t1567;

    // 0x1416429b0: and edi, esi
    *(bytes<0>*)<sym> = t1568;

    // 0x1416429b2: and eax, esi
    *(bytes<0>*)<sym> = t1569;

    // 0x1416429b4: and r11d, esi
    *(bytes<0>*)<sym> = t1570;

    // 0x1416429ba: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x8;
    *(uint8_t*)0x7fff001fedfa = 0x10;
    *(uint8_t*)0x7fff001fedf9 = 0xd7;
    *(uint64_t*)0x7fff001fedf8 = v21866;

    // 0x1416429c8: shr r12d, 0xc
    *(bytes<0>*)<sym> = t1571;

    // 0x1416429cc: lea edx, [r15 + r12]
    *(bytes<0>*)<sym> = t1572;

    // 0x1416429d0: and r12d, esi
    *(bytes<0>*)<sym> = t1573;

    // 0x1416429d6: shr r10d, 0xb
    *(bytes<0>*)<sym> = t1574;

    // 0x1416429dd: cmp di, ax
    *(bytes<0>*)<sym> = t1575;

    // 0x1416429e7: cmp r11w, ax
    *(bytes<0>*)<sym> = t1576;

    // 0x1416429ef: add edx, r8d
    *(bytes<0>*)<sym> = t1577;

    // 0x1416429f4: and eax, esi
    *(bytes<0>*)<sym> = t1578;

    // 0x1416429f6: sub edx, r10d
    *(bytes<0>*)<sym> = t1579;

    // 0x1416429f9: sub edx, r9d
    *(bytes<0>*)<sym> = t1580;

    // 0x1416429fc: and esi, edx
    *(bytes<0>*)<sym> = t1581;

    // 0x1416429fe: shl edx, 0xc
    *(bytes<0>*)<sym> = t1582;

    // 0x141642a01: or edx, r11d
    *(bytes<0>*)<sym> = t1583;

    // 0x141642a0d: shr r11d, 0x18
    *(bytes<0>*)<sym> = t1584;

    // 0x141642a11: shr ecx, 0x17
    *(bytes<0>*)<sym> = t1585;

    // 0x141642a14: cmp r12w, ax
    *(bytes<0>*)<sym> = t1586;

    // 0x141642a1c: add r15d, r8d
    *(bytes<0>*)<sym> = t1587;

    // 0x141642a1f: test r15d, 0xfff
    *(bytes<0>*)<sym> = t1588;

    // 0x141642a30: cmp si, ax
    *(bytes<0>*)<sym> = t1589;

    // 0x141642a36: add r10d, r9d
    *(bytes<0>*)<sym> = t1590;

    // 0x141642a39: neg r10d
    *(bytes<0>*)<sym> = t1591;

    // 0x141642a3c: test r10d, 0xfff
    *(bytes<0>*)<sym> = t1592;

    // 0x141642a59: movzx eax, r11b
    *(bytes<0>*)<sym> = t1593;
    *(bytes<0>*)<sym> = t1594;

    // 0x141642a5d: shl eax, 0x18
    *(bytes<0>*)<sym> = t1595;

    // 0x141642a60: and edx, 0xffffff
    *(bytes<0>*)<sym> = t1596;

    // 0x141642a66: or edx, eax
    *(bytes<0>*)<sym> = t1597;

    // 0x141642a76: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v22492;

    // 0x141642b58: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xf7;
    *(uint8_t*)0x7fff001fed4e = 0xbd;
    *(uint8_t*)0x7fff001fed4d = 0xd1;
    *(uint8_t*)0x7fff001fed4c = 0xbb;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0x7f;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v22750;

    // 0x141642b87: mov dword ptr [rbx + r14], edx
    *(uint8_t*)0x7fff001feddb = t1598;
    *(uint8_t*)0x7fff001fedda = t1599;
    *(uint8_t*)0x7fff001fedd9 = t1600;
    *(uint32_t*)0x7fff001fedd8 = v22480;

    // 0x141642ba5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x97;
    *(uint8_t*)0x7fff001fed55 = 0x3a;
    *(uint8_t*)0x7fff001fed54 = 0x4b;
    *(uint8_t*)0x7fff001fed53 = 0xea;
    *(uint8_t*)0x7fff001fed52 = 0x31;
    *(uint8_t*)0x7fff001fed51 = 0x85;
    *(uint64_t*)0x7fff001fed50 = v22844;

    // 0x141642bd7: mov qword ptr [r8 + r14], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22898;

    // 0x141642cdb: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23192;

    // 0x141642cf0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0xfc;
    *(uint8_t*)0x7fff001fed95 = 0x6;
    *(uint8_t*)0x7fff001fed94 = 0xaf;
    *(uint8_t*)0x7fff001fed93 = 0xf4;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v23209;

    // 0x141642cfa: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xcc;
    *(uint8_t*)0x7fff001fed3e = 0x93;
    *(uint8_t*)0x7fff001fed3d = 0xdf;
    *(uint8_t*)0x7fff001fed3c = 0xa0;
    *(uint8_t*)0x7fff001fed3b = 0x10;
    *(uint8_t*)0x7fff001fed3a = 0xcf;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v23224;

    // 0x141642d50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2a8ecf01fda7a14d;

    // 0x141642d60: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23340;

    // 0x141642e4e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb22229a4b7bf884;

    // 0x141642e5e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23637;

    // 0x141642e91: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x9a;
    *(uint8_t*)0x7fff001fed5e = 0xd7;
    *(uint8_t*)0x7fff001fed5d = 0x23;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0x1a;
    *(uint8_t*)0x7fff001fed5a = 0xf8;
    *(uint8_t*)0x7fff001fed59 = 0xb8;
    *(uint64_t*)0x7fff001fed58 = v23708;

    // 0x141642f21: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5b;
    *(uint8_t*)0x7fff001fed76 = 0x5e;
    *(uint8_t*)0x7fff001fed75 = 0x3d;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0xf5;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0x47;
    *(uint64_t*)0x7fff001fed70 = v23871;

    // 0x141642f64: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x41;
    *(uint8_t*)0x7fff001fed6e = 0x98;
    *(uint8_t*)0x7fff001fed6d = 0x29;
    *(uint8_t*)0x7fff001fed6c = 0xc8;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xb6;
    *(uint8_t*)0x7fff001fed69 = 0xc5;
    *(uint64_t*)0x7fff001fed68 = v23951;

    // 0x141642f78: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23975;
```
