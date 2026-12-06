# Devirtualized pseudocode — chain bdll_1803f85b7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f85b7` |
| seed | `0x9c28a9ca2e9bd2` |
| insns_emulated | `4000` |
| expected_insns | `5949` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x79906db5a9f1d2a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2552 |
| raw mem_writes | 4760 |
| stmts after lifting | 5108 |
| constant-only writes before fold | 2920 |
| constant-only writes after fold  | 2920 |
| byte-stores coalesced | 253 |
| stmts killed by DCE | 2026 |
| CSE duplicate RHS avoided | 104 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7d398584
   rdx = 0x7fff001fedc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fed98
   rip = 0x79906db5a9f1d2a8
```

## CSE common sub-expressions

```
    t1 = (v2940 * v2805)
    t2 = (v2978 ^ v2976)
    t3 = (v2993 * v2976)
    t4 = (v3004 >> 0x3c)
    t5 = (v3013 >> 0x1a)
    t6 = zext<?>(v3028)
    t7 = (v3021 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
    t8 = zext<?>(v3038)
    t9 = zext<?>(v3046)
   t10 = (v3053 ^ v3051)
   t11 = (v3055 * v3051)
   t12 = (v3066 >> 0x3c)
   t13 = (v3075 >> 0x1a)
   t14 = zext<?>(v3086)
   t15 = (v3079 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t16 = zext<?>(v3096)
   t17 = zext<?>(v3104)
   t18 = zext<?>(v3109)
   t19 = concat(extract<63:8>(v3178), (extract<7:0>(v3109) ^ 0x39))
   t20 = concat(extract<63:8>(v3178), ((extract<7:0>(v3109) ^ 0x39) + 0xdf))
   t21 = zext<?>(v3208)
   t22 = zext<?>(v3226)
   t23 = concat(extract<63:8>(v3110), (extract<7:0>(v3109) ^ 0x70))
   t24 = concat(extract<63:8>(v3110), ((extract<7:0>(v3109) ^ 0x70) + 0xaa))
   t25 = zext<?>(v3249)
   t26 = zext<?>(v3259)
   t27 = zext<?>(v3262)
   t28 = zext<?>(v3280)
   t29 = (v3326 * v3281)
   t30 = (v3328 + v2051)
   t31 = (v3366 * v2805)
   t32 = (v3372 & v3368)
   t33 = (v3394 & v3396)
   t34 = (v3416 >> 0x2a)
   t35 = zext<?>(v3444)
   t36 = (v3445 << 0x2a)
   t37 = (v3398 - v3460)
   t38 = (v3462 + v3453)
   t39 = (v4032 & v4040)
   t40 = zext<?>(v4064)
   t41 = (v4065 << 0x2a)
   t42 = (v4042 - v4009)
   t43 = (v4080 + v4073)
   t44 = zext<?>(v4160)
   t45 = zext<?>(v4168)
   t46 = zext<?>(v4198)
   t47 = concat(0x0, (((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4257)
   t49 = zext<?>(v4268)
   t50 = zext<?>(v4292)
   t51 = zext<?>(v4300)
   t52 = zext<?>(v4308)
   t53 = zext<?>(v4325)
   t54 = concat(extract<63:8>(v4161), (((~(v4342) & ~(v4346)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4350)
   t56 = concat(extract<63:8>(v4169), ((v4364 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4364 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4364 == 1) ? 0x1 : 0x0)) | (((~(v4342) & ~(v4346)) == 1) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v4293), 0x0)
   t60 = concat(extract<63:8>(v4326), extract<7:0>(v4325))
   t61 = concat(extract<63:8>(v4326), (extract<7:0>(v4325) + (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4364 == 1) ? 0x1 : 0x0)) | (((~(v4342) & ~(v4346)) == 1) ? 0x1 : 0x0))))
   t62 = zext<?>(v4464)
   t63 = zext<?>(v4467)
   t64 = zext<?>(v4475)
   t65 = zext<?>(v4483)
   t66 = (v4533 ^ v4529)
   t67 = (v4535 * v4529)
   t68 = (v4546 >> 0x3c)
   t69 = concat(extract<63:8>(v4161), 0x1a)
   t70 = zext<?>(v4559)
   t71 = (v4555 >> 0x1a)
   t72 = zext<?>(v4569)
   t73 = (v4562 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t74 = (v4572 ^ v4542)
   t75 = (v4579 * v4529)
   t76 = (v4594 ^ v4592)
   t77 = (v4598 * v4592)
   t78 = (v4609 >> 0x3c)
   t79 = zext<?>(v4620)
   t80 = zext<?>(v4623)
   t81 = (v4618 >> 0x1a)
   t82 = zext<?>(v4633)
   t83 = (v4626 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t84 = (v4636 ^ v4605)
   t85 = (v4643 * v4592)
   t86 = (v4650 ^ v4590)
   t87 = (v4661 ^ v4654)
   t88 = (v4672 ^ v4670)
   t89 = (v4674 * v4670)
   t90 = (v4685 >> 0x3c)
   t91 = (v4694 >> 0x1a)
   t92 = zext<?>(v4705)
   t93 = (v4698 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t94 = (v4708 ^ v4681)
   t95 = (v4715 * v4670)
   t96 = (v4722 ^ v4590)
   t97 = (v4744 ^ v4737)
   t98 = (v4746 | v4663)
   t99 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4792)
  t101 = (v4804 ^ v4802)
  t102 = (v4806 * v4802)
  t103 = (v4817 >> 0x3c)
  t104 = (v4826 >> 0x1a)
  t105 = zext<?>(v4837)
  t106 = (v4830 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
  t107 = (v4840 ^ v4813)
  t108 = (v4847 * v4802)
  t109 = (v4854 ^ v4590)
  t110 = (v4865 ^ v4858)
  t111 = concat(0x0, ((v4879 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4894)
  t113 = zext<?>(v4933)
  t114 = (v4521 * v4934)
  t115 = (v4952 + v4757)
  t116 = (v4923 * v4934)
  t117 = (v4966 + v4757)
  t118 = concat(extract<63:8>(v4590), 0x20)
  t119 = zext<?>(v5010)
  t120 = zext<?>(v5068)
  t121 = zext<?>(v5122)
  t122 = zext<?>(v5351)
  t123 = zext<?>(v5453)
  t124 = zext<?>(v5550)
  t125 = zext<?>(v5626)
  t126 = zext<?>(v5682)
  t127 = zext<?>(v5871)
  t128 = zext<?>(v5950)
  t129 = zext<?>(v6048)
  t130 = (v6158 ^ v6156)
  t131 = (v6160 * v6156)
  t132 = (v6171 >> 0x3c)
  t133 = (v6180 >> 0x1a)
  t134 = zext<?>(v6193)
  t135 = (v6186 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t136 = (v6196 ^ v6167)
  t137 = (v6213 * v6156)
  t138 = (v6220 ^ v4590)
  t139 = (v6286 + v6278)
  t140 = (v7085 - v7078)
  t141 = (v7087 + v7095)
  t142 = (v7087 - v7099)
  t143 = (v7113 + v7111)
  t144 = (v7099 + v7078)
  t145 = (v7141 - v7123)
  t146 = (v7164 + v7156)
  t147 = (v7180 - v7123)
  t148 = (v7198 + v7095)
  t149 = (v7230 + v7222)
  t150 = zext<?>(v7265)
  t151 = zext<?>(v7273)
  t152 = zext<?>(v7300)
  t153 = zext<?>(v7308)
  t154 = zext<?>(v7324)
  t155 = zext<?>(v7351)
  t156 = zext<?>(v7359)
  t157 = (v7362 * v7360)
  t158 = (v7364 - v7368)
  t159 = (v7382 * v7368)
  t160 = (v7360 - v7368)
  t161 = (v7463 * v3281)
  t162 = (v7469 | v4772)
  t163 = concat(extract<63:8>(v7471), ((v7476 == 0) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v7471), (((v7476 == 0) ? 0x1 : 0x0) | 0x1))
  t165 = zext<?>(v7488)
  t166 = (v7491 * v3332)
  t167 = (v7509 + v7465)
  t168 = zext<?>(v7975)
  t169 = concat(extract<63:8>(v7976), 0x0)
  t170 = zext<?>(v7985)
  t171 = concat(extract<63:8>(v7986), 0x0)
  t172 = (v7999 + v6224)
  t173 = zext<?>(v8043)
  t174 = concat(extract<63:8>(v8044), (extract<7:0>(v8007) - 0xf5))
  t175 = zext<?>(v8134)
  t176 = concat(extract<63:16>(v8135), 0x0)
  t177 = zext<?>(v8141)
  t178 = (v8007 >> 0x8)
  t179 = (v8817 - v8686)
  t180 = zext<?>(v9345)
  t181 = zext<?>(v9348)
  t182 = zext<?>(v9365)
  t183 = zext<?>(v9368)
  t184 = (v9376 >> 0x1e)
  t185 = zext<?>(v9396)
  t186 = zext<?>(v9399)
  t187 = zext<?>(v9424)
  t188 = zext<?>(v9427)
  t189 = zext<?>(v9438)
  t190 = (v9428 << 0x1e)
  t191 = (v9369 | v9446)
  t192 = (v9460 >> 0x3c)
  t193 = concat(extract<63:8>(v9473), (extract<7:0>(v9473) + zext<?>(v9493)))
  t194 = zext<?>(v9508)
  t195 = (v9509 << 0x3c)
  t196 = (v9453 & v9518)
  t197 = (v9520 | v9511)
  t198 = (v9567 - v9527)
  t199 = (v9624 - v9527)
  t200 = (v9849 ^ v9717)
  t201 = (v9851 + v9905)
  t202 = zext<?>(v10272)
  t203 = zext<?>(v10277)
  t204 = concat(0x0, ((v10294 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v10304)
  t206 = (v10313 << 0x1e)
  t207 = (v10278 | v10315)
  t208 = concat(extract<63:8>(v10305), ((v10334 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v10294 == 1) ? 0x1 : 0x0) & ((v10334 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, ((((v10294 == 1) ? 0x1 : 0x0) & ((v10334 == 1) ? 0x1 : 0x0)) + v9488))
  t211 = zext<?>(v10354)
  t212 = (v10355 << 0x3c)
  t213 = (v10322 & v10364)
  t214 = (v10366 | v10357)
  t215 = (v10380 + v10373)
  t216 = (v10388 - v10239)
  t217 = (v10396 + v10254)
  t218 = (v10832 - v9527)
  t219 = (v10373 - v9527)
  t220 = zext<?>(v11829)
  t221 = zext<?>(v11834)
  t222 = zext<?>(v11852)
  t223 = (v11853 << 0x1e)
  t224 = (v11835 | v11863)
  t225 = zext<?>(v11877)
  t226 = concat(extract<63:8>(v11893), (extract<7:0>(v11893) + zext<?>(v11887)))
  t227 = zext<?>(v11904)
  t228 = (v11905 << 0x3c)
  t229 = (v11870 & v11914)
  t230 = (v11916 | v11907)
  t231 = (v10830 - v11923)
  t232 = (v11959 - v11942)
  t233 = (v11961 + v11952)
  t234 = (v11979 - v11942)
  t235 = (v12003 + v11993)
  t236 = (v12024 - v11942)
  t237 = (v12026 + v12015)
  t238 = (v12062 + v12054)
  t239 = (v12197 ^ v12195)
  t240 = (v12199 * v12195)
  t241 = (v12210 >> 0x3c)
  t242 = (v12236 >> 0x2)
  t243 = zext<?>(v12247)
  t244 = (v12240 >> (zext<64>(extract<7:0>(v12212)) & 0x3f))
  t245 = (v12273 ^ v12271)
  t246 = (v12275 * v12271)
  t247 = (v12286 >> 0x3c)
  t248 = (v12295 >> 0x2)
  t249 = zext<?>(v12306)
  t250 = (v12299 >> (zext<64>(extract<7:0>(v12288)) & 0x3f))
  t251 = (v12250 ^ v12206)
  t252 = (v12316 * v12195)
  t253 = (v12309 ^ v12282)
  t254 = (v12327 * v12271)
  t255 = (v12323 ^ v12334)
  t256 = (v12347 ^ v12345)
  t257 = (v12349 * v12345)
  t258 = (v12360 >> 0x3c)
  t259 = (v12369 >> 0x2)
  t260 = zext<?>(v12380)
  t261 = (v12373 >> (zext<64>(extract<7:0>(v12362)) & 0x3f))
  t262 = (v12390 ^ v12338)
  t263 = (v12383 ^ v12356)
  t264 = (v12399 * v12345)
  t265 = (v12406 ^ v12334)
  t266 = (v12417 ^ v12410)
  t267 = (v12419 | v12392)
  t268 = concat(extract<63:8>(v12282), ((v12515 == 1) ? 0x1 : 0x0))
  t269 = (v12523 ^ v12519)
  t270 = (v12525 * v12519)
  t271 = (v12536 >> 0x3c)
  t272 = (v12545 >> 0x2)
  t273 = zext<?>(v12556)
  t274 = (v12549 >> (zext<64>(extract<7:0>(v12538)) & 0x3f))
  t275 = (v12559 ^ v12532)
  t276 = (v12566 * v12519)
  t277 = concat(extract<63:8>(v12282), 0x0)
  t278 = (v12573 ^ v12334)
  t279 = concat(0x0, ((v12606 == 1) ? 0x1 : 0x0))
  t280 = (v12614 ^ v12612)
  t281 = (v12616 * v12612)
  t282 = (v12627 >> 0x3c)
  t283 = (v12636 >> 0x2)
  t284 = zext<?>(v12649)
  t285 = (v12642 >> (zext<64>(extract<7:0>(v12629)) & 0x3f))
  t286 = (v12652 ^ v12638)
  t287 = (v12659 * v12612)
  t288 = (v12666 ^ v12334)
  t289 = (v12849 + v12677)
  t290 = concat(extract<63:8>(v12677), 0x0)
  t291 = zext<?>(v13119)
  t292 = concat(extract<63:8>(v13120), 0x0)
  t293 = (v13985 * v13987)
  t294 = (v13989 + v13997)
  t295 = (v13987 - v14019)
  t296 = (v14027 + v13993)
  t297 = (v14054 ^ v14062)
  t298 = (v14064 + v13997)
  t299 = (v14225 ^ v14062)
  t300 = -(v14233)
  t301 = (v14264 - v14256)
  t302 = (v14280 - v14256)
  t303 = -(v14256)
  t304 = (v14401 + v14403)
  t305 = (v14423 + v14431)
  t306 = (v14403 + v14624)
  t307 = (v14626 + v9905)
  t308 = (v14642 * v14624)
  t309 = (v14644 + v14423)
  t310 = (v14656 * v14624)
  t311 = (v14658 + v14423)
  t312 = zext<?>(v14777)
  t313 = zext<?>(v14784)
  t314 = zext<?>(v14787)
  t315 = zext<?>(v14813)
  t316 = zext<?>(v14818)
  t317 = (v14829 & v14827)
  t318 = zext<?>(v14851)
  t319 = zext<?>(v14856)
  t320 = zext<?>(v14864)
  t321 = zext<?>(v14867)
  t322 = zext<?>(v14875)
  t323 = zext<?>(v14883)
  t324 = zext<?>(v14891)
  t325 = (v14908 >> 0x1e)
  t326 = zext<?>(v14919)
  t327 = zext<?>(v14922)
  t328 = (v14937 >> 0x1e)
  t329 = zext<?>(v14946)
  t330 = zext<?>(v14949)
  t331 = concat(0x0, (((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v15006)
  t333 = (v15015 >> 0x1d)
  t334 = zext<?>(v15026)
  t335 = zext<?>(v15034)
  t336 = zext<?>(v15037)
  t337 = zext<?>(v15045)
  t338 = zext<?>(v15057)
  t339 = zext<?>(v15065)
  t340 = zext<?>(v15076)
  t341 = concat(0x0, (((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v15101)
  t343 = zext<?>(v15110)
  t344 = zext<?>(v15119)
  t345 = (v15111 << 0x1e)
  t346 = (v14892 | v15127)
  t347 = (v15017 >> 0x3c)
  t348 = (v15168 >> 0x3c)
  t349 = concat(extract<63:8>(v14884), 0x0)
  t350 = concat(0x0, ((v15240 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v15260)
  t352 = zext<?>(v15268)
  t353 = concat(extract<63:8>(v15261), (extract<7:0>(v15260) | extract<7:0>((v15252 + v15252))))
  t354 = (v15278 >> 0x3b)
  t355 = concat(extract<63:8>(v15261), ((extract<7:0>(v15260) | extract<7:0>((v15252 + v15252))) & extract<7:0>(v15280)))
  t356 = concat(0x0, ((((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0) & ((v15240 == 1) ? 0x1 : 0x0)))
  t357 = concat(0x0, (((((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0) & ((v15240 == 1) ? 0x1 : 0x0)) | (((~(v15212) & ~(v15216)) == 1) ? 0x1 : 0x0)))
  t358 = concat(0x7fff001ff0, (((~(v15310) & ~(v15314)) == 1) ? 0x1 : 0x0))
  t359 = concat(extract<63:8>(v15102), ((v15388 == 1) ? 0x1 : 0x0))
  t360 = concat(0x0, ((((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0) & ((v15388 == 1) ? 0x1 : 0x0)))
  t361 = concat(0x0, (((((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0) & ((v15388 == 1) ? 0x1 : 0x0)) | (((~(v15310) & ~(v15314)) == 1) ? 0x1 : 0x0)))
  t362 = concat(0x0, ((((((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0) & ((v15388 == 1) ? 0x1 : 0x0)) | (((~(v15310) & ~(v15314)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v15260) | extract<7:0>((v15252 + v15252))) & extract<7:0>(v15280))))
  t363 = concat(extract<63:8>(v15252), (extract<7:0>(v15252) + v15156))
  t364 = concat(extract<63:8>(v15252), ((extract<7:0>(v15252) + v15156) + (((((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0) & ((v15240 == 1) ? 0x1 : 0x0)) | (((~(v15212) & ~(v15216)) == 1) ? 0x1 : 0x0))))
  t365 = concat(extract<63:8>(v15252), (((extract<7:0>(v15252) + v15156) + (((((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0) & ((v15240 == 1) ? 0x1 : 0x0)) | (((~(v15212) & ~(v15216)) == 1) ? 0x1 : 0x0))) - ((((((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0) & ((v15388 == 1) ? 0x1 : 0x0)) | (((~(v15310) & ~(v15314)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v15260) | extract<7:0>((v15252 + v15252))) & extract<7:0>(v15280)))))
  t366 = zext<?>(v15439)
  t367 = (v15440 << 0x3c)
  t368 = (v15449 & v15134)
  t369 = (v15451 | v15442)
  t370 = (v15465 & v15458)
  t371 = (v15467 * v14831)
  t372 = (v15458 >> 0x24)
  t373 = zext<?>(v15491)
  t374 = zext<?>(v15494)
  t375 = (v15499 >> 0x24)
  t376 = zext<?>(v15510)
  t377 = zext<?>(v15515)
  t378 = (v15516 << 0x24)
  t379 = (v15524 + v15478)
  t380 = -(v15531)
  t381 = (v15567 - v15559)
  t382 = (v15583 - v15559)
  t383 = zext<?>(v15673)
  t384 = zext<?>(v15682)
  t385 = (v15691 * v15683)
  t386 = (v15671 - v15531)
  t387 = (v15693 - v15531)
  t388 = (v15884 - v15501)
  t389 = (v15886 + v14461)
  t390 = (v15904 + v15902)
  t391 = (v15918 * v15501)
  t392 = (v16200 * v16202)
  t393 = (v16208 * v16202)
  t394 = (v16686 + v12670)
  t395 = (v17188 * v17186)
  t396 = (v17194 >> 0x20)
  t397 = (v17203 >> 0x3c)
  t398 = (v17196 >> (zext<64>(extract<7:0>(v17205)) & 0x3f))
  t399 = (v17212 ^ v17190)
  t400 = (v17223 * v17186)
  t401 = (v17230 ^ v17184)
  t402 = (v17241 * v17234)
  t403 = (v17247 ^ v17184)
  t404 = (v17249 ^ v17243)
  t405 = zext<?>(v17263)
  t406 = zext<?>(v17268)
  t407 = (v17276 * v17234)
  t408 = (v17282 - v17278)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2049)
  t438 = extract<55:48>(v2049)
  t439 = extract<47:40>(v2049)
  t440 = extract<39:32>(v2049)
  t441 = extract<31:24>(v2049)
  t442 = extract<23:16>(v2049)
  t443 = extract<15:8>(v2049)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2247)
  t466 = extract<55:48>(v2247)
  t467 = extract<47:40>(v2247)
  t468 = extract<39:32>(v2247)
  t469 = extract<31:24>(v2247)
  t470 = extract<23:16>(v2247)
  t471 = extract<15:8>(v2247)
  t472 = extract<63:56>(v2058)
  t473 = extract<55:48>(v2058)
  t474 = extract<47:40>(v2058)
  t475 = extract<39:32>(v2058)
  t476 = extract<31:24>(v2058)
  t477 = extract<23:16>(v2058)
  t478 = extract<15:8>(v2058)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2805)
  t494 = extract<55:48>(v2805)
  t495 = extract<47:40>(v2805)
  t496 = extract<39:32>(v2805)
  t497 = extract<31:24>(v2805)
  t498 = extract<23:16>(v2805)
  t499 = extract<15:8>(v2805)
  t500 = extract<63:56>(v2942)
  t501 = extract<55:48>(v2942)
  t502 = extract<47:40>(v2942)
  t503 = extract<39:32>(v2942)
  t504 = extract<31:24>(v2942)
  t505 = extract<23:16>(v2942)
  t506 = extract<15:8>(v2942)
  t507 = extract<31:0>(v3006)
  t508 = (extract<31:0>(v3000) ^ extract<31:0>(v3031))
  t509 = (0x71b48ed7 * v3038)
  t510 = extract<31:0>(v3068)
  t511 = (extract<31:0>(v3062) ^ extract<31:0>(v3089))
  t512 = (0x5a733a51 * v3096)
  t513 = (v3104 ^ v3046)
  t514 = extract<63:56>(v3195)
  t515 = extract<55:48>(v3195)
  t516 = extract<47:40>(v3195)
  t517 = extract<39:32>(v3195)
  t518 = extract<31:24>(v3195)
  t519 = extract<23:16>(v3195)
  t520 = extract<15:8>(v3195)
  t521 = (extract<31:0>(v3195) * 0x36562659)
  t522 = extract<63:56>(v3209)
  t523 = extract<55:48>(v3209)
  t524 = extract<47:40>(v3209)
  t525 = extract<39:32>(v3209)
  t526 = extract<31:24>(v3208)
  t527 = extract<23:16>(v3208)
  t528 = extract<15:8>(v3208)
  t529 = (v3208 << (zext<32>(((extract<7:0>(v3109) ^ 0x39) + 0xdf)) & 0x1f))
  t530 = (v3226 ^ v3208)
  t531 = extract<31:0>(v3241)
  t532 = (v3249 >> (zext<32>(((extract<7:0>(v3109) ^ 0x70) + 0xaa)) & 0x1f))
  t533 = (v3262 ^ v3249)
  t534 = extract<63:56>(v3281)
  t535 = extract<55:48>(v3281)
  t536 = extract<47:40>(v3281)
  t537 = extract<39:32>(v3281)
  t538 = extract<31:24>(v3280)
  t539 = extract<23:16>(v3280)
  t540 = extract<15:8>(v3280)
  t541 = extract<63:56>(v3332)
  t542 = extract<55:48>(v3332)
  t543 = extract<47:40>(v3332)
  t544 = extract<39:32>(v3332)
  t545 = extract<31:24>(v3332)
  t546 = extract<23:16>(v3332)
  t547 = extract<15:8>(v3332)
  t548 = extract<63:56>(v3374)
  t549 = extract<55:48>(v3374)
  t550 = extract<47:40>(v3374)
  t551 = extract<39:32>(v3374)
  t552 = extract<31:24>(v3374)
  t553 = extract<23:16>(v3374)
  t554 = extract<15:8>(v3374)
  t555 = extract<63:56>(v3418)
  t556 = extract<55:48>(v3418)
  t557 = extract<47:40>(v3418)
  t558 = extract<39:32>(v3418)
  t559 = extract<31:24>(v3418)
  t560 = extract<23:16>(v3418)
  t561 = extract<15:8>(v3418)
  t562 = (v3398 - v3381)
  t563 = (extract<31:0>(v3418) + zext<?>(v3438))
  t564 = (v4042 - v3374)
  t565 = (extract<31:0>(v3418) + zext<?>(v4058))
  t566 = (v3208 & 0x3fff)
  t567 = (v3208 >> 0xe)
  t568 = -(extract<15:0>(v4160))
  t569 = (v4198 + extract<31:0>(v4238))
  t570 = (v4257 & 0x3fff)
  t571 = (0x3fff & v4257)
  t572 = (v4257 << 0xe)
  t573 = (v4300 | v4168)
  t574 = (v3208 >> 0x1c)
  t575 = -(extract<15:0>(v4268))
  t576 = (v4350 & 0x3fff)
  t577 = (extract<7:0>(v4325) + (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4364 == 1) ? 0x1 : 0x0)) | (((~(v4342) & ~(v4346)) == 1) ? 0x1 : 0x0)))
  t578 = zext<?>(v4463)
  t579 = (v4464 << 0x1c)
  t580 = (v4308 & 0xfffffff)
  t581 = (v4475 | v4467)
  t582 = extract<31:24>(v4483)
  t583 = extract<23:16>(v4483)
  t584 = extract<15:8>(v4483)
  t585 = extract<31:0>(v4557)
  t586 = extract<31:0>(v4548)
  t587 = extract<31:0>(v4611)
  t588 = extract<31:0>(v4687)
  t589 = extract<63:56>(v4590)
  t590 = extract<55:48>(v4590)
  t591 = extract<47:40>(v4590)
  t592 = extract<39:32>(v4590)
  t593 = extract<31:24>(v4590)
  t594 = extract<23:16>(v4590)
  t595 = extract<15:8>(v4590)
  t596 = extract<63:56>(v4772)
  t597 = extract<55:48>(v4772)
  t598 = extract<47:40>(v4772)
  t599 = extract<39:32>(v4772)
  t600 = extract<31:24>(v4772)
  t601 = extract<23:16>(v4772)
  t602 = extract<15:8>(v4772)
  t603 = extract<31:0>(v4790)
  t604 = extract<31:0>(v4819)
  t605 = extract<63:56>(v4874)
  t606 = extract<55:48>(v4874)
  t607 = extract<47:40>(v4874)
  t608 = extract<39:32>(v4874)
  t609 = extract<31:24>(v4874)
  t610 = extract<23:16>(v4874)
  t611 = extract<15:8>(v4874)
  t612 = extract<31:0>(v4892)
  t613 = ((v4879 == 1) ? 0x1 : 0x0)
  t614 = (v4792 & v4894)
  t615 = extract<63:56>(v4934)
  t616 = extract<55:48>(v4934)
  t617 = extract<47:40>(v4934)
  t618 = extract<39:32>(v4934)
  t619 = extract<31:24>(v4933)
  t620 = extract<23:16>(v4933)
  t621 = extract<15:8>(v4933)
  t622 = extract<31:0>(v5008)
  t623 = extract<31:0>(v6173)
  t624 = extract<63:56>(v6224)
  t625 = extract<55:48>(v6224)
  t626 = extract<47:40>(v6224)
  t627 = extract<39:32>(v6224)
  t628 = extract<31:24>(v6224)
  t629 = extract<23:16>(v6224)
  t630 = extract<15:8>(v6224)
  t631 = (v3208 << 0x17)
  t632 = (v7265 ^ v3208)
  t633 = (v7273 >> 0x17)
  t634 = (v7300 ^ v7273)
  t635 = (v7308 << 0xb)
  t636 = extract<63:56>(v7332)
  t637 = extract<55:48>(v7332)
  t638 = extract<47:40>(v7332)
  t639 = extract<39:32>(v7332)
  t640 = extract<31:24>(v7332)
  t641 = extract<23:16>(v7332)
  t642 = extract<15:8>(v7332)
  t643 = (v7324 ^ v7308)
  t644 = ~(v7351)
  t645 = extract<63:56>(v7444)
  t646 = extract<55:48>(v7444)
  t647 = extract<47:40>(v7444)
  t648 = extract<39:32>(v7444)
  t649 = extract<31:24>(v7444)
  t650 = extract<23:16>(v7444)
  t651 = extract<15:8>(v7444)
  t652 = (((v7476 == 0) ? 0x1 : 0x0) | 0x1)
  t653 = zext<?>(v7487)
  t654 = extract<63:56>(v7513)
  t655 = extract<55:48>(v7513)
  t656 = extract<47:40>(v7513)
  t657 = extract<39:32>(v7513)
  t658 = extract<31:24>(v7513)
  t659 = extract<23:16>(v7513)
  t660 = extract<15:8>(v7513)
  t661 = extract<31:0>(v8007)
  t662 = extract<31:0>(v8126)
  t663 = extract<31:0>(v8137)
  t664 = extract<63:56>(v8508)
  t665 = extract<55:48>(v8508)
  t666 = extract<47:40>(v8508)
  t667 = extract<39:32>(v8508)
  t668 = extract<31:24>(v8508)
  t669 = extract<23:16>(v8508)
  t670 = extract<15:8>(v8508)
  t671 = extract<63:56>(v8521)
  t672 = extract<55:48>(v8521)
  t673 = extract<47:40>(v8521)
  t674 = extract<39:32>(v8521)
  t675 = extract<31:24>(v8521)
  t676 = extract<23:16>(v8521)
  t677 = extract<15:8>(v8521)
  t678 = extract<63:56>(v8534)
  t679 = extract<55:48>(v8534)
  t680 = extract<47:40>(v8534)
  t681 = extract<39:32>(v8534)
  t682 = extract<31:24>(v8534)
  t683 = extract<23:16>(v8534)
  t684 = extract<15:8>(v8534)
  t685 = extract<63:56>(v9314)
  t686 = extract<55:48>(v9314)
  t687 = extract<47:40>(v9314)
  t688 = extract<39:32>(v9314)
  t689 = extract<31:24>(v9314)
  t690 = extract<23:16>(v9314)
  t691 = extract<15:8>(v9314)
  t692 = extract<31:0>(v9341)
  t693 = (v9345 & 0x3fffffff)
  t694 = extract<31:24>(v9348)
  t695 = extract<23:16>(v9348)
  t696 = extract<15:8>(v9348)
  t697 = extract<31:0>((0x2340 + v9341))
  t698 = (v9365 & 0x3fffffff)
  t699 = extract<63:56>(v9378)
  t700 = extract<55:48>(v9378)
  t701 = extract<47:40>(v9378)
  t702 = extract<39:32>(v9378)
  t703 = extract<31:24>(v9378)
  t704 = extract<23:16>(v9378)
  t705 = extract<15:8>(v9378)
  t706 = extract<31:0>(v9378)
  t707 = (v9396 & 0x3fffffff)
  t708 = extract<31:24>(v9399)
  t709 = extract<23:16>(v9399)
  t710 = extract<15:8>(v9399)
  t711 = (v9368 - v9348)
  t712 = (v9424 + zext<?>(v9418))
  t713 = (v9427 & 0x3fffffff)
  t714 = extract<63:56>(v9341)
  t715 = extract<55:48>(v9341)
  t716 = extract<47:40>(v9341)
  t717 = extract<39:32>(v9341)
  t718 = extract<31:24>(v9341)
  t719 = extract<23:16>(v9341)
  t720 = extract<15:8>(v9341)
  t721 = extract<63:56>(v9473)
  t722 = extract<55:48>(v9473)
  t723 = extract<47:40>(v9473)
  t724 = extract<39:32>(v9473)
  t725 = extract<31:24>(v9473)
  t726 = extract<23:16>(v9473)
  t727 = extract<15:8>(v9473)
  t728 = (v9438 - v9399)
  t729 = (extract<7:0>(v9473) + zext<?>(v9493))
  t730 = zext<?>(v9507)
  t731 = extract<63:56>(v9567)
  t732 = extract<55:48>(v9567)
  t733 = extract<47:40>(v9567)
  t734 = extract<39:32>(v9567)
  t735 = extract<31:24>(v9567)
  t736 = extract<23:16>(v9567)
  t737 = extract<15:8>(v9567)
  t738 = extract<63:56>(v9626)
  t739 = extract<55:48>(v9626)
  t740 = extract<47:40>(v9626)
  t741 = extract<39:32>(v9626)
  t742 = extract<31:24>(v9626)
  t743 = extract<23:16>(v9626)
  t744 = extract<15:8>(v9626)
  t745 = extract<63:56>(v9678)
  t746 = extract<55:48>(v9678)
  t747 = extract<47:40>(v9678)
  t748 = extract<39:32>(v9678)
  t749 = extract<31:24>(v9678)
  t750 = extract<23:16>(v9678)
  t751 = extract<15:8>(v9678)
  t752 = extract<63:56>(v9704)
  t753 = extract<55:48>(v9704)
  t754 = extract<47:40>(v9704)
  t755 = extract<39:32>(v9704)
  t756 = extract<31:24>(v9704)
  t757 = extract<23:16>(v9704)
  t758 = extract<15:8>(v9704)
  t759 = extract<63:56>(v9717)
  t760 = extract<55:48>(v9717)
  t761 = extract<47:40>(v9717)
  t762 = extract<39:32>(v9717)
  t763 = extract<31:24>(v9717)
  t764 = extract<23:16>(v9717)
  t765 = extract<15:8>(v9717)
  t766 = extract<63:56>(v9730)
  t767 = extract<55:48>(v9730)
  t768 = extract<47:40>(v9730)
  t769 = extract<39:32>(v9730)
  t770 = extract<31:24>(v9730)
  t771 = extract<23:16>(v9730)
  t772 = extract<15:8>(v9730)
  t773 = extract<63:56>(v9745)
  t774 = extract<55:48>(v9745)
  t775 = extract<47:40>(v9745)
  t776 = extract<39:32>(v9745)
  t777 = extract<31:24>(v9745)
  t778 = extract<23:16>(v9745)
  t779 = extract<15:8>(v9745)
  t780 = extract<63:56>(v9758)
  t781 = extract<55:48>(v9758)
  t782 = extract<47:40>(v9758)
  t783 = extract<39:32>(v9758)
  t784 = extract<31:24>(v9758)
  t785 = extract<23:16>(v9758)
  t786 = extract<15:8>(v9758)
  t787 = extract<63:56>(v9784)
  t788 = extract<55:48>(v9784)
  t789 = extract<47:40>(v9784)
  t790 = extract<39:32>(v9784)
  t791 = extract<31:24>(v9784)
  t792 = extract<23:16>(v9784)
  t793 = extract<15:8>(v9784)
  t794 = extract<63:56>(v9885)
  t795 = extract<55:48>(v9885)
  t796 = extract<47:40>(v9885)
  t797 = extract<39:32>(v9885)
  t798 = extract<31:24>(v9885)
  t799 = extract<23:16>(v9885)
  t800 = extract<15:8>(v9885)
  t801 = extract<63:56>(v9924)
  t802 = extract<55:48>(v9924)
  t803 = extract<47:40>(v9924)
  t804 = extract<39:32>(v9924)
  t805 = extract<31:24>(v9924)
  t806 = extract<23:16>(v9924)
  t807 = extract<15:8>(v9924)
  t808 = extract<31:0>((v9341 + v10270))
  t809 = (v10272 & 0x3fffffff)
  t810 = (v10277 - 0x2258)
  t811 = (extract<31:0>(v10302) + extract<31:0>(v10300))
  t812 = (v10304 & 0x3fffffff)
  t813 = ((((v10294 == 1) ? 0x1 : 0x0) & ((v10334 == 1) ? 0x1 : 0x0)) + v9488)
  t814 = zext<?>(v10353)
  t815 = extract<63:56>(v11116)
  t816 = extract<55:48>(v11116)
  t817 = extract<47:40>(v11116)
  t818 = extract<39:32>(v11116)
  t819 = extract<31:24>(v11116)
  t820 = extract<23:16>(v11116)
  t821 = extract<15:8>(v11116)
  t822 = extract<31:0>((0x1a28 + v11827))
  t823 = (v11829 & 0x3fffffff)
  t824 = (v11834 - v9348)
  t825 = (extract<31:0>(v11850) + zext<?>(v11844))
  t826 = (v11852 & 0x3fffffff)
  t827 = (v11877 - v9399)
  t828 = (extract<7:0>(v11893) + zext<?>(v11887))
  t829 = zext<?>(v11903)
  t830 = extract<63:56>(v12080)
  t831 = extract<55:48>(v12080)
  t832 = extract<47:40>(v12080)
  t833 = extract<39:32>(v12080)
  t834 = extract<31:24>(v12080)
  t835 = extract<23:16>(v12080)
  t836 = extract<15:8>(v12080)
  t837 = extract<31:0>(v12212)
  t838 = extract<31:0>(v12288)
  t839 = extract<31:0>(v12362)
  t840 = extract<31:0>(v12538)
  t841 = (v12584 - v12591)
  t842 = extract<31:0>(v12629)
  t843 = extract<63:56>(v12670)
  t844 = extract<55:48>(v12670)
  t845 = extract<47:40>(v12670)
  t846 = extract<39:32>(v12670)
  t847 = extract<31:24>(v12670)
  t848 = extract<23:16>(v12670)
  t849 = extract<15:8>(v12670)
  t850 = extract<31:0>(v12947)
  t851 = extract<63:56>(v14382)
  t852 = extract<55:48>(v14382)
  t853 = extract<47:40>(v14382)
  t854 = extract<39:32>(v14382)
  t855 = extract<31:24>(v14382)
  t856 = extract<23:16>(v14382)
  t857 = extract<15:8>(v14382)
  t858 = extract<31:0>(v14431)
  t859 = extract<31:0>((v14778 + v14782))
  t860 = (v14777 & extract<31:0>(v14782))
  t861 = extract<31:0>((v14788 * 0x2))
  t862 = (v14784 - v14813)
  t863 = extract<63:56>(v14831)
  t864 = extract<55:48>(v14831)
  t865 = extract<47:40>(v14831)
  t866 = extract<39:32>(v14831)
  t867 = extract<31:24>(v14831)
  t868 = extract<23:16>(v14831)
  t869 = extract<15:8>(v14831)
  t870 = extract<31:0>(v14849)
  t871 = (v14851 & 0x3fffffff)
  t872 = (v14864 & 0x3fffffff)
  t873 = (v14777 & 0x3fffffff)
  t874 = (v14784 & 0x3fffffff)
  t875 = (v14818 & 0x3fffffff)
  t876 = extract<31:0>(v14912)
  t877 = (v14919 & 0x3fffffff)
  t878 = extract<31:24>(v14922)
  t879 = extract<23:16>(v14922)
  t880 = extract<15:8>(v14922)
  t881 = extract<31:0>(v14939)
  t882 = (v14946 & 0x3fffffff)
  t883 = extract<31:24>(v14949)
  t884 = extract<23:16>(v14949)
  t885 = extract<15:8>(v14949)
  t886 = (v14856 - v14883)
  t887 = (v14875 >> 0x1d)
  t888 = extract<31:0>((v15027 + (v15007 * 0x2)))
  t889 = (v15034 & extract<31:0>(v15019))
  t890 = extract<31:0>((v15007 + v14996))
  t891 = extract<31:24>((v15007 + v14996))
  t892 = extract<23:16>((v15007 + v14996))
  t893 = extract<15:8>((v15007 + v14996))
  t894 = (v15006 & 0x3fffffff)
  t895 = (extract<31:0>(v14912) + v15045)
  t896 = (v15065 & 0x3fffffff)
  t897 = (v14891 - v14883)
  t898 = (v15037 + extract<31:0>(v15099))
  t899 = (v15065 - v15101)
  t900 = (0x3fffffff & v15110)
  t901 = extract<63:56>(v15141)
  t902 = extract<55:48>(v15141)
  t903 = extract<47:40>(v15141)
  t904 = extract<39:32>(v15141)
  t905 = extract<31:24>(v15141)
  t906 = extract<23:16>(v15141)
  t907 = extract<15:8>(v15141)
  t908 = (v14922 - v15076)
  t909 = (v15045 & 0x3fffffff)
  t910 = (v15057 >> 0x1d)
  t911 = extract<31:0>((v15252 + v15252))
  t912 = (v15119 - v15076)
  t913 = extract<63:56>(v15344)
  t914 = extract<55:48>(v15344)
  t915 = extract<47:40>(v15344)
  t916 = extract<39:32>(v15344)
  t917 = extract<31:24>(v15344)
  t918 = extract<23:16>(v15344)
  t919 = extract<15:8>(v15344)
  t920 = (v15101 & 0x3fffffff)
  t921 = (((extract<7:0>(v15252) + v15156) + (((((~(v14990) & ~(v14994)) == 1) ? 0x1 : 0x0) & ((v15240 == 1) ? 0x1 : 0x0)) | (((~(v15212) & ~(v15216)) == 1) ? 0x1 : 0x0))) - ((((((~(v15093) & ~(v15097)) == 1) ? 0x1 : 0x0) & ((v15388 == 1) ? 0x1 : 0x0)) | (((~(v15310) & ~(v15314)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v15260) | extract<7:0>((v15252 + v15252))) & extract<7:0>(v15280))))
  t922 = zext<?>(v15438)
  t923 = extract<31:0>(v15489)
  t924 = (v15491 * extract<31:0>(v15487))
  t925 = (extract<31:0>(v15503) * extract<31:0>(v15134))
  t926 = (v15510 + v15494)
  t927 = extract<63:56>(v15643)
  t928 = extract<55:48>(v15643)
  t929 = extract<47:40>(v15643)
  t930 = extract<39:32>(v15643)
  t931 = extract<31:24>(v15643)
  t932 = extract<23:16>(v15643)
  t933 = extract<15:8>(v15643)
  t934 = (0x680a7960 + extract<31:0>(v15671))
  t935 = (v15673 + 0x66aee0f5)
  t936 = extract<63:56>(v15805)
  t937 = extract<55:48>(v15805)
  t938 = extract<47:40>(v15805)
  t939 = extract<39:32>(v15805)
  t940 = extract<31:24>(v15805)
  t941 = extract<23:16>(v15805)
  t942 = extract<15:8>(v15805)
  t943 = extract<63:56>(v15964)
  t944 = extract<55:48>(v15964)
  t945 = extract<47:40>(v15964)
  t946 = extract<39:32>(v15964)
  t947 = extract<31:24>(v15964)
  t948 = extract<23:16>(v15964)
  t949 = extract<15:8>(v15964)
  t950 = extract<63:56>(v17078)
  t951 = extract<55:48>(v17078)
  t952 = extract<47:40>(v17078)
  t953 = extract<39:32>(v17078)
  t954 = extract<31:24>(v17078)
  t955 = extract<23:16>(v17078)
  t956 = extract<15:8>(v17078)
  t957 = extract<63:56>(v17036)
  t958 = extract<55:48>(v17036)
  t959 = extract<47:40>(v17036)
  t960 = extract<39:32>(v17036)
  t961 = extract<31:24>(v17036)
  t962 = extract<23:16>(v17036)
  t963 = extract<15:8>(v17036)
  t964 = extract<63:56>(v17070)
  t965 = extract<55:48>(v17070)
  t966 = extract<47:40>(v17070)
  t967 = extract<39:32>(v17070)
  t968 = extract<31:24>(v17070)
  t969 = extract<23:16>(v17070)
  t970 = extract<15:8>(v17070)
  t971 = (extract<31:0>(v17234) * 0x76529438)
  t972 = (v17263 ^ 0x3e0f6eb4)
  t973 = extract<7:0>(v17182)
  t974 = (0x2 * extract<7:0>(v17182))
  t975 = (0x3 * extract<7:0>(v17182))
  t976 = (0x4 * extract<7:0>(v17182))
  t977 = (0x5 * extract<7:0>(v17182))
  t978 = (0x6 * extract<7:0>(v17182))
  t979 = (0x7 * extract<7:0>(v17182))
  t980 = (0x8 * extract<7:0>(v17182))
  t981 = (0x9 * extract<7:0>(v17182))
  t982 = (0xa * extract<7:0>(v17182))
  t983 = (0xb * extract<7:0>(v17182))
  t984 = (0xc * extract<7:0>(v17182))
  t985 = (0xd * extract<7:0>(v17182))
  t986 = (0xe * extract<7:0>(v17182))
  t987 = (0xf * extract<7:0>(v17182))
  t988 = (0x10 * extract<7:0>(v17182))
  t989 = (0x11 * extract<7:0>(v17182))
  t990 = (0x12 * extract<7:0>(v17182))
  t991 = (0x13 * extract<7:0>(v17182))
  t992 = (0x14 * extract<7:0>(v17182))
  t993 = (0x15 * extract<7:0>(v17182))
  t994 = (0x16 * extract<7:0>(v17182))
  t995 = (0x17 * extract<7:0>(v17182))
  t996 = (0x18 * extract<7:0>(v17182))
  t997 = (0x19 * extract<7:0>(v17182))
  t998 = (0x1a * extract<7:0>(v17182))
  t999 = (0x1b * extract<7:0>(v17182))
  t1000 = (0x1c * extract<7:0>(v17182))
  t1001 = (0x1d * extract<7:0>(v17182))
  t1002 = (0x1e * extract<7:0>(v17182))
  t1003 = (0x1f * extract<7:0>(v17182))
  t1004 = (0x20 * extract<7:0>(v17182))
  t1005 = (0x21 * extract<7:0>(v17182))
  t1006 = (0x22 * extract<7:0>(v17182))
  t1007 = (0x23 * extract<7:0>(v17182))
  t1008 = (0x24 * extract<7:0>(v17182))
  t1009 = (0x25 * extract<7:0>(v17182))
  t1010 = (0x26 * extract<7:0>(v17182))
  t1011 = (0x27 * extract<7:0>(v17182))
  t1012 = (0x28 * extract<7:0>(v17182))
  t1013 = (0x29 * extract<7:0>(v17182))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dccc79: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816af38d: mov rbp, rsp
    rbp = v2770;

    // 0x1816af397: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816af3a3: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x1816af3a8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816af3b4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1816af422: mov r15, rdi
    r15 = v2936;

    // 0x1816af42f: imul rcx, r10
    rcx = t1;

    // 0x1816af43d: mov r13, rdx
    r13 = v2820;

    // 0x1816af452: mov rsi, rcx
    rsi = v2942;

    // 0x1816af455: mov rdi, rcx
    rdi = v2942;

    // 0x1816af45c: xor rsi, r9
    rsi = t2;

    // 0x1816af45f: imul rsi, r9
    rsi = t3;

    // 0x1816af463: mov rdx, rsi
    rdx = v3000;

    // 0x1816af466: shr rdx, 0x3c
    rdx = t4;

    // 0x1816af46a: mov r8, rsi
    r8 = v3000;

    // 0x1816af474: shr r8, cl
    r8 = t5;

    // 0x1816af477: mov ecx, edx
    rcx = t6;

    // 0x1816af479: shr r8, cl
    r8 = t7;

    // 0x1816af47c: xor esi, r8d
    rsi = t8;

    // 0x1816af47f: imul r9d, esi
    r9 = t9;

    // 0x1816af48d: mov r8, rdi
    r8 = v2980;

    // 0x1816af490: xor r8, rdx
    r8 = t10;

    // 0x1816af493: imul r8, rdx
    r8 = t11;

    // 0x1816af497: mov rsi, r8
    rsi = v3062;

    // 0x1816af49a: shr rsi, 0x3c
    rsi = t12;

    // 0x1816af49e: mov rbx, r8
    rbx = v3062;

    // 0x1816af4a4: shr rbx, cl
    rbx = t13;

    // 0x1816af4a7: mov ecx, esi
    rcx = t14;

    // 0x1816af4a9: shr rbx, cl
    rbx = t15;

    // 0x1816af4ac: xor r8d, ebx
    r8 = t16;

    // 0x1816af4af: imul edx, r8d
    rdx = t17;

    // 0x1816af4b3: xor edx, r9d
    rdx = t18;

    // 0x1816af4c3: mov r9, r13
    r9 = v2959;

    // 0x1816af4ca: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1816af4d2: mov rcx, r13
    rcx = v3139;

    // 0x1816af4df: sub rsi, rax
    rsi = v3162;

    // 0x1816af4e2: mov ecx, edx
    rcx = t18;

    // 0x1816af4e4: xor cl, 0x39
    rcx = t19;

    // 0x1816af4e7: add cl, 0xdf
    rcx = t20;

    // 0x1816af4ea: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1816af4f9: imul edi, edi, 0x36562659
    rdi = t21;

    // 0x1816af503: mov r8d, edi
    r8 = t21;

    // 0x1816af506: shl r8d, cl
    r8 = t22;

    // 0x1816af509: xor dl, 0x70
    rdx = t23;

    // 0x1816af50c: add dl, 0xaa
    rdx = t24;

    // 0x1816af50f: xor r8d, edi
    r8 = t25;

    // 0x1816af512: mov edi, r8d
    rdi = t25;

    // 0x1816af515: mov ecx, edx
    rcx = t26;

    // 0x1816af517: shr edi, cl
    rdi = t27;

    // 0x1816af526: xor edi, r8d
    rdi = t28;

    // 0x1816af530: add rax, r14
    rax = v2891;

    // 0x1816af533: mov rsi, r14
    rsi = v2891;

    // 0x1816af536: mov r11, r15
    r11 = v2938;

    // 0x1816af54b: imul rdx, rdi
    rdx = t29;

    // 0x1816af54f: add rdx, qword ptr [r12 + 0xc8]
    rdx = t30;

    // 0x1816af55e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1816af577: imul r14, r10
    r14 = t31;

    // 0x1816af585: and rax, r14
    rax = t32;

    // 0x1816af588: mov rdi, rax
    rdi = v3374;

    // 0x1816af592: lea r15, [rcx + r14]
    r15 = v3368;

    // 0x1816af5a0: and r15, rax
    r15 = t33;

    // 0x1816af5a3: mov rax, rcx
    rax = v3364;

    // 0x1816af5a6: mov rdx, rcx
    rdx = v3364;

    // 0x1816af5ad: mov rcx, r14
    rcx = v3368;

    // 0x1816af5b0: shr rcx, 0x2a
    rcx = t34;

    // 0x1816af5bb: adc eax, ecx
    rax = t35;

    // 0x1816af5bd: shl rax, 0x2a
    rax = t36;

    // 0x1816af5c8: sub r15, rcx
    r15 = t37;

    // 0x1816af5cb: add r15, rax
    r15 = t38;

    // 0x1816af5ce: mov rax, rsi
    rax = v3307;

    // 0x1816af5f0: mov r8, rdx
    r8 = v3407;

    // 0x1816af5f3: xor r8, rax
    r8 = v3509;

    // 0x1816af5fa: mov rsi, r8
    rsi = v3520;

    // 0x1816af613: mov r12, r8
    r12 = v3520;

    // 0x1816af632: mov rdi, rdx
    rdi = v3407;

    // 0x1816af635: mov r9, rdx
    r9 = v3407;

    // 0x1816af638: xor r9, rax
    r9 = v3592;

    // 0x1816af63f: mov rsi, r9
    rsi = v3605;

    // 0x1816af646: mov rdx, r9
    rdx = v3605;

    // 0x1816af65f: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x1816af675: mov r8, rdx
    r8 = v3645;

    // 0x1816af697: mov rsi, rdi
    rsi = v3594;

    // 0x1816af69e: xor rsi, rdx
    rsi = v3717;

    // 0x1816af6a5: mov r9, rsi
    r9 = v3739;

    // 0x1816af6ac: mov r12, rsi
    r12 = v3739;

    // 0x1816af6f0: xor rdi, r11
    rdi = v3835;

    // 0x1816af6f7: mov rsi, rdi
    rsi = v3844;

    // 0x1816af6fe: mov r12, rdi
    r12 = v3844;

    // 0x1816af73e: or rax, rcx
    rax = v3675;

    // 0x1816af741: imul rax, qword ptr [rbp - 0x70]
    rax = v3490;

    // 0x1816af754: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2959;

    // 0x1816af77d: mov r8, qword ptr [rbp - 0x48]
    r8 = v2938;

    // 0x1816af78d: add r14, rax
    r14 = v3368;

    // 0x1816af79a: and r14, rdx
    r14 = t39;

    // 0x1816af7a8: adc eax, dword ptr [rbp - 0x30]
    rax = t40;

    // 0x1816af7ab: shl rax, 0x2a
    rax = t41;

    // 0x1816af7af: sub r14, rsi
    r14 = t42;

    // 0x1816af7b2: add r14, rax
    r14 = t43;

    // 0x1816af7c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3209;

    // 0x1816af7ca: lea r15d, [rcx + rsi]
    r15 = t21;

    // 0x1816af7ce: mov r11d, r15d
    r11 = t21;

    // 0x1816af7d1: sub r15d, edx
    r15 = t21;

    // 0x1816af7e8: and r11d, edi
    r11 = t44;

    // 0x1816af7eb: and r15d, edi
    r15 = t45;

    // 0x1816af7fb: mov r12d, esi
    r12 = t21;

    // 0x1816af7fe: mov r8, rsi
    r8 = v4111;

    // 0x1816af801: shr r12d, 0xe
    r12 = t46;

    // 0x1816af805: add r9d, r12d
    r9 = t46;

    // 0x1816af815: seta sil
    rsi = t47;

    // 0x1816af822: add r9d, esi
    r9 = t48;

    // 0x1816af825: mov r14d, r9d
    r14 = t48;

    // 0x1816af828: and r14d, edi
    r14 = t49;

    // 0x1816af82b: sub r9d, r10d
    r9 = t48;

    // 0x1816af82e: sub r9d, ebx
    r9 = t48;

    // 0x1816af831: and edi, r9d
    rdi = t50;

    // 0x1816af834: shl r9d, 0xe
    r9 = t51;

    // 0x1816af838: or r9d, r15d
    r9 = t52;

    // 0x1816af83e: mov edx, r8d
    rdx = t21;

    // 0x1816af841: shr edx, 0x1c
    rdx = t53;

    // 0x1816af84b: seta r11b
    r11 = t54;

    // 0x1816af84f: add r12d, esi
    r12 = t55;

    // 0x1816af859: sete r15b
    r15 = t56;

    // 0x1816af85d: and sil, r15b
    rsi = t57;

    // 0x1816af860: or sil, r11b
    rsi = t58;

    // 0x1816af867: seta dil
    rdi = t59;

    // 0x1816af884: add dl, cl
    rdx = t60;

    // 0x1816af886: add dl, sil
    rdx = t61;

    // 0x1816af889: sub dl, bl
    rdx = t61;

    // 0x1816af88b: movzx eax, dl
    rax = t62;

    // 0x1816af88e: shl eax, 0x1c
    rax = t63;

    // 0x1816af891: and r9d, 0xfffffff
    r9 = t64;

    // 0x1816af898: or r9d, eax
    r9 = t65;

    // 0x1816af8ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v2959;

    // 0x1816af8b3: mov r15, qword ptr [rbp - 0x40]
    r15 = v3143;

    // 0x1816af8d1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2942;

    // 0x1816af8d5: mov rdx, rdi
    rdx = v4531;

    // 0x1816af8d8: xor rdx, rax
    rdx = t66;

    // 0x1816af8db: imul rdx, rax
    rdx = t67;

    // 0x1816af8df: mov rsi, rdx
    rsi = v4542;

    // 0x1816af8e2: shr rsi, 0x3c
    rsi = t68;

    // 0x1816af8e6: mov r9, rdx
    r9 = v4542;

    // 0x1816af8e9: mov r11b, byte ptr [rbp - 0x60]
    r11 = t69;

    // 0x1816af8ed: mov ecx, r11d
    rcx = t70;

    // 0x1816af8f0: shr r9, cl
    r9 = t71;

    // 0x1816af8f3: mov ecx, esi
    rcx = t72;

    // 0x1816af8f5: shr r9, cl
    r9 = t73;

    // 0x1816af8f8: xor r9, rdx
    r9 = t74;

    // 0x1816af8fb: imul r9, rax
    r9 = t75;

    // 0x1816af8ff: mov r10, r9
    r10 = v4586;

    // 0x1816af90c: mov rdx, rdi
    rdx = v4531;

    // 0x1816af90f: mov r14, rdi
    r14 = v4531;

    // 0x1816af912: xor rdx, rax
    rdx = t76;

    // 0x1816af915: imul rdx, rax
    rdx = t77;

    // 0x1816af919: mov rsi, rdx
    rsi = v4605;

    // 0x1816af91c: shr rsi, 0x3c
    rsi = t78;

    // 0x1816af920: mov rdi, rdx
    rdi = v4605;

    // 0x1816af923: mov ecx, r11d
    rcx = t79;

    // 0x1816af926: mov r9d, r11d
    r9 = t80;

    // 0x1816af929: shr rdi, cl
    rdi = t81;

    // 0x1816af92c: mov ecx, esi
    rcx = t82;

    // 0x1816af92e: shr rdi, cl
    rdi = t83;

    // 0x1816af931: xor rdi, rdx
    rdi = t84;

    // 0x1816af934: imul rdi, rax
    rdi = t85;

    // 0x1816af938: xor rdi, r10
    rdi = t86;

    // 0x1816af945: xor rax, rdi
    rax = t87;

    // 0x1816af952: mov rdi, r14
    rdi = v4596;

    // 0x1816af955: xor rdi, rdx
    rdi = t88;

    // 0x1816af958: imul rdi, rdx
    rdi = t89;

    // 0x1816af95c: mov rsi, rdi
    rsi = v4681;

    // 0x1816af95f: shr rsi, 0x3c
    rsi = t90;

    // 0x1816af963: mov r11, rdi
    r11 = v4681;

    // 0x1816af966: mov ecx, r9d
    rcx = t80;

    // 0x1816af969: shr r11, cl
    r11 = t91;

    // 0x1816af96c: mov ecx, esi
    rcx = t92;

    // 0x1816af96e: shr r11, cl
    r11 = t93;

    // 0x1816af971: xor r11, rdi
    r11 = t94;

    // 0x1816af974: imul r11, rdx
    r11 = t95;

    // 0x1816af97c: xor r11, r10
    r11 = t96;

    // 0x1816af989: xor rdx, r11
    rdx = t97;

    // 0x1816af99f: or rdx, rax
    rdx = t98;

    // 0x1816af9a9: sete cl
    rcx = t99;

    // 0x1816af9ac: mov r11d, ecx
    r11 = t100;

    // 0x1816af9bf: mov rdx, r14
    rdx = v4596;

    // 0x1816af9c2: xor rdx, rax
    rdx = t101;

    // 0x1816af9c5: imul rdx, rax
    rdx = t102;

    // 0x1816af9c9: mov rsi, rdx
    rsi = v4813;

    // 0x1816af9cc: shr rsi, 0x3c
    rsi = t103;

    // 0x1816af9d0: mov rdi, rdx
    rdi = v4813;

    // 0x1816af9d3: mov ecx, r9d
    rcx = t80;

    // 0x1816af9d6: shr rdi, cl
    rdi = t104;

    // 0x1816af9d9: mov ecx, esi
    rcx = t105;

    // 0x1816af9db: shr rdi, cl
    rdi = t106;

    // 0x1816af9de: xor rdi, rdx
    rdi = t107;

    // 0x1816af9e1: imul rdi, rax
    rdi = t108;

    // 0x1816af9e5: xor rdi, r10
    rdi = t109;

    // 0x1816af9f4: xor rcx, rdi
    rcx = t110;

    // 0x1816af9fe: sete al
    rax = t111;

    // 0x1816afa01: mov edx, eax
    rdx = t112;

    // 0x1816afa26: mov eax, r11d
    rax = t100;

    // 0x1816afa29: and eax, edx
    rax = t113;

    // 0x1816afa2f: imul rbx, rax
    rbx = t114;

    // 0x1816afa33: add rbx, r12
    rbx = t115;

    // 0x1816afa36: mov r14, rbx
    r14 = v4956;

    // 0x1816afa39: imul rcx, rax
    rcx = t116;

    // 0x1816afa3d: add rcx, r12
    rcx = t117;

    // 0x1816afa40: mov r12, rcx
    r12 = v4970;

    // 0x1816afa4d: mov r8, qword ptr [rbp - 0x68]
    r8 = v4019;

    // 0x1816afa51: mov rdx, r8
    rdx = v4982;

    // 0x1816afa54: xor rdx, rax
    rdx = v4980;

    // 0x1816afa5b: mov rsi, rdx
    rsi = v4993;

    // 0x1816afa62: mov rdi, rdx
    rdi = v4993;

    // 0x1816afa65: mov r10b, byte ptr [rbp - 1]
    r10 = t118;

    // 0x1816afa69: mov ecx, r10d
    rcx = t119;

    // 0x1816afa85: mov rdx, r8
    rdx = v4982;

    // 0x1816afa88: mov r13, r8
    r13 = v4982;

    // 0x1816afa8b: xor rdx, rax
    rdx = v5040;

    // 0x1816afa92: mov rsi, rdx
    rsi = v5053;

    // 0x1816afa99: mov r11, rdx
    r11 = v5053;

    // 0x1816afa9c: mov ecx, r10d
    rcx = t120;

    // 0x1816afaaa: mov r15, r11
    r15 = v5087;

    // 0x1816afab7: mov rbx, r8
    rbx = v4982;

    // 0x1816afaba: xor rbx, r11
    rbx = v5096;

    // 0x1816afac1: mov rsi, rbx
    rsi = v5107;

    // 0x1816afac8: mov rdx, rbx
    rdx = v5107;

    // 0x1816afacb: mov ecx, r10d
    rcx = t121;

    // 0x1816afae1: mov rax, qword ptr [rbp - 0x48]
    rax = v2938;

    // 0x1816afafa: mov r9, qword ptr [rbp - 0x10]
    r9 = v2807;

    // 0x1816afb26: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2824;

    // 0x1816afb57: add rax, rbx
    rax = v5260;

    // 0x1816afb5d: mov r12, rax
    r12 = v5270;

    // 0x1816afb75: mov r8, rcx
    r8 = v5304;

    // 0x1816afb8a: mov r14, r13
    r14 = v5044;

    // 0x1816afb8d: mov rdx, r13
    rdx = v5044;

    // 0x1816afb90: xor rdx, rax
    rdx = v5323;

    // 0x1816afb97: mov rsi, rdx
    rsi = v5336;

    // 0x1816afb9e: mov r11, rdx
    r11 = v5336;

    // 0x1816afba1: mov ecx, r10d
    rcx = t122;

    // 0x1816afbe5: mov rdx, r14
    rdx = v5325;

    // 0x1816afbe8: xor rdx, rax
    rdx = v5427;

    // 0x1816afbef: mov rsi, rdx
    rsi = v5438;

    // 0x1816afbf6: mov r11, rdx
    r11 = v5438;

    // 0x1816afbf9: mov ecx, r10d
    rcx = t123;

    // 0x1816afc01: shr r11, cl
    r11 = v5456;

    // 0x1816afc37: mov r14, qword ptr [rbp - 0x50]
    r14 = v3594;

    // 0x1816afc3b: mov rdx, r14
    rdx = v5524;

    // 0x1816afc3e: xor rdx, rax
    rdx = v5522;

    // 0x1816afc45: mov rsi, rdx
    rsi = v5535;

    // 0x1816afc4c: mov rdi, rdx
    rdi = v5535;

    // 0x1816afc4f: mov ecx, r10d
    rcx = t124;

    // 0x1816afc65: mov r11, rdi
    r11 = v5580;

    // 0x1816afc79: mov rdx, r14
    rdx = v5524;

    // 0x1816afc7c: xor rdx, rax
    rdx = v5600;

    // 0x1816afc83: mov rsi, rdx
    rsi = v5611;

    // 0x1816afc8a: mov r8, rdx
    r8 = v5611;

    // 0x1816afc8d: mov ecx, r10d
    rcx = t125;

    // 0x1816afca9: mov rdx, r14
    rdx = v5524;

    // 0x1816afcac: xor rdx, rax
    rdx = v5656;

    // 0x1816afcb3: mov rsi, rdx
    rsi = v5667;

    // 0x1816afcba: mov rdi, rdx
    rdi = v5667;

    // 0x1816afcbd: mov ecx, r10d
    rcx = t126;

    // 0x1816afcee: mov rax, qword ptr [rbp - 0x90]
    rax = v3927;

    // 0x1816afcff: sub rbx, r12
    rbx = v5238;

    // 0x1816afd0f: add rcx, rbx
    rcx = v5789;

    // 0x1816afd16: mov r15, rcx
    r15 = v5805;

    // 0x1816afd42: mov rdx, r14
    rdx = v5524;

    // 0x1816afd45: xor rdx, rax
    rdx = v5845;

    // 0x1816afd4c: mov rsi, rdx
    rsi = v5856;

    // 0x1816afd53: mov rdi, rdx
    rdi = v5856;

    // 0x1816afd56: mov ecx, r10d
    rcx = t127;

    // 0x1816afd8a: mov rdx, r14
    rdx = v5524;

    // 0x1816afd8d: xor rdx, rax
    rdx = v5924;

    // 0x1816afd94: mov rsi, rdx
    rsi = v5935;

    // 0x1816afd9b: mov rdi, rdx
    rdi = v5935;

    // 0x1816afd9e: mov ecx, r10d
    rcx = t128;

    // 0x1816afddd: xor r14, rdx
    r14 = v6024;

    // 0x1816afde4: mov rsi, r14
    rsi = v6033;

    // 0x1816afdeb: mov r9, r14
    r9 = v6033;

    // 0x1816afdee: mov ecx, r10d
    rcx = t129;

    // 0x1816afdf6: shr r9, cl
    r9 = v6051;

    // 0x1816afe13: sub rbx, r15
    rbx = v5779;

    // 0x1816afe23: add r13, rbx
    r13 = v6126;

    // 0x1816afe2a: mov rax, rbx
    rax = v6116;

    // 0x1816afe2d: sub rax, r13
    rax = v6146;

    // 0x1816afe3a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2942;

    // 0x1816afe3e: xor r8, rdx
    r8 = t130;

    // 0x1816afe41: imul r8, rdx
    r8 = t131;

    // 0x1816afe45: mov rsi, r8
    rsi = v6167;

    // 0x1816afe48: shr rsi, 0x3c
    rsi = t132;

    // 0x1816afe4c: mov r9, r8
    r9 = v6167;

    // 0x1816afe56: shr r9, cl
    r9 = t133;

    // 0x1816afe59: mov ecx, esi
    rcx = t134;

    // 0x1816afe5b: shr r9, cl
    r9 = t135;

    // 0x1816afe68: add r15, rax
    r15 = v6203;

    // 0x1816afe6b: xor r9, r8
    r9 = t136;

    // 0x1816afe6e: imul r9, rdx
    r9 = t137;

    // 0x1816afe72: xor r9, qword ptr [rbp - 0x30]
    r9 = t138;

    // 0x1816afe7d: mov rax, qword ptr [rbp - 0x28]
    rax = v2959;

    // 0x1816afe81: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2938;

    // 0x1816afe8f: lea rax, [rbx + r9]
    rax = v6224;

    // 0x1816afe93: sub rax, r13
    rax = v6268;

    // 0x1816afe96: sub rax, r15
    rax = v6270;

    // 0x1816afea3: add r12, rax
    r12 = t139;

    // 0x1816afeb0: mov r10, qword ptr [rbp - 0x50]
    r10 = v3594;

    // 0x1816afeb4: mov rdx, r10
    rdx = v6298;

    // 0x1816afeb7: xor rdx, rax
    rdx = v6296;

    // 0x1816afebe: mov rsi, rdx
    rsi = v6309;

    // 0x1816afec5: mov r11, rdx
    r11 = v6309;

    // 0x1816afee4: mov rdx, r10
    rdx = v6298;

    // 0x1816afee7: xor rdx, rax
    rdx = v6353;

    // 0x1816afeee: mov rsi, rdx
    rsi = v6364;

    // 0x1816afef5: mov r8, rdx
    r8 = v6364;

    // 0x1816aff0a: mov rax, qword ptr [rbp - 0x38]
    rax = v4934;

    // 0x1816aff40: mov rdi, r10
    rdi = v6298;

    // 0x1816aff43: mov rdx, r10
    rdx = v6298;

    // 0x1816aff46: xor rdx, rax
    rdx = v6465;

    // 0x1816aff4d: mov rsi, rdx
    rsi = v6478;

    // 0x1816aff54: mov r8, rdx
    r8 = v6478;

    // 0x1816aff7e: mov rax, rcx
    rax = v6546;

    // 0x1816aff92: mov rdx, rdi
    rdx = v6467;

    // 0x1816aff95: xor rdx, r10
    rdx = v6561;

    // 0x1816aff9c: mov rsi, rdx
    rsi = v6572;

    // 0x1816affa3: mov r8, rdx
    r8 = v6572;

    // 0x1816affb1: shr r8, cl
    r8 = v6591;

    // 0x1816affed: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3594;

    // 0x1816afff1: xor rcx, rdx
    rcx = v6675;

    // 0x1816afff8: mov rsi, rcx
    rsi = v6686;

    // 0x1816affff: mov r14, rcx
    r14 = v6686;

    // 0x1816b0002: mov r8, rcx
    r8 = v6686;

    // 0x1816b0016: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4134;

    // 0x1816b001d: mov edi, dword ptr [rbp - 0xe8]
    rdi = t65;

    // 0x1816b0034: add rbx, r14
    rbx = v6745;

    // 0x1816b0037: sub rbx, r13
    rbx = v6763;

    // 0x1816b003a: sub rbx, r15
    rbx = v6771;

    // 0x1816b003d: sub rbx, r12
    rbx = v6779;

    // 0x1816b004d: mov r11, qword ptr [rbp - 0x100]
    r11 = v3351;

    // 0x1816b0054: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5221;

    // 0x1816b0058: add rcx, r11
    rcx = v6805;

    // 0x1816b005b: add rcx, qword ptr [rbp - 0x118]
    rcx = v6809;

    // 0x1816b0062: add rcx, qword ptr [rbp - 0x110]
    rcx = v6817;

    // 0x1816b0069: add rcx, r13
    rcx = v6825;

    // 0x1816b006c: add rcx, r15
    rcx = v6833;

    // 0x1816b006f: add rcx, r12
    rcx = v6841;

    // 0x1816b0072: mov rdi, rcx
    rdi = v6849;

    // 0x1816b007f: mov r14, rax
    r14 = v6861;

    // 0x1816b008c: mov r9, qword ptr [rbp - 0x68]
    r9 = v4019;

    // 0x1816b0090: mov r8, r9
    r8 = v6876;

    // 0x1816b0093: xor r8, rsi
    r8 = v6874;

    // 0x1816b009a: mov rax, r8
    rax = v6887;

    // 0x1816b00a1: mov r10, r8
    r10 = v6887;

    // 0x1816b00c0: add rdi, rdx
    rdi = v6924;

    // 0x1816b00d1: mov rcx, r9
    rcx = v6876;

    // 0x1816b00d4: xor rcx, rdx
    rcx = v6951;

    // 0x1816b00db: mov rax, rcx
    rax = v6962;

    // 0x1816b00e2: mov r9, rcx
    r9 = v6962;

    // 0x1816b00e5: mov rbx, rcx
    rbx = v6962;

    // 0x1816b0104: mov rax, qword ptr [rbp - 0xa0]
    rax = v3662;

    // 0x1816b011c: mov rax, qword ptr [rbp - 0x78]
    rax = v6098;

    // 0x1816b0120: or rax, qword ptr [rbp - 0x90]
    rax = v5761;

    // 0x1816b0127: or rax, rcx
    rax = v7053;

    // 0x1816b0137: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1816b013e: sub rsi, r8
    rsi = t140;

    // 0x1816b014b: lea rcx, [rsi + rdx]
    rcx = t141;

    // 0x1816b014f: imul rcx, rax
    rcx = v7097;

    // 0x1816b0153: sub rsi, rcx
    rsi = t142;

    // 0x1816b0156: mov r10, rsi
    r10 = v7103;

    // 0x1816b0163: add rsi, r10
    rsi = t143;

    // 0x1816b0166: add rcx, r8
    rcx = t144;

    // 0x1816b0169: mov r12, qword ptr [rbp - 0x70]
    r12 = v6246;

    // 0x1816b017b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2959;

    // 0x1816b0182: sub r8, rcx
    r8 = t145;

    // 0x1816b0185: sub r8, rsi
    r8 = v7148;

    // 0x1816b0192: add r10, r8
    r10 = t146;

    // 0x1816b0195: mov r13, qword ptr [rbp - 0x38]
    r13 = v6410;

    // 0x1816b019d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2942;

    // 0x1816b01a1: sub r8, rcx
    r8 = t147;

    // 0x1816b01a4: sub r8, rsi
    r8 = v7182;

    // 0x1816b01a7: sub r8, r10
    r8 = v7190;

    // 0x1816b01aa: add r8, rdx
    r8 = t148;

    // 0x1816b01ad: add rcx, rsi
    rcx = v7123;

    // 0x1816b01b0: add rcx, r10
    rcx = v7214;

    // 0x1816b01bd: add rdx, rcx
    rdx = t149;

    // 0x1816b01c0: mov rdi, rdx
    rdi = v7232;

    // 0x1816b01c3: mov rsi, rbx
    rsi = v7139;

    // 0x1816b01ce: mov r10, qword ptr [rbp - 0x80]
    r10 = v3209;

    // 0x1816b01d2: mov edx, r10d
    rdx = t21;

    // 0x1816b01d5: shl edx, cl
    rdx = t150;

    // 0x1816b01d7: xor edx, r10d
    rdx = t151;

    // 0x1816b01e2: mov esi, edx
    rsi = t151;

    // 0x1816b01e4: shr esi, cl
    rsi = t152;

    // 0x1816b01e6: xor esi, edx
    rsi = t153;

    // 0x1816b01ef: mov ebx, esi
    rbx = t153;

    // 0x1816b01f1: shl ebx, cl
    rbx = t154;

    // 0x1816b01f3: add rdi, r8
    rdi = v7240;

    // 0x1816b01fa: xor ebx, esi
    rbx = t155;

    // 0x1816b01fc: not ebx
    rbx = t156;

    // 0x1816b0208: imul rcx, rbx
    rcx = t157;

    // 0x1816b020c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3195;

    // 0x1816b0213: sub rcx, rsi
    rcx = t158;

    // 0x1816b0224: imul rdx, rsi
    rdx = t159;

    // 0x1816b0228: sub rbx, rsi
    rbx = t160;

    // 0x1816b022b: add rsi, rcx
    rsi = v7368;

    // 0x1816b022e: sub rdx, rcx
    rdx = v7384;

    // 0x1816b0231: sub rbx, rcx
    rbx = v7388;

    // 0x1816b0238: add rsi, rdx
    rsi = v7396;

    // 0x1816b023b: sub rbx, rdx
    rbx = v7412;

    // 0x1816b0242: add rbx, rsi
    rbx = v7424;

    // 0x1816b0256: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t161;

    // 0x1816b025e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4874;

    // 0x1816b0265: or rdx, qword ptr [rbp - 0x148]
    rdx = t162;

    // 0x1816b026c: setne dl
    rdx = t163;

    // 0x1816b026f: or dl, byte ptr [rbp - 0xc8]
    rdx = t164;

    // 0x1816b0275: movzx edx, dl
    rdx = t165;

    // 0x1816b0278: or rdx, r14
    rdx = v7489;

    // 0x1816b027f: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t166;

    // 0x1816b0287: add rdx, rcx
    rdx = t167;

    // 0x1816b02a8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2807;

    // 0x1816b02ac: mov rsi, rdi
    rsi = v7551;

    // 0x1816b02af: add rsi, rcx
    rsi = v7543;

    // 0x1816b02b2: or rax, r12
    rax = v7069;

    // 0x1816b02b9: add rdx, rax
    rdx = v7534;

    // 0x1816b02bc: add rcx, qword ptr [rbp - 0x88]
    rcx = v5177;

    // 0x1816b02c3: sub rcx, rax
    rcx = v7582;

    // 0x1816b02d7: sub rcx, rax
    rcx = v7590;

    // 0x1816b02da: add rax, rdx
    rax = v7574;

    // 0x1816b02ee: add rdx, rcx
    rdx = v7638;

    // 0x1816b02f8: mov rax, qword ptr [rbp - 0x20]
    rax = v5304;

    // 0x1816b02fe: mov rax, rdi
    rax = v7551;

    // 0x1816b032c: mov r12, r11
    r12 = v6805;

    // 0x1816b0334: mov r10, rsi
    r10 = v7687;

    // 0x1816b037c: mov r11, rax
    r11 = v7792;

    // 0x1816b038a: mov r9, r10
    r9 = v7735;

    // 0x1816b0395: mov rax, qword ptr [rbp - 0xd8]
    rax = v2792;

    // 0x1816b03e8: mov r13, qword ptr [rbp - 0x48]
    r13 = v2938;

    // 0x1816b03fa: mov esi, dword ptr [rbp - 0xf4]
    rsi = t168;

    // 0x1816b0400: and sil, r13b
    rsi = t169;

    // 0x1816b0403: mov ecx, dword ptr [rbp - 0xf8]
    rcx = t170;

    // 0x1816b0409: and cl, sil
    rcx = t171;

    // 0x1816b0416: mov rax, r12
    rax = v7723;

    // 0x1816b041c: add r9, qword ptr [rbp - 0x128]
    r9 = t172;

    // 0x1816b043a: mov edi, r9d
    rdi = t173;

    // 0x1816b043d: sub dil, r8b
    rdi = t174;

    // 0x1816b0467: sub dil, r14b
    rdi = t174;

    // 0x1816b046a: sub dil, r8b
    rdi = t174;

    // 0x1816b046d: sub dil, al
    rdi = t174;

    // 0x1816b0470: mov eax, edi
    rax = t175;

    // 0x1816b0472: mul cl
    rax = t176;

    // 0x1816b0474: mov edi, eax
    rdi = t177;

    // 0x1816b049e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2824;

    // 0x1816b04a5: mov rax, qword ptr [rbp - 0x20]
    rax = v5304;

    // 0x1816b04ba: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2792;

    // 0x1816b04ce: mov r8, qword ptr [rbp - 0x18]
    r8 = v7735;

    // 0x1816b04da: mov rax, qword ptr [rbp - 0x10]
    rax = v7704;

    // 0x1816b04f4: mov r14, r11
    r14 = v8267;

    // 0x1816b0500: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7763;

    // 0x1816b0507: mov r8, r15
    r8 = v8368;

    // 0x1816b0519: mov r13, qword ptr [rbp - 0x160]
    r13 = v5158;

    // 0x1816b0520: mov rax, qword ptr [rbp - 0x88]
    rax = v5177;

    // 0x1816b0530: mov r13, qword ptr [rbp - 0x158]
    r13 = v5192;

    // 0x1816b0559: mov r14, qword ptr [rbp - 0x178]
    r14 = v2673;

    // 0x1816b0560: mov rax, qword ptr [rbp - 0x40]
    rax = v6932;

    // 0x1816b0567: mov rax, qword ptr [rbp - 0x80]
    rax = v7332;

    // 0x1816b056f: mov rax, qword ptr [rbp - 0xb0]
    rax = v7444;

    // 0x1816b057d: mov rax, qword ptr [rbp - 0x68]
    rax = v7513;

    // 0x1816b0588: mov rax, qword ptr [rbp - 0xc8]
    rax = v7642;

    // 0x1816b05c1: mov rax, qword ptr [rbp - 0x10]
    rax = v8324;

    // 0x1816b05c5: mov r11, qword ptr [rbp - 0x18]
    r11 = v8289;

    // 0x1816b05c9: lea rsi, [rax + r11]
    rsi = v8613;

    // 0x1816b05d0: add r8, rcx
    r8 = v8617;

    // 0x1816b05d8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3822;

    // 0x1816b05e5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2824;

    // 0x1816b05f1: mov rdx, rcx
    rdx = v8657;

    // 0x1816b05fe: mov r15, qword ptr [rbp - 0x100]
    r15 = v3351;

    // 0x1816b060f: add rsi, r8
    rsi = v8615;

    // 0x1816b0612: mov rdi, rcx
    rdi = v8678;

    // 0x1816b0620: add r8, rdi
    r8 = v8704;

    // 0x1816b0623: sub r10, r8
    r10 = v8708;

    // 0x1816b0629: sub r10, rax
    r10 = v8731;

    // 0x1816b062c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7792;

    // 0x1816b063a: sub r11, rdi
    r11 = v8756;

    // 0x1816b063d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6098;

    // 0x1816b0645: sub r10, r11
    r10 = v8739;

    // 0x1816b0659: mov rax, qword ptr [rbp - 0x130]
    rax = v6546;

    // 0x1816b0668: shr r9, 8
    r9 = t178;

    // 0x1816b066c: sub r9, rsi
    r9 = t179;

    // 0x1816b066f: sub r9, rdi
    r9 = v8824;

    // 0x1816b0672: sub r9, r11
    r9 = v8832;

    // 0x1816b0675: sub r9, r10
    r9 = v8840;

    // 0x1816b0678: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6410;

    // 0x1816b0687: sub r12, rdi
    r12 = v8869;

    // 0x1816b068a: sub r12, r11
    r12 = v8877;

    // 0x1816b068d: sub r12, r10
    r12 = v8885;

    // 0x1816b0690: sub r12, r9
    r12 = v8893;

    // 0x1816b0697: add rdi, rsi
    rdi = v8686;

    // 0x1816b069a: add rdi, r11
    rdi = v8913;

    // 0x1816b069d: add rdi, r10
    rdi = v8921;

    // 0x1816b06a0: add rdi, r9
    rdi = v8929;

    // 0x1816b06a3: add rdi, r12
    rdi = v8937;

    // 0x1816b06b0: mov rax, rdi
    rax = v8945;

    // 0x1816b06d1: mov rax, r15
    rax = v8668;

    // 0x1816b06d4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2792;

    // 0x1816b0706: mov rax, rdx
    rax = v9013;

    // 0x1816b0714: mov rax, rdx
    rax = v9013;

    // 0x1816b075c: add rax, r13
    rax = v9117;

    // 0x1816b0767: sub r13, rax
    r13 = v9113;

    // 0x1816b0774: add rcx, r13
    rcx = v9139;

    // 0x1816b077f: sub r13, rcx
    r13 = v9131;

    // 0x1816b078c: add rdx, r13
    rdx = v9161;

    // 0x1816b0793: sub r13, rdx
    r13 = v9153;

    // 0x1816b07a0: add rsi, r13
    rsi = v9183;

    // 0x1816b07af: mov r10, qword ptr [rbp - 0x50]
    r10 = v6872;

    // 0x1816b07b3: or r10, rbx
    r10 = v8856;

    // 0x1816b07b6: sub r13, rsi
    r13 = v9175;

    // 0x1816b07c3: add rdi, r13
    rdi = v9222;

    // 0x1816b07ca: mov r8, r9
    r8 = v9107;

    // 0x1816b07cd: add r8, r11
    r8 = v8993;

    // 0x1816b07d0: add r8, rax
    r8 = v9238;

    // 0x1816b07d3: add r8, rcx
    r8 = v9246;

    // 0x1816b07d6: add r8, rdx
    r8 = v9254;

    // 0x1816b07d9: add r8, rsi
    r8 = v9262;

    // 0x1816b07dc: add r8, rdi
    r8 = v9270;

    // 0x1816b07f0: mov r12, r14
    r12 = v8493;

    // 0x1816b07fa: pop rbp
    rbp = v2057;

    // 0x180995132: mov rbp, rsp
    rbp = v9319;

    // 0x18099513c: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180995146: mov ecx, r15d
    rcx = t180;

    // 0x180995149: and ecx, esi
    rcx = t181;

    // 0x18099514b: mov ebx, ecx
    rbx = t181;

    // 0x180995150: lea r13d, [r15 + 0x2340]
    r13 = t182;

    // 0x180995157: and r13d, esi
    r13 = t183;

    // 0x18099515a: mov rcx, r15
    rcx = v9341;

    // 0x18099515d: shr rcx, 0x1e
    rcx = t184;

    // 0x180995165: mov eax, ecx
    rax = t185;

    // 0x180995167: and eax, esi
    rax = t186;

    // 0x180995169: mov edi, eax
    rdi = t186;

    // 0x180995171: mov eax, ecx
    rax = t187;

    // 0x180995173: adc eax, 0
    rax = t188;

    // 0x180995176: mov ecx, eax
    rcx = t188;

    // 0x180995178: and ecx, esi
    rcx = t189;

    // 0x18099517a: shl rax, 0x1e
    rax = t190;

    // 0x18099517e: or r13, rax
    r13 = t191;

    // 0x180995181: mov rax, r15
    rax = v9341;

    // 0x18099518b: shr rax, 0x3c
    rax = t192;

    // 0x180995195: adc al, 0
    rax = t193;

    // 0x180995197: movzx eax, al
    rax = t194;

    // 0x18099519a: shl rax, 0x3c
    rax = t195;

    // 0x1809951a8: and r13, rcx
    r13 = t196;

    // 0x1809951ab: or r13, rax
    r13 = t197;

    // 0x1809951d6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809951ec: sub rcx, r13
    rcx = t198;

    // 0x18099520e: sub rax, r13
    rax = t199;

    // 0x180995215: sub rax, rcx
    rax = v9626;

    // 0x180995218: add rcx, r13
    rcx = v9527;

    // 0x18099521f: mov rdx, qword ptr [r12]
    rdx = v8495;

    // 0x18099522a: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180995233: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18099523f: mov rdx, qword ptr [r12 + 0x78]
    rdx = v8508;

    // 0x18099524b: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18099525a: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180995269: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180995271: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v8534;

    // 0x180995280: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18099529e: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1809952ad: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8547;

    // 0x1809952e9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809952f1: mov r10, qword ptr [r12 + 0x80]
    r10 = v8521;

    // 0x1809952fd: mov rax, r9
    rax = v9743;

    // 0x180995314: xor rdx, r11
    rdx = t200;

    // 0x18099531e: mov rcx, rax
    rcx = v9857;

    // 0x18099532b: add r10, rcx
    r10 = t201;

    // 0x180995350: mov r10, rbx
    r10 = v9853;

    // 0x180995353: mov r11, rbx
    r11 = v9853;

    // 0x180995373: or rcx, r10
    rcx = v9965;

    // 0x180995376: mov rdi, r11
    rdi = v9974;

    // 0x180995398: or r10, rcx
    r10 = v10067;

    // 0x1809953af: mov rdx, rcx
    rdx = v10103;

    // 0x1809953bf: mov r11, qword ptr [rbp - 0x50]
    r11 = v9580;

    // 0x1809953d4: mov rbx, rdi
    rbx = v10148;

    // 0x1809953db: sub rcx, rdx
    rcx = v10156;

    // 0x1809953e1: add rsi, rdx
    rsi = v10185;

    // 0x1809953e4: mov r9, r14
    r9 = v9622;

    // 0x1809953f2: add rsi, rcx
    rsi = v10193;

    // 0x180995416: mov rcx, rbx
    rcx = v10256;

    // 0x180995422: lea r11d, [r15 + rdi]
    r11 = t202;

    // 0x18099542b: and r11d, esi
    r11 = t203;

    // 0x180995434: setb r14b
    r14 = t204;

    // 0x180995438: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9378;

    // 0x18099543c: add edi, r14d
    rdi = t205;

    // 0x18099543f: mov r15, rdi
    r15 = v10305;

    // 0x180995442: shl r15, 0x1e
    r15 = t206;

    // 0x180995446: or r11, r15
    r11 = t207;

    // 0x18099544f: sete dil
    rdi = t208;

    // 0x180995453: and r14b, dil
    r14 = t209;

    // 0x180995456: add r14b, byte ptr [rbp - 0x28]
    r14 = t210;

    // 0x18099545a: movzx edi, r14b
    rdi = t211;

    // 0x18099545e: shl rdi, 0x3c
    rdi = t212;

    // 0x18099546c: and r11, r14
    r11 = t213;

    // 0x18099546f: or r11, rdi
    r11 = t214;

    // 0x180995472: sub rax, rcx
    rax = v9857;

    // 0x180995475: add rax, r11
    rax = t215;

    // 0x180995478: sub rax, r10
    rax = t216;

    // 0x18099547b: add rax, rdx
    rax = t217;

    // 0x1809954aa: mov rsi, rdi
    rsi = v10458;

    // 0x1809954b1: sub rbx, rcx
    rbx = v10256;

    // 0x1809954bb: add r10, rcx
    r10 = v10481;

    // 0x1809954be: sub rbx, rax
    rbx = v10473;

    // 0x1809954c1: add r10, rax
    r10 = v10489;

    // 0x1809954ce: mov r9, qword ptr [rbp - 0x130]
    r9 = v9853;

    // 0x1809954d5: mov r15, r9
    r15 = v10515;

    // 0x1809954d8: xor r15, rdi
    r15 = v10513;

    // 0x1809954df: mov rdx, r15
    rdx = v10526;

    // 0x1809954ed: mov r14, r15
    r14 = v10526;

    // 0x1809954fe: add r10, rbx
    r10 = v10505;

    // 0x180995512: mov rbx, r9
    rbx = v10515;

    // 0x180995515: xor rbx, rdi
    rbx = v10599;

    // 0x18099551c: mov rdx, rbx
    rdx = v10610;

    // 0x180995523: mov r15, rbx
    r15 = v10610;

    // 0x180995551: mov r15, r9
    r15 = v10515;

    // 0x180995554: xor r15, rdi
    r15 = v10670;

    // 0x18099555b: mov rdx, r15
    rdx = v10681;

    // 0x180995569: mov r12, r15
    r12 = v10681;

    // 0x18099559a: mov r15, r9
    r15 = v10515;

    // 0x18099559d: xor r15, rbx
    r15 = v10759;

    // 0x1809955a4: mov rdx, r15
    rdx = v10770;

    // 0x1809955ab: mov r12, r15
    r12 = v10770;

    // 0x1809955d6: mov r15, r14
    r15 = v10830;

    // 0x1809955d9: sub r15, r13
    r15 = t218;

    // 0x1809955e3: mov rdi, r9
    rdi = v10515;

    // 0x1809955e6: mov rdx, r9
    rdx = v10515;

    // 0x18099560b: mov rbx, rdi
    rbx = v10851;

    // 0x180995637: mov rcx, rdi
    rcx = v10851;

    // 0x180995662: mov r9, rax
    r9 = v11044;

    // 0x180995665: sub r11, r13
    r11 = t219;

    // 0x180995668: lea r8, [r15 + r13]
    r8 = v9527;

    // 0x18099566c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9626;

    // 0x180995670: sub rcx, r15
    rcx = v11062;

    // 0x180995673: sub r11, r15
    r11 = v11052;

    // 0x180995676: mov rax, rcx
    rax = v11064;

    // 0x18099567e: add r8, rax
    r8 = v11060;

    // 0x180995681: sub r11, rax
    r11 = v11072;

    // 0x180995684: sub rcx, rax
    rcx = v11064;

    // 0x180995687: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9622;

    // 0x180995692: add r8, r11
    r8 = v11086;

    // 0x18099569c: sub rcx, r11
    rcx = v11102;

    // 0x18099569f: mov rax, qword ptr [rbp - 0x80]
    rax = v10458;

    // 0x1809956b8: mov r11, rax
    r11 = v11164;

    // 0x1809956c4: or r11, rbx
    r11 = v11179;

    // 0x1809956d5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10218;

    // 0x180995705: or r11, rax
    r11 = v11260;

    // 0x18099571d: mov rcx, r10
    rcx = v11247;

    // 0x180995737: or rbx, rcx
    rbx = v11287;

    // 0x18099573c: mov rcx, r10
    rcx = v11247;

    // 0x180995752: or rbx, rax
    rbx = v11398;

    // 0x18099575f: mov r10, qword ptr [rbp - 0x48]
    r10 = v9534;

    // 0x180995766: mov rdi, r14
    rdi = v10830;

    // 0x180995769: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9743;

    // 0x180995784: mov r12, rdi
    r12 = v11427;

    // 0x180995787: mov r13, r9
    r13 = v11050;

    // 0x18099578e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10148;

    // 0x180995795: sub rax, rcx
    rax = v11457;

    // 0x18099579b: mov r9, rdx
    r9 = v11425;

    // 0x18099579e: add r8, rcx
    r8 = v11473;

    // 0x1809957a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9580;

    // 0x1809957a9: add r8, rax
    r8 = v11483;

    // 0x1809957b7: mov rax, rbx
    rax = v11405;

    // 0x1809957c1: add rax, r11
    rax = v11267;

    // 0x1809957d5: mov r8, r10
    r8 = v11414;

    // 0x180995825: mov rdx, rdi
    rdx = v11455;

    // 0x18099582b: sub rax, rcx
    rax = v11656;

    // 0x180995831: add r10, rcx
    r10 = v11672;

    // 0x180995838: add r10, rax
    r10 = v11680;

    // 0x18099584c: mov rax, qword ptr [rbp - 0x78]
    rax = v9867;

    // 0x180995864: sub rdx, r12
    rdx = v11746;

    // 0x18099587c: mov rdi, r9
    rdi = v11481;

    // 0x180995889: add r12, rcx
    r12 = v11789;

    // 0x180995893: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9341;

    // 0x18099589a: lea eax, [r10 + 0x1a28]
    rax = t220;

    // 0x1809958a7: and eax, r9d
    rax = t221;

    // 0x1809958ad: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9378;

    // 0x1809958b1: adc edx, 0
    rdx = t222;

    // 0x1809958b4: mov ecx, edx
    rcx = t222;

    // 0x1809958b6: shl rdx, 0x1e
    rdx = t223;

    // 0x1809958ba: or rax, rdx
    rax = t224;

    // 0x1809958bd: and ecx, r9d
    rcx = t225;

    // 0x1809958c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9473;

    // 0x1809958c7: adc cl, 0
    rcx = t226;

    // 0x1809958ca: movzx ecx, cl
    rcx = t227;

    // 0x1809958cd: shl rcx, 0x3c
    rcx = t228;

    // 0x1809958db: and rax, rdx
    rax = t229;

    // 0x1809958de: or rax, rcx
    rax = t230;

    // 0x1809958e1: sub r14, rax
    r14 = t231;

    // 0x1809958e8: add r14, rax
    r14 = v11923;

    // 0x1809958f8: mov rcx, rdi
    rcx = v11787;

    // 0x1809958fb: sub rcx, r14
    rcx = t232;

    // 0x1809958fe: add rcx, rax
    rcx = t233;

    // 0x180995908: mov rax, rdi
    rax = v11977;

    // 0x18099590b: sub rax, r14
    rax = t234;

    // 0x180995912: sub rcx, rax
    rcx = v11969;

    // 0x180995915: mov r11, rax
    r11 = v11989;

    // 0x180995922: add rax, rcx
    rax = t235;

    // 0x180995932: mov r9, r8
    r9 = v11562;

    // 0x180995935: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9691;

    // 0x18099593c: sub rdx, r14
    rdx = t236;

    // 0x18099593f: add rdx, rcx
    rdx = t237;

    // 0x180995946: sub rdx, r11
    rdx = v12034;

    // 0x180995949: sub rdx, rax
    rdx = v12046;

    // 0x180995956: add r8, rdx
    r8 = t238;

    // 0x180995959: add r11, r14
    r11 = v11942;

    // 0x18099595c: add r11, rax
    r11 = v12072;

    // 0x18099596c: mov rcx, rdi
    rcx = v11977;

    // 0x180995979: imul rcx, rax
    rcx = v12110;

    // 0x180995990: mov r8, qword ptr [rbp - 0x40]
    r8 = v11224;

    // 0x1809959bb: mov r15, r10
    r15 = v11827;

    // 0x1809959be: xor r15, rbx
    r15 = t239;

    // 0x1809959c1: imul r15, rbx
    r15 = t240;

    // 0x1809959c5: mov rdx, r15
    rdx = v12206;

    // 0x1809959c8: shr rdx, 0x3c
    rdx = t241;

    // 0x1809959d3: mov r11, r15
    r11 = v12206;

    // 0x1809959d8: shr r11, cl
    r11 = t242;

    // 0x1809959db: mov ecx, edx
    rcx = t243;

    // 0x1809959dd: shr r11, cl
    r11 = t244;

    // 0x1809959f4: mov r12, r10
    r12 = v11827;

    // 0x1809959f7: xor r12, r14
    r12 = t245;

    // 0x1809959fa: imul r12, r14
    r12 = t246;

    // 0x1809959fe: mov rdx, r12
    rdx = v12282;

    // 0x180995a01: shr rdx, 0x3c
    rdx = t247;

    // 0x180995a05: mov rdi, r12
    rdi = v12282;

    // 0x180995a0a: shr rdi, cl
    rdi = t248;

    // 0x180995a0d: mov ecx, edx
    rcx = t249;

    // 0x180995a0f: shr rdi, cl
    rdi = t250;

    // 0x180995a12: xor r11, r15
    r11 = t251;

    // 0x180995a15: imul r11, rbx
    r11 = t252;

    // 0x180995a19: xor rdi, r12
    rdi = t253;

    // 0x180995a1c: imul rdi, r14
    rdi = t254;

    // 0x180995a20: xor r11, rdi
    r11 = t255;

    // 0x180995a2d: mov r14, r10
    r14 = v11827;

    // 0x180995a30: xor r14, rbx
    r14 = t256;

    // 0x180995a33: imul r14, rbx
    r14 = t257;

    // 0x180995a37: mov rdx, r14
    rdx = v12356;

    // 0x180995a3a: shr rdx, 0x3c
    rdx = t258;

    // 0x180995a3e: mov r15, r14
    r15 = v12356;

    // 0x180995a43: shr r15, cl
    r15 = t259;

    // 0x180995a46: mov ecx, edx
    rcx = t260;

    // 0x180995a48: shr r15, cl
    r15 = t261;

    // 0x180995a55: xor rcx, r11
    rcx = t262;

    // 0x180995a58: xor r15, r14
    r15 = t263;

    // 0x180995a5b: imul r15, rbx
    r15 = t264;

    // 0x180995a5f: xor r15, rdi
    r15 = t265;

    // 0x180995a6c: xor rdx, r15
    rdx = t266;

    // 0x180995a80: mov r11, r13
    r11 = v11449;

    // 0x180995a8a: mov rsi, r9
    rsi = v12022;

    // 0x180995a8d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9580;

    // 0x180995ab9: add r8, r9
    r8 = v12485;

    // 0x180995ac4: or rdx, rcx
    rdx = t267;

    // 0x180995ac7: sete r12b
    r12 = t268;

    // 0x180995ad5: mov r8, r10
    r8 = v11827;

    // 0x180995ad8: mov r15, r10
    r15 = v11827;

    // 0x180995adb: xor r15, r14
    r15 = t269;

    // 0x180995ade: imul r15, r14
    r15 = t270;

    // 0x180995ae2: mov rdx, r15
    rdx = v12532;

    // 0x180995ae5: shr rdx, 0x3c
    rdx = t271;

    // 0x180995ae9: mov r13, r15
    r13 = v12532;

    // 0x180995aee: shr r13, cl
    r13 = t272;

    // 0x180995af1: mov ecx, edx
    rcx = t273;

    // 0x180995af3: shr r13, cl
    r13 = t274;

    // 0x180995af6: xor r13, r15
    r13 = t275;

    // 0x180995af9: imul r13, r14
    r13 = t276;

    // 0x180995afd: and r12b, bl
    r12 = t277;

    // 0x180995b00: xor r13, rdi
    r13 = t278;

    // 0x180995b12: sete dl
    rdx = t279;

    // 0x180995b15: mov r10, rdx
    r10 = v12608;

    // 0x180995b22: mov rcx, r8
    rcx = v12521;

    // 0x180995b25: xor rcx, r14
    rcx = t280;

    // 0x180995b28: imul rcx, r14
    rcx = t281;

    // 0x180995b2c: mov rdx, rcx
    rdx = v12623;

    // 0x180995b2f: shr rdx, 0x3c
    rdx = t282;

    // 0x180995b33: mov r8, rcx
    r8 = v12623;

    // 0x180995b36: mov rbx, rcx
    rbx = v12623;

    // 0x180995b3b: shr r8, cl
    r8 = t283;

    // 0x180995b3e: mov ecx, edx
    rcx = t284;

    // 0x180995b40: shr r8, cl
    r8 = t285;

    // 0x180995b43: xor r8, rbx
    r8 = t286;

    // 0x180995b46: imul r8, r14
    r8 = t287;

    // 0x180995b4a: xor r8, rdi
    r8 = t288;

    // 0x180995b4d: mov rbx, r8
    rbx = v12670;

    // 0x180995b61: mov r8, qword ptr [rbp - 0x120]
    r8 = v9797;

    // 0x180995b68: mov r14, r8
    r14 = v12692;

    // 0x180995b6b: xor r14, rdi
    r14 = v12690;

    // 0x180995b72: mov rax, r14
    rax = v12703;

    // 0x180995b81: mov r13, r14
    r13 = v12703;

    // 0x180995baa: mov r14, r8
    r14 = v12692;

    // 0x180995bad: mov r12, r8
    r12 = v12692;

    // 0x180995bb0: xor r14, rdi
    r14 = v12784;

    // 0x180995bb7: mov rax, r14
    rax = v12797;

    // 0x180995bbe: mov r15, r14
    r15 = v12797;

    // 0x180995bd2: sub r9, qword ptr [rbp - 0x10]
    r9 = v12481;

    // 0x180995be0: add rcx, rbx
    rcx = t289;

    // 0x180995be3: add rcx, r9
    rcx = v12851;

    // 0x180995bf3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9622;

    // 0x180995bfd: sub r9, rcx
    r9 = v12841;

    // 0x180995c0a: add rcx, r9
    rcx = v12901;

    // 0x180995c18: mov r10, rcx
    r10 = v12924;

    // 0x180995c2b: sete bl
    rbx = t290;

    // 0x180995c3b: mov rax, r12
    rax = v12788;

    // 0x180995c3e: xor rax, r14
    rax = v12953;

    // 0x180995c45: mov rdi, rax
    rdi = v12964;

    // 0x180995c4c: mov r15, rax
    r15 = v12964;

    // 0x180995c59: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11116;

    // 0x180995c60: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11145;

    // 0x180995c64: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v11541;

    // 0x180995c8b: mov r15, rcx
    r15 = v13049;

    // 0x180995c9f: mov rdi, r12
    rdi = v12788;

    // 0x180995ca2: xor rdi, rax
    rdi = v13064;

    // 0x180995ca9: mov rsi, rdi
    rsi = v13075;

    // 0x180995cb0: mov r14, rdi
    r14 = v13075;

    // 0x180995cc4: mov eax, ebx
    rax = t291;

    // 0x180995cc6: and al, r15b
    rax = t292;

    // 0x180995cc9: and al, r8b
    rax = t292;

    // 0x180995d07: mov r14, r12
    r14 = v12788;

    // 0x180995d0a: xor r14, rdi
    r14 = v13177;

    // 0x180995d11: mov rsi, r14
    rsi = v13188;

    // 0x180995d18: mov r8, r14
    r8 = v13188;

    // 0x180995d2f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11497;

    // 0x180995d48: lea rcx, [r9 + r8]
    rcx = v13255;

    // 0x180995d4c: mov rdx, r10
    rdx = v12928;

    // 0x180995d56: sub rcx, r10
    rcx = v13273;

    // 0x180995d7e: mov rdi, r9
    rdi = v12893;

    // 0x180995d81: sub rdi, rax
    rdi = v13343;

    // 0x180995d8e: mov r15, r12
    r15 = v12788;

    // 0x180995d91: xor r15, r14
    r15 = v13353;

    // 0x180995d98: mov rsi, r15
    rsi = v13364;

    // 0x180995d9f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9534;

    // 0x180995dab: mov r13, r15
    r13 = v13364;

    // 0x180995dc2: add r8, rdi
    r8 = v13416;

    // 0x180995dd6: mov r14, r12
    r14 = v12788;

    // 0x180995dd9: xor r14, rdi
    r14 = v13437;

    // 0x180995de0: mov rsi, r14
    rsi = v13448;

    // 0x180995de7: mov r15, r14
    r15 = v13448;

    // 0x180995e15: mov rsi, r12
    rsi = v12788;

    // 0x180995e18: xor rsi, rdi
    rsi = v13508;

    // 0x180995e1f: mov rax, rsi
    rax = v13519;

    // 0x180995e26: mov r15, rsi
    r15 = v13519;

    // 0x180995e54: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10458;

    // 0x180995e76: mov rdi, r12
    rdi = v12788;

    // 0x180995e79: xor rdi, rax
    rdi = v13629;

    // 0x180995e80: mov rsi, rdi
    rsi = v13640;

    // 0x180995e87: mov r15, rdi
    r15 = v13640;

    // 0x180995e9e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11692;

    // 0x180995ea9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11762;

    // 0x180995ead: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11808;

    // 0x180995ed2: mov rax, qword ptr [rbp - 0x98]
    rax = v12080;

    // 0x180995ed9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12135;

    // 0x180995ef6: mov rdx, rcx
    rdx = v13777;

    // 0x180995f03: xor r12, rax
    r12 = v13786;

    // 0x180995f0a: mov rsi, r12
    rsi = v13795;

    // 0x180995f11: mov r14, r12
    r14 = v13795;

    // 0x180995f28: add r14, r9
    r14 = v13839;

    // 0x180995f2b: sub r14, qword ptr [rbp - 0x170]
    r14 = v13846;

    // 0x180995f32: sub r14, r10
    r14 = v13854;

    // 0x180995f35: sub r14, r8
    r14 = v13862;

    // 0x180995f45: add r11, qword ptr [rbp - 0x160]
    r11 = v9665;

    // 0x180995f4c: add r11, qword ptr [rbp - 0x10]
    r11 = v13888;

    // 0x180995f50: add r11, qword ptr [rbp - 0x180]
    r11 = v13896;

    // 0x180995f57: add r11, qword ptr [rbp - 0x178]
    r11 = v13904;

    // 0x180995f5e: add r11, r8
    r11 = v13912;

    // 0x180995f6e: mov r11, rdx
    r11 = v13784;

    // 0x180995f7c: add rcx, rax
    rcx = v13930;

    // 0x180995f8d: mov r12, qword ptr [rbp - 0x48]
    r12 = v9534;

    // 0x180995f9e: mov r8, qword ptr [rbp - 0x68]
    r8 = v9678;

    // 0x180995fa2: imul rcx, r8
    rcx = t293;

    // 0x180995fb0: mov rsi, rdx
    rsi = v13993;

    // 0x180995fb6: add rcx, rsi
    rcx = t294;

    // 0x180995fb9: mov r14, qword ptr [rbp - 0x118]
    r14 = v11449;

    // 0x180995fc4: add rax, rcx
    rax = v13978;

    // 0x180995fc7: sub r8, rax
    r8 = t295;

    // 0x180995fca: add r8, rdx
    r8 = t296;

    // 0x180995fe7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9717;

    // 0x180995fee: xor rdx, r9
    rdx = t297;

    // 0x180995ff1: add rdx, rsi
    rdx = t298;

    // 0x180995ff4: mov r13, qword ptr [rbp - 0x58]
    r13 = v12755;

    // 0x180995ff8: mov rsi, r13
    rsi = v14079;

    // 0x180995ffb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12451;

    // 0x180995fff: or rsi, rdi
    rsi = v14083;

    // 0x18099600d: sub rdx, rsi
    rdx = v14071;

    // 0x180996010: sub rdx, rcx
    rdx = v14107;

    // 0x180996013: sub r8, rsi
    r8 = v14035;

    // 0x180996016: add rsi, rax
    rsi = v14019;

    // 0x180996019: mov rax, qword ptr [rbp - 0x20]
    rax = v13308;

    // 0x18099601d: or rax, qword ptr [rbp - 0x28]
    rax = v12911;

    // 0x180996025: mov r10, rax
    r10 = v14141;

    // 0x180996028: sub r8, rdx
    r8 = v14123;

    // 0x18099602b: add rsi, rdx
    rsi = v14131;

    // 0x18099603b: mov rax, r11
    rax = v13938;

    // 0x18099603e: or rax, qword ptr [rbp - 0x70]
    rax = v13603;

    // 0x180996046: mov rbx, rax
    rbx = v14182;

    // 0x180996049: add rcx, r8
    rcx = v14172;

    // 0x18099606d: xor rcx, r9
    rcx = t299;

    // 0x180996070: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11247;

    // 0x180996074: sub rsi, rcx
    rsi = t300;

    // 0x180996077: mov r9, r14
    r9 = v14013;

    // 0x18099607e: add rsi, rcx
    rsi = v14233;

    // 0x180996081: mov r15, qword ptr [rbp - 0x158]
    r15 = v9885;

    // 0x180996088: sub r15, rsi
    r15 = t301;

    // 0x18099608f: mov r11, rdi
    r11 = v14083;

    // 0x180996092: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9704;

    // 0x180996099: sub rdx, rsi
    rdx = t302;

    // 0x18099609c: sub rdx, r15
    rdx = v14282;

    // 0x18099609f: mov rax, qword ptr [rbp - 0x18]
    rax = v13758;

    // 0x1809960a3: sub rax, rsi
    rax = t303;

    // 0x1809960a6: sub rax, r15
    rax = v14300;

    // 0x1809960a9: add r15, rsi
    r15 = v14256;

    // 0x1809960ac: mov rcx, rdx
    rcx = v14290;

    // 0x1809960af: mov r8, r13
    r8 = v14079;

    // 0x1809960b6: sub rax, rcx
    rax = v14308;

    // 0x1809960b9: sub rdx, rcx
    rdx = v14290;

    // 0x1809960bc: add r15, rcx
    r15 = v14316;

    // 0x1809960c3: mov r14, r10
    r14 = v14152;

    // 0x1809960c6: sub rdx, rax
    rdx = v14340;

    // 0x1809960c9: add r15, rax
    r15 = v14348;

    // 0x1809960d0: add r15, rdx
    r15 = v14370;

    // 0x1809960da: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9924;

    // 0x1809960eb: add rsi, r15
    rsi = t304;

    // 0x1809960ee: mov rax, r9
    rax = v14250;

    // 0x1809960f1: mov r10, r9
    r10 = v14250;

    // 0x1809960f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11715;

    // 0x180996106: mov rdi, qword ptr [rbp - 0x100]
    rdi = v9758;

    // 0x18099610d: lea rcx, [r9 + rdi]
    rcx = t305;

    // 0x180996111: sub rcx, rax
    rcx = v14433;

    // 0x180996118: mov r13, r11
    r13 = v14278;

    // 0x18099611f: add rax, qword ptr [rbp - 0x78]
    rax = v9867;

    // 0x180996137: sub rdx, rcx
    rdx = v14479;

    // 0x18099613a: mov rcx, rsi
    rcx = v14405;

    // 0x18099613d: sub rcx, r11
    rcx = v14495;

    // 0x180996140: mov rax, rcx
    rax = v14497;

    // 0x180996143: mov rsi, rcx
    rsi = v14497;

    // 0x18099614a: mov r12, r8
    r12 = v14326;

    // 0x18099614d: sub rdx, rax
    rdx = v14487;

    // 0x18099615d: sub rsi, rax
    rsi = v14507;

    // 0x180996160: mov r8, qword ptr [rbp - 0xb8]
    r8 = v11789;

    // 0x180996167: add r11, r8
    r11 = v14541;

    // 0x18099616a: add r11, rax
    r11 = v14543;

    // 0x180996178: sub rsi, rcx
    rsi = v14533;

    // 0x18099617b: add r11, rcx
    r11 = v14551;

    // 0x180996186: add r11, rsi
    r11 = v14582;

    // 0x180996190: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9730;

    // 0x180996197: add r15, rsi
    r15 = t306;

    // 0x18099619a: add r15, qword ptr [rbp - 0xf0]
    r15 = t307;

    // 0x1809961ab: imul rax, rsi
    rax = t308;

    // 0x1809961af: add rax, r9
    rax = t309;

    // 0x1809961bc: imul rcx, rsi
    rcx = t310;

    // 0x1809961c0: add rcx, r9
    rcx = t311;

    // 0x1809961c3: mov rsi, r10
    rsi = v14415;

    // 0x1809961c6: or rsi, r13
    rsi = v14447;

    // 0x1809961cd: sub rax, rsi
    rax = v14648;

    // 0x1809961d0: sub r15, rsi
    r15 = v14634;

    // 0x1809961d3: sub rcx, rsi
    rcx = v14662;

    // 0x1809961d6: add rsi, r8
    rsi = v14541;

    // 0x1809961dd: sub r15, rax
    r15 = v14691;

    // 0x1809961e0: sub rcx, rax
    rcx = v14699;

    // 0x1809961e3: add rsi, rax
    rsi = v14707;

    // 0x1809961ea: sub rcx, r15
    rcx = v14727;

    // 0x1809961ed: add rsi, r15
    rsi = v14735;

    // 0x1809961f4: add rsi, rcx
    rsi = v14755;

    // 0x1809961f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v13758;

    // 0x1809961fb: lea eax, [r9 + rdi]
    rax = t312;

    // 0x1809961ff: mov ecx, eax
    rcx = t312;

    // 0x180996201: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9567;

    // 0x180996208: lea r15d, [rax + rdx]
    r15 = t313;

    // 0x18099620c: and eax, edx
    rax = t314;

    // 0x18099620e: mov r8, rdx
    r8 = v14782;

    // 0x18099621e: lea eax, [rdx + rax*2]
    rax = t315;

    // 0x180996221: mov r10d, r15d
    r10 = t313;

    // 0x180996224: sub r15d, eax
    r15 = t316;

    // 0x180996231: mov rax, qword ptr [rbp - 0x150]
    rax = v9784;

    // 0x180996238: and rax, rdx
    rax = t317;

    // 0x180996242: mov rdx, r8
    rdx = v14795;

    // 0x180996245: mov ebx, edx
    rbx = t318;

    // 0x18099624c: and ebx, eax
    rbx = t319;

    // 0x18099624e: mov r8d, edi
    r8 = t320;

    // 0x180996251: and r8d, eax
    r8 = t321;

    // 0x180996254: and ecx, eax
    rcx = t322;

    // 0x180996256: and r10d, eax
    r10 = t323;

    // 0x180996259: and r15d, eax
    r15 = t324;

    // 0x180996266: mov rax, rdx
    rax = v14849;

    // 0x180996269: mov r14, rdx
    r14 = v14849;

    // 0x18099626c: shr rax, 0x1e
    rax = t325;

    // 0x180996270: mov edx, eax
    rdx = t326;

    // 0x180996272: and edx, r11d
    rdx = t327;

    // 0x180996278: mov rdx, rdi
    rdx = v14431;

    // 0x18099627b: shr rdx, 0x1e
    rdx = t328;

    // 0x18099627f: mov edi, edx
    rdi = t329;

    // 0x180996281: and edi, r11d
    rdi = t330;

    // 0x180996299: seta r13b
    r13 = t331;

    // 0x1809962a0: add edx, r9d
    rdx = t332;

    // 0x1809962a3: mov r8, r14
    r8 = v14910;

    // 0x1809962a6: mov r12, r14
    r12 = v14910;

    // 0x1809962a9: shr r8, 0x1d
    r8 = t333;

    // 0x1809962ad: shr ecx, 0x1d
    rcx = t334;

    // 0x1809962b0: lea ebx, [rcx + rdx*2]
    rbx = t335;

    // 0x1809962b3: and ebx, r8d
    rbx = t336;

    // 0x1809962b6: lea r8d, [rdx + r13]
    r8 = t337;

    // 0x1809962be: mov ecx, edx
    rcx = t332;

    // 0x1809962c0: and ecx, r11d
    rcx = t338;

    // 0x1809962c3: add eax, r8d
    rax = t339;

    // 0x1809962c6: mov r14d, eax
    r14 = t339;

    // 0x1809962c9: and r14d, r11d
    r14 = t340;

    // 0x1809962d1: seta dl
    rdx = t341;

    // 0x1809962d4: add ebx, edx
    rbx = t342;

    // 0x1809962d6: sub eax, ebx
    rax = t343;

    // 0x1809962d8: and r11d, eax
    r11 = t344;

    // 0x1809962db: shl rax, 0x1e
    rax = t345;

    // 0x1809962df: or r15, rax
    r15 = t346;

    // 0x1809962e2: shr r12, 0x3c
    r12 = t347;

    // 0x1809962ed: mov r8, qword ptr [rbp - 0x18]
    r8 = v13758;

    // 0x1809962f5: mov rax, qword ptr [rbp - 0x100]
    rax = v9758;

    // 0x1809962fc: shr rax, 0x3c
    rax = t348;

    // 0x180996306: seta r10b
    r10 = t349;

    // 0x180996323: mov r10, qword ptr [rbp - 0x138]
    r10 = v10083;

    // 0x18099632a: mov r9, qword ptr [rbp - 0x188]
    r9 = v12120;

    // 0x180996343: sete r10b
    r10 = t350;

    // 0x180996347: add al, r8b
    rax = v15170;

    // 0x18099634a: add al, dil
    rax = v15244;

    // 0x18099634d: shr ecx, 0x1d
    rcx = t351;

    // 0x180996350: lea edi, [rax + rax]
    rdi = t352;

    // 0x180996353: or cl, dil
    rcx = t353;

    // 0x180996356: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9567;

    // 0x18099635d: shr rdi, 0x3b
    rdi = t354;

    // 0x180996361: and cl, dil
    rcx = t355;

    // 0x180996364: and r13b, r10b
    r13 = t356;

    // 0x180996367: or r13b, byte ptr [rbp - 0x38]
    r13 = t357;

    // 0x18099636e: mov r12, qword ptr [rbp - 0x198]
    r12 = v9304;

    // 0x180996375: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13955;

    // 0x18099637d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14195;

    // 0x180996389: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v14382;

    // 0x180996395: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14605;

    // 0x1809963a4: seta dil
    rdi = t358;

    // 0x1809963b6: sete bl
    rbx = t359;

    // 0x1809963b9: and dl, bl
    rdx = t360;

    // 0x1809963bb: or dl, dil
    rdx = t361;

    // 0x1809963be: add dl, cl
    rdx = t362;

    // 0x1809963c0: add al, byte ptr [rbp - 0xb8]
    rax = t363;

    // 0x1809963c6: add al, r13b
    rax = t364;

    // 0x1809963c9: sub al, dl
    rax = t365;

    // 0x1809963cb: movzx eax, al
    rax = t366;

    // 0x1809963ce: shl rax, 0x3c
    rax = t367;

    // 0x1809963dc: and rcx, r15
    rcx = t368;

    // 0x1809963df: or rcx, rax
    rcx = t369;

    // 0x1809963ec: and rax, rcx
    rax = t370;

    // 0x1809963ef: imul rax, qword ptr [rbp - 0xd8]
    rax = t371;

    // 0x1809963f7: mov rsi, rax
    rsi = v15474;

    // 0x1809963fa: shr rcx, 0x24
    rcx = t372;

    // 0x1809963fe: mov rax, rcx
    rax = v15480;

    // 0x180996401: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9784;

    // 0x180996408: mov ecx, edx
    rcx = t373;

    // 0x18099640a: imul ecx, eax
    rcx = t374;

    // 0x18099640d: mov rax, rdx
    rax = v15489;

    // 0x180996410: mov rdi, rdx
    rdi = v15489;

    // 0x180996413: shr rax, 0x24
    rax = t375;

    // 0x180996417: imul eax, r15d
    rax = t376;

    // 0x18099641b: add eax, ecx
    rax = t377;

    // 0x18099641d: shl rax, 0x24
    rax = t378;

    // 0x180996421: add rax, rsi
    rax = t379;

    // 0x180996433: sub rcx, rax
    rcx = t380;

    // 0x180996436: mov rbx, qword ptr [rbp - 0x118]
    rbx = v11449;

    // 0x180996441: add rcx, rax
    rcx = v15531;

    // 0x180996444: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9745;

    // 0x18099644b: sub rdx, rcx
    rdx = t381;

    // 0x18099644e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14085;

    // 0x180996459: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9730;

    // 0x180996460: sub rsi, rcx
    rsi = t382;

    // 0x180996463: add rcx, r8
    rcx = v15559;

    // 0x180996466: sub rsi, r8
    rsi = v15585;

    // 0x180996469: sub rdx, r8
    rdx = v15569;

    // 0x18099646c: mov r10, qword ptr [rbp - 0x90]
    r10 = v14360;

    // 0x180996477: add rcx, rsi
    rcx = v15593;

    // 0x18099647a: sub rdx, rsi
    rdx = v15609;

    // 0x180996482: add rdx, rcx
    rdx = v15623;

    // 0x18099648d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9534;

    // 0x180996497: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9758;

    // 0x18099649e: add ecx, esi
    rcx = t383;

    // 0x1809964a0: add ecx, 0x66aee0f5
    rcx = t384;

    // 0x1809964b0: imul rdx, rcx
    rdx = t385;

    // 0x1809964b4: mov r8, qword ptr [rbp - 0x28]
    r8 = v12911;

    // 0x1809964b8: mov r13, qword ptr [rbp - 0x60]
    r13 = v12451;

    // 0x1809964bc: or r8, r13
    r8 = v15699;

    // 0x1809964bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v12755;

    // 0x1809964c3: or r8, r9
    r8 = v15708;

    // 0x1809964c6: mov rcx, r8
    rcx = v15710;

    // 0x1809964c9: or rcx, qword ptr [rbp - 0x20]
    rcx = v13308;

    // 0x1809964cd: or rcx, rbx
    rcx = v15553;

    // 0x1809964d0: sub rsi, rax
    rsi = t386;

    // 0x1809964d7: sub rdx, rax
    rdx = t387;

    // 0x1809964da: add rax, rcx
    rax = v15531;

    // 0x1809964dd: sub rdx, rcx
    rdx = v15745;

    // 0x1809964e0: sub rsi, rcx
    rsi = v15733;

    // 0x1809964e3: mov r14, qword ptr [rbp - 0x70]
    r14 = v13603;

    // 0x1809964eb: add rax, rdx
    rax = v15753;

    // 0x1809964ee: sub rsi, rdx
    rsi = v15769;

    // 0x1809964f1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v13784;

    // 0x1809964fc: add rsi, rax
    rsi = v15783;

    // 0x180996510: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v9771;

    // 0x180996517: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13758;

    // 0x18099651b: sub rcx, rdx
    rcx = v15833;

    // 0x180996524: or rax, r15
    rax = v15847;

    // 0x180996527: imul rax, rcx
    rax = v15837;

    // 0x18099652b: add rax, rdx
    rax = v15861;

    // 0x180996536: mov rax, qword ptr [rbp - 0x88]
    rax = v9743;

    // 0x18099653d: sub rax, rdi
    rax = t388;

    // 0x180996540: add rax, qword ptr [rbp - 0x78]
    rax = t389;

    // 0x180996544: mov rcx, rax
    rcx = v15894;

    // 0x180996551: add rax, rcx
    rax = t390;

    // 0x180996562: imul rcx, rdi
    rcx = t391;

    // 0x180996566: sub rcx, rax
    rcx = v15920;

    // 0x18099656d: add rcx, rax
    rcx = v15914;

    // 0x180996570: add rdi, rcx
    rdi = v15501;

    // 0x18099657a: add rcx, rdi
    rcx = v15944;

    // 0x18099658f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9853;

    // 0x18099659a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v11267;

    // 0x1809965a8: add rax, rcx
    rax = v15991;

    // 0x1809965bc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9797;

    // 0x1809965ca: sub rcx, rdi
    rcx = v16033;

    // 0x1809965de: sub rdx, rdi
    rdx = v16055;

    // 0x1809965e4: sub rsi, rdi
    rsi = v16071;

    // 0x1809965e7: add rdi, rax
    rdi = v16005;

    // 0x1809965ea: mov r11, r9
    r11 = v15708;

    // 0x1809965f1: sub rdx, rcx
    rdx = v16063;

    // 0x1809965f4: sub rsi, rcx
    rsi = v16079;

    // 0x1809965f7: add rdi, rcx
    rdi = v16087;

    // 0x1809965fa: mov rax, rdx
    rax = v16101;

    // 0x180996601: sub rsi, rax
    rsi = v16109;

    // 0x180996604: sub rdx, rax
    rdx = v16101;

    // 0x180996607: mov rcx, rdi
    rcx = v16117;

    // 0x18099660a: add rcx, rax
    rcx = v16147;

    // 0x180996611: sub rdx, rsi
    rdx = v16139;

    // 0x180996614: add rcx, rsi
    rcx = v16149;

    // 0x18099661b: add rcx, rdx
    rcx = v16169;

    // 0x180996630: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9567;

    // 0x180996637: imul rax, rcx
    rax = t392;

    // 0x180996645: imul rdx, rcx
    rdx = t393;

    // 0x180996649: mov r9, qword ptr [rbp - 0x40]
    r9 = v11224;

    // 0x18099664d: sub rcx, r9
    rcx = v16202;

    // 0x180996650: mov rsi, rbx
    rsi = v15553;

    // 0x180996657: add r9, rsi
    r9 = v16226;

    // 0x18099665a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9885;

    // 0x180996661: sub rdi, r9
    rdi = v16238;

    // 0x180996668: add rsi, rdi
    rsi = v16248;

    // 0x18099666b: sub rcx, rsi
    rcx = v16216;

    // 0x18099666e: sub rax, r9
    rax = v16204;

    // 0x180996671: sub rax, rdi
    rax = v16268;

    // 0x180996674: sub rdx, r9
    rdx = v16210;

    // 0x180996677: sub rdx, rdi
    rdx = v16284;

    // 0x18099667a: mov rsi, rdi
    rsi = v16248;

    // 0x18099667d: add rsi, r9
    rsi = v16230;

    // 0x180996684: sub rcx, rax
    rcx = v16260;

    // 0x180996687: sub rdx, rax
    rdx = v16292;

    // 0x18099668a: add rsi, rax
    rsi = v16310;

    // 0x180996691: sub rdx, r10
    rdx = v16322;

    // 0x180996694: sub rcx, r10
    rcx = v16314;

    // 0x180996697: add rsi, r10
    rsi = v16338;

    // 0x18099669e: sub rcx, rdx
    rcx = v16350;

    // 0x1809966a1: add rsi, rdx
    rsi = v16366;

    // 0x1809966a8: add rsi, rcx
    rsi = v16386;

    // 0x1809966b3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v9823;

    // 0x1809966cb: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v9810;

    // 0x1809966e5: mov rax, qword ptr [rbp - 0x50]
    rax = v9580;

    // 0x1809966e9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9622;

    // 0x1809966f6: mov r9, qword ptr [rbp - 0x48]
    r9 = v9534;

    // 0x1809966fd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10458;

    // 0x180996718: mov rax, qword ptr [rbp - 0xc0]
    rax = v13049;

    // 0x180996729: or rax, rbx
    rax = v15553;

    // 0x180996733: add rdx, rsi
    rdx = v16544;

    // 0x180996736: add rax, qword ptr [rbp - 0x148]
    rax = v11591;

    // 0x180996754: or r8, qword ptr [rbp - 0x68]
    r8 = v14193;

    // 0x180996780: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13308;

    // 0x180996784: or r8, rbx
    r8 = v16637;

    // 0x18099678a: or r8, rax
    r8 = v16646;

    // 0x180996797: imul rax, r8
    rax = v16655;

    // 0x1809967c2: add rax, qword ptr [rbp - 0xd0]
    rax = t394;

    // 0x1809967cd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13255;

    // 0x1809967d4: sub rdx, rax
    rdx = v16700;

    // 0x1809967e8: mov rsi, qword ptr [rbp - 0x160]
    rsi = v9665;

    // 0x1809967ef: add rax, rsi
    rax = v16724;

    // 0x1809967f2: add rax, rcx
    rax = v16726;

    // 0x180996813: add rdx, rcx
    rdx = v16754;

    // 0x18099683d: mov rsi, rdi
    rsi = v16624;

    // 0x180996840: add rax, rdi
    rax = v16806;

    // 0x180996847: sub rsi, rax
    rsi = v16808;

    // 0x180996854: add rcx, rsi
    rcx = v16830;

    // 0x18099685b: sub rsi, rcx
    rsi = v16822;

    // 0x180996868: add rdx, rsi
    rdx = v16852;

    // 0x180996870: sub rsi, rdx
    rsi = v16844;

    // 0x180996873: mov r9, rsi
    r9 = v16866;

    // 0x180996880: add rsi, r9
    rsi = v16876;

    // 0x180996887: sub r9, rsi
    r9 = v16874;

    // 0x180996894: add rdi, r9
    rdi = v16898;

    // 0x18099689b: sub r9, rdi
    r9 = v16890;

    // 0x1809968a8: add r8, r9
    r8 = v16920;

    // 0x1809968af: mov r9, r10
    r9 = v16620;

    // 0x1809968b2: add r9, qword ptr [rbp - 0x168]
    r9 = v9691;

    // 0x1809968b9: add r9, rax
    r9 = v16936;

    // 0x1809968bc: add r9, rcx
    r9 = v16944;

    // 0x1809968bf: add r9, rdx
    r9 = v16952;

    // 0x1809968c2: add r9, rsi
    r9 = v16960;

    // 0x1809968c5: add r9, rdi
    r9 = v16968;

    // 0x1809968c8: add r9, r8
    r9 = v16976;

    // 0x1809968e3: pop rbp
    rbp = v9314;

    // 0x1803b7533: mov rsp, r12
    rsp = v15316;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15331;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15344;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15357;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14767;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15643;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15805;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15865;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15964;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16181;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16390;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v16671;

    // 0x180197317: mov rax, r9
    rax = v17064;

    // 0x18019731a: mov rsi, rcx
    rsi = v17050;

    // 0x180197327: mov r10, rcx
    r10 = v17050;

    // 0x18019732a: imul r10, r9
    r10 = t395;

    // 0x18019732e: mov r14, r10
    r14 = v17190;

    // 0x180197331: shr r14, 0x20
    r14 = t396;

    // 0x180197335: mov rcx, r10
    rcx = v17190;

    // 0x180197338: shr rcx, 0x3c
    rcx = t397;

    // 0x18019733c: shr r14, cl
    r14 = t398;

    // 0x18019733f: mov ebx, r8d
    rbx = 0x20;

    // 0x180197342: mov rdi, rdx
    rdi = v17052;

    // 0x180197345: xor r14, r10
    r14 = t399;

    // 0x180197348: imul r14, r9
    r14 = t400;

    // 0x18019734c: xor r14, rsi
    r14 = t401;

    // 0x180197359: imul rcx, r14
    rcx = t402;

    // 0x180197367: xor r9, rsi
    r9 = t403;

    // 0x18019736a: xor r9, rcx
    r9 = t404;

    // 0x18019736d: imul ecx, r14d, 0x76529438
    rcx = t405;

    // 0x180197374: xor ecx, 0x3e0f6eb4
    rcx = t406;

    // 0x180197384: imul rdx, r14
    rdx = t407;

    // 0x18019738f: sub r10, rdx
    r10 = t408;

    // 0x180197392: lea rdx, [rsp + 0x20]
    rdx = 0x7fff001fedc0;

    // 0x180197397: mov r8, rax
    r8 = v17182;

    // 0x18019739a: call r10
    rsp = 0x7fff001fed98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee7f = t416;
    *(uint8_t*)0x7fff001fee7e = t417;
    *(uint8_t*)0x7fff001fee7d = t418;
    *(uint8_t*)0x7fff001fee7c = t419;
    *(uint8_t*)0x7fff001fee7b = t420;
    *(uint8_t*)0x7fff001fee7a = t421;
    *(uint8_t*)0x7fff001fee79 = t422;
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
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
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
    *(uint8_t*)0x7fff001feebf = t430;
    *(uint8_t*)0x7fff001feebe = t431;
    *(uint8_t*)0x7fff001feebd = t432;
    *(uint8_t*)0x7fff001feebc = t433;
    *(uint8_t*)0x7fff001feebb = t434;
    *(uint8_t*)0x7fff001feeba = t435;
    *(uint8_t*)0x7fff001feeb9 = t436;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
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
    *(uint8_t*)0x7fff001feee7 = t444;
    *(uint8_t*)0x7fff001feee6 = t445;
    *(uint8_t*)0x7fff001feee5 = t446;
    *(uint8_t*)0x7fff001feee4 = t447;
    *(uint8_t*)0x7fff001feee3 = t448;
    *(uint8_t*)0x7fff001feee2 = t449;
    *(uint8_t*)0x7fff001feee1 = t450;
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
    *(uint8_t*)0x7fff001feeff = t451;
    *(uint8_t*)0x7fff001feefe = t452;
    *(uint8_t*)0x7fff001feefd = t453;
    *(uint8_t*)0x7fff001feefc = t454;
    *(uint8_t*)0x7fff001feefb = t455;
    *(uint8_t*)0x7fff001feefa = t456;
    *(uint8_t*)0x7fff001feef9 = t457;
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
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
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
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef7f = t479;
    *(uint8_t*)0x7fff001fef7e = t480;
    *(uint8_t*)0x7fff001fef7d = t481;
    *(uint8_t*)0x7fff001fef7c = t482;
    *(uint8_t*)0x7fff001fef7b = t483;
    *(uint8_t*)0x7fff001fef7a = t484;
    *(uint8_t*)0x7fff001fef79 = t485;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t486;
    *(uint8_t*)0x7fff001fefbe = t487;
    *(uint8_t*)0x7fff001fefbd = t488;
    *(uint8_t*)0x7fff001fefbc = t489;
    *(uint8_t*)0x7fff001fefbb = t490;
    *(uint8_t*)0x7fff001fefba = t491;
    *(uint8_t*)0x7fff001fefb9 = t492;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f85ce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dccc8a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dccc9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816af38c: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816af39c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1816af3b0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x1816af3c1: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2824;

    // 0x1816af3d8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x1816af3e9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2872;

    // 0x1816af405: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdc618984135c24db;

    // 0x1816af41b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdc618984135c24dc;

    // 0x1816af433: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t493;
    *(uint8_t*)0x7fff001fed8e = t494;
    *(uint8_t*)0x7fff001fed8d = t495;
    *(uint8_t*)0x7fff001fed8c = t496;
    *(uint8_t*)0x7fff001fed8b = t497;
    *(uint8_t*)0x7fff001fed8a = t498;
    *(uint8_t*)0x7fff001fed89 = t499;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1816af458: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x1816af477: mov ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1816af47c: xor esi, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1816af47f: imul r9d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1816af4a7: mov ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1816af4ac: xor r8d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1816af4af: imul edx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1816af4b3: xor edx, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1816af4c6: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x1816af4d8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3143;

    // 0x1816af4f2: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t514;
    *(uint8_t*)0x7fff001fed86 = t515;
    *(uint8_t*)0x7fff001fed85 = t516;
    *(uint8_t*)0x7fff001fed84 = t517;
    *(uint8_t*)0x7fff001fed83 = t518;
    *(uint8_t*)0x7fff001fed82 = t519;
    *(uint8_t*)0x7fff001fed81 = t520;
    *(uint64_t*)0x7fff001fed80 = v3195;

    // 0x1816af4f9: imul edi, edi, 0x36562659
    *(bytes<0>*)<sym> = t521;

    // 0x1816af4ff: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t522;
    *(uint8_t*)0x7fff001fedb6 = t523;
    *(uint8_t*)0x7fff001fedb5 = t524;
    *(uint8_t*)0x7fff001fedb4 = t525;
    *(uint8_t*)0x7fff001fedb3 = t526;
    *(uint8_t*)0x7fff001fedb2 = t527;
    *(uint8_t*)0x7fff001fedb1 = t528;
    *(uint64_t*)0x7fff001fedb0 = v3209;

    // 0x1816af506: shl r8d, cl
    *(bytes<0>*)<sym> = t529;

    // 0x1816af50f: xor r8d, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1816af515: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1816af517: shr edi, cl
    *(bytes<0>*)<sym> = t532;

    // 0x1816af526: xor edi, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x1816af529: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t534;
    *(uint8_t*)0x7fff001fed7e = t535;
    *(uint8_t*)0x7fff001fed7d = t536;
    *(uint8_t*)0x7fff001fed7c = t537;
    *(uint8_t*)0x7fff001fed7b = t538;
    *(uint8_t*)0x7fff001fed7a = t539;
    *(uint8_t*)0x7fff001fed79 = t540;
    *(uint64_t*)0x7fff001fed78 = v3281;

    // 0x1816af539: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2938;

    // 0x1816af557: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t541;
    *(uint8_t*)0x7fff001fed76 = t542;
    *(uint8_t*)0x7fff001fed75 = t543;
    *(uint8_t*)0x7fff001fed74 = t544;
    *(uint8_t*)0x7fff001fed73 = t545;
    *(uint8_t*)0x7fff001fed72 = t546;
    *(uint8_t*)0x7fff001fed71 = t547;
    *(uint64_t*)0x7fff001fed70 = v3332;

    // 0x1816af562: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3351;

    // 0x1816af58b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t548;
    *(uint8_t*)0x7fff001fedae = t549;
    *(uint8_t*)0x7fff001fedad = t550;
    *(uint8_t*)0x7fff001fedac = t551;
    *(uint8_t*)0x7fff001fedab = t552;
    *(uint8_t*)0x7fff001fedaa = t553;
    *(uint8_t*)0x7fff001feda9 = t554;
    *(uint64_t*)0x7fff001feda8 = v3374;

    // 0x1816af5b4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t555;
    *(uint8_t*)0x7fff001fee06 = t556;
    *(uint8_t*)0x7fff001fee05 = t557;
    *(uint8_t*)0x7fff001fee04 = t558;
    *(uint8_t*)0x7fff001fee03 = t559;
    *(uint8_t*)0x7fff001fee02 = t560;
    *(uint8_t*)0x7fff001fee01 = t561;
    *(uint64_t*)0x7fff001fee00 = v3418;

    // 0x1816af5b8: cmp r15, rdi
    *(bytes<0>*)<sym> = t562;

    // 0x1816af5bb: adc eax, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x1816af5e2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3490;

    // 0x1816af60c: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x1816af668: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3662;

    // 0x1816af684: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4a45d92124439369;

    // 0x1816af69a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3594;

    // 0x1816af6c9: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3689;

    // 0x1816af6d9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x542bfe2c94104e54;

    // 0x1816af6df: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3822;

    // 0x1816af724: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xd6aa71625db72ff1;

    // 0x1816af72f: mov dword ptr [rbp - 0x54], edx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1816af737: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3927;

    // 0x1816af789: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4019;

    // 0x1816af7a1: cmp r14, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t564;

    // 0x1816af7a8: adc eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t565;

    // 0x1816af7d8: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v4134;

    // 0x1816af7e8: and r11d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1816af7eb: and r15d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1816af801: shr r12d, 0xe
    *(bytes<0>*)<sym> = t567;

    // 0x1816af811: cmp dx, r11w
    *(bytes<0>*)<sym> = t568;

    // 0x1816af81b: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816af822: add r9d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1816af828: and r14d, edi
    *(bytes<0>*)<sym> = t570;

    // 0x1816af831: and edi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x1816af834: shl r9d, 0xe
    *(bytes<0>*)<sym> = t572;

    // 0x1816af838: or r9d, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x1816af841: shr edx, 0x1c
    *(bytes<0>*)<sym> = t574;

    // 0x1816af847: cmp r13w, r14w
    *(bytes<0>*)<sym> = t575;

    // 0x1816af84f: add r12d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1816af852: test r12d, 0x3fff
    *(bytes<0>*)<sym> = t576;

    // 0x1816af863: cmp di, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816af871: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816af88b: movzx eax, dl
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x1816af88e: shl eax, 0x1c
    *(bytes<0>*)<sym> = t579;

    // 0x1816af891: and r9d, 0xfffffff
    *(bytes<0>*)<sym> = t580;

    // 0x1816af898: or r9d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1816af89b: mov dword ptr [rbp - 0xe8], r9d
    *(uint8_t*)0x7fff001fed4b = t582;
    *(uint8_t*)0x7fff001fed4a = t583;
    *(uint8_t*)0x7fff001fed49 = t584;
    *(uint32_t*)0x7fff001fed48 = v4483;

    // 0x1816af8ed: mov ecx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1816af8f3: mov ecx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x1816af923: mov ecx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1816af926: mov r9d, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1816af92c: mov ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1816af96c: mov ecx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x1816af978: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v4590;

    // 0x1816af9a2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t596;
    *(uint8_t*)0x7fff001fecee = t597;
    *(uint8_t*)0x7fff001feced = t598;
    *(uint8_t*)0x7fff001fecec = t599;
    *(uint8_t*)0x7fff001feceb = t600;
    *(uint8_t*)0x7fff001fecea = t601;
    *(uint8_t*)0x7fff001fece9 = t602;
    *(uint64_t*)0x7fff001fece8 = v4772;

    // 0x1816af9ac: mov r11d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1816af9af: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = t603;

    // 0x1816af9d9: mov ecx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x1816af9f7: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t605;
    *(uint8_t*)0x7fff001fecf6 = t606;
    *(uint8_t*)0x7fff001fecf5 = t607;
    *(uint8_t*)0x7fff001fecf4 = t608;
    *(uint8_t*)0x7fff001fecf3 = t609;
    *(uint8_t*)0x7fff001fecf2 = t610;
    *(uint8_t*)0x7fff001fecf1 = t611;
    *(uint64_t*)0x7fff001fecf0 = v4874;

    // 0x1816afa01: mov edx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1816afa03: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3c = t613;
    *(uint32_t*)0x7fff001fed3c = t612;

    // 0x1816afa29: and eax, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1816afa2b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t615;
    *(uint8_t*)0x7fff001fedfe = t616;
    *(uint8_t*)0x7fff001fedfd = t617;
    *(uint8_t*)0x7fff001fedfc = t618;
    *(uint8_t*)0x7fff001fedfb = t619;
    *(uint8_t*)0x7fff001fedfa = t620;
    *(uint8_t*)0x7fff001fedf9 = t621;
    *(uint64_t*)0x7fff001fedf8 = v4934;

    // 0x1816afa69: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afa9c: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afacb: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afae9: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v5158;

    // 0x1816afb02: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5177;

    // 0x1816afb0d: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v5192;

    // 0x1816afb31: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5221;

    // 0x1816afb46: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v5242;

    // 0x1816afb6f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816afb78: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5304;

    // 0x1816afb7c: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1816afba1: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afbc9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816afbd0: mov dword ptr [rbp - 0xe0], r13d
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1816afbd7: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1816afbf9: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afc1a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816afc23: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x1816afc4f: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afc68: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v5580;

    // 0x1816afc8d: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afcbd: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afcdc: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v5726;

    // 0x1816afce7: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v5744;

    // 0x1816afcf8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5761;

    // 0x1816afd19: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5805;

    // 0x1816afd2d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5078b0790c7e46f3;

    // 0x1816afd34: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1816afd56: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afd75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x98d7934b452cd604;

    // 0x1816afd7c: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1816afd9e: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afdc5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1942d4e97c8c6ec9;

    // 0x1816afdcd: mov dword ptr [rbp - 0xe4], edx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1816afdee: mov ecx, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1816afe03: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v6078;

    // 0x1816afe0f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6098;

    // 0x1816afe59: mov ecx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x1816afe76: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t624;
    *(uint8_t*)0x7fff001fed0e = t625;
    *(uint8_t*)0x7fff001fed0d = t626;
    *(uint8_t*)0x7fff001fed0c = t627;
    *(uint8_t*)0x7fff001fed0b = t628;
    *(uint8_t*)0x7fff001fed0a = t629;
    *(uint8_t*)0x7fff001fed09 = t630;
    *(uint64_t*)0x7fff001fed08 = v6224;

    // 0x1816afe87: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6246;

    // 0x1816aff10: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6410;

    // 0x1816aff28: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4f0866ea91a32653;

    // 0x1816aff2f: mov dword ptr [rbp - 0xec], r9d
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1816aff78: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd66fe8fec6c81504;

    // 0x1816aff81: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v6546;

    // 0x1816affc0: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1816affd7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa92b4c36151b9425;

    // 0x1816b0023: mov dword ptr [rsi + rcx], edi
    *(uint8_t*)0x7fff001fed9b = t582;
    *(uint8_t*)0x7fff001fed9a = t583;
    *(uint8_t*)0x7fff001fed99 = t584;
    *(uint32_t*)0x7fff001fed98 = v4483;

    // 0x1816b0030: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6745;

    // 0x1816b00c3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6932;

    // 0x1816b01d5: shl edx, cl
    *(bytes<0>*)<sym> = t631;

    // 0x1816b01d7: xor edx, r10d
    *(bytes<0>*)<sym> = t632;

    // 0x1816b01e4: shr esi, cl
    *(bytes<0>*)<sym> = t633;

    // 0x1816b01e6: xor esi, edx
    *(bytes<0>*)<sym> = t634;

    // 0x1816b01f1: shl ebx, cl
    *(bytes<0>*)<sym> = t635;

    // 0x1816b01f6: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t636;
    *(uint8_t*)0x7fff001fedb6 = t637;
    *(uint8_t*)0x7fff001fedb5 = t638;
    *(uint8_t*)0x7fff001fedb4 = t639;
    *(uint8_t*)0x7fff001fedb3 = t640;
    *(uint8_t*)0x7fff001fedb2 = t641;
    *(uint8_t*)0x7fff001fedb1 = t642;
    *(uint64_t*)0x7fff001fedb0 = v7332;

    // 0x1816b01fa: xor ebx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1816b01fc: not ebx
    *(bytes<0>*)<sym> = t644;

    // 0x1816b0245: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t645;
    *(uint8_t*)0x7fff001fed86 = t646;
    *(uint8_t*)0x7fff001fed85 = t647;
    *(uint8_t*)0x7fff001fed84 = t648;
    *(uint8_t*)0x7fff001fed83 = t649;
    *(uint8_t*)0x7fff001fed82 = t650;
    *(uint8_t*)0x7fff001fed81 = t651;
    *(uint64_t*)0x7fff001fed80 = v7444;

    // 0x1816b0275: movzx edx, dl
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1816b027b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6872;

    // 0x1816b028a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t654;
    *(uint8_t*)0x7fff001fedce = t655;
    *(uint8_t*)0x7fff001fedcd = t656;
    *(uint8_t*)0x7fff001fedcc = t657;
    *(uint8_t*)0x7fff001fedcb = t658;
    *(uint8_t*)0x7fff001fedca = t659;
    *(uint8_t*)0x7fff001fedc9 = t660;
    *(uint64_t*)0x7fff001fedc8 = v7513;

    // 0x1816b02f1: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v7642;

    // 0x1816b0328: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7704;

    // 0x1816b0361: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7763;

    // 0x1816b037f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v7792;

    // 0x1816b038d: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7735;

    // 0x1816b039e: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x80330ea8;

    // 0x1816b03fa: mov esi, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t612;

    // 0x1816b0403: mov ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t603;

    // 0x1816b043a: mov edi, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x1816b0470: mov eax, edi
    *(bytes<0>*)<sym> = t662;

    // 0x1816b0474: mov edi, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1816b04b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8247;

    // 0x1816b04d6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8289;

    // 0x1816b04e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8324;

    // 0x1816b0510: cmp edx, eax
    *(bytes<0>*)<sym> = 0x7fcca7c1;

    // 0x1816b0527: mov qword ptr [r13 + rdx], rax
    *(uint64_t*)0x7fff001fed98 = v8398;

    // 0x1816b0537: mov qword ptr [r13 + rdx], rax
    *(uint64_t*)0x7fff001fed98 = v8398;

    // 0x1816b0557: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816b0564: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v8495;

    // 0x1816b056b: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t664;
    *(uint8_t*)0x7fff001feebe = t665;
    *(uint8_t*)0x7fff001feebd = t666;
    *(uint8_t*)0x7fff001feebc = t667;
    *(uint8_t*)0x7fff001feebb = t668;
    *(uint8_t*)0x7fff001feeba = t669;
    *(uint8_t*)0x7fff001feeb9 = t670;
    *(uint64_t*)0x7fff001feeb8 = v8508;

    // 0x1816b0576: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t671;
    *(uint8_t*)0x7fff001feec6 = t672;
    *(uint8_t*)0x7fff001feec5 = t673;
    *(uint8_t*)0x7fff001feec4 = t674;
    *(uint8_t*)0x7fff001feec3 = t675;
    *(uint8_t*)0x7fff001feec2 = t676;
    *(uint8_t*)0x7fff001feec1 = t677;
    *(uint64_t*)0x7fff001feec0 = v8521;

    // 0x1816b0581: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t678;
    *(uint8_t*)0x7fff001fef0e = t679;
    *(uint8_t*)0x7fff001fef0d = t680;
    *(uint8_t*)0x7fff001fef0c = t681;
    *(uint8_t*)0x7fff001fef0b = t682;
    *(uint8_t*)0x7fff001fef0a = t683;
    *(uint8_t*)0x7fff001fef09 = t684;
    *(uint64_t*)0x7fff001fef08 = v8534;

    // 0x1816b058f: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8547;

    // 0x1816b0599: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816b06be: mov dword ptr [r14 + 0x199], edi
    *(uint32_t*)0x7fff001fefd9 = 0xbf1a6279;

    // 0x1816b06c9: mov word ptr [r14 + 0x19d], di
    *(uint16_t*)0x7fff001fefdd = 0x68d7;

    // 0x1816b071b: mov word ptr [r14 + 0x1a5], dx
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x1816b0727: mov dword ptr [r14 + 0x1a1], eax
    *(uint32_t*)0x7fff001fefe1 = 0x1803e76;

    // 0x180995131: push rbp
    *(uint8_t*)0x7fff001fee37 = t685;
    *(uint8_t*)0x7fff001fee36 = t686;
    *(uint8_t*)0x7fff001fee35 = t687;
    *(uint8_t*)0x7fff001fee34 = t688;
    *(uint8_t*)0x7fff001fee33 = t689;
    *(uint8_t*)0x7fff001fee32 = t690;
    *(uint8_t*)0x7fff001fee31 = t691;
    *(uint64_t*)0x7fff001fee30 = v9314;

    // 0x180995146: mov ecx, r15d
    *(bytes<0>*)<sym> = t692;

    // 0x180995149: and ecx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x18099514d: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t694;
    *(uint8_t*)0x7fff001fedd2 = t695;
    *(uint8_t*)0x7fff001fedd1 = t696;
    *(uint32_t*)0x7fff001fedd0 = v9348;

    // 0x180995150: lea r13d, [r15 + 0x2340]
    *(bytes<0>*)<sym> = t697;

    // 0x180995157: and r13d, esi
    *(bytes<0>*)<sym> = t698;

    // 0x180995161: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v9378;

    // 0x180995165: mov eax, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x180995167: and eax, esi
    *(bytes<0>*)<sym> = t707;

    // 0x18099516b: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t708;
    *(uint8_t*)0x7fff001fedda = t709;
    *(uint8_t*)0x7fff001fedd9 = t710;
    *(uint32_t*)0x7fff001fedd8 = v9399;

    // 0x18099516e: cmp r13d, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x180995171: mov eax, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x180995173: adc eax, 0
    *(bytes<0>*)<sym> = t712;

    // 0x180995178: and ecx, esi
    *(bytes<0>*)<sym> = t713;

    // 0x180995184: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t714;
    *(uint8_t*)0x7fff001fed66 = t715;
    *(uint8_t*)0x7fff001fed65 = t716;
    *(uint8_t*)0x7fff001fed64 = t717;
    *(uint8_t*)0x7fff001fed63 = t718;
    *(uint8_t*)0x7fff001fed62 = t719;
    *(uint8_t*)0x7fff001fed61 = t720;
    *(uint64_t*)0x7fff001fed60 = v9341;

    // 0x18099518f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t721;
    *(uint8_t*)0x7fff001fee0e = t722;
    *(uint8_t*)0x7fff001fee0d = t723;
    *(uint8_t*)0x7fff001fee0c = t724;
    *(uint8_t*)0x7fff001fee0b = t725;
    *(uint8_t*)0x7fff001fee0a = t726;
    *(uint8_t*)0x7fff001fee09 = t727;
    *(uint64_t*)0x7fff001fee08 = v9473;

    // 0x180995193: cmp ecx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x180995197: movzx eax, al
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1809951c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd93a9e468bff1db9;

    // 0x1809951d3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd93a9e468bff1dba;

    // 0x1809951de: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t731;
    *(uint8_t*)0x7fff001fed2e = t732;
    *(uint8_t*)0x7fff001fed2d = t733;
    *(uint8_t*)0x7fff001fed2c = t734;
    *(uint8_t*)0x7fff001fed2b = t735;
    *(uint8_t*)0x7fff001fed2a = t736;
    *(uint8_t*)0x7fff001fed29 = t737;
    *(uint64_t*)0x7fff001fed28 = v9567;

    // 0x1809951e8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9580;

    // 0x180995200: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8c89097d3701428e;

    // 0x180995211: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t738;
    *(uint8_t*)0x7fff001fee16 = t739;
    *(uint8_t*)0x7fff001fee15 = t740;
    *(uint8_t*)0x7fff001fee14 = t741;
    *(uint8_t*)0x7fff001fee13 = t742;
    *(uint8_t*)0x7fff001fee12 = t743;
    *(uint8_t*)0x7fff001fee11 = t744;
    *(uint64_t*)0x7fff001fee10 = v9626;

    // 0x180995223: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x2b;
    *(uint8_t*)0x7fff001fecd6 = 0x84;
    *(uint8_t*)0x7fff001fecd5 = 0x10;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x4f;
    *(uint8_t*)0x7fff001fecd2 = 0xc4;
    *(uint8_t*)0x7fff001fecd1 = 0x8f;
    *(uint64_t*)0x7fff001fecd0 = v9665;

    // 0x18099522f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t745;
    *(uint8_t*)0x7fff001fedce = t746;
    *(uint8_t*)0x7fff001fedcd = t747;
    *(uint8_t*)0x7fff001fedcc = t748;
    *(uint8_t*)0x7fff001fedcb = t749;
    *(uint8_t*)0x7fff001fedca = t750;
    *(uint8_t*)0x7fff001fedc9 = t751;
    *(uint64_t*)0x7fff001fedc8 = v9678;

    // 0x180995238: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v9691;

    // 0x180995244: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t752;
    *(uint8_t*)0x7fff001fed56 = t753;
    *(uint8_t*)0x7fff001fed55 = t754;
    *(uint8_t*)0x7fff001fed54 = t755;
    *(uint8_t*)0x7fff001fed53 = t756;
    *(uint8_t*)0x7fff001fed52 = t757;
    *(uint8_t*)0x7fff001fed51 = t758;
    *(uint64_t*)0x7fff001fed50 = v9704;

    // 0x180995253: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t759;
    *(uint8_t*)0x7fff001fed5e = t760;
    *(uint8_t*)0x7fff001fed5d = t761;
    *(uint8_t*)0x7fff001fed5c = t762;
    *(uint8_t*)0x7fff001fed5b = t763;
    *(uint8_t*)0x7fff001fed5a = t764;
    *(uint8_t*)0x7fff001fed59 = t765;
    *(uint64_t*)0x7fff001fed58 = v9717;

    // 0x180995262: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t766;
    *(uint8_t*)0x7fff001fed0e = t767;
    *(uint8_t*)0x7fff001fed0d = t768;
    *(uint8_t*)0x7fff001fed0c = t769;
    *(uint8_t*)0x7fff001fed0b = t770;
    *(uint8_t*)0x7fff001fed0a = t771;
    *(uint8_t*)0x7fff001fed09 = t772;
    *(uint64_t*)0x7fff001fed08 = v9730;

    // 0x180995279: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t773;
    *(uint8_t*)0x7fff001fec8e = t774;
    *(uint8_t*)0x7fff001fec8d = t775;
    *(uint8_t*)0x7fff001fec8c = t776;
    *(uint8_t*)0x7fff001fec8b = t777;
    *(uint8_t*)0x7fff001fec8a = t778;
    *(uint8_t*)0x7fff001fec89 = t779;
    *(uint64_t*)0x7fff001fec88 = v9745;

    // 0x180995288: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t780;
    *(uint8_t*)0x7fff001fed36 = t781;
    *(uint8_t*)0x7fff001fed35 = t782;
    *(uint8_t*)0x7fff001fed34 = t783;
    *(uint8_t*)0x7fff001fed33 = t784;
    *(uint8_t*)0x7fff001fed32 = t785;
    *(uint8_t*)0x7fff001fed31 = t786;
    *(uint64_t*)0x7fff001fed30 = v9758;

    // 0x180995297: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v9771;

    // 0x1809952a6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t787;
    *(uint8_t*)0x7fff001fece6 = t788;
    *(uint8_t*)0x7fff001fece5 = t789;
    *(uint8_t*)0x7fff001fece4 = t790;
    *(uint8_t*)0x7fff001fece3 = t791;
    *(uint8_t*)0x7fff001fece2 = t792;
    *(uint8_t*)0x7fff001fece1 = t793;
    *(uint64_t*)0x7fff001fece0 = v9784;

    // 0x1809952b5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9797;

    // 0x1809952c4: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9810;

    // 0x1809952d3: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9823;

    // 0x1809952e2: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9836;

    // 0x180995310: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v9867;

    // 0x180995317: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t794;
    *(uint8_t*)0x7fff001fecde = t795;
    *(uint8_t*)0x7fff001fecdd = t796;
    *(uint8_t*)0x7fff001fecdc = t797;
    *(uint8_t*)0x7fff001fecdb = t798;
    *(uint8_t*)0x7fff001fecda = t799;
    *(uint8_t*)0x7fff001fecd9 = t800;
    *(uint64_t*)0x7fff001fecd8 = v9885;

    // 0x180995324: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x8c;
    *(uint8_t*)0x7fff001fed46 = 0xf7;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint64_t*)0x7fff001fed40 = v9905;

    // 0x18099532e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t801;
    *(uint8_t*)0x7fff001fed4e = t802;
    *(uint8_t*)0x7fff001fed4d = t803;
    *(uint8_t*)0x7fff001fed4c = t804;
    *(uint8_t*)0x7fff001fed4b = t805;
    *(uint8_t*)0x7fff001fed4a = t806;
    *(uint8_t*)0x7fff001fed49 = t807;
    *(uint64_t*)0x7fff001fed48 = v9924;

    // 0x180995356: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9853;

    // 0x180995366: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x28;

    // 0x18099537d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099539b: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10083;

    // 0x1809953b2: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v9743;

    // 0x1809953d7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10148;

    // 0x1809953e7: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9622;

    // 0x1809953f5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10218;

    // 0x180995422: lea r11d, [r15 + rdi]
    *(bytes<0>*)<sym> = t808;

    // 0x18099542b: and r11d, esi
    *(bytes<0>*)<sym> = t809;

    // 0x180995431: cmp r11d, edi
    *(bytes<0>*)<sym> = t810;

    // 0x18099543c: add edi, r14d
    *(bytes<0>*)<sym> = t811;

    // 0x180995449: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t812;

    // 0x18099545a: movzx edi, r14b
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x18099548c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4eb295e09e34990b;

    // 0x18099548f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18099549f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4eb295e09e34990c;

    // 0x1809954a2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0x68;
    *(uint8_t*)0x7fff001feded = 0xd7;
    *(uint8_t*)0x7fff001fedec = 0xbf;
    *(uint8_t*)0x7fff001fedeb = 0x1a;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0x79;
    *(uint64_t*)0x7fff001fede8 = v9534;

    // 0x1809954ad: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10458;

    // 0x180995562: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v9304;

    // 0x180995606: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099561b: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180995695: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t815;
    *(uint8_t*)0x7fff001fed6e = t816;
    *(uint8_t*)0x7fff001fed6d = t817;
    *(uint8_t*)0x7fff001fed6c = t818;
    *(uint8_t*)0x7fff001fed6b = t819;
    *(uint8_t*)0x7fff001fed6a = t820;
    *(uint8_t*)0x7fff001fed69 = t821;
    *(uint64_t*)0x7fff001fed68 = v11116;

    // 0x1809956a7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11145;

    // 0x1809956b5: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809956c9: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809956dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11224;

    // 0x180995720: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11247;

    // 0x18099572c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x180995743: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809957ac: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xc9;
    *(uint8_t*)0x7fff001fee06 = 0xf4;
    *(uint8_t*)0x7fff001fee05 = 0xe8;
    *(uint8_t*)0x7fff001fee04 = 0xd4;
    *(uint64_t*)0x7fff001fee00 = v11497;

    // 0x1809957b0: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11267;

    // 0x1809957c4: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v11541;

    // 0x1809957db: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x19;
    *(uint8_t*)0x7fff001fec96 = 0xfa;
    *(uint8_t*)0x7fff001fec95 = 0x59;
    *(uint8_t*)0x7fff001fec94 = 0x56;
    *(uint8_t*)0x7fff001fec93 = 0xbe;
    *(uint8_t*)0x7fff001fec92 = 0x2d;
    *(uint8_t*)0x7fff001fec91 = 0x4f;
    *(uint64_t*)0x7fff001fec90 = v11564;

    // 0x1809957f1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11591;

    // 0x1809957fc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11610;

    // 0x18099583b: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v11692;

    // 0x180995853: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v11715;

    // 0x18099586b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11762;

    // 0x180995882: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11789;

    // 0x18099588c: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v11808;

    // 0x18099589a: lea eax, [r10 + 0x1a28]
    *(bytes<0>*)<sym> = t822;

    // 0x1809958a7: and eax, r9d
    *(bytes<0>*)<sym> = t823;

    // 0x1809958aa: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t824;

    // 0x1809958b1: adc edx, 0
    *(bytes<0>*)<sym> = t825;

    // 0x1809958bd: and ecx, r9d
    *(bytes<0>*)<sym> = t826;

    // 0x1809958c0: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t827;

    // 0x1809958ca: movzx ecx, cl
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x18099595f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t830;
    *(uint8_t*)0x7fff001fed9e = t831;
    *(uint8_t*)0x7fff001fed9d = t832;
    *(uint8_t*)0x7fff001fed9c = t833;
    *(uint8_t*)0x7fff001fed9b = t834;
    *(uint8_t*)0x7fff001fed9a = t835;
    *(uint8_t*)0x7fff001fed99 = t836;
    *(uint64_t*)0x7fff001fed98 = v12080;

    // 0x18099597d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xec;
    *(uint64_t*)0x7fff001feca8 = v12120;

    // 0x180995989: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v12135;

    // 0x1809959a4: cmp edi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809959db: mov ecx, edx
    *(bytes<0>*)<sym> = t837;

    // 0x1809959e3: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x180995a0d: mov ecx, edx
    *(bytes<0>*)<sym> = t838;

    // 0x180995a46: mov ecx, edx
    *(bytes<0>*)<sym> = t839;

    // 0x180995a79: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11449;

    // 0x180995a94: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12451;

    // 0x180995ac0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12495;

    // 0x180995af1: mov ecx, edx
    *(bytes<0>*)<sym> = t840;

    // 0x180995b0f: cmp r13, rcx
    *(bytes<0>*)<sym> = t841;

    // 0x180995b3e: mov ecx, edx
    *(bytes<0>*)<sym> = t842;

    // 0x180995b50: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t843;
    *(uint8_t*)0x7fff001fed66 = t844;
    *(uint8_t*)0x7fff001fed65 = t845;
    *(uint8_t*)0x7fff001fed64 = t846;
    *(uint8_t*)0x7fff001fed63 = t847;
    *(uint8_t*)0x7fff001fed62 = t848;
    *(uint8_t*)0x7fff001fed61 = t849;
    *(uint64_t*)0x7fff001fed60 = v12670;

    // 0x180995b95: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12755;

    // 0x180995bea: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12867;

    // 0x180995c10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12911;

    // 0x180995c28: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7e3e7edcbf6e6f4;

    // 0x180995c2e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180995c6b: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x2347 = 0x0;
    *(uint8_t*)0x2346 = 0x0;
    *(uint8_t*)0x2345 = 0x0;
    *(uint8_t*)0x2344 = 0x0;
    *(uint8_t*)0x2343 = 0x0;
    *(uint8_t*)0x2342 = 0x0;
    *(uint8_t*)0x2341 = 0x0;
    *(uint64_t*)0x2340 = v13001;

    // 0x180995c85: cmp r15, rax
    *(bytes<0>*)<sym> = 0x21da04f6a6df51a5;

    // 0x180995c8e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13049;

    // 0x180995cc4: mov eax, ebx
    *(bytes<0>*)<sym> = t850;

    // 0x180995cdb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x58f2b6c33b6ad47f;

    // 0x180995cf7: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180995d33: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint128_t*)0x7fff001ff0ec = 0x0;

    // 0x180995d41: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x1c;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0xa8;
    *(uint8_t*)0x7fff001fed6c = 0x17;
    *(uint8_t*)0x7fff001fed6b = 0xf9;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0x26;
    *(uint64_t*)0x7fff001fed68 = v13255;

    // 0x180995d4f: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12928;

    // 0x180995d6b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13308;

    // 0x180995d77: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13330;

    // 0x180995e5d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13603;

    // 0x180995ea5: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x180995eb4: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x180995ecf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfc0933ab5a17505c;

    // 0x180995ee4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13758;

    // 0x180995f71: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13784;

    // 0x180995f7f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x64;
    *(uint8_t*)0x7fff001fee26 = 0x60;
    *(uint8_t*)0x7fff001fee25 = 0xeb;
    *(uint8_t*)0x7fff001fee24 = 0x22;
    *(uint8_t*)0x7fff001fee23 = 0xa0;
    *(uint8_t*)0x7fff001fee22 = 0x50;
    *(uint8_t*)0x7fff001fee21 = 0xc;
    *(uint64_t*)0x7fff001fee20 = v13955;

    // 0x180996002: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14085;

    // 0x18099604c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14195;

    // 0x1809960d3: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t851;
    *(uint8_t*)0x7fff001fed56 = t852;
    *(uint8_t*)0x7fff001fed55 = t853;
    *(uint8_t*)0x7fff001fed54 = t854;
    *(uint8_t*)0x7fff001fed53 = t855;
    *(uint8_t*)0x7fff001fed52 = t856;
    *(uint8_t*)0x7fff001fed51 = t857;
    *(uint64_t*)0x7fff001fed50 = v14382;

    // 0x180996130: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x38;
    *(uint8_t*)0x7fff001fedbe = 0x8f;
    *(uint8_t*)0x7fff001fedbd = 0xe3;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0x85;
    *(uint8_t*)0x7fff001fedba = 0x91;
    *(uint8_t*)0x7fff001fedb9 = 0x4b;
    *(uint64_t*)0x7fff001fedb8 = v14461;

    // 0x18099616d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14360;

    // 0x18099617e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14193;

    // 0x180996189: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v14605;

    // 0x1809961fb: lea eax, [r9 + rdi]
    *(bytes<0>*)<sym> = t858;

    // 0x180996208: lea r15d, [rax + rdx]
    *(bytes<0>*)<sym> = t859;

    // 0x18099620c: and eax, edx
    *(bytes<0>*)<sym> = t860;

    // 0x180996215: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0xf4;

    // 0x18099621e: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t861;

    // 0x180996224: sub r15d, eax
    *(bytes<0>*)<sym> = t862;

    // 0x18099623b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t863;
    *(uint8_t*)0x7fff001fed5e = t864;
    *(uint8_t*)0x7fff001fed5d = t865;
    *(uint8_t*)0x7fff001fed5c = t866;
    *(uint8_t*)0x7fff001fed5b = t867;
    *(uint8_t*)0x7fff001fed5a = t868;
    *(uint8_t*)0x7fff001fed59 = t869;
    *(uint64_t*)0x7fff001fed58 = v14831;

    // 0x180996245: mov ebx, edx
    *(bytes<0>*)<sym> = t870;

    // 0x18099624c: and ebx, eax
    *(bytes<0>*)<sym> = t871;

    // 0x18099624e: mov r8d, edi
    *(bytes<0>*)<sym> = t858;

    // 0x180996251: and r8d, eax
    *(bytes<0>*)<sym> = t872;

    // 0x180996254: and ecx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x180996256: and r10d, eax
    *(bytes<0>*)<sym> = t874;

    // 0x180996259: and r15d, eax
    *(bytes<0>*)<sym> = t875;

    // 0x180996270: mov edx, eax
    *(bytes<0>*)<sym> = t876;

    // 0x180996272: and edx, r11d
    *(bytes<0>*)<sym> = t877;

    // 0x180996275: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t878;
    *(uint8_t*)0x7fff001fedfa = t879;
    *(uint8_t*)0x7fff001fedf9 = t880;
    *(uint32_t*)0x7fff001fedf8 = v14922;

    // 0x18099627f: mov edi, edx
    *(bytes<0>*)<sym> = t881;

    // 0x180996281: and edi, r11d
    *(bytes<0>*)<sym> = t882;

    // 0x180996284: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t883;
    *(uint8_t*)0x7fff001fed82 = t884;
    *(uint8_t*)0x7fff001fed81 = t885;
    *(uint32_t*)0x7fff001fed80 = v14949;

    // 0x18099628c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180996296: cmp ebx, r10d
    *(bytes<0>*)<sym> = t886;

    // 0x1809962a0: add edx, r9d
    *(bytes<0>*)<sym> = t881;

    // 0x1809962ad: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t887;

    // 0x1809962b0: lea ebx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t888;

    // 0x1809962b3: and ebx, r8d
    *(bytes<0>*)<sym> = t889;

    // 0x1809962b6: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t890;

    // 0x1809962ba: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = t891;
    *(uint8_t*)0x7fff001fee02 = t892;
    *(uint8_t*)0x7fff001fee01 = t893;
    *(uint32_t*)0x7fff001fee00 = v15045;

    // 0x1809962c0: and ecx, r11d
    *(bytes<0>*)<sym> = t894;

    // 0x1809962c3: add eax, r8d
    *(bytes<0>*)<sym> = t895;

    // 0x1809962c9: and r14d, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x1809962ce: cmp r15d, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x1809962d4: add ebx, edx
    *(bytes<0>*)<sym> = t898;

    // 0x1809962d6: sub eax, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x1809962d8: and r11d, eax
    *(bytes<0>*)<sym> = t900;

    // 0x1809962e6: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t901;
    *(uint8_t*)0x7fff001fed7e = t902;
    *(uint8_t*)0x7fff001fed7d = t903;
    *(uint8_t*)0x7fff001fed7c = t904;
    *(uint8_t*)0x7fff001fed7b = t905;
    *(uint8_t*)0x7fff001fed7a = t906;
    *(uint8_t*)0x7fff001fed79 = t907;
    *(uint64_t*)0x7fff001fed78 = v15141;

    // 0x180996300: cmp dword ptr [rbp - 0xb0], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099630a: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18099631b: cmp dword ptr [rbp - 0x38], r14d
    *(bytes<0>*)<sym> = t908;

    // 0x180996338: mov dword ptr [r9 + r10], r12d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x1;
    *(uint32_t*)0x7fff001fec50 = 0x1;

    // 0x18099633c: test dword ptr [rbp - 0x30], 0x3fffffff
    *(bytes<0>*)<sym> = t909;

    // 0x18099634d: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t910;

    // 0x180996350: lea edi, [rax + rax]
    *(bytes<0>*)<sym> = t911;

    // 0x18099636b: cmp r11d, r14d
    *(bytes<0>*)<sym> = t912;

    // 0x180996379: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0xeb;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v15318;

    // 0x180996384: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15331;

    // 0x180996390: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t913;
    *(uint8_t*)0x7fff001feebe = t914;
    *(uint8_t*)0x7fff001feebd = t915;
    *(uint8_t*)0x7fff001feebc = t916;
    *(uint8_t*)0x7fff001feebb = t917;
    *(uint8_t*)0x7fff001feeba = t918;
    *(uint8_t*)0x7fff001feeb9 = t919;
    *(uint64_t*)0x7fff001feeb8 = v15344;

    // 0x18099639c: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v15357;

    // 0x1809963a8: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x7f;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x1f;
    *(uint8_t*)0x7fff001feef9 = 0xf0;
    *(uint64_t*)0x7fff001feef8 = v14767;

    // 0x1809963b0: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t920;

    // 0x1809963cb: movzx eax, al
    *(bytes<0>*)<sym> = t921;
    *(bytes<0>*)<sym> = t922;

    // 0x180996408: mov ecx, edx
    *(bytes<0>*)<sym> = t923;

    // 0x18099640a: imul ecx, eax
    *(bytes<0>*)<sym> = t924;

    // 0x180996417: imul eax, r15d
    *(bytes<0>*)<sym> = t925;

    // 0x18099641b: add eax, ecx
    *(bytes<0>*)<sym> = t926;

    // 0x180996485: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t927;
    *(uint8_t*)0x7fff001fef0e = t928;
    *(uint8_t*)0x7fff001fef0d = t929;
    *(uint8_t*)0x7fff001fef0c = t930;
    *(uint8_t*)0x7fff001fef0b = t931;
    *(uint8_t*)0x7fff001fef0a = t932;
    *(uint8_t*)0x7fff001fef09 = t933;
    *(uint64_t*)0x7fff001fef08 = v15643;

    // 0x18099649e: add ecx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x1809964a0: add ecx, 0x66aee0f5
    *(bytes<0>*)<sym> = t935;

    // 0x1809964ff: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t936;
    *(uint8_t*)0x7fff001fef36 = t937;
    *(uint8_t*)0x7fff001fef35 = t938;
    *(uint8_t*)0x7fff001fef34 = t939;
    *(uint8_t*)0x7fff001fef33 = t940;
    *(uint8_t*)0x7fff001fef32 = t941;
    *(uint8_t*)0x7fff001fef31 = t942;
    *(uint64_t*)0x7fff001fef30 = v15805;

    // 0x18099652e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15865;

    // 0x18099657d: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t943;
    *(uint8_t*)0x7fff001fef7e = t944;
    *(uint8_t*)0x7fff001fef7d = t945;
    *(uint8_t*)0x7fff001fef7c = t946;
    *(uint8_t*)0x7fff001fef7b = t947;
    *(uint8_t*)0x7fff001fef7a = t948;
    *(uint8_t*)0x7fff001fef79 = t949;
    *(uint64_t*)0x7fff001fef78 = v15964;

    // 0x18099661e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16181;

    // 0x1809966ab: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16390;

    // 0x180996744: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16569;

    // 0x18099674c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16561;

    // 0x1809967b0: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v16671;

    // 0x180996816: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16766;

    // 0x18099682b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16787;

    // 0x1803b7536: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803b753b;

    // 0x1803b7543: call 0x18019730a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803b7548;

    // 0x18019730a: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v17062;

    // 0x18019730c: push rsi
    *(uint8_t*)0x7fff001fefef = t950;
    *(uint8_t*)0x7fff001fefee = t951;
    *(uint8_t*)0x7fff001fefed = t952;
    *(uint8_t*)0x7fff001fefec = t953;
    *(uint8_t*)0x7fff001fefeb = t954;
    *(uint8_t*)0x7fff001fefea = t955;
    *(uint8_t*)0x7fff001fefe9 = t956;
    *(uint64_t*)0x7fff001fefe8 = v17078;

    // 0x18019730d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t957;
    *(uint8_t*)0x7fff001fefe6 = t958;
    *(uint8_t*)0x7fff001fefe5 = t959;
    *(uint8_t*)0x7fff001fefe4 = t960;
    *(uint8_t*)0x7fff001fefe3 = t961;
    *(uint8_t*)0x7fff001fefe2 = t962;
    *(uint8_t*)0x7fff001fefe1 = t963;
    *(uint64_t*)0x7fff001fefe0 = v17036;

    // 0x18019730e: push rbp
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v17092;

    // 0x18019730f: push rbx
    *(uint8_t*)0x7fff001fefd7 = t964;
    *(uint8_t*)0x7fff001fefd6 = t965;
    *(uint8_t*)0x7fff001fefd5 = t966;
    *(uint8_t*)0x7fff001fefd4 = t967;
    *(uint8_t*)0x7fff001fefd3 = t968;
    *(uint8_t*)0x7fff001fefd2 = t969;
    *(uint8_t*)0x7fff001fefd1 = t970;
    *(uint64_t*)0x7fff001fefd0 = v17070;

    // 0x18019736d: imul ecx, r14d, 0x76529438
    *(bytes<0>*)<sym> = t971;

    // 0x180197374: xor ecx, 0x3e0f6eb4
    *(bytes<0>*)<sym> = t972;

    // 0x18019739a: call r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0x73;
    *(uint64_t*)0x7fff001fed98 = 0x18019739d;

    // 0x79906db5a9f1c9ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x79906db5a9f1c9bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x79906db5a9f1c9be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x79906db5a9f1c9c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x79906db5a9f1c9c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x79906db5a9f1c9c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x79906db5a9f1c9c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x79906db5a9f1c9c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x79906db5a9f1c9ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x79906db5a9f1c9cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x79906db5a9f1c9ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x79906db5a9f1c9d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x79906db5a9f1c9d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x79906db5a9f1c9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x79906db5a9f1c9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x79906db5a9f1c9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x79906db5a9f1c9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x79906db5a9f1c9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x79906db5a9f1c9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x79906db5a9f1c9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x79906db5a9f1c9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x79906db5a9f1c9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x79906db5a9f1c9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x79906db5a9f1c9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x79906db5a9f1c9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x79906db5a9f1c9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x79906db5a9f1c9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x79906db5a9f1c9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x79906db5a9f1c9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x79906db5a9f1c9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x79906db5a9f1c9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x79906db5a9f1c9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x79906db5a9f1c9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x79906db5a9f1c9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x79906db5a9f1c9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x79906db5a9f1ca00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x79906db5a9f1ca02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x79906db5a9f1ca04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x79906db5a9f1ca06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x79906db5a9f1ca08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x79906db5a9f1ca0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;
```
