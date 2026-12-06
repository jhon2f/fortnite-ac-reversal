# Devirtualized pseudocode — chain driver_1404079e4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404079e4` |
| seed | `0x34f2c7f77e25402b` |
| insns_emulated | `4000` |
| expected_insns | `2003` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1405d9d47` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3556 |
| raw mem_writes | 2970 |
| stmts after lifting | 6526 |
| constant-only writes before fold | 4424 |
| constant-only writes after fold  | 4424 |
| byte-stores coalesced | 312 |
| stmts killed by DCE | 3546 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xec08e4
   rcx = 0x7
   rdx = 0x181f9b99384b27af
   r12 = 0x96fe701
   r13 = 0x0
   rsp = 0x7fff001fec40
   rip = 0x1405d9d4a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3645)
    t2 = zext<?>(v3648)
    t3 = zext<?>(v3658)
    t4 = zext<?>(v3661)
    t5 = zext<?>(v3669)
    t6 = zext<?>(v3678)
    t7 = zext<?>(v3686)
    t8 = zext<?>(v3695)
    t9 = zext<?>(v3704)
   t10 = zext<?>(v3713)
   t11 = (v3755 >> 0x2)
   t12 = concat(0x0, (((~(v3799) & ~(v3803)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, (((~(v3816) & ~(v3820)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3824)
   t15 = zext<?>(v3827)
   t16 = (v3836 << 0x19)
   t17 = (v3714 | v3838)
   t18 = zext<?>(v3852)
   t19 = zext<?>(v3860)
   t20 = concat(0x0, (((~(v3878) & ~(v3882)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3893)
   t22 = zext<?>(v3896)
   t23 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3907)
   t25 = zext<?>(v3915)
   t26 = concat(extract<63:16>(v3916), (extract<15:0>(v3915) - zext<?>(v3925)))
   t27 = (v4047 & v3845)
   t28 = zext<?>(v4056)
   t29 = (v4057 << 0x32)
   t30 = (v4049 | v4065)
   t31 = (v10331 ^ v10327)
   t32 = (v10333 * v10327)
   t33 = (v10344 >> 0x3c)
   t34 = (v10353 >> 0x20)
   t35 = (v10355 >> (zext<64>(extract<7:0>(v10346)) & 0x3f))
   t36 = (v10371 ^ v10369)
   t37 = (v10375 * v10369)
   t38 = (v10386 >> 0x3c)
   t39 = (v10395 >> 0x20)
   t40 = (v10397 >> (zext<64>(extract<7:0>(v10388)) & 0x3f))
   t41 = (v10362 ^ v10340)
   t42 = (v10411 * v10327)
   t43 = (v10404 ^ v10382)
   t44 = (v10422 * v10369)
   t45 = (v10418 ^ v10429)
   t46 = (v10440 ^ v10433)
   t47 = (v10451 ^ v10449)
   t48 = (v10453 * v10449)
   t49 = (v10464 >> 0x3c)
   t50 = (v10473 >> 0x20)
   t51 = (v10475 >> (zext<64>(extract<7:0>(v10466)) & 0x3f))
   t52 = (v10482 ^ v10460)
   t53 = (v10489 * v10449)
   t54 = (v10496 ^ v10429)
   t55 = (v10507 ^ v10500)
   t56 = (v10518 ^ v10516)
   t57 = (v10520 * v10516)
   t58 = (v10531 >> 0x3c)
   t59 = (v10540 >> 0x20)
   t60 = (v10542 >> (zext<64>(extract<7:0>(v10533)) & 0x3f))
   t61 = (v10509 | v10442)
   t62 = (v10549 ^ v10527)
   t63 = (v10563 * v10516)
   t64 = (v10570 ^ v10429)
   t65 = (v10581 ^ v10574)
   t66 = (v10583 | v10556)
   t67 = concat(0x0, ((v10599 == 0) ? 0x1 : 0x0))
   t68 = zext<?>(v10810)
   t69 = zext<?>(v10813)
   t70 = zext<?>(v10821)
   t71 = zext<?>(v10832)
   t72 = zext<?>(v10837)
   t73 = zext<?>(v10845)
   t74 = zext<?>(v10854)
   t75 = zext<?>(v10857)
   t76 = zext<?>(v10866)
   t77 = (v10874 >> 0x1c)
   t78 = (v10896 >> 0x1b)
   t79 = zext<?>(v10918)
   t80 = zext<?>(v10921)
   t81 = concat(0x0, ((v10938 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v10963)
   t84 = zext<?>(v10968)
   t85 = zext<?>(v10973)
   t86 = zext<?>(v10982)
   t87 = (v10983 << 0x1c)
   t88 = (v10867 | v10993)
   t89 = zext<?>(v11009)
   t90 = zext<?>(v11017)
   t91 = (v11027 >> 0x38)
   t92 = (v11025 >> 0x37)
   t93 = concat(0xf1e839, (0xa & extract<7:0>(v11047)))
   t94 = concat(0x22ac9, ((v11093 == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v10964), ((v11106 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, ((((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)) | ((v11093 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v11010), (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v11134)
  t100 = zext<?>(v11143)
  t101 = concat(extract<63:8>(v11144), ((v11157 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, ((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, (((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, ((((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)) + (0xa & extract<7:0>(v11047))))
  t105 = concat(0x0, (zext<16>(((((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)) + (0xa & extract<7:0>(v11047)))) * 0xff))
  t106 = concat(0x0, (((((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)) | ((v11093 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11029)))
  t107 = concat(0x0, ((((((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)) | ((v11093 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11029)) + extract<7:0>((zext<16>(((((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)) + (0xa & extract<7:0>(v11047)))) * 0xff))))
  t108 = concat(0x0, (((((((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)) | ((v11093 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11029)) + extract<7:0>((zext<16>(((((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)) + (0xa & extract<7:0>(v11047)))) * 0xff))) + 0x85))
  t109 = zext<?>(v11212)
  t110 = (v11213 << 0x38)
  t111 = (v11000 & v11222)
  t112 = (v11224 | v11215)
  t113 = (v11260 - v11231)
  t114 = -(v11231)
  t115 = (v11276 - v11270)
  t116 = (v11298 + v11231)
  t117 = (v11408 - v11336)
  t118 = (v11336 + v11418)
  t119 = (v11433 - v11418)
  t120 = (v11457 + v11449)
  t121 = (v11828 - v11815)
  t122 = (v11852 + v11844)
  t123 = zext<?>(v12231)
  t124 = zext<?>(v12239)
  t125 = zext<?>(v12242)
  t126 = zext<?>(v12253)
  t127 = zext<?>(v12271)
  t128 = zext<?>(v12294)
  t129 = zext<?>(v12302)
  t130 = zext<?>(v12332)
  t131 = concat(0x0, (((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v12375)
  t134 = zext<?>(v12386)
  t135 = zext<?>(v12394)
  t136 = zext<?>(v12403)
  t137 = zext<?>(v12412)
  t138 = (v12404 << 0x1c)
  t139 = (v12303 | v12420)
  t140 = zext<?>(v12445)
  t141 = concat(0xe0016, (((~(v12462) & ~(v12466)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v12472)
  t143 = concat(extract<63:8>(v12473), ((v12486 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0) & ((v12486 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (((((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0) & ((v12486 == 1) ? 0x1 : 0x0)) | (((~(v12462) & ~(v12466)) == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v12551), (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v12592)
  t148 = zext<?>(v12601)
  t149 = concat(0x7fff001fee, ((v12615 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, (((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)) | (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, ((((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)) | (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12445)))
  t153 = concat(0x0, (zext<16>(((((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)) | (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12445))) * 0xff))
  t154 = concat(0x0, (0x60 + v11044))
  t155 = concat(0x0, ((0x60 + v11044) + (((((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0) & ((v12486 == 1) ? 0x1 : 0x0)) | (((~(v12462) & ~(v12466)) == 1) ? 0x1 : 0x0))))
  t156 = (v12427 & v12661)
  t157 = concat(0x0, (((0x60 + v11044) + (((((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0) & ((v12486 == 1) ? 0x1 : 0x0)) | (((~(v12462) & ~(v12466)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)) | (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12445))) * 0xff))))
  t158 = zext<?>(v12679)
  t159 = (v12680 << 0x38)
  t160 = (v12663 | v12682)
  t161 = (v12696 * v12689)
  t162 = (v12698 + v12712)
  t163 = (v12712 + v4011)
  t164 = (v12728 - v12738)
  t165 = (v12738 + v12702)
  t166 = (v12762 + v12754)
  t167 = (v12764 + v12750)
  t168 = (v12837 & 0xffffffffffffff00)
  t169 = (v12839 | v12826)
  t170 = (v12846 - v12828)
  t171 = (v12863 + v12828)
  t172 = (v12835 - v12867)
  t173 = (v12887 - v12867)
  t174 = (v12889 + v12804)
  t175 = (v12867 + v12883)
  t176 = (v12897 - v12883)
  t177 = (v12921 + v12913)
  t178 = (v13363 - v13361)
  t179 = (v13365 + v13354)
  t180 = (v13381 + v13373)
  t181 = (v13410 * v12551)
  t182 = (v14148 & v14146)
  t183 = (v14157 >> 0x26)
  t184 = (v13315 + v14166)
  t185 = (v14168 & v14146)
  t186 = zext<?>(v14185)
  t187 = zext<?>(v14188)
  t188 = (v14189 << 0x26)
  t189 = (v14197 | v14170)
  t190 = (v13315 + 0x276)
  t191 = (v14211 & v14146)
  t192 = concat(extract<63:8>(v14170), 0x1)
  t193 = (v14235 - v14204)
  t194 = zext<?>(v14259)
  t195 = (v14260 << 0x26)
  t196 = (v14268 | v14219)
  t197 = (v13361 - v14275)
  t198 = concat(extract<63:8>(v14170), v13537)
  t199 = concat(extract<63:8>(v14275), v13537)
  t200 = (v14460 ^ v14456)
  t201 = (v14462 * v14456)
  t202 = (v14473 >> 0x3c)
  t203 = (v14482 >> 0x20)
  t204 = (v14484 >> (zext<64>(extract<7:0>(v14475)) & 0x3f))
  t205 = (v14491 ^ v14469)
  t206 = (v14507 ^ v14505)
  t207 = (v14509 * v14505)
  t208 = (v14520 >> 0x3c)
  t209 = (v14529 >> 0x20)
  t210 = (v14531 >> (zext<64>(extract<7:0>(v14522)) & 0x3f))
  t211 = (v14498 * v14456)
  t212 = (v14538 ^ v14516)
  t213 = (v14549 * v14505)
  t214 = (v14556 ^ v14545)
  t215 = (v14569 ^ v14567)
  t216 = (v14571 * v14567)
  t217 = (v14582 >> 0x3c)
  t218 = (v14591 >> 0x20)
  t219 = (v14593 >> (zext<64>(extract<7:0>(v14584)) & 0x3f))
  t220 = (v14607 ^ v14560)
  t221 = (v14600 ^ v14578)
  t222 = (v14616 * v14567)
  t223 = (v14623 ^ v14545)
  t224 = (v14634 ^ v14627)
  t225 = (v14636 | v14609)
  t226 = concat(0x0, ((v14682 == 1) ? 0x1 : 0x0))
  t227 = (v14688 ^ v14686)
  t228 = (v14692 * v14686)
  t229 = (v14703 >> 0x3c)
  t230 = (v14712 >> 0x20)
  t231 = (v14714 >> (zext<64>(extract<7:0>(v14705)) & 0x3f))
  t232 = (v14721 ^ v14699)
  t233 = (v14728 * v14686)
  t234 = (v14735 ^ v14545)
  t235 = concat(0x0, ((v14754 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v14760)
  t237 = (v14768 * v14662)
  t238 = (v14776 - v14772)
  t239 = (v14796 + v14772)
  t240 = (v14804 + v14792)
  t241 = concat(extract<63:8>(v14792), v13537)
  t242 = (v14690 ^ v15325)
  t243 = (v15327 * v15325)
  t244 = (v15338 >> 0x3c)
  t245 = (v15347 >> 0x20)
  t246 = (v15349 >> (zext<64>(extract<7:0>(v15340)) & 0x3f))
  t247 = (v15356 ^ v15334)
  t248 = (v15363 * v15325)
  t249 = (v15370 ^ v14545)
  t250 = (v15417 - v15317)
  t251 = (v15435 + v15427)
  t252 = (v15898 ^ v15894)
  t253 = (v15900 * v15894)
  t254 = (v15911 >> 0x3c)
  t255 = (v15920 >> 0x20)
  t256 = (v15922 >> (zext<64>(extract<7:0>(v15913)) & 0x3f))
  t257 = (v15929 ^ v15907)
  t258 = (v15946 * v15894)
  t259 = (v15959 ^ v15957)
  t260 = (v15961 * v15957)
  t261 = (v15972 >> 0x3c)
  t262 = (v15981 >> 0x20)
  t263 = (v15983 >> (zext<64>(extract<7:0>(v15974)) & 0x3f))
  t264 = (v15990 ^ v15968)
  t265 = (v15997 * v15957)
  t266 = (v16004 ^ v15953)
  t267 = (v16015 ^ v16008)
  t268 = (v16026 ^ v16024)
  t269 = (v16028 * v16024)
  t270 = (v16039 >> 0x3c)
  t271 = (v16048 >> 0x20)
  t272 = (v16050 >> (zext<64>(extract<7:0>(v16041)) & 0x3f))
  t273 = (v16057 ^ v16035)
  t274 = (v16064 * v16024)
  t275 = (v16071 ^ v15953)
  t276 = (v16082 ^ v16075)
  t277 = (v16084 | v16017)
  t278 = concat(extract<63:8>(v16119), ((v16124 == 1) ? 0x1 : 0x0))
  t279 = concat(extract<63:8>(v16119), 0x0)
  t280 = (v16135 ^ v16137)
  t281 = (v16139 * v16137)
  t282 = (v16150 >> 0x3c)
  t283 = (v16159 >> 0x20)
  t284 = (v16161 >> (zext<64>(extract<7:0>(v16152)) & 0x3f))
  t285 = (v16168 ^ v16146)
  t286 = (v16175 * v16137)
  t287 = (v16182 ^ v15953)
  t288 = concat(0x0, ((v16201 == 1) ? 0x1 : 0x0))
  t289 = (v16231 ^ v16229)
  t290 = (v16233 * v16229)
  t291 = (v16244 >> 0x3c)
  t292 = (v16253 >> 0x20)
  t293 = (v16255 >> (zext<64>(extract<7:0>(v16246)) & 0x3f))
  t294 = (v16262 ^ v16240)
  t295 = (v16269 * v16229)
  t296 = (v16276 ^ v15953)
  t297 = (v16298 - v15317)
  t298 = (v16340 + v16332)
  t299 = (v16419 & v16415)
  t300 = (v16421 + v16421)
  t301 = (v16415 + v16417)
  t302 = (v16436 - v16428)
  t303 = (v16456 & v16454)
  t304 = (v16444 & v16454)
  t305 = (v16446 & v16454)
  t306 = (v16479 >> 0x2a)
  t307 = (v16488 >> 0x29)
  t308 = zext<?>(v16497)
  t309 = concat(0x0, (((~(v16514) & ~(v16518)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v16522)
  t311 = zext<?>(v16544)
  t312 = zext<?>(v16553)
  t313 = zext<?>(v16562)
  t314 = (v16563 << 0x2a)
  t315 = (v16571 | v16472)
  t316 = (v16598 - v16596)
  t317 = (v16614 * v16596)
  t318 = (v15374 - v16778)
  t319 = (v16842 + v16821)
  t320 = (v16901 * v13470)
  t321 = (v17336 * v17338)
  t322 = (v17340 - v17344)
  t323 = (v17354 + v17344)
  t324 = (v17375 * v17338)
  t325 = (v17338 - v17367)
  t326 = (v17377 - v17367)
  t327 = (v17502 & 0xffffffffffffff00)
  t328 = (v17511 | v17504)
  t329 = (v17520 * v17513)
  t330 = (v17538 * v17534)
  t331 = (v17544 * v17534)
  t332 = (v17540 + v17500)
  t333 = (v17522 - v17500)
  t334 = (v17558 + v17546)
  t335 = (v17596 * v17500)
  t336 = (v17598 + v17588)
  t337 = (v17726 - v17728)
  t338 = (v17738 + v17728)
  t339 = -(v17761)
  t340 = (v17913 - v17883)
  t341 = (v17959 + v17951)
  t342 = (v18375 * v14204)
  t343 = (v22347 >> 0x26)
  t344 = (v22358 >> 0x26)
  t345 = zext<?>(v22367)
  t346 = (v22378 & v22376)
  t347 = (v22356 + v22345)
  t348 = (v22387 & v22376)
  t349 = (v22396 + 0x226)
  t350 = (v22404 & v22376)
  t351 = concat(0x0, (((~(v22428) & ~(v22432)) == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v22444)
  t353 = (v22445 << 0x26)
  t354 = (v22453 | v22412)
  t355 = (v22469 - v22460)
  t356 = (v22487 - v22460)
  t357 = (v22481 + v22460)
  t358 = (v22489 - v22481)
  t359 = (v23243 * v18636)
  t360 = zext<?>(v23260)
  t361 = (v23279 | v23261)
  t362 = (v23218 * v23281)
  t363 = (v23235 - v23299)
  t364 = (v23311 + v23303)
  t365 = (v23299 + v19775)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<31:0>(v3641)
  t451 = (v3645 & 0x1ffffff)
  t452 = (v3658 | 0xfff)
  t453 = (0xfff + extract<31:0>(v3641))
  t454 = (v3669 & 0x1ffffff)
  t455 = -(v3661)
  t456 = (v3686 + extract<31:0>(v3641))
  t457 = (v3695 + 0xfff)
  t458 = (v3704 & 0x1ffffff)
  t459 = extract<63:56>(v3641)
  t460 = extract<55:48>(v3641)
  t461 = extract<47:40>(v3641)
  t462 = extract<39:32>(v3641)
  t463 = extract<31:24>(v3641)
  t464 = extract<23:16>(v3641)
  t465 = extract<15:8>(v3641)
  t466 = extract<63:56>(v3768)
  t467 = extract<55:48>(v3768)
  t468 = extract<47:40>(v3768)
  t469 = extract<39:32>(v3768)
  t470 = extract<31:24>(v3768)
  t471 = extract<23:16>(v3768)
  t472 = extract<15:8>(v3768)
  t473 = (v3648 - v3678)
  t474 = (v3713 - v3678)
  t475 = extract<31:0>(v3805)
  t476 = (v3824 - extract<31:0>(v3822))
  t477 = (extract<31:0>(v3641) >> 0x19)
  t478 = (extract<31:0>(v3805) + v3852)
  t479 = (v3827 - v3860)
  t480 = extract<31:0>(v3822)
  t481 = (v3893 + v3852)
  t482 = (extract<31:0>(v3905) & extract<31:0>(v3822))
  t483 = (v3907 | extract<31:0>(v3884))
  t484 = (v3860 - v3852)
  t485 = extract<63:56>(v3946)
  t486 = extract<55:48>(v3946)
  t487 = extract<47:40>(v3946)
  t488 = extract<39:32>(v3946)
  t489 = extract<31:24>(v3946)
  t490 = extract<23:16>(v3946)
  t491 = extract<15:8>(v3946)
  t492 = extract<63:56>(v3959)
  t493 = extract<55:48>(v3959)
  t494 = extract<47:40>(v3959)
  t495 = extract<39:32>(v3959)
  t496 = extract<31:24>(v3959)
  t497 = extract<23:16>(v3959)
  t498 = extract<15:8>(v3959)
  t499 = extract<63:56>(v3972)
  t500 = extract<55:48>(v3972)
  t501 = extract<47:40>(v3972)
  t502 = extract<39:32>(v3972)
  t503 = extract<31:24>(v3972)
  t504 = extract<23:16>(v3972)
  t505 = extract<15:8>(v3972)
  t506 = extract<63:56>(v3998)
  t507 = extract<55:48>(v3998)
  t508 = extract<47:40>(v3998)
  t509 = extract<39:32>(v3998)
  t510 = extract<31:24>(v3998)
  t511 = extract<23:16>(v3998)
  t512 = extract<15:8>(v3998)
  t513 = extract<63:56>(v4011)
  t514 = extract<55:48>(v4011)
  t515 = extract<47:40>(v4011)
  t516 = extract<39:32>(v4011)
  t517 = extract<31:24>(v4011)
  t518 = extract<23:16>(v4011)
  t519 = extract<15:8>(v4011)
  t520 = extract<63:56>(v4024)
  t521 = extract<55:48>(v4024)
  t522 = extract<47:40>(v4024)
  t523 = extract<39:32>(v4024)
  t524 = extract<31:24>(v4024)
  t525 = extract<23:16>(v4024)
  t526 = extract<15:8>(v4024)
  t527 = -(extract<31:0>(v4039))
  t528 = extract<63:56>(v4352)
  t529 = extract<55:48>(v4352)
  t530 = extract<47:40>(v4352)
  t531 = extract<39:32>(v4352)
  t532 = extract<31:24>(v4352)
  t533 = extract<23:16>(v4352)
  t534 = extract<15:8>(v4352)
  t535 = extract<63:56>(v4072)
  t536 = extract<55:48>(v4072)
  t537 = extract<47:40>(v4072)
  t538 = extract<39:32>(v4072)
  t539 = extract<31:24>(v4072)
  t540 = extract<23:16>(v4072)
  t541 = extract<15:8>(v4072)
  t542 = extract<31:0>(v10808)
  t543 = (v10810 & 0x1d9a019)
  t544 = (v10813 + v10813)
  t545 = extract<31:0>((v10808 + v10830))
  t546 = (v10832 & 0xfffffff)
  t547 = -(v10821)
  t548 = extract<31:0>((v10808 + v10846))
  t549 = (v10854 + 0x9d9a019)
  t550 = (v10857 & 0xfffffff)
  t551 = extract<63:56>(v10876)
  t552 = extract<55:48>(v10876)
  t553 = extract<47:40>(v10876)
  t554 = extract<39:32>(v10876)
  t555 = extract<31:24>(v10876)
  t556 = extract<23:16>(v10876)
  t557 = extract<15:8>(v10876)
  t558 = extract<63:56>(v10900)
  t559 = extract<55:48>(v10900)
  t560 = extract<47:40>(v10900)
  t561 = extract<39:32>(v10900)
  t562 = extract<31:24>(v10900)
  t563 = extract<23:16>(v10900)
  t564 = extract<15:8>(v10900)
  t565 = extract<31:0>(v10900)
  t566 = (v10918 & 0x4559259)
  t567 = (v10837 - 0x9d9a019)
  t568 = (v10866 - v10837)
  t569 = extract<31:0>((v10944 + v10883))
  t570 = extract<31:0>((v10964 + v10966))
  t571 = (v10968 - v10921)
  t572 = (v10973 - extract<31:0>(v10961))
  t573 = (v10968 & 0xfffffff)
  t574 = (v10982 & 0xfffffff)
  t575 = extract<63:56>(v11029)
  t576 = extract<55:48>(v11029)
  t577 = extract<47:40>(v11029)
  t578 = extract<39:32>(v11029)
  t579 = extract<31:24>(v11029)
  t580 = extract<23:16>(v11029)
  t581 = extract<15:8>(v11029)
  t582 = extract<63:56>(v11047)
  t583 = extract<55:48>(v11047)
  t584 = extract<47:40>(v11047)
  t585 = extract<39:32>(v11047)
  t586 = extract<31:24>(v11047)
  t587 = extract<23:16>(v11047)
  t588 = extract<15:8>(v11047)
  t589 = (v11009 - 0x22ac92c)
  t590 = (v10963 & 0xfffffff)
  t591 = (v11017 - v11009)
  t592 = (v10921 + extract<31:0>(v10961))
  t593 = -(v11134)
  t594 = (v11143 & 0xfffffff)
  t595 = (((((((v10938 == 1) ? 0x1 : 0x0) & ((v11106 == 1) ? 0x1 : 0x0)) | ((v11093 == 1) ? 0x1 : 0x0)) + extract<7:0>(v11029)) + extract<7:0>((zext<16>(((((((~(v10955) & ~(v10959)) == 1) ? 0x1 : 0x0) & ((v11157 == 1) ? 0x1 : 0x0)) | (((~(v11126) & ~(v11130)) == 1) ? 0x1 : 0x0)) + (0xa & extract<7:0>(v11047)))) * 0xff))) + 0x85)
  t596 = zext<?>(v11211)
  t597 = extract<63:56>(v11306)
  t598 = extract<55:48>(v11306)
  t599 = extract<47:40>(v11306)
  t600 = extract<39:32>(v11306)
  t601 = extract<31:24>(v11306)
  t602 = extract<23:16>(v11306)
  t603 = extract<15:8>(v11306)
  t604 = extract<63:56>(v11524)
  t605 = extract<55:48>(v11524)
  t606 = extract<47:40>(v11524)
  t607 = extract<39:32>(v11524)
  t608 = extract<31:24>(v11524)
  t609 = extract<23:16>(v11524)
  t610 = extract<15:8>(v11524)
  t611 = (0xa7f070a6 & extract<31:0>(v12229))
  t612 = extract<31:0>((v12219 + v12229))
  t613 = (v12231 + v12231)
  t614 = (v12239 - v12242)
  t615 = (0x1c002cd4 & extract<31:0>(v10900))
  t616 = (v12239 & 0xfffffff)
  t617 = (v12253 & 0xfffffff)
  t618 = (0xe00166a + extract<31:0>(v12330))
  t619 = (0x7f070a6 - v12294)
  t620 = (v12302 - v12294)
  t621 = (v12332 + extract<31:0>(v12356))
  t622 = (v12375 & 0xfffffff)
  t623 = (v12375 - v12271)
  t624 = (v12394 - extract<31:0>(v12373))
  t625 = (0xfffffff & v12403)
  t626 = (extract<31:0>(v12443) & 0xc1)
  t627 = (0xe00166a - v12386)
  t628 = (extract<31:0>(v12470) + extract<31:0>(v12356))
  t629 = (v12472 & 0xfffffff)
  t630 = (v12412 - v12386)
  t631 = extract<63:56>(v12527)
  t632 = extract<55:48>(v12527)
  t633 = extract<47:40>(v12527)
  t634 = extract<39:32>(v12527)
  t635 = extract<31:24>(v12527)
  t636 = extract<23:16>(v12527)
  t637 = extract<15:8>(v12527)
  t638 = extract<63:56>(v11471)
  t639 = extract<55:48>(v11471)
  t640 = extract<47:40>(v11471)
  t641 = extract<39:32>(v11471)
  t642 = extract<31:24>(v11471)
  t643 = extract<23:16>(v11471)
  t644 = extract<15:8>(v11471)
  t645 = extract<63:56>(v12551)
  t646 = extract<55:48>(v12551)
  t647 = extract<47:40>(v12551)
  t648 = extract<39:32>(v12551)
  t649 = extract<31:24>(v12551)
  t650 = extract<23:16>(v12551)
  t651 = extract<15:8>(v12551)
  t652 = extract<63:56>(v11866)
  t653 = extract<55:48>(v11866)
  t654 = extract<47:40>(v11866)
  t655 = extract<39:32>(v11866)
  t656 = extract<31:24>(v11866)
  t657 = extract<23:16>(v11866)
  t658 = extract<15:8>(v11866)
  t659 = (v12271 + extract<31:0>(v12373))
  t660 = -(v12592)
  t661 = (v12601 & 0xfffffff)
  t662 = (((0x60 + v11044) + (((((~(v12350) & ~(v12354)) == 1) ? 0x1 : 0x0) & ((v12486 == 1) ? 0x1 : 0x0)) | (((~(v12462) & ~(v12466)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v12367) & ~(v12371)) == 1) ? 0x1 : 0x0) & ((v12615 == 1) ? 0x1 : 0x0)) | (((~(v12506) & ~(v12510)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12445))) * 0xff)))
  t663 = zext<?>(v12678)
  t664 = extract<63:56>(v12772)
  t665 = extract<55:48>(v12772)
  t666 = extract<47:40>(v12772)
  t667 = extract<39:32>(v12772)
  t668 = extract<31:24>(v12772)
  t669 = extract<23:16>(v12772)
  t670 = extract<15:8>(v12772)
  t671 = extract<63:56>(v12937)
  t672 = extract<55:48>(v12937)
  t673 = extract<47:40>(v12937)
  t674 = extract<39:32>(v12937)
  t675 = extract<31:24>(v12937)
  t676 = extract<23:16>(v12937)
  t677 = extract<15:8>(v12937)
  t678 = extract<63:56>(v13236)
  t679 = extract<55:48>(v13236)
  t680 = extract<47:40>(v13236)
  t681 = extract<39:32>(v13236)
  t682 = extract<31:24>(v13236)
  t683 = extract<23:16>(v13236)
  t684 = extract<15:8>(v13236)
  t685 = extract<63:56>(v13276)
  t686 = extract<55:48>(v13276)
  t687 = extract<47:40>(v13276)
  t688 = extract<39:32>(v13276)
  t689 = extract<31:24>(v13276)
  t690 = extract<23:16>(v13276)
  t691 = extract<15:8>(v13276)
  t692 = extract<63:56>(v13289)
  t693 = extract<55:48>(v13289)
  t694 = extract<47:40>(v13289)
  t695 = extract<39:32>(v13289)
  t696 = extract<31:24>(v13289)
  t697 = extract<23:16>(v13289)
  t698 = extract<15:8>(v13289)
  t699 = extract<63:56>(v13412)
  t700 = extract<55:48>(v13412)
  t701 = extract<47:40>(v13412)
  t702 = extract<39:32>(v13412)
  t703 = extract<31:24>(v13412)
  t704 = extract<23:16>(v13412)
  t705 = extract<15:8>(v13412)
  t706 = extract<63:56>(v13442)
  t707 = extract<55:48>(v13442)
  t708 = extract<47:40>(v13442)
  t709 = extract<39:32>(v13442)
  t710 = extract<31:24>(v13442)
  t711 = extract<23:16>(v13442)
  t712 = extract<15:8>(v13442)
  t713 = extract<63:56>(v13470)
  t714 = extract<55:48>(v13470)
  t715 = extract<47:40>(v13470)
  t716 = extract<39:32>(v13470)
  t717 = extract<31:24>(v13470)
  t718 = extract<23:16>(v13470)
  t719 = extract<15:8>(v13470)
  t720 = extract<63:56>(v13509)
  t721 = extract<55:48>(v13509)
  t722 = extract<47:40>(v13509)
  t723 = extract<39:32>(v13509)
  t724 = extract<31:24>(v13509)
  t725 = extract<23:16>(v13509)
  t726 = extract<15:8>(v13509)
  t727 = extract<63:56>(v13522)
  t728 = extract<55:48>(v13522)
  t729 = extract<47:40>(v13522)
  t730 = extract<39:32>(v13522)
  t731 = extract<31:24>(v13522)
  t732 = extract<23:16>(v13522)
  t733 = extract<15:8>(v13522)
  t734 = (v14170 - v14166)
  t735 = extract<31:0>(v14159)
  t736 = (v14185 + zext<?>(v14179))
  t737 = (v14219 - v14150)
  t738 = (extract<31:0>(v14159) + zext<?>(v14253))
  t739 = extract<63:56>(v14204)
  t740 = extract<55:48>(v14204)
  t741 = extract<47:40>(v14204)
  t742 = extract<39:32>(v14204)
  t743 = extract<31:24>(v14204)
  t744 = extract<23:16>(v14204)
  t745 = extract<15:8>(v14204)
  t746 = (v14739 - v14746)
  t747 = (extract<31:0>(v14758) & extract<31:0>(v14684))
  t748 = extract<63:56>(v14812)
  t749 = extract<55:48>(v14812)
  t750 = extract<47:40>(v14812)
  t751 = extract<39:32>(v14812)
  t752 = extract<31:24>(v14812)
  t753 = extract<23:16>(v14812)
  t754 = extract<15:8>(v14812)
  t755 = (v16186 - v16193)
  t756 = extract<63:56>(v16280)
  t757 = extract<55:48>(v16280)
  t758 = extract<47:40>(v16280)
  t759 = extract<39:32>(v16280)
  t760 = extract<31:24>(v16280)
  t761 = extract<23:16>(v16280)
  t762 = extract<15:8>(v16280)
  t763 = (extract<31:0>(v16490) & 0x307000)
  t764 = (v16472 - v16465)
  t765 = (extract<31:0>(v16520) | v16497)
  t766 = (v16465 - v16458)
  t767 = (extract<31:0>(v16481) + zext<?>(v16532))
  t768 = (v16544 - v16522)
  t769 = (v16553 + 0x183800)
  t770 = extract<63:56>(v16578)
  t771 = extract<55:48>(v16578)
  t772 = extract<47:40>(v16578)
  t773 = extract<39:32>(v16578)
  t774 = extract<31:24>(v16578)
  t775 = extract<23:16>(v16578)
  t776 = extract<15:8>(v16578)
  t777 = extract<63:56>(v17449)
  t778 = extract<55:48>(v17449)
  t779 = extract<47:40>(v17449)
  t780 = extract<39:32>(v17449)
  t781 = extract<31:24>(v17449)
  t782 = extract<23:16>(v17449)
  t783 = extract<15:8>(v17449)
  t784 = extract<63:56>(v17668)
  t785 = extract<55:48>(v17668)
  t786 = extract<47:40>(v17668)
  t787 = extract<39:32>(v17668)
  t788 = extract<31:24>(v17668)
  t789 = extract<23:16>(v17668)
  t790 = extract<15:8>(v17668)
  t791 = extract<63:56>(v17742)
  t792 = extract<55:48>(v17742)
  t793 = extract<47:40>(v17742)
  t794 = extract<39:32>(v17742)
  t795 = extract<31:24>(v17742)
  t796 = extract<23:16>(v17742)
  t797 = extract<15:8>(v17742)
  t798 = extract<63:56>(v17847)
  t799 = extract<55:48>(v17847)
  t800 = extract<47:40>(v17847)
  t801 = extract<39:32>(v17847)
  t802 = extract<31:24>(v17847)
  t803 = extract<23:16>(v17847)
  t804 = extract<15:8>(v17847)
  t805 = extract<63:56>(v18360)
  t806 = extract<55:48>(v18360)
  t807 = extract<47:40>(v18360)
  t808 = extract<39:32>(v18360)
  t809 = extract<31:24>(v18360)
  t810 = extract<23:16>(v18360)
  t811 = extract<15:8>(v18360)
  t812 = extract<63:56>(v18583)
  t813 = extract<55:48>(v18583)
  t814 = extract<47:40>(v18583)
  t815 = extract<39:32>(v18583)
  t816 = extract<31:24>(v18583)
  t817 = extract<23:16>(v18583)
  t818 = extract<15:8>(v18583)
  t819 = extract<63:56>(v18623)
  t820 = extract<55:48>(v18623)
  t821 = extract<47:40>(v18623)
  t822 = extract<39:32>(v18623)
  t823 = extract<31:24>(v18623)
  t824 = extract<23:16>(v18623)
  t825 = extract<15:8>(v18623)
  t826 = extract<63:56>(v18636)
  t827 = extract<55:48>(v18636)
  t828 = extract<47:40>(v18636)
  t829 = extract<39:32>(v18636)
  t830 = extract<31:24>(v18636)
  t831 = extract<23:16>(v18636)
  t832 = extract<15:8>(v18636)
  t833 = extract<63:56>(v18767)
  t834 = extract<55:48>(v18767)
  t835 = extract<47:40>(v18767)
  t836 = extract<39:32>(v18767)
  t837 = extract<31:24>(v18767)
  t838 = extract<23:16>(v18767)
  t839 = extract<15:8>(v18767)
  t840 = extract<63:56>(v18784)
  t841 = extract<55:48>(v18784)
  t842 = extract<47:40>(v18784)
  t843 = extract<39:32>(v18784)
  t844 = extract<31:24>(v18784)
  t845 = extract<23:16>(v18784)
  t846 = extract<15:8>(v18784)
  t847 = extract<63:56>(v18862)
  t848 = extract<55:48>(v18862)
  t849 = extract<47:40>(v18862)
  t850 = extract<39:32>(v18862)
  t851 = extract<31:24>(v18862)
  t852 = extract<23:16>(v18862)
  t853 = extract<15:8>(v18862)
  t854 = extract<63:56>(v18888)
  t855 = extract<55:48>(v18888)
  t856 = extract<47:40>(v18888)
  t857 = extract<39:32>(v18888)
  t858 = extract<31:24>(v18888)
  t859 = extract<23:16>(v18888)
  t860 = extract<15:8>(v18888)
  t861 = extract<63:56>(v18914)
  t862 = extract<55:48>(v18914)
  t863 = extract<47:40>(v18914)
  t864 = extract<39:32>(v18914)
  t865 = extract<31:24>(v18914)
  t866 = extract<23:16>(v18914)
  t867 = extract<15:8>(v18914)
  t868 = extract<63:56>(v18940)
  t869 = extract<55:48>(v18940)
  t870 = extract<47:40>(v18940)
  t871 = extract<39:32>(v18940)
  t872 = extract<31:24>(v18940)
  t873 = extract<23:16>(v18940)
  t874 = extract<15:8>(v18940)
  t875 = extract<63:56>(v18953)
  t876 = extract<55:48>(v18953)
  t877 = extract<47:40>(v18953)
  t878 = extract<39:32>(v18953)
  t879 = extract<31:24>(v18953)
  t880 = extract<23:16>(v18953)
  t881 = extract<15:8>(v18953)
  t882 = (extract<31:0>(v22360) + extract<31:0>(v22349))
  t883 = (v22380 - v22389)
  t884 = (v22412 - v22389)
  t885 = ((extract<31:0>(v22434) + v22367) + zext<?>(v22438))
  t886 = extract<63:56>(v23245)
  t887 = extract<55:48>(v23245)
  t888 = extract<47:40>(v23245)
  t889 = extract<39:32>(v23245)
  t890 = extract<31:24>(v23245)
  t891 = extract<23:16>(v23245)
  t892 = extract<15:8>(v23245)
  t893 = (extract<31:0>(v23245) & 0x1)
  t894 = extract<63:56>(v23261)
  t895 = extract<55:48>(v23261)
  t896 = extract<47:40>(v23261)
  t897 = extract<39:32>(v23261)
  t898 = extract<31:24>(v23260)
  t899 = extract<23:16>(v23260)
  t900 = extract<15:8>(v23260)
  t901 = extract<63:56>(v23281)
  t902 = extract<55:48>(v23281)
  t903 = extract<47:40>(v23281)
  t904 = extract<39:32>(v23281)
  t905 = extract<31:24>(v23281)
  t906 = extract<23:16>(v23281)
  t907 = extract<15:8>(v23281)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e54197: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14128a87d: mov rbp, rsp
    rbp = v2770;

    // 0x14128a887: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14128a896: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14128a8ac: mov rax, rcx
    rax = v2818;

    // 0x14128a8af: mov r11, rcx
    r11 = v2818;

    // 0x14128a8bc: mov rdi, r8
    rdi = v2805;

    // 0x14128a8bf: xor rdi, rsi
    rdi = v2824;

    // 0x14128a8c6: mov rcx, rdi
    rcx = v2835;

    // 0x14128a8cd: mov rdx, rdi
    rdx = v2835;

    // 0x14128a8d7: sub rax, r8
    rax = v2820;

    // 0x14128a8eb: mov rdi, r8
    rdi = v2805;

    // 0x14128a8ee: xor rdi, rsi
    rdi = v2883;

    // 0x14128a8f5: mov rcx, rdi
    rcx = v2894;

    // 0x14128a8fc: mov r9, rdi
    r9 = v2894;

    // 0x14128a910: mov r10, r9
    r10 = v2930;

    // 0x14128a92a: mov rdi, r8
    rdi = v2805;

    // 0x14128a92d: mov r9, r8
    r9 = v2805;

    // 0x14128a930: xor rdi, rdx
    rdi = v2952;

    // 0x14128a937: mov rcx, rdi
    rcx = v2965;

    // 0x14128a93e: mov r8, rdi
    r8 = v2965;

    // 0x14128a968: or rcx, rsi
    rcx = v2945;

    // 0x14128a978: mov rdi, r9
    rdi = v2956;

    // 0x14128a97b: xor rdi, rsi
    rdi = v3048;

    // 0x14128a982: mov rcx, rdi
    rcx = v3059;

    // 0x14128a989: mov r8, rdi
    r8 = v3059;

    // 0x14128a993: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14128a9c3: imul rax, rcx
    rax = v2864;

    // 0x14128a9dd: mov r14, rdx
    r14 = v3172;

    // 0x14128a9ed: mov rcx, r15
    rcx = v2792;

    // 0x14128a9f3: mov r12, r11
    r12 = v2822;

    // 0x14128a9f9: mov r15, rcx
    r15 = v3187;

    // 0x14128aa0a: mov r8, r9
    r8 = v2956;

    // 0x14128aa0d: xor r8, rdi
    r8 = v3218;

    // 0x14128aa14: mov rcx, r8
    rcx = v3229;

    // 0x14128aa1b: mov r10, r8
    r10 = v3229;

    // 0x14128aa43: mov r8, r9
    r8 = v2956;

    // 0x14128aa46: xor r8, rdi
    r8 = v3279;

    // 0x14128aa4d: mov rcx, r8
    rcx = v3290;

    // 0x14128aa54: mov rsi, r8
    rsi = v3290;

    // 0x14128aa72: mov r8, r9
    r8 = v2956;

    // 0x14128aa75: mov r11, r9
    r11 = v2956;

    // 0x14128aa78: xor r8, rdi
    r8 = v3337;

    // 0x14128aa7f: mov rcx, r8
    rcx = v3350;

    // 0x14128aa86: mov r9, r8
    r9 = v3350;

    // 0x14128aaa7: mov rbx, r10
    rbx = v3275;

    // 0x14128aac5: mov rdi, rsi
    rdi = v3428;

    // 0x14128aac8: sub rdi, r11
    rdi = v3430;

    // 0x14128aad2: mov r8, r12
    r8 = v3195;

    // 0x14128aaeb: mov r10, r11
    r10 = v3341;

    // 0x14128aaee: mov r13, r11
    r13 = v3341;

    // 0x14128aaf8: xor r10, r9
    r10 = v3478;

    // 0x14128aaff: mov rcx, r10
    rcx = v3502;

    // 0x14128ab06: mov r11, r10
    r11 = v3502;

    // 0x14128ab3b: mov r10, qword ptr [rbp - 0x68]
    r10 = v3088;

    // 0x14128ab5a: add rdx, r8
    rdx = v3454;

    // 0x14128ab61: add rsi, r8
    rsi = v3454;

    // 0x14128ab64: mov r15, qword ptr [rbp - 0x140]
    r15 = v2673;

    // 0x14128ab6b: mov r11, qword ptr [r15 + 0x50]
    r11 = v2054;

    // 0x14128ab74: mov ebx, r11d
    rbx = t1;

    // 0x14128ab77: and ebx, ecx
    rbx = t2;

    // 0x14128ab7f: mov r9d, r11d
    r9 = t3;

    // 0x14128ab82: or r9d, r8d
    r9 = t4;

    // 0x14128ab85: add r8d, r11d
    r8 = t5;

    // 0x14128ab88: and r8d, ecx
    r8 = t6;

    // 0x14128ab8b: neg r9d
    r9 = t7;

    // 0x14128ab8e: add r9d, r11d
    r9 = t8;

    // 0x14128ab91: add r9d, 0xfff
    r9 = t9;

    // 0x14128ab98: and r9d, ecx
    r9 = t10;

    // 0x14128aba6: mov r12, r10
    r12 = v3577;

    // 0x14128abaf: mov r10, r11
    r10 = v3641;

    // 0x14128abb9: shr r10, cl
    r10 = t11;

    // 0x14128abcc: seta cl
    rcx = t12;

    // 0x14128abd4: seta bl
    rbx = t13;

    // 0x14128abd7: mov r8d, ecx
    r8 = t14;

    // 0x14128abda: sub r8d, ebx
    r8 = t15;

    // 0x14128abdd: mov r10, r8
    r10 = v3828;

    // 0x14128abe0: shl r10, 0x19
    r10 = t16;

    // 0x14128abe4: or r9, r10
    r9 = t17;

    // 0x14128abe7: shr r11d, 0x19
    r11 = t18;

    // 0x14128abeb: add ecx, r11d
    rcx = t19;

    // 0x14128abf4: seta r14b
    r14 = t20;

    // 0x14128abfb: mov r8d, ebx
    r8 = t21;

    // 0x14128abfe: add r8d, r11d
    r8 = t22;

    // 0x14128ac01: sete r10b
    r10 = t23;

    // 0x14128ac05: and r10d, ebx
    r10 = t24;

    // 0x14128ac08: or r10d, r14d
    r10 = t25;

    // 0x14128ac0e: lea rax, [rax + r13]
    rax = v3140;

    // 0x14128ac12: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x14128ac1c: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x14128ac27: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x14128ac32: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x14128ac40: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x14128ac4e: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x14128ac5c: mov rcx, qword ptr [r15 + 0x158]
    rcx = v2059;

    // 0x14128ac6a: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x14128ac7c: sbb r10w, 0
    r10 = t26;

    // 0x14128ac8b: and r8, r9
    r8 = t27;

    // 0x14128ac8e: neg r10d
    r10 = t28;

    // 0x14128ac91: shl r10, 0x32
    r10 = t29;

    // 0x14128ac95: or r8, r10
    r8 = t30;

    // 0x14128acac: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x14128acd7: mov r11, r13
    r11 = v4037;

    // 0x14128acda: xor r11, r10
    r11 = v4129;

    // 0x14128ace1: mov rcx, r11
    rcx = v4140;

    // 0x14128ace8: mov r9, r11
    r9 = v4140;

    // 0x14128acfc: mov rax, r13
    rax = v4037;

    // 0x14128acff: xor rax, rbx
    rax = v4169;

    // 0x14128ad06: mov rcx, rax
    rcx = v4180;

    // 0x14128ad0d: mov r14, rax
    r14 = v4180;

    // 0x14128ad46: mov r11, r13
    r11 = v4037;

    // 0x14128ad49: xor r11, r9
    r11 = v4247;

    // 0x14128ad50: mov rcx, r11
    rcx = v4269;

    // 0x14128ad57: mov rbx, r11
    rbx = v4269;

    // 0x14128ad81: or rcx, r10
    rcx = v4240;

    // 0x14128ad8b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3768;

    // 0x14128ada3: mov r9, r13
    r9 = v4037;

    // 0x14128ada6: xor r9, rdx
    r9 = v4367;

    // 0x14128adad: mov rcx, r9
    rcx = v4378;

    // 0x14128adb4: mov r10, r9
    r10 = v4378;

    // 0x14128ade3: mov rsi, rcx
    rsi = v4450;

    // 0x14128adf7: mov r13, qword ptr [rbp - 0x68]
    r13 = v3088;

    // 0x14128ae0f: mov r8, rsi
    r8 = v4457;

    // 0x14128ae19: mov rcx, r8
    rcx = v4501;

    // 0x14128ae1c: mov r10, r8
    r10 = v4501;

    // 0x14128ae23: imul rcx, r15
    rcx = v4121;

    // 0x14128ae2c: add rdx, r15
    rdx = v4121;

    // 0x14128ae32: mov r15, r12
    r15 = v4090;

    // 0x14128ae3b: mov r11, qword ptr [rbp - 0x60]
    r11 = v3174;

    // 0x14128ae43: add rdi, rdx
    rdi = v4557;

    // 0x14128ae5e: mov rdx, rcx
    rdx = v4581;

    // 0x14128ae61: mov r9, rcx
    r9 = v4581;

    // 0x14128ae64: xor rdx, rax
    rdx = v4583;

    // 0x14128ae6b: mov rcx, rdx
    rcx = v4596;

    // 0x14128ae72: mov rsi, rdx
    rsi = v4596;

    // 0x14128ae7f: mov r8, rsi
    r8 = v4625;

    // 0x14128ae8c: mov rdi, r9
    rdi = v4587;

    // 0x14128ae8f: xor rdi, rsi
    rdi = v4634;

    // 0x14128ae96: mov rcx, rdi
    rcx = v4645;

    // 0x14128ae9d: mov rdx, rdi
    rdx = v4645;

    // 0x14128aebf: mov rsi, r9
    rsi = v4587;

    // 0x14128aec6: xor rsi, rax
    rsi = v4696;

    // 0x14128aecd: mov rcx, rsi
    rcx = v4718;

    // 0x14128aed4: mov rdi, rsi
    rdi = v4718;

    // 0x14128aef5: mov rbx, r8
    rbx = v4674;

    // 0x14128af19: mov r14, qword ptr [rbp - 0x88]
    r14 = v4092;

    // 0x14128af20: mov rax, r14
    rax = v4805;

    // 0x14128af33: mov r12, rax
    r12 = v4819;

    // 0x14128af3f: or r8, rcx
    r8 = v4749;

    // 0x14128af4f: mov r8, r9
    r8 = v4587;

    // 0x14128af52: xor r8, rdi
    r8 = v4856;

    // 0x14128af59: mov rcx, r8
    rcx = v4867;

    // 0x14128af60: mov r9, r8
    r9 = v4867;

    // 0x14128af9c: mov rdi, rax
    rdi = v4948;

    // 0x14128afc3: mov rdx, r10
    rdx = v4510;

    // 0x14128afc9: mov rcx, rdx
    rcx = v5016;

    // 0x14128afcc: mov r10, rdx
    r10 = v5016;

    // 0x14128afd6: imul rcx, r12
    rcx = v4827;

    // 0x14128afda: mov rdx, rdi
    rdx = v4966;

    // 0x14128aff4: mov rdx, rcx
    rdx = v5064;

    // 0x14128aff7: mov rbx, rcx
    rbx = v5064;

    // 0x14128affa: xor rdx, rdi
    rdx = v5066;

    // 0x14128b001: mov rcx, rdx
    rcx = v5079;

    // 0x14128b008: mov rsi, rdx
    rsi = v5079;

    // 0x14128b01f: mov r9, rbx
    r9 = v5070;

    // 0x14128b022: xor r9, r8
    r9 = v5115;

    // 0x14128b029: mov rcx, r9
    rcx = v5126;

    // 0x14128b030: mov rdx, r9
    rdx = v5126;

    // 0x14128b052: mov r8, rbx
    r8 = v5070;

    // 0x14128b055: xor r8, rdi
    r8 = v5177;

    // 0x14128b05c: mov rcx, r8
    rcx = v5188;

    // 0x14128b063: mov r9, r8
    r9 = v5188;

    // 0x14128b09e: mov r8, rbx
    r8 = v5070;

    // 0x14128b0a1: xor r8, rdi
    r8 = v5260;

    // 0x14128b0a8: mov rcx, r8
    rcx = v5271;

    // 0x14128b0af: mov r9, r8
    r9 = v5271;

    // 0x14128b15a: or rsi, r10
    rsi = v5025;

    // 0x14128b164: imul rdx, rsi
    rdx = v5507;

    // 0x14128b175: add r9, rcx
    r9 = v5555;

    // 0x14128b1e0: mov rcx, rdx
    rcx = v5744;

    // 0x14128b1e8: mov r9, rcx
    r9 = v5751;

    // 0x14128b1f2: mov r13, rdi
    r13 = v5588;

    // 0x14128b1ff: mov rdi, rdx
    rdi = v5753;

    // 0x14128b35b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5751;

    // 0x14128b375: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5588;

    // 0x14128b396: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5856;

    // 0x14128b3b4: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6163;

    // 0x14128b401: mov rbx, qword ptr [rbp - 0x180]
    rbx = v6305;

    // 0x14128b40d: mov rax, qword ptr [rbp - 0x28]
    rax = v6213;

    // 0x14128b462: mov r12, r15
    r12 = v6702;

    // 0x14128b4ae: mov rax, qword ptr [rbp - 0x28]
    rax = v6213;

    // 0x14128b5a6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6755;

    // 0x14128b60d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6960;

    // 0x14128b627: mov rax, qword ptr [rbp - 0x20]
    rax = v6702;

    // 0x14128b8d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4587;

    // 0x14128b8e3: mov r9, qword ptr [rbp - 0x120]
    r9 = v5070;

    // 0x14128b8f0: mov rdi, rcx
    rdi = v8571;

    // 0x14128b8f3: mov r10, rcx
    r10 = v8571;

    // 0x14128b91f: or rdx, rdi
    rdx = v8656;

    // 0x14128b925: mov rdi, r10
    rdi = v8597;

    // 0x14128b956: or rdx, rcx
    rdx = v8729;

    // 0x14128b959: mov rdi, r9
    rdi = v8584;

    // 0x14128b964: mov r8, r9
    r8 = v8584;

    // 0x14128b976: sub r9, rdx
    r9 = v8785;

    // 0x14128b979: mov rbx, qword ptr [rbp - 0x188]
    rbx = v5517;

    // 0x14128b980: imul r9, rbx
    r9 = v8787;

    // 0x14128b98b: sub r10, rdx
    r10 = v8801;

    // 0x14128b991: mov r11, qword ptr [rbp - 0x60]
    r11 = v3174;

    // 0x14128b9d0: mov r15, qword ptr [rbp - 0x190]
    r15 = v5567;

    // 0x14128ba0c: add rdx, r9
    rdx = v8797;

    // 0x14128bab3: mov rcx, rbx
    rcx = v8795;

    // 0x14128bab6: imul rcx, qword ptr [rbp - 0x198]
    rcx = v4819;

    // 0x14128babe: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4966;

    // 0x14128bacf: mov r9, r11
    r9 = v8819;

    // 0x14128bada: mov r11, rcx
    r11 = v9308;

    // 0x14128bb2a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3088;

    // 0x14128bb31: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4092;

    // 0x14128bb66: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4501;

    // 0x14128bb6a: imul rcx, rax
    rcx = v9479;

    // 0x14128bb6e: mov r15, qword ptr [rbp - 0x70]
    r15 = v3568;

    // 0x14128bb76: add rsi, rax
    rsi = v9479;

    // 0x14128bb7c: mov rax, rdi
    rax = v9460;

    // 0x14128bb8d: add rax, rsi
    rax = v9552;

    // 0x14128bbd6: add rcx, rsi
    rcx = v9629;

    // 0x14128bbe7: mov rdi, rdx
    rdi = v9322;

    // 0x14128bbf1: mov rcx, rdi
    rcx = v9671;

    // 0x14128bbf8: mov rax, rdi
    rax = v9671;

    // 0x14128bc0c: mov r9, rdx
    r9 = v9322;

    // 0x14128bc16: mov rcx, r9
    rcx = v9711;

    // 0x14128bc1d: mov r10, r9
    r10 = v9711;

    // 0x14128bc3f: mov r8, rdx
    r8 = v9322;

    // 0x14128bc49: mov rcx, r8
    rcx = v9773;

    // 0x14128bc50: mov rsi, r8
    rsi = v9773;

    // 0x14128bc6e: mov r8, rdx
    r8 = v9322;

    // 0x14128bc78: mov rcx, r8
    rcx = v9831;

    // 0x14128bc7f: mov r9, r8
    r9 = v9831;

    // 0x14128bce6: mov rcx, rdx
    rcx = v9960;

    // 0x14128bced: mov r10, rdx
    r10 = v9960;

    // 0x14128bd2b: mov r8, qword ptr [rbp - 0x40]
    r8 = v4587;

    // 0x14128bd2f: xor r8, rdx
    r8 = v10047;

    // 0x14128bd36: mov rcx, r8
    rcx = v10058;

    // 0x14128bd3d: mov rdi, r8
    rdi = v10058;

    // 0x14128bd55: sub rdi, rax
    rdi = v10098;

    // 0x14128bd62: mov r9, qword ptr [rbp - 0x150]
    r9 = v4037;

    // 0x14128bd69: xor r9, r8
    r9 = v10113;

    // 0x14128bd70: mov rcx, r9
    rcx = v10124;

    // 0x14128bd77: mov rsi, r9
    rsi = v10124;

    // 0x14128bda8: add rdx, rax
    rdx = v10043;

    // 0x14128bdab: mov rcx, rsi
    rcx = v10174;

    // 0x14128bdae: sub rcx, rdx
    rcx = v10204;

    // 0x14128bdc8: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3341;

    // 0x14128bdcf: mov r8, rbx
    r8 = v10226;

    // 0x14128bdd2: xor r8, rdi
    r8 = v10224;

    // 0x14128bdd9: mov rcx, r8
    rcx = v10237;

    // 0x14128bde0: mov rsi, r8
    rsi = v10237;

    // 0x14128bdfc: imul rax, qword ptr [rbp - 0x158]
    rax = v10216;

    // 0x14128be04: add rax, rdx
    rax = v10295;

    // 0x14128be07: mov rcx, rsi
    rcx = v10277;

    // 0x14128be24: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4011;

    // 0x14128be2b: mov r10, rdi
    r10 = v10329;

    // 0x14128be2e: xor r10, r8
    r10 = t31;

    // 0x14128be31: imul r10, r8
    r10 = t32;

    // 0x14128be35: mov rcx, r10
    rcx = v10340;

    // 0x14128be38: shr rcx, 0x3c
    rcx = t33;

    // 0x14128be3c: mov r9, r10
    r9 = v10340;

    // 0x14128be3f: shr r9, 0x20
    r9 = t34;

    // 0x14128be43: shr r9, cl
    r9 = t35;

    // 0x14128be50: mov r14, rdi
    r14 = v10329;

    // 0x14128be53: mov rsi, rdi
    rsi = v10329;

    // 0x14128be56: xor r14, r11
    r14 = t36;

    // 0x14128be59: imul r14, r11
    r14 = t37;

    // 0x14128be5d: mov rcx, r14
    rcx = v10382;

    // 0x14128be60: shr rcx, 0x3c
    rcx = t38;

    // 0x14128be64: mov rdi, r14
    rdi = v10382;

    // 0x14128be67: shr rdi, 0x20
    rdi = t39;

    // 0x14128be6b: shr rdi, cl
    rdi = t40;

    // 0x14128be6e: xor r9, r10
    r9 = t41;

    // 0x14128be71: imul r9, r8
    r9 = t42;

    // 0x14128be75: xor rdi, r14
    rdi = t43;

    // 0x14128be78: imul rdi, r11
    rdi = t44;

    // 0x14128be7c: xor r9, rdi
    r9 = t45;

    // 0x14128be89: xor r8, r9
    r8 = t46;

    // 0x14128be96: mov r10, rsi
    r10 = v10373;

    // 0x14128be99: xor r10, r9
    r10 = t47;

    // 0x14128be9c: imul r10, r9
    r10 = t48;

    // 0x14128bea0: mov rcx, r10
    rcx = v10460;

    // 0x14128bea3: shr rcx, 0x3c
    rcx = t49;

    // 0x14128bea7: mov r11, r10
    r11 = v10460;

    // 0x14128beaa: shr r11, 0x20
    r11 = t50;

    // 0x14128beae: shr r11, cl
    r11 = t51;

    // 0x14128beb1: xor r11, r10
    r11 = t52;

    // 0x14128beb4: imul r11, r9
    r11 = t53;

    // 0x14128beb8: xor r11, rdi
    r11 = t54;

    // 0x14128bec5: xor r9, r11
    r9 = t55;

    // 0x14128bed2: mov r11, rsi
    r11 = v10373;

    // 0x14128bed5: xor r11, r10
    r11 = t56;

    // 0x14128bed8: imul r11, r10
    r11 = t57;

    // 0x14128bedc: mov rcx, r11
    rcx = v10527;

    // 0x14128bedf: shr rcx, 0x3c
    rcx = t58;

    // 0x14128bee3: mov r14, r11
    r14 = v10527;

    // 0x14128bee6: shr r14, 0x20
    r14 = t59;

    // 0x14128beea: shr r14, cl
    r14 = t60;

    // 0x14128beed: or r9, r8
    r9 = t61;

    // 0x14128bef0: xor r14, r11
    r14 = t62;

    // 0x14128bef3: imul r14, r10
    r14 = t63;

    // 0x14128bef7: xor r14, rdi
    r14 = t64;

    // 0x14128bf04: xor rcx, r14
    rcx = t65;

    // 0x14128bf07: imul rdx, qword ptr [rbp - 0x90]
    rdx = v10319;

    // 0x14128bf0f: or rcx, r9
    rcx = t66;

    // 0x14128bf17: setne sil
    rsi = t67;

    // 0x14128bf1b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3174;

    // 0x14128bf21: mov r10, rsi
    r10 = v10607;

    // 0x14128bf28: mov rsi, r15
    rsi = v9520;

    // 0x14128bf3b: xor rbx, rdi
    rbx = v10647;

    // 0x14128bf42: mov rcx, rbx
    rcx = v10656;

    // 0x14128bf49: mov r9, rbx
    r9 = v10656;

    // 0x14128bf7b: sub r9, rcx
    r9 = v10719;

    // 0x14128bf92: add rax, rcx
    rax = v10759;

    // 0x14128bfa6: add rcx, rdx
    rcx = v10777;

    // 0x14128bfad: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3972;

    // 0x14128bfb4: mov eax, edx
    rax = t68;

    // 0x14128bfb6: and eax, 0x1d9a019
    rax = t69;

    // 0x14128bfbb: add eax, eax
    rax = t70;

    // 0x14128bfc3: lea r9d, [rdx + r8]
    r9 = t71;

    // 0x14128bfcc: and r9d, edi
    r9 = t72;

    // 0x14128bfcf: neg eax
    rax = t73;

    // 0x14128bfd1: lea ecx, [rdx + rax]
    rcx = t74;

    // 0x14128bfd4: add ecx, 0x9d9a019
    rcx = t75;

    // 0x14128bfda: and ecx, edi
    rcx = t76;

    // 0x14128bfdc: mov rax, rdx
    rax = v10808;

    // 0x14128bfdf: shr rax, 0x1c
    rax = t77;

    // 0x14128bfe3: mov rsi, rax
    rsi = v10876;

    // 0x14128bfed: mov rax, rdx
    rax = v10808;

    // 0x14128bff0: mov r15, rdx
    r15 = v10808;

    // 0x14128bff3: shr rax, 0x1b
    rax = t78;

    // 0x14128bffe: mov edi, eax
    rdi = t79;

    // 0x14128c000: and edi, 0x4559259
    rdi = t80;

    // 0x14128c00b: setb dl
    rdx = t81;

    // 0x14128c013: seta al
    rax = t82;

    // 0x14128c016: lea r9d, [rdx + rsi]
    r9 = t83;

    // 0x14128c020: lea r14d, [r9 + r10]
    r14 = t84;

    // 0x14128c024: mov r8d, r14d
    r8 = t84;

    // 0x14128c027: sub r14d, edi
    r14 = t85;

    // 0x14128c02a: sub r14d, eax
    r14 = t86;

    // 0x14128c02d: mov r11d, r14d
    r11 = t86;

    // 0x14128c030: shl r14, 0x1c
    r14 = t87;

    // 0x14128c034: or rcx, r14
    rcx = t88;

    // 0x14128c03c: and r8d, ebx
    r8 = t89;

    // 0x14128c03f: and r11d, ebx
    r11 = t90;

    // 0x14128c042: mov rsi, r15
    rsi = v10898;

    // 0x14128c045: mov rbx, r15
    rbx = v10898;

    // 0x14128c048: shr rbx, 0x38
    rbx = t91;

    // 0x14128c053: shr rsi, 0x37
    rsi = t92;

    // 0x14128c05e: mov r15, qword ptr [rbp - 0x68]
    r15 = v3088;

    // 0x14128c06d: and r14b, sil
    r14 = t93;

    // 0x14128c073: setb r10b
    r10 = t94;

    // 0x14128c07e: sete r9b
    r9 = t95;

    // 0x14128c082: and dl, r9b
    rdx = t96;

    // 0x14128c085: or dl, r10b
    rdx = t97;

    // 0x14128c08b: seta r8b
    r8 = t98;

    // 0x14128c08f: add edi, eax
    rdi = t99;

    // 0x14128c091: neg edi
    rdi = t100;

    // 0x14128c099: sete dil
    rdi = t101;

    // 0x14128c09d: and al, dil
    rax = t102;

    // 0x14128c0a0: or al, r8b
    rax = t103;

    // 0x14128c0a3: add al, r14b
    rax = t104;

    // 0x14128c0a6: mul byte ptr [rbp - 1]
    rax = t105;

    // 0x14128c0a9: add dl, bl
    rdx = t106;

    // 0x14128c0ab: add dl, al
    rdx = t107;

    // 0x14128c0ad: add dl, 0x85
    rdx = t108;

    // 0x14128c0b0: movzx eax, dl
    rax = t109;

    // 0x14128c0b3: shl rax, 0x38
    rax = t110;

    // 0x14128c0c1: and rcx, rdx
    rcx = t111;

    // 0x14128c0c4: or rcx, rax
    rcx = t112;

    // 0x14128c0c7: mov rax, qword ptr [rbp - 0x78]
    rax = v4501;

    // 0x14128c0cb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10607;

    // 0x14128c0cf: or rax, rdi
    rax = v11238;

    // 0x14128c0d6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3946;

    // 0x14128c0dd: sub rdx, rcx
    rdx = t113;

    // 0x14128c0e0: imul rdx, rax
    rdx = v11262;

    // 0x14128c0e4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4587;

    // 0x14128c0e8: sub rsi, rcx
    rsi = t114;

    // 0x14128c0eb: sub rsi, rdx
    rsi = t115;

    // 0x14128c0ee: mov r8, qword ptr [rbp - 0x70]
    r8 = v10629;

    // 0x14128c0f6: add rsi, rdx
    rsi = v11270;

    // 0x14128c0f9: add rsi, rcx
    rsi = t116;

    // 0x14128c112: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5016;

    // 0x14128c119: or rcx, rdi
    rcx = v11343;

    // 0x14128c11e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10016;

    // 0x14128c133: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5489;

    // 0x14128c13c: or rsi, rcx
    rsi = v11345;

    // 0x14128c146: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3959;

    // 0x14128c14d: sub rdx, rax
    rdx = t117;

    // 0x14128c150: imul rdx, rsi
    rdx = v11410;

    // 0x14128c161: mov r10, r15
    r10 = v11065;

    // 0x14128c167: add rax, rdx
    rax = t118;

    // 0x14128c16a: sub rcx, rdx
    rcx = t119;

    // 0x14128c177: add r13, rcx
    r13 = t120;

    // 0x14128c17e: add r13, rax
    r13 = v11441;

    // 0x14128c181: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3341;

    // 0x14128c188: mov rax, qword ptr [rbp - 0xf8]
    rax = v3641;

    // 0x14128c18f: sub rax, rsi
    rax = v11481;

    // 0x14128c192: mov rdx, r8
    rdx = v11292;

    // 0x14128c195: mov r15, r8
    r15 = v11292;

    // 0x14128c198: or rdx, qword ptr [rbp - 0x90]
    rdx = v3122;

    // 0x14128c19f: or rdx, rdi
    rdx = v11495;

    // 0x14128c1a9: imul rax, rdx
    rax = v11483;

    // 0x14128c1ad: add rax, rsi
    rax = v11520;

    // 0x14128c1b7: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5588;

    // 0x14128c1cf: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v5812;

    // 0x14128c1dc: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5751;

    // 0x14128c1e6: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5753;

    // 0x14128c202: mov r12, rsi
    r12 = v11583;

    // 0x14128c20b: mov r14, rdi
    r14 = v11592;

    // 0x14128c210: mov rdi, rsi
    rdi = v11657;

    // 0x14128c217: or r11, rdi
    r11 = v11667;

    // 0x14128c229: mov r8, qword ptr [rbp - 0x28]
    r8 = v9564;

    // 0x14128c22d: mov r9, qword ptr [rbp - 0x20]
    r9 = v9641;

    // 0x14128c25c: mov rcx, r11
    rcx = v11674;

    // 0x14128c26c: or rcx, rax
    rcx = v11780;

    // 0x14128c26f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3998;

    // 0x14128c276: sub rdx, rcx
    rdx = v11805;

    // 0x14128c279: imul rdx, qword ptr [rbp - 0xe0]
    rdx = v11807;

    // 0x14128c28e: sub rax, rcx
    rax = v11821;

    // 0x14128c291: add rcx, rdx
    rcx = v11815;

    // 0x14128c294: sub rax, rdx
    rax = t121;

    // 0x14128c2a1: add r12, rax
    r12 = t122;

    // 0x14128c2a8: add r12, rcx
    r12 = v11836;

    // 0x14128c2ab: mov rax, qword ptr [rbp - 0xe8]
    rax = v3341;

    // 0x14128c2b2: mov r9, qword ptr [rbp - 0x40]
    r9 = v4587;

    // 0x14128c2b6: sub rax, r9
    rax = v11874;

    // 0x14128c2be: mov r8, qword ptr [rbp - 0x98]
    r8 = v3768;

    // 0x14128c2c5: sub r8, r9
    r8 = v11890;

    // 0x14128c2c8: sub r8, rax
    r8 = v11892;

    // 0x14128c2cb: add rax, r9
    rax = v11876;

    // 0x14128c2ce: mov rdi, rax
    rdi = v11908;

    // 0x14128c2db: mov rsi, r9
    rsi = v11876;

    // 0x14128c2de: xor rsi, rdx
    rsi = v11918;

    // 0x14128c2e5: mov rcx, rsi
    rcx = v11929;

    // 0x14128c2ec: mov rax, rsi
    rax = v11929;

    // 0x14128c2f6: mov rcx, r8
    rcx = v11900;

    // 0x14128c2fd: add rcx, rdi
    rcx = v11916;

    // 0x14128c318: mov rsi, r9
    rsi = v11876;

    // 0x14128c31b: xor rsi, rdx
    rsi = v11994;

    // 0x14128c322: mov rcx, rsi
    rcx = v12005;

    // 0x14128c325: mov rdi, rsi
    rdi = v12005;

    // 0x14128c368: mov r9, qword ptr [rbp - 0x150]
    r9 = v4037;

    // 0x14128c36f: mov rsi, r9
    rsi = v12091;

    // 0x14128c372: xor rsi, rax
    rsi = v12089;

    // 0x14128c379: mov rcx, rsi
    rcx = v12102;

    // 0x14128c380: mov rdx, rsi
    rdx = v12102;

    // 0x14128c3a1: xor r9, rdi
    r9 = v12141;

    // 0x14128c3a8: mov rcx, r9
    rcx = v12150;

    // 0x14128c3af: mov r8, r9
    r8 = v12150;

    // 0x14128c3e6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3972;

    // 0x14128c3ed: and eax, ecx
    rax = t123;

    // 0x14128c3ef: lea r8d, [rsi + rcx]
    r8 = t124;

    // 0x14128c3f3: add eax, eax
    rax = t125;

    // 0x14128c3f5: mov edx, r8d
    rdx = t124;

    // 0x14128c3f8: sub r8d, eax
    r8 = t126;

    // 0x14128c3fb: mov rdi, rsi
    rdi = v12219;

    // 0x14128c402: and edi, dword ptr [rbp - 0xc0]
    rdi = t127;

    // 0x14128c419: and edx, ebx
    rdx = t128;

    // 0x14128c41b: and r8d, ebx
    r8 = t129;

    // 0x14128c41e: mov rcx, rsi
    rcx = v12219;

    // 0x14128c431: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10876;

    // 0x14128c438: add ecx, r15d
    rcx = t130;

    // 0x14128c43f: seta bl
    rbx = t131;

    // 0x14128c447: seta al
    rax = t132;

    // 0x14128c44a: add ecx, ebx
    rcx = t133;

    // 0x14128c44c: mov r9d, ecx
    r9 = t133;

    // 0x14128c44f: and r9d, r10d
    r9 = t134;

    // 0x14128c452: sub ecx, edi
    rcx = t135;

    // 0x14128c454: sub ecx, eax
    rcx = t136;

    // 0x14128c456: and r10d, ecx
    r10 = t137;

    // 0x14128c459: shl rcx, 0x1c
    rcx = t138;

    // 0x14128c45d: or r8, rcx
    r8 = t139;

    // 0x14128c460: mov rdx, rsi
    rdx = v12219;

    // 0x14128c467: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11047;

    // 0x14128c46e: and ecx, esi
    rcx = t140;

    // 0x14128c477: seta r11b
    r11 = t141;

    // 0x14128c47b: mov rsi, r15
    rsi = v12330;

    // 0x14128c47e: add esi, ebx
    rsi = t142;

    // 0x14128c486: sete sil
    rsi = t143;

    // 0x14128c48a: and bl, sil
    rbx = t144;

    // 0x14128c48d: or bl, r11b
    rbx = t145;

    // 0x14128c493: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x14128c49a: mov r10, qword ptr [rbp - 0x18]
    r10 = v10789;

    // 0x14128c4a1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v11306;

    // 0x14128c4b0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11524;

    // 0x14128c4c2: seta r9b
    r9 = t146;

    // 0x14128c4c6: mov r11, qword ptr [rbp - 0x98]
    r11 = v11964;

    // 0x14128c4d4: mov r12, rsi
    r12 = v12512;

    // 0x14128c4d7: add edi, eax
    rdi = t147;

    // 0x14128c4d9: neg edi
    rdi = t148;

    // 0x14128c4e1: sete sil
    rsi = t149;

    // 0x14128c4e5: and al, sil
    rax = t150;

    // 0x14128c4e8: or al, r9b
    rax = t151;

    // 0x14128c4eb: add al, cl
    rax = t152;

    // 0x14128c4ed: mul byte ptr [rbp - 1]
    rax = t153;

    // 0x14128c4f0: add dl, byte ptr [rbp - 0xc8]
    rdx = t154;

    // 0x14128c4f6: add dl, bl
    rdx = t155;

    // 0x14128c502: and r8, rcx
    r8 = t156;

    // 0x14128c505: add dl, al
    rdx = t157;

    // 0x14128c507: movzx eax, dl
    rax = t158;

    // 0x14128c50a: shl rax, 0x38
    rax = t159;

    // 0x14128c50e: or r8, rax
    r8 = t160;

    // 0x14128c51b: imul rax, r8
    rax = t161;

    // 0x14128c51f: add r14, qword ptr [rbp - 0x40]
    r14 = v12063;

    // 0x14128c530: add rax, rcx
    rax = t162;

    // 0x14128c533: add rcx, qword ptr [rbp - 0x138]
    rcx = t163;

    // 0x14128c53a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4450;

    // 0x14128c541: imul rax, rdi
    rax = v12720;

    // 0x14128c545: sub rcx, rax
    rcx = t164;

    // 0x14128c548: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v12742;

    // 0x14128c550: add rax, r14
    rax = t165;

    // 0x14128c55d: add rdx, rax
    rdx = t166;

    // 0x14128c560: add rdx, rcx
    rdx = t167;

    // 0x14128c582: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3088;

    // 0x14128c592: or r8, rcx
    r8 = v12826;

    // 0x14128c595: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4024;

    // 0x14128c59c: mov rdx, rsi
    rdx = v12835;

    // 0x14128c59f: and rdx, 0xffffffffffffff00
    rdx = t168;

    // 0x14128c5a6: or rdx, rcx
    rdx = t169;

    // 0x14128c5a9: sub rdx, r8
    rdx = t170;

    // 0x14128c5ac: mov r9, qword ptr [rbp - 0x100]
    r9 = v4928;

    // 0x14128c5b3: imul rdx, r9
    rdx = v12853;

    // 0x14128c5b7: add rdx, r8
    rdx = t171;

    // 0x14128c5ba: sub rsi, rdx
    rsi = t172;

    // 0x14128c5bd: imul rsi, qword ptr [rbp - 0x78]
    rsi = v12875;

    // 0x14128c5c2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2792;

    // 0x14128c5c9: sub rcx, rdx
    rcx = t173;

    // 0x14128c5cc: add rcx, rax
    rcx = t174;

    // 0x14128c5cf: add rdx, rsi
    rdx = t175;

    // 0x14128c5d2: sub rcx, rsi
    rcx = t176;

    // 0x14128c5df: add rax, rcx
    rax = t177;

    // 0x14128c5e2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10629;

    // 0x14128c5ea: add rax, rdx
    rax = v12905;

    // 0x14128c5f5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9896;

    // 0x14128c5fc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10174;

    // 0x14128c610: imul rax, rdi
    rax = v12970;

    // 0x14128c617: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10277;

    // 0x14128c62b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3122;

    // 0x14128c632: imul rcx, r8
    rcx = v13002;

    // 0x14128c65a: mov r11, qword ptr [rbp - 0x58]
    r11 = v10607;

    // 0x14128c662: add rdx, rax
    rdx = v13044;

    // 0x14128c66d: mov rcx, r9
    rcx = v12861;

    // 0x14128c67e: imul rax, rcx
    rax = v13086;

    // 0x14128c68c: imul rdx, rcx
    rdx = v13092;

    // 0x14128c69e: imul rsi, rdi
    rsi = v13100;

    // 0x14128c6b2: imul rdi, r8
    rdi = v13116;

    // 0x14128c6c0: sub rdx, rcx
    rdx = v13128;

    // 0x14128c6e1: add rax, rcx
    rax = v13186;

    // 0x14128c6e4: add rax, r8
    rax = v13194;

    // 0x14128c6fe: pop rbp
    rbp = v2057;

    // 0x1429e8904: mov rbp, rsp
    rbp = v13241;

    // 0x1429e890e: mov rax, qword ptr [r12]
    rax = v12514;

    // 0x1429e8919: mov rax, qword ptr [r12 + 8]
    rax = v12527;

    // 0x1429e8925: mov rax, qword ptr [r12 + 0x30]
    rax = v11471;

    // 0x1429e8931: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v12577;

    // 0x1429e893d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1429e8945: mov rdi, qword ptr [r12 + 0x198]
    rdi = v13058;

    // 0x1429e8984: mov rcx, r8
    rcx = v13315;

    // 0x1429e8987: sub rcx, r9
    rcx = t178;

    // 0x1429e898a: add rcx, rax
    rcx = t179;

    // 0x1429e8997: add rax, rcx
    rax = t180;

    // 0x1429e899e: mov rbx, rdx
    rbx = v13350;

    // 0x1429e89b9: imul rcx, qword ptr [r12 + 0x50]
    rcx = t181;

    // 0x1429e89ce: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1429e89dd: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1429e89e5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1429e89f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v11866;

    // 0x1429e8a1b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v12772;

    // 0x1429e8a2a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12937;

    // 0x1429e8a48: mov rsi, rdi
    rsi = v13317;

    // 0x1429e8a78: mov rdx, r9
    rdx = v13361;

    // 0x1429e8a7b: mov r12, r10
    r12 = v13455;

    // 0x1429e8a99: mov rdi, rax
    rdi = v13593;

    // 0x1429e8ab0: sub rdx, r10
    rdx = v13662;

    // 0x1429e8ac3: add rcx, r10
    rcx = v13688;

    // 0x1429e8aca: add rcx, r11
    rcx = v13696;

    // 0x1429e8ae5: mov r11, rdx
    r11 = v13718;

    // 0x1429e8ae8: xor r11, r10
    r11 = v13720;

    // 0x1429e8aef: mov rcx, r11
    rcx = v13731;

    // 0x1429e8af6: mov rbx, r11
    rbx = v13731;

    // 0x1429e8b0d: mov r15, rdx
    r15 = v13718;

    // 0x1429e8b10: xor r15, r14
    r15 = v13767;

    // 0x1429e8b17: mov rcx, r15
    rcx = v13778;

    // 0x1429e8b1e: mov r11, r15
    r11 = v13778;

    // 0x1429e8b40: mov r14, rdx
    r14 = v13718;

    // 0x1429e8b4a: xor r14, r10
    r14 = v13829;

    // 0x1429e8b51: mov rcx, r14
    rcx = v13851;

    // 0x1429e8b58: mov r15, r14
    r15 = v13851;

    // 0x1429e8bad: or r13, rcx
    r13 = v13882;

    // 0x1429e8bbe: xor rdx, r13
    rdx = v13961;

    // 0x1429e8bc5: mov rcx, rdx
    rcx = v13970;

    // 0x1429e8bcc: mov rax, rdx
    rax = v13970;

    // 0x1429e8bfd: imul rax, rdx
    rax = v14054;

    // 0x1429e8c01: mov r13, qword ptr [rbp - 0x30]
    r13 = v13599;

    // 0x1429e8c15: add r11, r14
    r11 = v14086;

    // 0x1429e8c51: mov r11, r8
    r11 = v13315;

    // 0x1429e8c54: and r11, r14
    r11 = t182;

    // 0x1429e8c57: mov rcx, r8
    rcx = v13315;

    // 0x1429e8c5a: shr rcx, 0x26
    rcx = t183;

    // 0x1429e8c63: lea rdx, [r8 + rax]
    rdx = t184;

    // 0x1429e8c67: and rdx, r14
    rdx = t185;

    // 0x1429e8c6d: mov eax, ecx
    rax = t186;

    // 0x1429e8c6f: adc eax, 0
    rax = t187;

    // 0x1429e8c72: shl rax, 0x26
    rax = t188;

    // 0x1429e8c76: or rax, rdx
    rax = t189;

    // 0x1429e8c79: add r8, 0x276
    r8 = t190;

    // 0x1429e8c80: and r8, r14
    r8 = t191;

    // 0x1429e8c83: mov dl, byte ptr [rbp - 0x20]
    rdx = t192;

    // 0x1429e8c86: or dl, byte ptr [rbp - 0x28]
    rdx = t192;

    // 0x1429e8c89: mov r15, r9
    r15 = v13361;

    // 0x1429e8c8c: sub r15, rax
    r15 = t193;

    // 0x1429e8c93: imul r15, r14
    r15 = v14237;

    // 0x1429e8c9a: adc ecx, 0
    rcx = t194;

    // 0x1429e8c9d: shl rcx, 0x26
    rcx = t195;

    // 0x1429e8ca1: or rcx, r8
    rcx = t196;

    // 0x1429e8ca4: sub r9, rcx
    r9 = t197;

    // 0x1429e8ca7: imul r9, r14
    r9 = v14282;

    // 0x1429e8cab: mov dl, byte ptr [r15 + rax]
    rdx = t198;

    // 0x1429e8cb6: mov cl, byte ptr [r9 + rcx]
    rcx = t199;

    // 0x1429e8cca: mov rdi, r13
    rdi = v14060;

    // 0x1429e8ccd: mov r8, r13
    r8 = v14060;

    // 0x1429e8ce0: imul r9, r14
    r9 = v14336;

    // 0x1429e8d12: mov r13, rsi
    r13 = v13542;

    // 0x1429e8d19: mov rcx, rdi
    rcx = v14322;

    // 0x1429e8d2c: imul rdx, r14
    rdx = v14428;

    // 0x1429e8d40: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v13289;

    // 0x1429e8d47: mov rdx, rdi
    rdx = v14458;

    // 0x1429e8d4a: xor rdx, r9
    rdx = t200;

    // 0x1429e8d4d: imul rdx, r9
    rdx = t201;

    // 0x1429e8d51: mov rcx, rdx
    rcx = v14469;

    // 0x1429e8d54: shr rcx, 0x3c
    rcx = t202;

    // 0x1429e8d58: mov r8, rdx
    r8 = v14469;

    // 0x1429e8d5b: shr r8, 0x20
    r8 = t203;

    // 0x1429e8d5f: shr r8, cl
    r8 = t204;

    // 0x1429e8d62: xor r8, rdx
    r8 = t205;

    // 0x1429e8d6f: mov r12, rdi
    r12 = v14458;

    // 0x1429e8d72: xor r12, rdx
    r12 = t206;

    // 0x1429e8d75: imul r12, rdx
    r12 = t207;

    // 0x1429e8d79: mov rcx, r12
    rcx = v14516;

    // 0x1429e8d7c: shr rcx, 0x3c
    rcx = t208;

    // 0x1429e8d80: mov r15, r12
    r15 = v14516;

    // 0x1429e8d83: shr r15, 0x20
    r15 = t209;

    // 0x1429e8d87: shr r15, cl
    r15 = t210;

    // 0x1429e8d8a: imul r8, r9
    r8 = t211;

    // 0x1429e8d8e: xor r15, r12
    r15 = t212;

    // 0x1429e8d91: imul r15, rdx
    r15 = t213;

    // 0x1429e8d95: xor r15, r8
    r15 = t214;

    // 0x1429e8da2: mov r9, rdi
    r9 = v14458;

    // 0x1429e8da5: xor r9, rdx
    r9 = t215;

    // 0x1429e8da8: imul r9, rdx
    r9 = t216;

    // 0x1429e8dac: mov rcx, r9
    rcx = v14578;

    // 0x1429e8daf: shr rcx, 0x3c
    rcx = t217;

    // 0x1429e8db3: mov r12, r9
    r12 = v14578;

    // 0x1429e8db6: shr r12, 0x20
    r12 = t218;

    // 0x1429e8dba: shr r12, cl
    r12 = t219;

    // 0x1429e8dc7: xor rcx, r15
    rcx = t220;

    // 0x1429e8dca: xor r12, r9
    r12 = t221;

    // 0x1429e8dcd: imul r12, rdx
    r12 = t222;

    // 0x1429e8dd1: xor r12, r8
    r12 = t223;

    // 0x1429e8dde: xor rdx, r12
    rdx = t224;

    // 0x1429e8e01: or rdx, rcx
    rdx = t225;

    // 0x1429e8e04: sete r13b
    r13 = t226;

    // 0x1429e8e12: mov rax, rdi
    rax = v14458;

    // 0x1429e8e15: mov r9, rdi
    r9 = v14458;

    // 0x1429e8e18: xor rax, rdx
    rax = t227;

    // 0x1429e8e1b: imul rax, rdx
    rax = t228;

    // 0x1429e8e1f: mov rcx, rax
    rcx = v14699;

    // 0x1429e8e22: shr rcx, 0x3c
    rcx = t229;

    // 0x1429e8e26: mov r12, rax
    r12 = v14699;

    // 0x1429e8e29: shr r12, 0x20
    r12 = t230;

    // 0x1429e8e2d: shr r12, cl
    r12 = t231;

    // 0x1429e8e30: xor r12, rax
    r12 = t232;

    // 0x1429e8e33: imul r12, rdx
    r12 = t233;

    // 0x1429e8e37: xor r12, r8
    r12 = t234;

    // 0x1429e8e4c: sete cl
    rcx = t235;

    // 0x1429e8e4f: and ecx, r13d
    rcx = t236;

    // 0x1429e8e52: mov rax, rcx
    rax = v14761;

    // 0x1429e8e55: mov r13, rcx
    r13 = v14761;

    // 0x1429e8e58: imul rax, r10
    rax = t237;

    // 0x1429e8e60: sub r15, rax
    r15 = t238;

    // 0x1429e8e63: imul r15, r14
    r15 = v14784;

    // 0x1429e8e6b: add rsi, rax
    rsi = t239;

    // 0x1429e8e6e: add rsi, r15
    rsi = t240;

    // 0x1429e8e7f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13302;

    // 0x1429e8e83: mov rax, rsi
    rax = v14833;

    // 0x1429e8e86: xor rax, rdi
    rax = v14831;

    // 0x1429e8e8d: mov rcx, rax
    rcx = v14844;

    // 0x1429e8e94: mov rdx, rax
    rdx = v14844;

    // 0x1429e8e9b: shr rdx, cl
    rdx = v14859;

    // 0x1429e8ea1: mov r10, rdx
    r10 = v14873;

    // 0x1429e8eae: mov rdx, rsi
    rdx = v14833;

    // 0x1429e8eb1: mov r12, rsi
    r12 = v14833;

    // 0x1429e8eb4: xor rdx, rax
    rdx = v14882;

    // 0x1429e8ebb: mov rcx, rdx
    rcx = v14895;

    // 0x1429e8ec2: mov rsi, rdx
    rsi = v14895;

    // 0x1429e8ee1: mov rdx, r12
    rdx = v14886;

    // 0x1429e8ee4: xor rdx, rax
    rdx = v14939;

    // 0x1429e8eeb: mov rcx, rdx
    rcx = v14950;

    // 0x1429e8ef2: mov rdi, rdx
    rdi = v14950;

    // 0x1429e8f1d: mov rdx, r12
    rdx = v14886;

    // 0x1429e8f20: xor rdx, rax
    rdx = v15006;

    // 0x1429e8f27: mov rcx, rdx
    rcx = v15017;

    // 0x1429e8f2e: mov rdi, rdx
    rdi = v15017;

    // 0x1429e8f77: mov rdx, r12
    rdx = v14886;

    // 0x1429e8f7a: xor rdx, rax
    rdx = v15117;

    // 0x1429e8f81: mov rcx, rdx
    rcx = v15128;

    // 0x1429e8f88: mov r14, rdx
    r14 = v15128;

    // 0x1429e8f9c: mov r15b, byte ptr [rbp - 0x20]
    r15 = t241;

    // 0x1429e8fcb: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13718;

    // 0x1429e8fd2: xor rdx, rax
    rdx = v15202;

    // 0x1429e8fd9: mov rcx, rdx
    rcx = v15213;

    // 0x1429e8fe0: mov r11, rdx
    r11 = v15213;

    // 0x1429e9003: mov rax, r11
    rax = v15271;

    // 0x1429e9006: sub rax, rdi
    rax = v15293;

    // 0x1429e9016: imul rsi, qword ptr [rbp - 0x78]
    rsi = v15305;

    // 0x1429e901b: add rsi, rdi
    rsi = v15313;

    // 0x1429e9028: xor r9, rdx
    r9 = t242;

    // 0x1429e902b: imul r9, rdx
    r9 = t243;

    // 0x1429e902f: mov rcx, r9
    rcx = v15334;

    // 0x1429e9032: shr rcx, 0x3c
    rcx = t244;

    // 0x1429e9036: mov r15, r9
    r15 = v15334;

    // 0x1429e9039: shr r15, 0x20
    r15 = t245;

    // 0x1429e903d: shr r15, cl
    r15 = t246;

    // 0x1429e9040: xor r15, r9
    r15 = t247;

    // 0x1429e9043: imul r15, rdx
    r15 = t248;

    // 0x1429e9047: xor r15, r8
    r15 = t249;

    // 0x1429e904a: mov rax, qword ptr [rbp - 0x10]
    rax = v13542;

    // 0x1429e904e: mov r8, qword ptr [rbp - 0x18]
    r8 = v13593;

    // 0x1429e906a: mov rax, r15
    rax = v15374;

    // 0x1429e906d: sub rax, rsi
    rax = t250;

    // 0x1429e9070: sub rax, r10
    rax = v15419;

    // 0x1429e907d: add rbx, rax
    rbx = t251;

    // 0x1429e908a: mov r11, r12
    r11 = v14886;

    // 0x1429e908d: xor r11, rdi
    r11 = v15445;

    // 0x1429e9094: mov rcx, r11
    rcx = v15456;

    // 0x1429e909b: mov rdx, r11
    rdx = v15456;

    // 0x1429e90af: mov r14, r12
    r14 = v14886;

    // 0x1429e90b2: mov r9, r12
    r9 = v14886;

    // 0x1429e90b5: xor r14, rax
    r14 = v15485;

    // 0x1429e90bc: mov rcx, r14
    rcx = v15498;

    // 0x1429e90c3: mov r12, r14
    r12 = v15498;

    // 0x1429e90f5: mov r11, r9
    r11 = v15489;

    // 0x1429e90f8: xor r11, rdi
    r11 = v15565;

    // 0x1429e90ff: mov rcx, r11
    rcx = v15576;

    // 0x1429e9106: mov r14, r11
    r14 = v15576;

    // 0x1429e9127: mov rdi, r13
    rdi = v14770;

    // 0x1429e9148: mov r11, r9
    r11 = v15489;

    // 0x1429e914b: mov r12, r9
    r12 = v15489;

    // 0x1429e914e: xor r11, rdi
    r11 = v15665;

    // 0x1429e9155: mov rcx, r11
    rcx = v15678;

    // 0x1429e915c: mov r14, r11
    r14 = v15678;

    // 0x1429e9185: mov r9, rcx
    r9 = v15749;

    // 0x1429e9192: mov rdi, r12
    rdi = v15669;

    // 0x1429e9195: xor rdi, rax
    rdi = v15753;

    // 0x1429e919c: mov rcx, rdi
    rcx = v15764;

    // 0x1429e91a3: mov r14, rdi
    r14 = v15764;

    // 0x1429e91c5: mov rcx, r14
    rcx = v15824;

    // 0x1429e91cb: sub rcx, r10
    rcx = v15833;

    // 0x1429e91ce: sub rcx, rbx
    rcx = v15841;

    // 0x1429e91ea: lea r12, [rax + rsi]
    r12 = v15317;

    // 0x1429e91ee: add r12, r8
    r12 = v15884;

    // 0x1429e91fb: mov r9, qword ptr [rbp - 0x98]
    r9 = v13509;

    // 0x1429e9202: mov r11, r9
    r11 = v15896;

    // 0x1429e9205: xor r11, r13
    r11 = t252;

    // 0x1429e9208: imul r11, r13
    r11 = t253;

    // 0x1429e920c: mov rcx, r11
    rcx = v15907;

    // 0x1429e920f: shr rcx, 0x3c
    rcx = t254;

    // 0x1429e9213: mov rdx, r11
    rdx = v15907;

    // 0x1429e9216: shr rdx, 0x20
    rdx = t255;

    // 0x1429e921a: shr rdx, cl
    rdx = t256;

    // 0x1429e922a: xor rdx, r11
    rdx = t257;

    // 0x1429e922d: imul rdx, r13
    rdx = t258;

    // 0x1429e923b: mov r13, r9
    r13 = v15896;

    // 0x1429e923e: xor r13, r11
    r13 = t259;

    // 0x1429e9241: imul r13, r11
    r13 = t260;

    // 0x1429e9245: mov rcx, r13
    rcx = v15968;

    // 0x1429e9248: shr rcx, 0x3c
    rcx = t261;

    // 0x1429e924c: mov r12, r13
    r12 = v15968;

    // 0x1429e924f: shr r12, 0x20
    r12 = t262;

    // 0x1429e9253: shr r12, cl
    r12 = t263;

    // 0x1429e9256: xor r12, r13
    r12 = t264;

    // 0x1429e9259: imul r12, r11
    r12 = t265;

    // 0x1429e925d: xor r12, rdx
    r12 = t266;

    // 0x1429e926a: xor r13, r12
    r13 = t267;

    // 0x1429e9277: mov rax, r9
    rax = v15896;

    // 0x1429e927a: xor rax, r11
    rax = t268;

    // 0x1429e927d: imul rax, r11
    rax = t269;

    // 0x1429e9281: mov rcx, rax
    rcx = v16035;

    // 0x1429e9284: shr rcx, 0x3c
    rcx = t270;

    // 0x1429e9288: mov r12, rax
    r12 = v16035;

    // 0x1429e928b: shr r12, 0x20
    r12 = t271;

    // 0x1429e928f: shr r12, cl
    r12 = t272;

    // 0x1429e9292: xor r12, rax
    r12 = t273;

    // 0x1429e9295: imul r12, r11
    r12 = t274;

    // 0x1429e9299: xor r12, rdx
    r12 = t275;

    // 0x1429e92a6: xor rax, r12
    rax = t276;

    // 0x1429e92a9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13542;

    // 0x1429e92ad: mov r11, qword ptr [rbp - 0x28]
    r11 = v13350;

    // 0x1429e92bf: or rax, r13
    rax = t277;

    // 0x1429e92c2: sete al
    rax = t278;

    // 0x1429e92c5: and al, r11b
    rax = t279;

    // 0x1429e92c8: mov r11, r9
    r11 = v15896;

    // 0x1429e92d5: xor r11, r13
    r11 = t280;

    // 0x1429e92d8: imul r11, r13
    r11 = t281;

    // 0x1429e92dc: mov rcx, r11
    rcx = v16146;

    // 0x1429e92df: shr rcx, 0x3c
    rcx = t282;

    // 0x1429e92e3: mov r12, r11
    r12 = v16146;

    // 0x1429e92e6: shr r12, 0x20
    r12 = t283;

    // 0x1429e92ea: shr r12, cl
    r12 = t284;

    // 0x1429e92ed: xor r12, r11
    r12 = t285;

    // 0x1429e92f0: imul r12, r13
    r12 = t286;

    // 0x1429e92f4: xor r12, rdx
    r12 = t287;

    // 0x1429e9309: sete cl
    rcx = t288;

    // 0x1429e9311: mov r12, rcx
    r12 = v16209;

    // 0x1429e9325: mov r11, r9
    r11 = v15896;

    // 0x1429e9328: xor r11, rax
    r11 = t289;

    // 0x1429e932b: imul r11, rax
    r11 = t290;

    // 0x1429e932f: mov rcx, r11
    rcx = v16240;

    // 0x1429e9332: shr rcx, 0x3c
    rcx = t291;

    // 0x1429e9336: mov r9, r11
    r9 = v16240;

    // 0x1429e9339: shr r9, 0x20
    r9 = t292;

    // 0x1429e933d: shr r9, cl
    r9 = t293;

    // 0x1429e9340: xor r9, r11
    r9 = t294;

    // 0x1429e9343: imul r9, rax
    r9 = t295;

    // 0x1429e9347: xor r9, rdx
    r9 = t296;

    // 0x1429e9351: mov rax, r9
    rax = v16280;

    // 0x1429e9354: sub rax, rsi
    rax = t297;

    // 0x1429e9357: sub rax, r10
    rax = v16300;

    // 0x1429e935a: sub rax, rbx
    rax = v16308;

    // 0x1429e935d: sub rax, r8
    rax = v16316;

    // 0x1429e9360: sub rax, rdi
    rax = v16324;

    // 0x1429e936d: add rcx, rax
    rcx = t298;

    // 0x1429e9377: add rsi, qword ptr [rbp - 0x18]
    rsi = v16350;

    // 0x1429e937b: add rsi, r8
    rsi = v16358;

    // 0x1429e937e: add rsi, rdi
    rsi = v16366;

    // 0x1429e9392: add rax, rcx
    rax = v16384;

    // 0x1429e93a3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13442;

    // 0x1429e93aa: mov rdx, rdi
    rdx = v16417;

    // 0x1429e93ad: and rdx, rcx
    rdx = t299;

    // 0x1429e93b0: add rdx, rdx
    rdx = t300;

    // 0x1429e93b3: add rcx, rdi
    rcx = t301;

    // 0x1429e93b6: mov rax, rcx
    rax = v16436;

    // 0x1429e93b9: sub rcx, rdx
    rcx = t302;

    // 0x1429e93c6: mov rsi, rdi
    rsi = v16417;

    // 0x1429e93c9: and rsi, rdx
    rsi = t303;

    // 0x1429e93cc: and rax, rdx
    rax = t304;

    // 0x1429e93cf: and rcx, rdx
    rcx = t305;

    // 0x1429e93d2: mov r8, rdi
    r8 = v16417;

    // 0x1429e93d5: shr r8, 0x2a
    r8 = t306;

    // 0x1429e93d9: mov rdx, rdi
    rdx = v16417;

    // 0x1429e93dc: shr rdx, 0x29
    rdx = t307;

    // 0x1429e93e0: and edx, 0x307000
    rdx = t308;

    // 0x1429e93eb: seta dil
    rdi = t309;

    // 0x1429e93ef: or edi, edx
    rdi = t310;

    // 0x1429e93fe: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14812;

    // 0x1429e9405: adc r8d, 0
    r8 = t311;

    // 0x1429e9409: sub r8d, edi
    r8 = t312;

    // 0x1429e940c: add r8d, 0x183800
    r8 = t313;

    // 0x1429e9413: shl r8, 0x2a
    r8 = t314;

    // 0x1429e9417: or r8, rcx
    r8 = t315;

    // 0x1429e941e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13470;

    // 0x1429e9422: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13412;

    // 0x1429e9426: sub rdx, rcx
    rdx = t316;

    // 0x1429e9429: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15385;

    // 0x1429e943b: imul r12, rcx
    r12 = t317;

    // 0x1429e943f: sub r12, rdx
    r12 = v16616;

    // 0x1429e9442: mov r8, qword ptr [rbp - 0x138]
    r8 = v15634;

    // 0x1429e944d: add r12, rdx
    r12 = v16610;

    // 0x1429e946d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14036;

    // 0x1429e9471: mov r13, rsi
    r13 = v16654;

    // 0x1429e9474: or r13, qword ptr [rbp - 0x20]
    r13 = v16656;

    // 0x1429e948a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13302;

    // 0x1429e94a6: imul rdx, r13
    rdx = v16708;

    // 0x1429e94bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v15073;

    // 0x1429e94bf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15271;

    // 0x1429e94d3: imul r13, rsi
    r13 = v16766;

    // 0x1429e94e7: mov rcx, rdi
    rcx = v16608;

    // 0x1429e94ee: sub r15, r13
    r15 = t318;

    // 0x1429e94f5: sub r15, rdx
    r15 = v16802;

    // 0x1429e94f8: mov rsi, rdx
    rsi = v16798;

    // 0x1429e950c: add rdx, r15
    rdx = t319;

    // 0x1429e951d: sub r14, rsi
    r14 = v16867;

    // 0x1429e9520: sub r14, rdx
    r14 = v16875;

    // 0x1429e953a: imul r15, qword ptr [rbp - 0x40]
    r15 = t320;

    // 0x1429e953f: sub r15, r12
    r15 = v16903;

    // 0x1429e9542: mov rdi, qword ptr [rbp - 0x148]
    rdi = v15795;

    // 0x1429e954d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16725;

    // 0x1429e9558: add r9, rdx
    r9 = v16923;

    // 0x1429e9566: add rbx, rdx
    rbx = v16923;

    // 0x1429e9569: sub rbx, r9
    rbx = v16965;

    // 0x1429e9577: sub rax, r9
    rax = v16744;

    // 0x1429e957a: sub rax, rbx
    rax = v16996;

    // 0x1429e9588: mov rdx, rcx
    rdx = v16796;

    // 0x1429e958b: mov rax, qword ptr [rbp - 0xb0]
    rax = v13483;

    // 0x1429e95b9: add rsi, r14
    rsi = v17054;

    // 0x1429e95d5: sub r14, rsi
    r14 = v17054;

    // 0x1429e95d8: add rdx, r14
    rdx = v17087;

    // 0x1429e95e6: mov rdx, rcx
    rdx = v16796;

    // 0x1429e95e9: mov r9, rcx
    r9 = v16796;

    // 0x1429e95ec: mov rax, qword ptr [rbp - 0x80]
    rax = v13496;

    // 0x1429e9617: add rcx, r13
    rcx = v17147;

    // 0x1429e9633: sub r13, rcx
    r13 = v17147;

    // 0x1429e9636: add rdx, r13
    rdx = v17180;

    // 0x1429e9653: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16658;

    // 0x1429e9657: imul rdx, rsi
    rdx = v17226;

    // 0x1429e9668: mov r11, r9
    r11 = v17120;

    // 0x1429e9676: sub rdx, rax
    rdx = v17230;

    // 0x1429e9691: sub rdx, rax
    rdx = v17261;

    // 0x1429e96a9: mov r9, rdi
    r9 = v16915;

    // 0x1429e96ac: or r9, r8
    r9 = v16628;

    // 0x1429e96b9: mov rax, qword ptr [rbp - 0x160]
    rax = v13276;

    // 0x1429e96c0: imul rcx, rax
    rcx = t321;

    // 0x1429e96c4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16578;

    // 0x1429e96c8: sub rcx, rdi
    rcx = t322;

    // 0x1429e96cb: imul rcx, rsi
    rcx = v17346;

    // 0x1429e96cf: mov r10, r9
    r10 = v17329;

    // 0x1429e96d2: or r10, r11
    r10 = v17244;

    // 0x1429e96d5: add rcx, rdi
    rcx = t323;

    // 0x1429e96e2: imul rbx, rax
    rbx = t324;

    // 0x1429e96e6: sub rax, rcx
    rax = t325;

    // 0x1429e96ed: sub rbx, rcx
    rbx = t326;

    // 0x1429e96f0: sub rbx, r10
    rbx = v17393;

    // 0x1429e96f3: sub rax, r10
    rax = v17381;

    // 0x1429e96f6: add r10, rcx
    r10 = v17367;

    // 0x1429e96fe: sub rax, rbx
    rax = v17409;

    // 0x1429e9701: add r10, rbx
    r10 = v17417;

    // 0x1429e970c: add r10, rax
    r10 = v17437;

    // 0x1429e970f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v12590;

    // 0x1429e9716: mov rax, qword ptr [rbp - 0x18]
    rax = v16396;

    // 0x1429e9721: mov rax, qword ptr [rbp - 0x10]
    rax = v13542;

    // 0x1429e9729: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13289;

    // 0x1429e9730: mov rcx, r8
    rcx = v17500;

    // 0x1429e9733: and rcx, 0xffffffffffffff00
    rcx = t327;

    // 0x1429e973d: or rax, rcx
    rax = t328;

    // 0x1429e974a: imul r10, rax
    r10 = t329;

    // 0x1429e9758: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16658;

    // 0x1429e975c: imul rsi, rcx
    rsi = v17526;

    // 0x1429e9760: imul rcx, r8
    rcx = v17500;

    // 0x1429e976e: imul rbx, rcx
    rbx = t330;

    // 0x1429e977c: imul rax, rcx
    rax = t331;

    // 0x1429e9780: add rbx, r8
    rbx = t332;

    // 0x1429e9783: sub r10, r8
    r10 = t333;

    // 0x1429e9786: add r10, rax
    r10 = t334;

    // 0x1429e9789: mov r11, qword ptr [rbp - 0x30]
    r11 = v15385;

    // 0x1429e9791: add rbx, r10
    rbx = v17550;

    // 0x1429e9794: sub rax, r10
    rax = v17546;

    // 0x1429e97a1: imul rcx, r8
    rcx = t335;

    // 0x1429e97a5: mov r10, rax
    r10 = v17588;

    // 0x1429e97ac: add rbx, r10
    rbx = v17580;

    // 0x1429e97af: add rcx, rax
    rcx = t336;

    // 0x1429e97b2: sub rcx, r10
    rcx = v17616;

    // 0x1429e97b5: sub rax, r10
    rax = v17588;

    // 0x1429e97b8: mov r8, qword ptr [rbp - 0x70]
    r8 = v16102;

    // 0x1429e97c0: add rbx, rcx
    rbx = v17608;

    // 0x1429e97c3: sub rax, rcx
    rax = v17632;

    // 0x1429e97c6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v16209;

    // 0x1429e97d1: add rax, rbx
    rax = v17646;

    // 0x1429e97d8: or r9, r8
    r9 = v17640;

    // 0x1429e97db: mov rax, qword ptr [rbp - 0x20]
    rax = v15242;

    // 0x1429e97df: or rax, r11
    rax = v17574;

    // 0x1429e97e2: or rax, rcx
    rax = v17662;

    // 0x1429e97e5: mov r11, rcx
    r11 = v17662;

    // 0x1429e97e8: or rax, r9
    rax = v17687;

    // 0x1429e97eb: or rax, qword ptr [rbp - 0x78]
    rax = v14036;

    // 0x1429e97ef: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13442;

    // 0x1429e97f6: mov r10, qword ptr [rbp - 0x68]
    r10 = v16578;

    // 0x1429e97fa: sub rcx, r10
    rcx = t337;

    // 0x1429e97fd: imul rax, rcx
    rax = v17730;

    // 0x1429e9801: add rax, r10
    rax = t338;

    // 0x1429e980b: mov r10, qword ptr [rbp - 0x40]
    r10 = v13470;

    // 0x1429e980f: lea rax, [r12 + r10]
    rax = v17761;

    // 0x1429e9816: mov rcx, r12
    rcx = v17765;

    // 0x1429e9819: sub rcx, r10
    rcx = t339;

    // 0x1429e982e: add rcx, r10
    rcx = v17775;

    // 0x1429e9831: add rax, r15
    rax = v17763;

    // 0x1429e9834: sub rcx, r15
    rcx = v17789;

    // 0x1429e9837: sub r12, r15
    r12 = v17765;

    // 0x1429e983e: add rax, rcx
    rax = v17797;

    // 0x1429e9841: sub r12, rcx
    r12 = v17813;

    // 0x1429e9848: mov r15, r11
    r15 = v17710;

    // 0x1429e984b: add r12, rax
    r12 = v17825;

    // 0x1429e9855: mov r11, qword ptr [rbp - 0xe0]
    r11 = v16798;

    // 0x1429e985c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v16852;

    // 0x1429e986b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16778;

    // 0x1429e986f: add rax, rdi
    rax = v17883;

    // 0x1429e9872: mov rcx, qword ptr [rbp - 0x48]
    rcx = v17211;

    // 0x1429e9876: add rax, rcx
    rax = v17885;

    // 0x1429e9886: mov rax, qword ptr [rbp - 0x150]
    rax = v16280;

    // 0x1429e988d: sub rax, rdi
    rax = t340;

    // 0x1429e9890: sub rax, r11
    rax = v17915;

    // 0x1429e9893: sub rax, rbx
    rax = v17923;

    // 0x1429e989a: sub rax, rcx
    rax = v17931;

    // 0x1429e989d: sub rax, r10
    rax = v17943;

    // 0x1429e98aa: add rbx, rax
    rbx = t341;

    // 0x1429e98ad: sub rdx, qword ptr [rbp - 0x50]
    rdx = v17294;

    // 0x1429e98c2: sub rdx, r11
    rdx = v17969;

    // 0x1429e98d2: mov r12, rax
    r12 = v18001;

    // 0x1429e98d5: mov rax, qword ptr [rbp - 0x10]
    rax = v13542;

    // 0x1429e98ef: sub r13, qword ptr [rbp - 0x38]
    r13 = v17180;

    // 0x1429e98f3: add rcx, r13
    rcx = v18030;

    // 0x1429e98fa: sub r13, rcx
    r13 = v18030;

    // 0x1429e9907: or rdi, r15
    rdi = v18064;

    // 0x1429e990a: or r9, r15
    r9 = v17845;

    // 0x1429e9919: or r15, r8
    r15 = v17640;

    // 0x1429e991c: mov r12, qword ptr [rbp - 0x28]
    r12 = v16923;

    // 0x1429e9920: add r12, qword ptr [rbp - 0x168]
    r12 = v13427;

    // 0x1429e9927: mov r8, qword ptr [rbp - 0x140]
    r8 = v16710;

    // 0x1429e9935: mov rax, qword ptr [rbp - 0x100]
    rax = v16950;

    // 0x1429e993c: sub r12, rax
    r12 = v18113;

    // 0x1429e993f: add r8, rax
    r8 = v18123;

    // 0x1429e9942: mov rax, qword ptr [rbp - 0x110]
    rax = v16981;

    // 0x1429e9949: sub r12, rax
    r12 = v18133;

    // 0x1429e994c: add r8, rax
    r8 = v18141;

    // 0x1429e994f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v17012;

    // 0x1429e9956: sub r12, rdx
    r12 = v18151;

    // 0x1429e9959: mov rax, r12
    rax = v18169;

    // 0x1429e995c: add r8, rdx
    r8 = v18159;

    // 0x1429e9970: add r12, rax
    r12 = v18197;

    // 0x1429e9973: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12590;

    // 0x1429e9993: add r12, qword ptr [rbp - 0xb0]
    r12 = v13483;

    // 0x1429e999a: add r12, qword ptr [rbp - 0x118]
    r12 = v17066;

    // 0x1429e99a1: mov rax, qword ptr [rbp - 0xf8]
    rax = v17103;

    // 0x1429e99a8: add r12, rax
    r12 = v18244;

    // 0x1429e99ab: sub r14, rax
    r14 = v17087;

    // 0x1429e99b2: add r14, r12
    r14 = v18246;

    // 0x1429e99b5: mov r12, rdx
    r12 = v18209;

    // 0x1429e99d1: add r14, qword ptr [rbp - 0x80]
    r14 = v13496;

    // 0x1429e99d5: add r14, qword ptr [rbp - 0xf0]
    r14 = v17159;

    // 0x1429e99dc: add r14, qword ptr [rbp - 0x38]
    r14 = v17196;

    // 0x1429e99e0: add r14, rcx
    r14 = v18046;

    // 0x1429e99e3: add r13, r14
    r13 = v18317;

    // 0x1429e99f7: imul rax, rdi
    rax = v18344;

    // 0x1429e9a08: imul rdx, qword ptr [rbp - 0x98]
    rdx = v13509;

    // 0x1429e9a22: imul rax, qword ptr [rbp - 0x158]
    rax = t342;

    // 0x1429e9a2a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13718;

    // 0x1429e9a31: sub rax, rdx
    rax = v18377;

    // 0x1429e9a39: mov r8, qword ptr [rbp - 0x170]
    r8 = v13522;

    // 0x1429e9a40: sub r8, rdx
    r8 = v18395;

    // 0x1429e9a43: add rdx, rax
    rdx = v18391;

    // 0x1429e9a46: sub r8, rax
    r8 = v18397;

    // 0x1429e9a4d: add r9, rdx
    r9 = v18405;

    // 0x1429e9a58: mov rax, qword ptr [rbp - 0x58]
    rax = v16778;

    // 0x1429e9a63: add rax, qword ptr [rbp - 0x40]
    rax = v18446;

    // 0x1429e9a67: add rax, qword ptr [rbp - 0x48]
    rax = v18454;

    // 0x1429e9a6b: add rax, r10
    rax = v18462;

    // 0x1429e9a6e: mov rcx, rax
    rcx = v18470;

    // 0x1429e9a7e: add rax, rbx
    rax = v18482;

    // 0x1429e9a90: add rsi, qword ptr [rbp - 0xe8]
    rsi = v18509;

    // 0x1429e9a97: add rsi, qword ptr [rbp - 0xd8]
    rsi = v18517;

    // 0x1429e9a9e: add rsi, qword ptr [rbp - 0x50]
    rsi = v18525;

    // 0x1429e9aa2: add rsi, r11
    rsi = v18533;

    // 0x1429e9aa5: add rsi, qword ptr [rbp - 0x10]
    rsi = v18541;

    // 0x1429e9ac1: pop rbp
    rbp = v13236;

    // 0x1405d8e14: mov rbp, rsp
    rbp = v18588;

    // 0x1405d8e17: sub rsp, 0x1f0
    rsp = 0x7fff001fec40;

    // 0x1405d8e1e: mov rax, qword ptr [r12]
    rax = v17459;

    // 0x1405d8e29: mov rax, qword ptr [r12 + 8]
    rax = v17449;

    // 0x1405d8e35: mov rax, qword ptr [r12 + 0x30]
    rax = v17668;

    // 0x1405d8e4d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1405d8e59: mov rdi, qword ptr [r12 + 0x198]
    rdi = v18490;

    // 0x1405d8e73: mov r9, rcx
    r9 = v18694;

    // 0x1405d8e81: mov rax, rdx
    rax = v18662;

    // 0x1405d8ebe: mov rdx, qword ptr [r12 + 0x50]
    rdx = v12551;

    // 0x1405d8eca: imul rcx, r9
    rcx = v18740;

    // 0x1405d8ece: mov rdx, qword ptr [r12 + 0x88]
    rdx = v17742;

    // 0x1405d8efb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1405d8f28: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17847;

    // 0x1405d8f37: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v18201;

    // 0x1405d8f46: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1405d8f55: mov rdx, qword ptr [r12 + 0x108]
    rdx = v18266;

    // 0x1405d8f64: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1405d8f73: mov rdx, qword ptr [r12 + 0x128]
    rdx = v18325;

    // 0x1405d8f82: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1405d8f91: mov rdx, qword ptr [r12 + 0x158]
    rdx = v18360;

    // 0x1405d8fbe: mov rdx, qword ptr [r12 + 0x170]
    rdx = v18425;

    // 0x1405d8fee: mov r8, rsi
    r8 = v19035;

    // 0x1405d90ab: mov r10, rsi
    r10 = v19232;

    // 0x1405d9119: mov r12, rdx
    r12 = v19345;

    // 0x1405d911c: xor r12, r14
    r12 = v19347;

    // 0x1405d9123: mov rcx, r12
    rcx = v19369;

    // 0x1405d912a: mov r15, r12
    r15 = v19369;

    // 0x1405d9152: mov r12, rdx
    r12 = v19345;

    // 0x1405d9155: xor r12, r14
    r12 = v19419;

    // 0x1405d915c: mov rcx, r12
    rcx = v19430;

    // 0x1405d9163: mov rbx, r12
    rbx = v19430;

    // 0x1405d918e: mov rax, rdx
    rax = v19345;

    // 0x1405d9198: xor rax, r15
    rax = v19486;

    // 0x1405d919f: mov rcx, rax
    rcx = v19508;

    // 0x1405d91a6: mov r12, rax
    r12 = v19508;

    // 0x1405d91c4: xor rdx, rsi
    rdx = v19555;

    // 0x1405d91cb: mov rcx, rdx
    rcx = v19564;

    // 0x1405d91d2: mov rax, rdx
    rax = v19564;

    // 0x1405d9203: mov rax, qword ptr [rbp - 0x58]
    rax = v18694;

    // 0x1405d9207: mov rdi, r8
    rdi = v19043;

    // 0x1405d920a: imul rdi, rax
    rdi = v19638;

    // 0x1405d920e: mov r8, qword ptr [rbp - 0x40]
    r8 = v19064;

    // 0x1405d9212: imul r8, rax
    r8 = v19644;

    // 0x1405d9216: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19102;

    // 0x1405d921a: imul rcx, rax
    rcx = v19650;

    // 0x1405d9222: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19140;

    // 0x1405d9226: imul rcx, rax
    rcx = v19667;

    // 0x1405d922e: imul r13, rax
    r13 = v19178;

    // 0x1405d9236: imul r11, rax
    r11 = v19205;

    // 0x1405d9241: imul r10, rax
    r10 = v19240;

    // 0x1405d924c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v19261;

    // 0x1405d9250: imul rcx, rax
    rcx = v19729;

    // 0x1405d9258: imul r9, rax
    r9 = v19400;

    // 0x1405d9263: mov r11, rax
    r11 = v19636;

    // 0x1405d9270: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18662;

    // 0x1405d9289: mov rax, qword ptr [rbp - 0x60]
    rax = v18675;

    // 0x1405d92b5: mov r15, qword ptr [rbp - 0x78]
    r15 = v19330;

    // 0x1405d9300: movdqu xmm0, xmmword ptr [rdi + rdx]
    zmm0 = 0x0;

    // 0x1405d9305: movdqu xmm1, xmmword ptr [r8 + rdx]
    zmm1 = 0x0;

    // 0x1405d930b: mov r8, rdx
    r8 = v19946;

    // 0x1405d934c: imul rax, rdx
    rax = v20080;

    // 0x1405d9350: mov rdx, r8
    rdx = v19952;

    // 0x1405d9353: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18662;

    // 0x1405d936d: imul rcx, r11
    rcx = v20117;

    // 0x1405d937b: mov rax, qword ptr [rbp - 0x28]
    rax = v19652;

    // 0x1405d938a: mov rax, qword ptr [rbp - 0x10]
    rax = v19669;

    // 0x1405d9399: mov rax, qword ptr [rbp - 0x30]
    rax = v19684;

    // 0x1405d93a8: mov rax, qword ptr [rbp - 0xd0]
    rax = v19699;

    // 0x1405d93ba: mov rax, qword ptr [rbp - 0xc8]
    rax = v19714;

    // 0x1405d93cc: mov rax, qword ptr [rbp - 0x18]
    rax = v19731;

    // 0x1405d93db: mov rax, qword ptr [rbp - 0x80]
    rax = v19775;

    // 0x1405d93df: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v19746;

    // 0x1405d942d: mov r8, rdx
    r8 = v20345;

    // 0x1405d944b: mov r15, rdi
    r15 = v20273;

    // 0x1405d96a0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v20873;

    // 0x1405d96b1: mov rax, qword ptr [rbp - 0x10]
    rax = v21050;

    // 0x1405d96b8: mov rax, qword ptr [rbp - 0x30]
    rax = v21072;

    // 0x1405d972a: mov rax, qword ptr [rbp - 0x10]
    rax = v21050;

    // 0x1405d977f: mov rax, qword ptr [rbp - 0x18]
    rax = v21017;

    // 0x1405d978a: mov rdx, rax
    rdx = v21753;

    // 0x1405d9849: mov r15, qword ptr [rbp - 0x60]
    r15 = v18675;

    // 0x1405d98f4: mov rbx, r8
    rbx = v22336;

    // 0x1405d98f7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v18862;

    // 0x1405d98fe: mov rax, r8
    rax = v22345;

    // 0x1405d9901: shr rax, 0x26
    rax = t343;

    // 0x1405d9905: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v18940;

    // 0x1405d990c: mov rcx, rsi
    rcx = v22356;

    // 0x1405d990f: shr rcx, 0x26
    rcx = t344;

    // 0x1405d9913: add ecx, eax
    rcx = t345;

    // 0x1405d991f: mov rax, r8
    rax = v22345;

    // 0x1405d9922: and rax, r9
    rax = t346;

    // 0x1405d9925: lea rdx, [rsi + r8]
    rdx = t347;

    // 0x1405d9929: and rdx, r9
    rdx = t348;

    // 0x1405d992c: add rsi, r8
    rsi = t347;

    // 0x1405d992f: add rsi, 0x226
    rsi = t349;

    // 0x1405d9936: and rsi, r9
    rsi = t350;

    // 0x1405d993e: seta dil
    rdi = t351;

    // 0x1405d9945: adc edi, ecx
    rdi = t352;

    // 0x1405d9947: shl rdi, 0x26
    rdi = t353;

    // 0x1405d994b: or rdi, rsi
    rdi = t354;

    // 0x1405d9955: mov rcx, rdx
    rcx = v22467;

    // 0x1405d9958: sub rcx, rdi
    rcx = t355;

    // 0x1405d995b: mov r8, qword ptr [rbp - 0x40]
    r8 = v20067;

    // 0x1405d995f: imul rcx, r8
    rcx = v22471;

    // 0x1405d996a: mov rax, r14
    rax = v22485;

    // 0x1405d996d: sub rax, rdi
    rax = t356;

    // 0x1405d9970: lea r12, [rcx + rdi]
    r12 = t357;

    // 0x1405d9974: sub rax, rcx
    rax = t358;

    // 0x1405d9977: mov r10, qword ptr [rbp - 0x58]
    r10 = v18694;

    // 0x1405d997b: imul rax, r10
    rax = v22499;

    // 0x1405d997f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v20258;

    // 0x1405d9983: mov rcx, rsi
    rcx = v22513;

    // 0x1405d9989: mov r15, qword ptr [rbp - 0xb0]
    r15 = v19345;

    // 0x1405d9990: add r15, rsi
    r15 = v22513;

    // 0x1405d99a4: or rsi, r15
    rsi = v22534;

    // 0x1405d99b1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v20145;

    // 0x1405d99bd: mov rcx, rdx
    rcx = v22467;

    // 0x1405d99c0: sub rcx, rsi
    rcx = v22589;

    // 0x1405d99c3: imul rcx, r8
    rcx = v22591;

    // 0x1405d99c7: sub r14, rsi
    r14 = v22485;

    // 0x1405d99ca: add rsi, rcx
    rsi = v22599;

    // 0x1405d99cd: mov rdi, rcx
    rdi = v22599;

    // 0x1405d99d0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v19330;

    // 0x1405d99dc: mov rdx, r14
    rdx = v22637;

    // 0x1405d99ec: mov r15, rbx
    r15 = v22630;

    // 0x1405d99ff: imul rdx, r10
    rdx = v22645;

    // 0x1405d9a03: mov r14, r10
    r14 = v22507;

    // 0x1405d9a47: mov r9, r11
    r9 = v22580;

    // 0x1405d9ac4: mov r9, qword ptr [rbp - 0x60]
    r9 = v18675;

    // 0x1405d9ad8: mov r10, qword ptr [rbp - 0x90]
    r10 = v19807;

    // 0x1405d9aee: mov rbx, qword ptr [rbp - 0x40]
    rbx = v20067;

    // 0x1405d9af2: imul rdx, rbx
    rdx = v23025;

    // 0x1405d9afc: imul rcx, r14
    rcx = v23049;

    // 0x1405d9b4b: mov r12, r8
    r12 = v23184;

    // 0x1405d9b55: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19293;

    // 0x1405d9b59: mov rcx, r10
    rcx = v23023;

    // 0x1405d9b86: imul rdx, qword ptr [rbp - 0x100]
    rdx = t359;

    // 0x1405d9b95: and edx, 1
    rdx = t360;

    // 0x1405d9b9c: mov rdi, rbx
    rdi = v23043;

    // 0x1405d9b9f: or rdi, rdx
    rdi = t361;

    // 0x1405d9ba6: imul r8, rdi
    r8 = t362;

    // 0x1405d9baa: sub rcx, r8
    rcx = t363;

    // 0x1405d9bb7: add rdi, rcx
    rdi = t364;

    // 0x1405d9bc4: mov r13, qword ptr [rbp - 0x28]
    r13 = v20258;

    // 0x1405d9bc8: mov r9, r13
    r9 = v23323;

    // 0x1405d9bcb: xor r9, rdx
    r9 = v23321;

    // 0x1405d9bd2: mov rcx, r9
    rcx = v23334;

    // 0x1405d9bd9: mov r10, r9
    r10 = v23334;

    // 0x1405d9be3: add r8, qword ptr [rbp - 0x80]
    r8 = t365;

    // 0x1405d9bee: mov r15, r10
    r15 = v23378;

    // 0x1405d9bfb: mov r9, r13
    r9 = v23323;

    // 0x1405d9bfe: xor r9, rdx
    r9 = v23384;

    // 0x1405d9c05: mov rcx, r9
    rcx = v23395;

    // 0x1405d9c0c: mov r10, r9
    r10 = v23395;

    // 0x1405d9c23: mov r11, r13
    r11 = v23323;

    // 0x1405d9c26: xor r11, r9
    r11 = v23431;

    // 0x1405d9c2d: mov rcx, r11
    rcx = v23442;

    // 0x1405d9c34: mov rbx, r11
    rbx = v23442;

    // 0x1405d9c3b: shr rbx, cl
    rbx = v23457;

    // 0x1405d9c49: imul rdi, r14
    rdi = v23313;

    // 0x1405d9c61: add rdx, r15
    rdx = 0x181f9b99384b27af;

    // 0x1405d9c87: mov rbx, r13
    rbx = v23323;

    // 0x1405d9c8a: xor rbx, r11
    rbx = v23554;

    // 0x1405d9c91: mov rcx, rbx
    rcx = v23565;

    // 0x1405d9c98: mov r15, rbx
    r15 = v23565;

    // 0x1405d9cc9: sete bl
    rbx = 0x0;

    // 0x1405d9ccc: movabs r9, 0xd29ad4766aadb395
    r9 = 0xd29ad4766aadb395;

    // 0x1405d9cd6: mov r11, r13
    r11 = v23323;

    // 0x1405d9cd9: xor r11, r9
    r11 = v23657;

    // 0x1405d9cdc: imul r11, r9
    r11 = 0xb948a3ef995bb4b9;

    // 0x1405d9ce0: mov rcx, r11
    rcx = v23668;

    // 0x1405d9ce7: mov r15, r11
    r15 = v23668;

    // 0x1405d9cfc: xor r15, r10
    r15 = 0x8298dd267e713189;

    // 0x1405d9d1f: mov r8, rcx
    r8 = v23761;

    // 0x1405d9d22: movabs rsi, 0x756d2726e8d1558d
    rsi = 0x756d2726e8d1558d;

    // 0x1405d9d2c: mov rdi, rax
    rdi = v23746;

    // 0x1405d9d2f: mov r10, rax
    r10 = v23746;

    // 0x1405d9d32: xor rdi, rsi
    rdi = v23765;

    // 0x1405d9d35: imul rdi, rsi
    rdi = 0x760472185cd0efa9;

    // 0x1405d9d39: mov rcx, rdi
    rcx = v23778;

    // 0x1405d9d3c: shr rcx, 0x3c
    rcx = 0x7;

    // 0x1405d9d40: mov rax, rdi
    rax = v23778;

    // 0x1405d9d47: shr rax, cl
    rax = 0xec08e4;

    // 0x1404079ec: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1404079f1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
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
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x1404079fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e541a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e541b9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14128a87c: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14128a88f: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14128a89e: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x14128a952: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v2941;

    // 0x14128a9af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128a9bc: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3122;

    // 0x14128a9d3: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3088;

    // 0x14128a9d7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfad8887e76c9d9fa;

    // 0x14128a9fc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3187;

    // 0x14128aaaa: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3275;

    // 0x14128aaf1: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3341;

    // 0x14128ab27: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfad6cc8cad10aa10;

    // 0x14128ab52: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3568;

    // 0x14128ab74: mov ebx, r11d
    *(bytes<0>*)<sym> = t450;

    // 0x14128ab77: and ebx, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x14128ab7f: mov r9d, r11d
    *(bytes<0>*)<sym> = t450;

    // 0x14128ab82: or r9d, r8d
    *(bytes<0>*)<sym> = t452;

    // 0x14128ab85: add r8d, r11d
    *(bytes<0>*)<sym> = t453;

    // 0x14128ab88: and r8d, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x14128ab8b: neg r9d
    *(bytes<0>*)<sym> = t455;

    // 0x14128ab8e: add r9d, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x14128ab91: add r9d, 0xfff
    *(bytes<0>*)<sym> = t457;

    // 0x14128ab98: and r9d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x14128ab9b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3174;

    // 0x14128abb2: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t459;
    *(uint8_t*)0x7fff001fed3e = t460;
    *(uint8_t*)0x7fff001fed3d = t461;
    *(uint8_t*)0x7fff001fed3c = t462;
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint64_t*)0x7fff001fed38 = v3641;

    // 0x14128abbc: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t466;
    *(uint8_t*)0x7fff001fed9e = t467;
    *(uint8_t*)0x7fff001fed9d = t468;
    *(uint8_t*)0x7fff001fed9c = t469;
    *(uint8_t*)0x7fff001fed9b = t470;
    *(uint8_t*)0x7fff001fed9a = t471;
    *(uint8_t*)0x7fff001fed99 = t472;
    *(uint64_t*)0x7fff001fed98 = v3768;

    // 0x14128abc9: cmp ebx, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x14128abd1: cmp r9d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x14128abd7: mov r8d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x14128abda: sub r8d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x14128abe7: shr r11d, 0x19
    *(bytes<0>*)<sym> = t477;

    // 0x14128abeb: add ecx, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x14128abf1: cmp r8d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x14128abfb: mov r8d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x14128abfe: add r8d, r11d
    *(bytes<0>*)<sym> = t481;

    // 0x14128ac05: and r10d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x14128ac08: or r10d, r14d
    *(bytes<0>*)<sym> = t483;

    // 0x14128ac0b: cmp ecx, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x14128ac15: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3933;

    // 0x14128ac20: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t485;
    *(uint8_t*)0x7fff001fed66 = t486;
    *(uint8_t*)0x7fff001fed65 = t487;
    *(uint8_t*)0x7fff001fed64 = t488;
    *(uint8_t*)0x7fff001fed63 = t489;
    *(uint8_t*)0x7fff001fed62 = t490;
    *(uint8_t*)0x7fff001fed61 = t491;
    *(uint64_t*)0x7fff001fed60 = v3946;

    // 0x14128ac2b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t492;
    *(uint8_t*)0x7fff001fed5e = t493;
    *(uint8_t*)0x7fff001fed5d = t494;
    *(uint8_t*)0x7fff001fed5c = t495;
    *(uint8_t*)0x7fff001fed5b = t496;
    *(uint8_t*)0x7fff001fed5a = t497;
    *(uint8_t*)0x7fff001fed59 = t498;
    *(uint64_t*)0x7fff001fed58 = v3959;

    // 0x14128ac39: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t499;
    *(uint8_t*)0x7fff001fecee = t500;
    *(uint8_t*)0x7fff001feced = t501;
    *(uint8_t*)0x7fff001fecec = t502;
    *(uint8_t*)0x7fff001feceb = t503;
    *(uint8_t*)0x7fff001fecea = t504;
    *(uint8_t*)0x7fff001fece9 = t505;
    *(uint64_t*)0x7fff001fece8 = v3972;

    // 0x14128ac47: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3985;

    // 0x14128ac55: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t506;
    *(uint8_t*)0x7fff001fec7e = t507;
    *(uint8_t*)0x7fff001fec7d = t508;
    *(uint8_t*)0x7fff001fec7c = t509;
    *(uint8_t*)0x7fff001fec7b = t510;
    *(uint8_t*)0x7fff001fec7a = t511;
    *(uint8_t*)0x7fff001fec79 = t512;
    *(uint64_t*)0x7fff001fec78 = v3998;

    // 0x14128ac63: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t513;
    *(uint8_t*)0x7fff001fecfe = t514;
    *(uint8_t*)0x7fff001fecfd = t515;
    *(uint8_t*)0x7fff001fecfc = t516;
    *(uint8_t*)0x7fff001fecfb = t517;
    *(uint8_t*)0x7fff001fecfa = t518;
    *(uint8_t*)0x7fff001fecf9 = t519;
    *(uint64_t*)0x7fff001fecf8 = v4011;

    // 0x14128ac71: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t520;
    *(uint8_t*)0x7fff001fec76 = t521;
    *(uint8_t*)0x7fff001fec75 = t522;
    *(uint8_t*)0x7fff001fec74 = t523;
    *(uint8_t*)0x7fff001fec73 = t524;
    *(uint8_t*)0x7fff001fec72 = t525;
    *(uint8_t*)0x7fff001fec71 = t526;
    *(uint64_t*)0x7fff001fec70 = v4024;

    // 0x14128ac8e: neg r10d
    *(bytes<0>*)<sym> = t527;

    // 0x14128acb6: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4092;

    // 0x14128ad3f: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v4037;

    // 0x14128ad68: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v4227;

    // 0x14128ad92: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed2f = t528;
    *(uint8_t*)0x7fff001fed2e = t529;
    *(uint8_t*)0x7fff001fed2d = t530;
    *(uint8_t*)0x7fff001fed2c = t531;
    *(uint8_t*)0x7fff001fed2b = t532;
    *(uint8_t*)0x7fff001fed2a = t533;
    *(uint8_t*)0x7fff001fed29 = t534;
    *(uint64_t*)0x7fff001fed28 = v4352;

    // 0x14128adbe: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fed2f = t535;
    *(uint8_t*)0x7fff001fed2e = t536;
    *(uint8_t*)0x7fff001fed2d = t537;
    *(uint8_t*)0x7fff001fed2c = t538;
    *(uint8_t*)0x7fff001fed2b = t539;
    *(uint8_t*)0x7fff001fed2a = t540;
    *(uint8_t*)0x7fff001fed29 = t541;
    *(uint64_t*)0x7fff001fed28 = v4072;

    // 0x14128add6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128ade6: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4450;

    // 0x14128ae1f: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4501;

    // 0x14128aec2: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4587;

    // 0x14128aef8: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4674;

    // 0x14128af36: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4819;

    // 0x14128af7e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128af8b: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4928;

    // 0x14128afa5: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4966;

    // 0x14128afbc: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4995;

    // 0x14128afcf: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v5016;

    // 0x14128b0f9: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v5070;

    // 0x14128b108: mov dword ptr [rbp - 0x114], esi
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x14128b11f: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b14c: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5489;

    // 0x14128b15d: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v5517;

    // 0x14128b178: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v5567;

    // 0x14128b1a3: cmp cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b1a9: cmp cl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x14128b1ac: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x14128b1c5: cmp dl, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x14128b1cc: cmp dl, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x14128b1eb: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5751;

    // 0x14128b1f5: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5588;

    // 0x14128b202: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v5753;

    // 0x14128b20b: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14128b213: mov qword ptr [rbp - 0x1a8], rsi
    *(uint64_t*)0x7fff001fec88 = v5812;

    // 0x14128b22c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5856;

    // 0x14128b241: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b24e: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b268: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14128b297: mov dword ptr [rbp - 0x10c], eax
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14128b2f1: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v6163;

    // 0x14128b310: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6213;

    // 0x14128b31c: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b343: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6305;

    // 0x14128b34c: cmp dword ptr [rbp - 0x10c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b356: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b38e: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b3a1: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b3b1: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b3ca: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b465: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6702;

    // 0x14128b477: cmp si, r8w
    *(bytes<0>*)<sym> = 0x5a61;

    // 0x14128b47e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6755;

    // 0x14128b491: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x14128b4a6: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x12cf;

    // 0x14128b4c1: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b4d4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b503: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6960;

    // 0x14128b569: cmp word ptr [rbp - 0x20], r13w
    *(bytes<0>*)<sym> = 0xee75;

    // 0x14128b572: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14128b58c: mov dword ptr [rbp - 0x28], r9d
    *(uint32_t*)0x7fff001fee08 = 0x891;

    // 0x14128b59b: cmp dword ptr [rbp - 0xc], 0x3e0a
    *(bytes<0>*)<sym> = 0xffffc1f7;

    // 0x14128b5bd: cmp word ptr [rbp - 8], r11w
    *(bytes<0>*)<sym> = 0x3e09;

    // 0x14128b5c9: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0xfd33;

    // 0x14128b5d1: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x7d33;

    // 0x14128b615: mov dword ptr [rbp - 0xc], eax
    *(uint32_t*)0x7fff001fee24 = 0x3e48ac;

    // 0x14128b61a: cmp word ptr [rbp - 0x18], r13w
    *(bytes<0>*)<sym> = 0xfcea;

    // 0x14128b624: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14128b66a: cmp ax, bx
    *(bytes<0>*)<sym> = 0x2000;

    // 0x14128b6f0: mov dword ptr [rbp - 0x34], r14d
    *(uint32_t*)0x7fff001fedfc = 0xa80;

    // 0x14128b6fb: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x5ad0;

    // 0x14128b737: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0xa;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x79;
    *(uint32_t*)0x7fff001fee28 = 0xa00793c;

    // 0x14128b743: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x393c;

    // 0x14128b746: and dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x5bf9;

    // 0x14128b74e: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x5bf9;

    // 0x14128b75c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x5bf0000;

    // 0x14128b773: cmp word ptr [rbp - 0x28], bx
    *(bytes<0>*)<sym> = 0xfdef;

    // 0x14128b77b: test r11w, r11w
    *(bytes<0>*)<sym> = 0x211;

    // 0x14128b790: test r9w, r9w
    *(bytes<0>*)<sym> = 0x22;

    // 0x14128b7a1: cmp r12w, bx
    *(bytes<0>*)<sym> = 0xffde;

    // 0x14128b7ce: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x5050;

    // 0x14128b7d5: cmp r9w, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b7ee: cmp r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0xffc8c000;

    // 0x14128b809: cmp di, word ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x22bd;

    // 0x14128b828: cmp di, si
    *(bytes<0>*)<sym> = 0x1192;

    // 0x14128b887: cmp cx, dx
    *(bytes<0>*)<sym> = 0x9c00;

    // 0x14128b898: cmp si, bx
    *(bytes<0>*)<sym> = 0x1bf;

    // 0x14128b8b5: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x12df;

    // 0x14128b908: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b92c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b933: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128b9ae: cmp sil, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14128b9b5: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x14128ba05: cmp sil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x14128ba19: cmp sil, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x14128ba34: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128ba3a: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128ba66: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x14128ba7c: cmp dil, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x14128ba91: test r9b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14128ba9e: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128baf6: cmp di, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x14128bb09: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128bb1c: mov dword ptr [r10 + r11], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x496fe7cb;

    // 0x14128bb90: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9564;

    // 0x14128bbd9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9641;

    // 0x14128bcb0: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v9896;

    // 0x14128bcca: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v9931;

    // 0x14128bd10: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10016;

    // 0x14128bd9c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v10174;

    // 0x14128bdf8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10277;

    // 0x14128bf24: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10607;

    // 0x14128bf2d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10629;

    // 0x14128bfa9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10789;

    // 0x14128bfb4: mov eax, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14128bfb6: and eax, 0x1d9a019
    *(bytes<0>*)<sym> = t543;

    // 0x14128bfbb: add eax, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14128bfc3: lea r9d, [rdx + r8]
    *(bytes<0>*)<sym> = t545;

    // 0x14128bfcc: and r9d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x14128bfcf: neg eax
    *(bytes<0>*)<sym> = t547;

    // 0x14128bfd1: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t548;

    // 0x14128bfd4: add ecx, 0x9d9a019
    *(bytes<0>*)<sym> = t549;

    // 0x14128bfda: and ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x14128bfe6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t551;
    *(uint8_t*)0x7fff001fed86 = t552;
    *(uint8_t*)0x7fff001fed85 = t553;
    *(uint8_t*)0x7fff001fed84 = t554;
    *(uint8_t*)0x7fff001fed83 = t555;
    *(uint8_t*)0x7fff001fed82 = t556;
    *(uint8_t*)0x7fff001fed81 = t557;
    *(uint64_t*)0x7fff001fed80 = v10876;

    // 0x14128bff7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t558;
    *(uint8_t*)0x7fff001fed76 = t559;
    *(uint8_t*)0x7fff001fed75 = t560;
    *(uint8_t*)0x7fff001fed74 = t561;
    *(uint8_t*)0x7fff001fed73 = t562;
    *(uint8_t*)0x7fff001fed72 = t563;
    *(uint8_t*)0x7fff001fed71 = t564;
    *(uint64_t*)0x7fff001fed70 = v10900;

    // 0x14128bffe: mov edi, eax
    *(bytes<0>*)<sym> = t565;

    // 0x14128c000: and edi, 0x4559259
    *(bytes<0>*)<sym> = t566;

    // 0x14128c008: cmp r9d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x14128c010: cmp ecx, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x14128c016: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t569;

    // 0x14128c020: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t570;

    // 0x14128c027: sub r14d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x14128c02a: sub r14d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x14128c03c: and r8d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x14128c03f: and r11d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x14128c04c: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t575;
    *(uint8_t*)0x7fff001fed6e = t576;
    *(uint8_t*)0x7fff001fed6d = t577;
    *(uint8_t*)0x7fff001fed6c = t578;
    *(uint8_t*)0x7fff001fed6b = t579;
    *(uint8_t*)0x7fff001fed6a = t580;
    *(uint8_t*)0x7fff001fed69 = t581;
    *(uint64_t*)0x7fff001fed68 = v11029;

    // 0x14128c057: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t582;
    *(uint8_t*)0x7fff001fed7e = t583;
    *(uint8_t*)0x7fff001fed7d = t584;
    *(uint8_t*)0x7fff001fed7c = t585;
    *(uint8_t*)0x7fff001fed7b = t586;
    *(uint8_t*)0x7fff001fed7a = t587;
    *(uint8_t*)0x7fff001fed79 = t588;
    *(uint64_t*)0x7fff001fed78 = v11047;

    // 0x14128c070: cmp r8d, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x14128c077: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t590;

    // 0x14128c088: cmp r11d, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x14128c08f: add edi, eax
    *(bytes<0>*)<sym> = t592;

    // 0x14128c091: neg edi
    *(bytes<0>*)<sym> = t593;

    // 0x14128c093: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t594;

    // 0x14128c0b0: movzx eax, dl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x14128c0d2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11242;

    // 0x14128c0fc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t597;
    *(uint8_t*)0x7fff001fed66 = t598;
    *(uint8_t*)0x7fff001fed65 = t599;
    *(uint8_t*)0x7fff001fed64 = t600;
    *(uint8_t*)0x7fff001fed63 = t601;
    *(uint8_t*)0x7fff001fed62 = t602;
    *(uint8_t*)0x7fff001fed61 = t603;
    *(uint64_t*)0x7fff001fed60 = v11306;

    // 0x14128c12f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v11368;

    // 0x14128c13f: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v11390;

    // 0x14128c1a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v11502;

    // 0x14128c1b0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t604;
    *(uint8_t*)0x7fff001fed3e = t605;
    *(uint8_t*)0x7fff001fed3d = t606;
    *(uint8_t*)0x7fff001fed3c = t607;
    *(uint8_t*)0x7fff001fed3b = t608;
    *(uint8_t*)0x7fff001fed3a = t609;
    *(uint8_t*)0x7fff001fed39 = t610;
    *(uint64_t*)0x7fff001fed38 = v11524;

    // 0x14128c1f2: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128c1f9: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128c21a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128c231: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fecc0 = v11695;

    // 0x14128c241: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128c300: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11964;

    // 0x14128c357: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12063;

    // 0x14128c3ed: and eax, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x14128c3ef: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t612;

    // 0x14128c3f3: add eax, eax
    *(bytes<0>*)<sym> = t613;

    // 0x14128c3f8: sub r8d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x14128c402: and edi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t615;

    // 0x14128c419: and edx, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x14128c41b: and r8d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x14128c438: add ecx, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x14128c43d: cmp eax, edx
    *(bytes<0>*)<sym> = t619;

    // 0x14128c444: cmp r8d, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14128c44a: add ecx, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x14128c44f: and r9d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x14128c452: sub ecx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x14128c454: sub ecx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x14128c456: and r10d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x14128c46e: and ecx, esi
    *(bytes<0>*)<sym> = t626;

    // 0x14128c474: cmp r11d, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x14128c47e: add esi, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x14128c480: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t629;

    // 0x14128c490: cmp r10d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x14128c49e: mov qword ptr [rsi], r10
    *(uint64_t*)0x7fff001fee40 = v12514;

    // 0x14128c4a8: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
    *(uint64_t*)0x7fff001fee48 = v12527;

    // 0x14128c4ac: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t638;
    *(uint8_t*)0x7fff001fee76 = t639;
    *(uint8_t*)0x7fff001fee75 = t640;
    *(uint8_t*)0x7fff001fee74 = t641;
    *(uint8_t*)0x7fff001fee73 = t642;
    *(uint8_t*)0x7fff001fee72 = t643;
    *(uint8_t*)0x7fff001fee71 = t644;
    *(uint64_t*)0x7fff001fee70 = v11471;

    // 0x14128c4b7: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t645;
    *(uint8_t*)0x7fff001fee96 = t646;
    *(uint8_t*)0x7fff001fee95 = t647;
    *(uint8_t*)0x7fff001fee94 = t648;
    *(uint8_t*)0x7fff001fee93 = t649;
    *(uint8_t*)0x7fff001fee92 = t650;
    *(uint8_t*)0x7fff001fee91 = t651;
    *(uint64_t*)0x7fff001fee90 = v12551;

    // 0x14128c4bb: mov qword ptr [rsi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v11866;

    // 0x14128c4cd: mov qword ptr [rsi + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v12577;

    // 0x14128c4d7: add edi, eax
    *(bytes<0>*)<sym> = t659;

    // 0x14128c4d9: neg edi
    *(bytes<0>*)<sym> = t660;

    // 0x14128c4db: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t661;

    // 0x14128c507: movzx eax, dl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x14128c563: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t664;
    *(uint8_t*)0x7fff001fef9e = t665;
    *(uint8_t*)0x7fff001fef9d = t666;
    *(uint8_t*)0x7fff001fef9c = t667;
    *(uint8_t*)0x7fff001fef9b = t668;
    *(uint8_t*)0x7fff001fef9a = t669;
    *(uint8_t*)0x7fff001fef99 = t670;
    *(uint64_t*)0x7fff001fef98 = v12772;

    // 0x14128c5ed: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v12937;

    // 0x14128c665: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13058;

    // 0x1429e8903: push rbp
    *(uint8_t*)0x7fff001fee37 = t678;
    *(uint8_t*)0x7fff001fee36 = t679;
    *(uint8_t*)0x7fff001fee35 = t680;
    *(uint8_t*)0x7fff001fee34 = t681;
    *(uint8_t*)0x7fff001fee33 = t682;
    *(uint8_t*)0x7fff001fee32 = t683;
    *(uint8_t*)0x7fff001fee31 = t684;
    *(uint64_t*)0x7fff001fee30 = v13236;

    // 0x1429e8912: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v13263;

    // 0x1429e891e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t685;
    *(uint8_t*)0x7fff001fecd6 = t686;
    *(uint8_t*)0x7fff001fecd5 = t687;
    *(uint8_t*)0x7fff001fecd4 = t688;
    *(uint8_t*)0x7fff001fecd3 = t689;
    *(uint8_t*)0x7fff001fecd2 = t690;
    *(uint8_t*)0x7fff001fecd1 = t691;
    *(uint64_t*)0x7fff001fecd0 = v13276;

    // 0x1429e892a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t692;
    *(uint8_t*)0x7fff001fed96 = t693;
    *(uint8_t*)0x7fff001fed95 = t694;
    *(uint8_t*)0x7fff001fed94 = t695;
    *(uint8_t*)0x7fff001fed93 = t696;
    *(uint8_t*)0x7fff001fed92 = t697;
    *(uint8_t*)0x7fff001fed91 = t698;
    *(uint64_t*)0x7fff001fed90 = v13289;

    // 0x1429e8939: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v13302;

    // 0x1429e8957: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4bf9adabcbbd6191;

    // 0x1429e895a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1429e896a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4bf9adabcbbd6192;

    // 0x1429e89a1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13350;

    // 0x1429e89bf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t699;
    *(uint8_t*)0x7fff001fedd6 = t700;
    *(uint8_t*)0x7fff001fedd5 = t701;
    *(uint8_t*)0x7fff001fedd4 = t702;
    *(uint8_t*)0x7fff001fedd3 = t703;
    *(uint8_t*)0x7fff001fedd2 = t704;
    *(uint8_t*)0x7fff001fedd1 = t705;
    *(uint64_t*)0x7fff001fedd0 = v13412;

    // 0x1429e89c7: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v13427;

    // 0x1429e89d6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t706;
    *(uint8_t*)0x7fff001fed8e = t707;
    *(uint8_t*)0x7fff001fed8d = t708;
    *(uint8_t*)0x7fff001fed8c = t709;
    *(uint8_t*)0x7fff001fed8b = t710;
    *(uint8_t*)0x7fff001fed8a = t711;
    *(uint8_t*)0x7fff001fed89 = t712;
    *(uint64_t*)0x7fff001fed88 = v13442;

    // 0x1429e89ed: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v13457;

    // 0x1429e89fc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t713;
    *(uint8_t*)0x7fff001fedf6 = t714;
    *(uint8_t*)0x7fff001fedf5 = t715;
    *(uint8_t*)0x7fff001fedf4 = t716;
    *(uint8_t*)0x7fff001fedf3 = t717;
    *(uint8_t*)0x7fff001fedf2 = t718;
    *(uint8_t*)0x7fff001fedf1 = t719;
    *(uint64_t*)0x7fff001fedf0 = v13470;

    // 0x1429e8a08: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13483;

    // 0x1429e8a17: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v13496;

    // 0x1429e8a23: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t720;
    *(uint8_t*)0x7fff001fed9e = t721;
    *(uint8_t*)0x7fff001fed9d = t722;
    *(uint8_t*)0x7fff001fed9c = t723;
    *(uint8_t*)0x7fff001fed9b = t724;
    *(uint8_t*)0x7fff001fed9a = t725;
    *(uint8_t*)0x7fff001fed99 = t726;
    *(uint64_t*)0x7fff001fed98 = v13509;

    // 0x1429e8a32: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t727;
    *(uint8_t*)0x7fff001fecc6 = t728;
    *(uint8_t*)0x7fff001fecc5 = t729;
    *(uint8_t*)0x7fff001fecc4 = t730;
    *(uint8_t*)0x7fff001fecc3 = t731;
    *(uint8_t*)0x7fff001fecc2 = t732;
    *(uint8_t*)0x7fff001fecc1 = t733;
    *(uint64_t*)0x7fff001fecc0 = v13522;

    // 0x1429e8a39: mov word ptr [rax + r9], dx
    *(uint16_t*)0x7fff001fecb0 = 0x0;

    // 0x1429e8a58: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc697ecfd81172393;

    // 0x1429e8a5b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v12590;

    // 0x1429e8a72: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc697ecfd81172394;

    // 0x1429e8a81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13599;

    // 0x1429e8a9c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13593;

    // 0x1429e8b43: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13718;

    // 0x1429e8bec: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e8bf5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v14036;

    // 0x1429e8c43: mov qword ptr [rax + r11], rcx
    *(uint64_t*)0x7fff001fecb8 = v14125;

    // 0x1429e8c6a: cmp rdx, rax
    *(bytes<0>*)<sym> = t734;

    // 0x1429e8c6d: mov eax, ecx
    *(bytes<0>*)<sym> = t735;

    // 0x1429e8c6f: adc eax, 0
    *(bytes<0>*)<sym> = t736;

    // 0x1429e8c97: cmp r8, r11
    *(bytes<0>*)<sym> = t737;

    // 0x1429e8c9a: adc ecx, 0
    *(bytes<0>*)<sym> = t738;

    // 0x1429e8caf: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t739;
    *(uint8_t*)0x7fff001fecde = t740;
    *(uint8_t*)0x7fff001fecdd = t741;
    *(uint8_t*)0x7fff001fecdc = t742;
    *(uint8_t*)0x7fff001fecdb = t743;
    *(uint8_t*)0x7fff001fecda = t744;
    *(uint8_t*)0x7fff001fecd9 = t745;
    *(uint64_t*)0x7fff001fecd8 = v14204;

    // 0x1429e8ce4: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v13597;

    // 0x1429e8cf3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14375;

    // 0x1429e8d15: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13542;

    // 0x1429e8e44: cmp r12, rax
    *(bytes<0>*)<sym> = t746;

    // 0x1429e8e4f: and ecx, r13d
    *(bytes<0>*)<sym> = t747;

    // 0x1429e8e71: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t748;
    *(uint8_t*)0x7fff001fedce = t749;
    *(uint8_t*)0x7fff001fedcd = t750;
    *(uint8_t*)0x7fff001fedcc = t751;
    *(uint8_t*)0x7fff001fedcb = t752;
    *(uint8_t*)0x7fff001fedca = t753;
    *(uint8_t*)0x7fff001fedc9 = t754;
    *(uint64_t*)0x7fff001fedc8 = v14812;

    // 0x1429e8f52: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v15073;

    // 0x1429e8fba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5d850a2a08d0e568;

    // 0x1429e8fed: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15242;

    // 0x1429e8ffb: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15271;

    // 0x1429e9055: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15385;

    // 0x1429e912d: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v15634;

    // 0x1429e917f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb2ffa8060f4c79eb;

    // 0x1429e91b4: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v15795;

    // 0x1429e91e6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15871;

    // 0x1429e92b7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v16102;

    // 0x1429e9301: cmp r12, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x1429e9314: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v16209;

    // 0x1429e934a: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t756;
    *(uint8_t*)0x7fff001fece6 = t757;
    *(uint8_t*)0x7fff001fece5 = t758;
    *(uint8_t*)0x7fff001fece4 = t759;
    *(uint8_t*)0x7fff001fece3 = t760;
    *(uint8_t*)0x7fff001fece2 = t761;
    *(uint8_t*)0x7fff001fece1 = t762;
    *(uint64_t*)0x7fff001fece0 = v16280;

    // 0x1429e9395: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16396;

    // 0x1429e93e0: and edx, 0x307000
    *(bytes<0>*)<sym> = t763;

    // 0x1429e93e8: cmp rcx, rax
    *(bytes<0>*)<sym> = t764;

    // 0x1429e93ef: or edi, edx
    *(bytes<0>*)<sym> = t765;

    // 0x1429e93f1: cmp rax, rsi
    *(bytes<0>*)<sym> = t766;

    // 0x1429e9405: adc r8d, 0
    *(bytes<0>*)<sym> = t767;

    // 0x1429e9409: sub r8d, edi
    *(bytes<0>*)<sym> = t768;

    // 0x1429e940c: add r8d, 0x183800
    *(bytes<0>*)<sym> = t769;

    // 0x1429e941a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t770;
    *(uint8_t*)0x7fff001fedce = t771;
    *(uint8_t*)0x7fff001fedcd = t772;
    *(uint8_t*)0x7fff001fedcc = t773;
    *(uint8_t*)0x7fff001fedcb = t774;
    *(uint8_t*)0x7fff001fedca = t775;
    *(uint8_t*)0x7fff001fedc9 = t776;
    *(uint64_t*)0x7fff001fedc8 = v16578;

    // 0x1429e9478: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v16658;

    // 0x1429e9491: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v16678;

    // 0x1429e94aa: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v16710;

    // 0x1429e94b4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16725;

    // 0x1429e94f1: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v16778;

    // 0x1429e94fb: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v16798;

    // 0x1429e9513: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v16852;

    // 0x1429e9554: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v16923;

    // 0x1429e955f: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v16950;

    // 0x1429e9570: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v16981;

    // 0x1429e9581: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v17012;

    // 0x1429e9596: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v17031;

    // 0x1429e95c0: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17066;

    // 0x1429e95df: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v17103;

    // 0x1429e95f4: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v17124;

    // 0x1429e961e: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v17159;

    // 0x1429e963d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17196;

    // 0x1429e9645: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v17211;

    // 0x1429e966f: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v17246;

    // 0x1429e968a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17279;

    // 0x1429e96a5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v17312;

    // 0x1429e971a: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = 0x29;
    *(uint8_t*)0x7fff001fee46 = 0xf;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0x37;
    *(uint8_t*)0x7fff001fee43 = 0xd5;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v17459;

    // 0x1429e971d: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t777;
    *(uint8_t*)0x7fff001fee4e = t778;
    *(uint8_t*)0x7fff001fee4d = t779;
    *(uint8_t*)0x7fff001fee4c = t780;
    *(uint8_t*)0x7fff001fee4b = t781;
    *(uint8_t*)0x7fff001fee4a = t782;
    *(uint8_t*)0x7fff001fee49 = t783;
    *(uint64_t*)0x7fff001fee48 = v17449;

    // 0x1429e97d4: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t784;
    *(uint8_t*)0x7fff001fee76 = t785;
    *(uint8_t*)0x7fff001fee75 = t786;
    *(uint8_t*)0x7fff001fee74 = t787;
    *(uint8_t*)0x7fff001fee73 = t788;
    *(uint8_t*)0x7fff001fee72 = t789;
    *(uint8_t*)0x7fff001fee71 = t790;
    *(uint64_t*)0x7fff001fee70 = v17668;

    // 0x1429e9804: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t791;
    *(uint8_t*)0x7fff001feece = t792;
    *(uint8_t*)0x7fff001feecd = t793;
    *(uint8_t*)0x7fff001feecc = t794;
    *(uint8_t*)0x7fff001feecb = t795;
    *(uint8_t*)0x7fff001feeca = t796;
    *(uint8_t*)0x7fff001feec9 = t797;
    *(uint64_t*)0x7fff001feec8 = v17742;

    // 0x1429e984e: mov qword ptr [rdi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t798;
    *(uint8_t*)0x7fff001fef2e = t799;
    *(uint8_t*)0x7fff001fef2d = t800;
    *(uint8_t*)0x7fff001fef2c = t801;
    *(uint8_t*)0x7fff001fef2b = t802;
    *(uint8_t*)0x7fff001fef2a = t803;
    *(uint8_t*)0x7fff001fef29 = t804;
    *(uint64_t*)0x7fff001fef28 = v17847;

    // 0x1429e9867: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17870;

    // 0x1429e9915: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v18089;

    // 0x1429e997a: mov qword ptr [rdx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18201;

    // 0x1429e99b8: mov qword ptr [rdx + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18266;

    // 0x1429e99e6: mov qword ptr [rdx + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18325;

    // 0x1429e9a10: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t805;
    *(uint8_t*)0x7fff001fef9e = t806;
    *(uint8_t*)0x7fff001fef9d = t807;
    *(uint8_t*)0x7fff001fef9c = t808;
    *(uint8_t*)0x7fff001fef9b = t809;
    *(uint8_t*)0x7fff001fef9a = t810;
    *(uint8_t*)0x7fff001fef99 = t811;
    *(uint64_t*)0x7fff001fef98 = v18360;

    // 0x1429e9a50: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18425;

    // 0x1429e9a81: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf2;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0xfd;
    *(uint8_t*)0x7fff001fefdb = 0x78;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v18490;

    // 0x1405d8e13: push rbp
    *(uint8_t*)0x7fff001fee37 = t812;
    *(uint8_t*)0x7fff001fee36 = t813;
    *(uint8_t*)0x7fff001fee35 = t814;
    *(uint8_t*)0x7fff001fee34 = t815;
    *(uint8_t*)0x7fff001fee33 = t816;
    *(uint8_t*)0x7fff001fee32 = t817;
    *(uint8_t*)0x7fff001fee31 = t818;
    *(uint64_t*)0x7fff001fee30 = v18583;

    // 0x1405d8e22: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x29;
    *(uint8_t*)0x7fff001fed2e = 0xf;
    *(uint8_t*)0x7fff001fed2d = 0x9f;
    *(uint8_t*)0x7fff001fed2c = 0x37;
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0xf7;
    *(uint8_t*)0x7fff001fed29 = 0x8;
    *(uint64_t*)0x7fff001fed28 = v18610;

    // 0x1405d8e2e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t819;
    *(uint8_t*)0x7fff001fed7e = t820;
    *(uint8_t*)0x7fff001fed7d = t821;
    *(uint8_t*)0x7fff001fed7c = t822;
    *(uint8_t*)0x7fff001fed7b = t823;
    *(uint8_t*)0x7fff001fed7a = t824;
    *(uint8_t*)0x7fff001fed79 = t825;
    *(uint64_t*)0x7fff001fed78 = v18623;

    // 0x1405d8e3a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t826;
    *(uint8_t*)0x7fff001fed36 = t827;
    *(uint8_t*)0x7fff001fed35 = t828;
    *(uint8_t*)0x7fff001fed34 = t829;
    *(uint8_t*)0x7fff001fed33 = t830;
    *(uint8_t*)0x7fff001fed32 = t831;
    *(uint8_t*)0x7fff001fed31 = t832;
    *(uint64_t*)0x7fff001fed30 = v18636;

    // 0x1405d8e46: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v18649;

    // 0x1405d8e55: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v18662;

    // 0x1405d8e6d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa402388cc38d5b9c;

    // 0x1405d8e76: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18694;

    // 0x1405d8ec3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t833;
    *(uint8_t*)0x7fff001fecee = t834;
    *(uint8_t*)0x7fff001feced = t835;
    *(uint8_t*)0x7fff001fecec = t836;
    *(uint8_t*)0x7fff001feceb = t837;
    *(uint8_t*)0x7fff001fecea = t838;
    *(uint8_t*)0x7fff001fece9 = t839;
    *(uint64_t*)0x7fff001fece8 = v18767;

    // 0x1405d8ed6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t840;
    *(uint8_t*)0x7fff001fece6 = t841;
    *(uint8_t*)0x7fff001fece5 = t842;
    *(uint8_t*)0x7fff001fece4 = t843;
    *(uint8_t*)0x7fff001fece3 = t844;
    *(uint8_t*)0x7fff001fece2 = t845;
    *(uint8_t*)0x7fff001fece1 = t846;
    *(uint64_t*)0x7fff001fece0 = v18784;

    // 0x1405d8ee5: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18797;

    // 0x1405d8ef4: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18810;

    // 0x1405d8f03: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v18823;

    // 0x1405d8f12: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18836;

    // 0x1405d8f21: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18849;

    // 0x1405d8f30: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t847;
    *(uint8_t*)0x7fff001fed56 = t848;
    *(uint8_t*)0x7fff001fed55 = t849;
    *(uint8_t*)0x7fff001fed54 = t850;
    *(uint8_t*)0x7fff001fed53 = t851;
    *(uint8_t*)0x7fff001fed52 = t852;
    *(uint8_t*)0x7fff001fed51 = t853;
    *(uint64_t*)0x7fff001fed50 = v18862;

    // 0x1405d8f3f: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18875;

    // 0x1405d8f4e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t854;
    *(uint8_t*)0x7fff001fec96 = t855;
    *(uint8_t*)0x7fff001fec95 = t856;
    *(uint8_t*)0x7fff001fec94 = t857;
    *(uint8_t*)0x7fff001fec93 = t858;
    *(uint8_t*)0x7fff001fec92 = t859;
    *(uint8_t*)0x7fff001fec91 = t860;
    *(uint64_t*)0x7fff001fec90 = v18888;

    // 0x1405d8f5d: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18901;

    // 0x1405d8f6c: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t861;
    *(uint8_t*)0x7fff001fec86 = t862;
    *(uint8_t*)0x7fff001fec85 = t863;
    *(uint8_t*)0x7fff001fec84 = t864;
    *(uint8_t*)0x7fff001fec83 = t865;
    *(uint8_t*)0x7fff001fec82 = t866;
    *(uint8_t*)0x7fff001fec81 = t867;
    *(uint64_t*)0x7fff001fec80 = v18914;

    // 0x1405d8f7b: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18927;

    // 0x1405d8f8a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t868;
    *(uint8_t*)0x7fff001fed4e = t869;
    *(uint8_t*)0x7fff001fed4d = t870;
    *(uint8_t*)0x7fff001fed4c = t871;
    *(uint8_t*)0x7fff001fed4b = t872;
    *(uint8_t*)0x7fff001fed4a = t873;
    *(uint8_t*)0x7fff001fed49 = t874;
    *(uint64_t*)0x7fff001fed48 = v18940;

    // 0x1405d8f99: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t875;
    *(uint8_t*)0x7fff001fec76 = t876;
    *(uint8_t*)0x7fff001fec75 = t877;
    *(uint8_t*)0x7fff001fec74 = t878;
    *(uint8_t*)0x7fff001fec73 = t879;
    *(uint8_t*)0x7fff001fec72 = t880;
    *(uint8_t*)0x7fff001fec71 = t881;
    *(uint64_t*)0x7fff001fec70 = v18953;

    // 0x1405d8fa8: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18966;

    // 0x1405d8fb7: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18979;

    // 0x1405d8fc6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18992;

    // 0x1405d8fcd: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint64_t*)0x7fff001ff3d8 = v18759;

    // 0x1405d900e: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v19064;

    // 0x1405d902f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v19102;

    // 0x1405d9050: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v19140;

    // 0x1405d90cb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v19261;

    // 0x1405d90d9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xf2;
    *(uint8_t*)0x7fff001fedd6 = 0xda;
    *(uint8_t*)0x7fff001fedd5 = 0x41;
    *(uint8_t*)0x7fff001fedd4 = 0xfd;
    *(uint8_t*)0x7fff001fedd3 = 0x78;
    *(uint8_t*)0x7fff001fedd2 = 0x56;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v18675;

    // 0x1405d90e0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x63;
    *(uint8_t*)0x7fff001fede6 = 0x24;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0x28;
    *(uint8_t*)0x7fff001fede3 = 0xa8;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0x26;
    *(uint64_t*)0x7fff001fede0 = v19293;

    // 0x1405d9102: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v19330;

    // 0x1405d9112: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v18274;

    // 0x1405d9191: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v19345;

    // 0x1405d921e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19652;

    // 0x1405d922a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19669;

    // 0x1405d9232: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v19684;

    // 0x1405d923a: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v19699;

    // 0x1405d9245: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v19714;

    // 0x1405d9254: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v19731;

    // 0x1405d925c: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v19746;

    // 0x1405d927b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v19775;

    // 0x1405d929a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xfc;
    *(uint64_t*)0x7fff001feda0 = v19807;

    // 0x1405d92db: cmp dx, 1
    *(bytes<0>*)<sym> = 0xffe;

    // 0x1405d92e5: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1405d92f7: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9344: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20067;

    // 0x1405d935a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xfc;
    *(uint64_t*)0x7fff001feda8 = v20090;

    // 0x1405d9374: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v20145;

    // 0x1405d9383: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v20166;

    // 0x1405d9392: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20181;

    // 0x1405d93a1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20196;

    // 0x1405d93b3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20211;

    // 0x1405d93c5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20226;

    // 0x1405d93d4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20241;

    // 0x1405d93ea: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20258;

    // 0x1405d940c: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1405d9412: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1405d9430: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20345;

    // 0x1405d943c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20385;

    // 0x1405d944e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20273;

    // 0x1405d946b: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9475: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d949d: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d94a8: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d94b9: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d94c5: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9538: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1405d9550: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x59f;

    // 0x1405d9562: mov dword ptr [rbp - 0x44], ebx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint8_t*)0x7fff001fedec = 0x3e;
    *(uint32_t*)0x7fff001fedec = 0xb3e;

    // 0x1405d9576: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20873;

    // 0x1405d95c2: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x7;
    *(uint32_t*)0x7fff001fede8 = 0x72a;

    // 0x1405d95cc: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v21017;

    // 0x1405d95d3: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0xfe75;

    // 0x1405d95db: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21050;

    // 0x1405d95ea: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v21072;

    // 0x1405d95fc: cmp word ptr [rbp - 0x68], cx
    *(bytes<0>*)<sym> = 0xf04e;

    // 0x1405d9616: cmp r12w, bx
    *(bytes<0>*)<sym> = 0xf500;

    // 0x1405d964d: cmp di, r8w
    *(bytes<0>*)<sym> = 0x664;

    // 0x1405d965b: cmp di, bx
    *(bytes<0>*)<sym> = 0xffb2;

    // 0x1405d9667: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21296;

    // 0x1405d9689: cmp word ptr [rbp - 0x18], ax
    *(bytes<0>*)<sym> = 0xfcea;

    // 0x1405d9718: mov dword ptr [rbp - 0x70], r9d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0xb;
    *(uint32_t*)0x7fff001fedc0 = 0xb85;

    // 0x1405d9731: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0xd89;

    // 0x1405d9748: cmp r8w, di
    *(bytes<0>*)<sym> = 0x277;

    // 0x1405d9753: cmp bx, di
    *(bytes<0>*)<sym> = 0x6f0;

    // 0x1405d975a: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x6f0;

    // 0x1405d978f: cmp word ptr [rbp - 0x30], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d97ba: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d97c3: cmp dx, bx
    *(bytes<0>*)<sym> = 0x280;

    // 0x1405d9828: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x93c;

    // 0x1405d9854: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0xb93;

    // 0x1405d9862: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xfffffb93;

    // 0x1405d98b0: cmp di, dx
    *(bytes<0>*)<sym> = 0x37e;

    // 0x1405d98d5: cmp ax, si
    *(bytes<0>*)<sym> = 0xfd02;

    // 0x1405d98dd: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9913: add ecx, eax
    *(bytes<0>*)<sym> = t882;

    // 0x1405d993b: cmp rax, rdx
    *(bytes<0>*)<sym> = t883;

    // 0x1405d9942: cmp rsi, rdx
    *(bytes<0>*)<sym> = t884;

    // 0x1405d9945: adc edi, ecx
    *(bytes<0>*)<sym> = t885;

    // 0x1405d999a: cmp r15, rcx
    *(bytes<0>*)<sym> = v22534;

    // 0x1405d99ef: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x9;
    *(uint8_t*)0x7fff001fed12 = 0x6f;
    *(uint8_t*)0x7fff001fed11 = 0xe7;
    *(uint64_t*)0x7fff001fed10 = v22630;

    // 0x1405d9a1e: cmp bl, r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1405d9a28: cmp bl, dil
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1405d9a76: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9a82: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9a96: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9a9f: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d9b1f: cmp di, 1
    *(bytes<0>*)<sym> = 0x700;

    // 0x1405d9b38: cmp dx, 1
    *(bytes<0>*)<sym> = 0x7fe;

    // 0x1405d9b4e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x9;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0xe7;
    *(uint64_t*)0x7fff001fed88 = v23184;

    // 0x1405d9b8e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t886;
    *(uint8_t*)0x7fff001fed26 = t887;
    *(uint8_t*)0x7fff001fed25 = t888;
    *(uint8_t*)0x7fff001fed24 = t889;
    *(uint8_t*)0x7fff001fed23 = t890;
    *(uint8_t*)0x7fff001fed22 = t891;
    *(uint8_t*)0x7fff001fed21 = t892;
    *(uint64_t*)0x7fff001fed20 = v23245;

    // 0x1405d9b95: and edx, 1
    *(bytes<0>*)<sym> = t893;

    // 0x1405d9b98: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t894;
    *(uint8_t*)0x7fff001fee1e = t895;
    *(uint8_t*)0x7fff001fee1d = t896;
    *(uint8_t*)0x7fff001fee1c = t897;
    *(uint8_t*)0x7fff001fee1b = t898;
    *(uint8_t*)0x7fff001fee1a = t899;
    *(uint8_t*)0x7fff001fee19 = t900;
    *(uint64_t*)0x7fff001fee18 = v23261;

    // 0x1405d9ba2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t901;
    *(uint8_t*)0x7fff001fee06 = t902;
    *(uint8_t*)0x7fff001fee05 = t903;
    *(uint8_t*)0x7fff001fee04 = t904;
    *(uint8_t*)0x7fff001fee03 = t905;
    *(uint8_t*)0x7fff001fee02 = t906;
    *(uint8_t*)0x7fff001fee01 = t907;
    *(uint64_t*)0x7fff001fee00 = v23281;

    // 0x1405d9c50: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xb8;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0xf2;
    *(uint8_t*)0x7fff001fed84 = 0xdc;
    *(uint8_t*)0x7fff001fed83 = 0xe5;
    *(uint8_t*)0x7fff001fed82 = 0xc0;
    *(uint8_t*)0x7fff001fed81 = 0xad;
    *(uint64_t*)0x7fff001fed80 = v23490;

    // 0x1405d9c79: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23541;

    // 0x1405d9cc0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23628;

    // 0x1405d9cf1: mov dword ptr [rsi + rax], r12d
    *(uint8_t*)0x7fff001fec43 = 0x9;
    *(uint8_t*)0x7fff001fec42 = 0x6f;
    *(uint8_t*)0x7fff001fec41 = 0xe7;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x96fe701;

    // 0x1405d9d0d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x982c6ec8678a5f4;

    // 0x1405d9d18: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23748;
```
