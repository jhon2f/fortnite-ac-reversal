# Devirtualized pseudocode — chain driver_14043187a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043187a` |
| seed | `0xd9317888c5caa053` |
| insns_emulated | `4000` |
| expected_insns | `1924` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25584` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1811 |
| raw mem_writes | 5696 |
| stmts after lifting | 3633 |
| constant-only writes before fold | 2076 |
| constant-only writes after fold  | 2076 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 1312 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x41cd1ea19bd9d81b
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25586
```

## CSE common sub-expressions

```
    t1 = (v2942 & v2846)
    t2 = (v2846 >> 0x29)
    t3 = (v7220 >> 0x2)
    t4 = zext<?>(v7229)
    t5 = (v7212 * v7230)
    t6 = zext<?>(v7247)
    t7 = zext<?>(v7292)
    t8 = zext<?>(v7295)
    t9 = zext<?>(v7328)
   t10 = zext<?>(v7333)
   t11 = zext<?>(v7341)
   t12 = zext<?>(v7353)
   t13 = zext<?>(v7361)
   t14 = zext<?>(v7370)
   t15 = zext<?>(v7379)
   t16 = zext<?>(v7388)
   t17 = zext<?>(v7391)
   t18 = zext<?>(v7402)
   t19 = zext<?>(v7410)
   t20 = concat(extract<63:16>(v7326), (extract<15:0>(v7295) + zext<?>(v7420)))
   t21 = zext<?>(v7478)
   t22 = zext<?>(v7497)
   t23 = zext<?>(v7500)
   t24 = concat(0x0, (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0))
   t25 = concat(extract<63:16>(v7326), ((extract<15:0>(v7295) + zext<?>(v7420)) + zext<?>(v7534)))
   t26 = zext<?>(v7548)
   t27 = zext<?>(v7551)
   t28 = zext<?>(v7560)
   t29 = (v7937 ^ v7933)
   t30 = (v7939 * v7933)
   t31 = (v7950 >> 0x3c)
   t32 = (v7959 >> 0x20)
   t33 = (v7961 >> (zext<64>(extract<7:0>(v7952)) & 0x3f))
   t34 = (v7977 ^ v7975)
   t35 = (v7979 * v7975)
   t36 = (v7990 >> 0x3c)
   t37 = (v7999 >> 0x20)
   t38 = (v8001 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
   t39 = (v7968 ^ v7946)
   t40 = (v8015 * v7933)
   t41 = (v8008 ^ v7986)
   t42 = (v8026 * v7975)
   t43 = (v8039 ^ v8037)
   t44 = (v8041 * v8037)
   t45 = (v8052 >> 0x3c)
   t46 = (v8061 >> 0x20)
   t47 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
   t48 = (v8070 ^ v8048)
   t49 = (v8077 * v8037)
   t50 = (v8084 ^ v8022)
   t51 = (v8097 ^ v8095)
   t52 = (v8099 * v8095)
   t53 = (v8110 >> 0x3c)
   t54 = (v8119 >> 0x20)
   t55 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
   t56 = (v8135 ^ v8088)
   t57 = (v8128 ^ v8106)
   t58 = (v8144 * v8095)
   t59 = (v8151 ^ v8022)
   t60 = (v8162 ^ v8155)
   t61 = (v8033 ^ v8022)
   t62 = (v8189 + v8171)
   t63 = (v8164 | v8137)
   t64 = concat(0x0, ((v8211 == 1) ? 0x1 : 0x0))
   t65 = (v8217 ^ v8215)
   t66 = (v8219 * v8215)
   t67 = (v8230 >> 0x3c)
   t68 = (v8239 >> 0x20)
   t69 = (v8241 >> (zext<64>(extract<7:0>(v8232)) & 0x3f))
   t70 = (v8248 ^ v8226)
   t71 = (v8255 * v8215)
   t72 = (v8262 ^ v8022)
   t73 = concat(0x0, ((v8281 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v8287)
   t75 = (v8191 * v8288)
   t76 = (v8310 - v8306)
   t77 = (v8617 - v8366)
   t78 = (v8800 - v8798)
   t79 = (v8774 - v8366)
   t80 = (v8838 + v8830)
   t81 = -(v8798)
   t82 = (v8881 + v8873)
   t83 = (v7935 ^ v8891)
   t84 = (v8895 * v8891)
   t85 = (v8906 >> 0x3c)
   t86 = (v8915 >> 0x20)
   t87 = (v8917 >> (zext<64>(extract<7:0>(v8908)) & 0x3f))
   t88 = (v8933 ^ v8931)
   t89 = (v8937 * v8931)
   t90 = (v8948 >> 0x3c)
   t91 = (v8957 >> 0x20)
   t92 = (v8959 >> (zext<64>(extract<7:0>(v8950)) & 0x3f))
   t93 = (v8924 ^ v8902)
   t94 = (v8973 * v8891)
   t95 = (v8966 ^ v8944)
   t96 = (v8984 * v8931)
   t97 = (v8991 ^ v8980)
   t98 = (v9002 ^ v8995)
   t99 = (v9015 ^ v9011)
  t100 = (v9017 * v9011)
  t101 = (v9028 >> 0x3c)
  t102 = (v9037 >> 0x20)
  t103 = (v9039 >> (zext<64>(extract<7:0>(v9030)) & 0x3f))
  t104 = (v9046 ^ v9024)
  t105 = (v9053 * v9011)
  t106 = (v9060 ^ v8980)
  t107 = (v9071 ^ v9064)
  t108 = (v9073 | v9004)
  t109 = concat(extract<63:8>(v9004), ((v9113 == 1) ? 0x1 : 0x0))
  t110 = (v9131 ^ v9129)
  t111 = (v9135 * v9129)
  t112 = (v9146 >> 0x3c)
  t113 = (v9155 >> 0x20)
  t114 = (v9157 >> (zext<64>(extract<7:0>(v9148)) & 0x3f))
  t115 = concat(extract<63:8>(v9004), 0x0)
  t116 = (v9164 ^ v9142)
  t117 = (v9187 * v9129)
  t118 = (v9194 ^ v8980)
  t119 = zext<?>(v9243)
  t120 = concat(0x0, ((v9220 == 1) ? 0x1 : 0x0))
  t121 = (v9259 ^ v9257)
  t122 = (v9261 * v9257)
  t123 = (v9272 >> 0x3c)
  t124 = (v9281 >> 0x20)
  t125 = (v9283 >> (zext<64>(extract<7:0>(v9274)) & 0x3f))
  t126 = (v9290 ^ v9268)
  t127 = (v9317 * v9257)
  t128 = (v9324 ^ v8980)
  t129 = (v9346 - v8366)
  t130 = (v9390 + v9382)
  t131 = (v8366 + v4968)
  t132 = (v9432 + v9424)
  t133 = (v9549 * v8288)
  t134 = (v9551 - v9553)
  t135 = (v9507 - v9557)
  t136 = zext<?>(v9636)
  t137 = zext<?>(v9639)
  t138 = zext<?>(v9649)
  t139 = zext<?>(v9652)
  t140 = zext<?>(v9660)
  t141 = zext<?>(v9669)
  t142 = zext<?>(v9678)
  t143 = zext<?>(v9686)
  t144 = zext<?>(v9695)
  t145 = zext<?>(v9704)
  t146 = zext<?>(v9713)
  t147 = (v9721 >> 0x19)
  t148 = zext<?>(v9730)
  t149 = zext<?>(v9733)
  t150 = (v9741 >> 0x18)
  t151 = zext<?>(v9750)
  t152 = concat(0x0, (((~(v9767) & ~(v9771)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v9796)
  t154 = zext<?>(v9807)
  t155 = zext<?>(v9816)
  t156 = (v9817 << 0x19)
  t157 = (v9714 | v9827)
  t158 = zext<?>(v9841)
  t159 = zext<?>(v9849)
  t160 = (v9857 >> 0x32)
  t161 = (v9866 >> 0x31)
  t162 = zext<?>(v9875)
  t163 = zext<?>(v9883)
  t164 = zext<?>(v9891)
  t165 = concat(0x0, ((v9912 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v9916)
  t167 = concat(0x0, (((~(v9933) & ~(v9937)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v9958)
  t169 = zext<?>(v9966)
  t170 = concat(extract<63:16>(v9859), (extract<15:0>(v9859) + zext<?>(v9977)))
  t171 = zext<?>(v9991)
  t172 = (v10000 & v9834)
  t173 = zext<?>(v10009)
  t174 = (v10010 << 0x32)
  t175 = (v10002 | v10018)
  t176 = (v10032 * v10025)
  t177 = (v10038 - v9585)
  t178 = (v10034 - v9585)
  t179 = (v10127 * v10129)
  t180 = (v10131 - v10135)
  t181 = (v10145 * v10137)
  t182 = (v10147 + v10135)
  t183 = (v10129 - v10151)
  t184 = (v10137 - v10147)
  t185 = (v10213 - v10135)
  t186 = (v10215 - v10147)
  t187 = (v10386 * v10025)
  t188 = (v10025 - v9634)
  t189 = (v10388 - v9634)
  t190 = zext<?>(v10457)
  t191 = zext<?>(v10465)
  t192 = zext<?>(v10489)
  t193 = (v10522 >> 0x15)
  t194 = zext<?>(v10531)
  t195 = zext<?>(v10534)
  t196 = concat(0x0, (((~(v10551) & ~(v10555)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((~(v10568) & ~(v10572)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v10583)
  t199 = zext<?>(v10594)
  t200 = zext<?>(v10603)
  t201 = (v10604 << 0x15)
  t202 = zext<?>(v10630)
  t203 = zext<?>(v10638)
  t204 = (v10669 >> 0x2a)
  t205 = zext<?>(v10678)
  t206 = zext<?>(v10681)
  t207 = concat(0x0, (((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v10713)
  t209 = concat(0x0, ((v10734 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v10738)
  t211 = zext<?>(v10741)
  t212 = zext<?>(v10749)
  t213 = concat(0x0, (((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v10774)
  t215 = zext<?>(v10777)
  t216 = zext<?>(v10786)
  t217 = concat(0x0, ((v10807 == 1) ? 0x1 : 0x0))
  t218 = (v10621 & v10811)
  t219 = zext<?>(v10820)
  t220 = zext<?>(v10823)
  t221 = zext<?>(v10831)
  t222 = zext<?>(v10839)
  t223 = zext<?>(v10852)
  t224 = zext<?>(v10860)
  t225 = zext<?>(v10869)
  t226 = zext<?>(v10878)
  t227 = (v10870 << 0x2a)
  t228 = (v10813 | v10886)
  t229 = (v10455 >> 0x3f)
  t230 = zext<?>(v10916)
  t231 = concat(extract<63:8>(v10917), extract<7:0>(v10909))
  t232 = concat(extract<63:8>(v10926), (extract<7:0>(v10926) ^ extract<7:0>(v10909)))
  t233 = concat(0x0, (((~(v10942) & ~(v10946)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v10734 == 1) ? 0x1 : 0x0) & v10710))
  t235 = concat(0x0, ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710)))
  t236 = zext<?>(v10964)
  t237 = concat(extract<63:8>(v10917), ((v10978 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v10917), (((v10978 == 1) ? 0x1 : 0x0) & ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710))))
  t239 = concat(extract<63:8>(v10917), ((((v10978 == 1) ? 0x1 : 0x0) & ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710))) | (((~(v10942) & ~(v10946)) == 1) ? 0x1 : 0x0)))
  t240 = concat(extract<63:8>(v10917), (((((v10978 == 1) ? 0x1 : 0x0) & ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710))) | (((~(v10942) & ~(v10946)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10926) ^ extract<7:0>(v10909))))
  t241 = concat(0x0, (((~(v11005) & ~(v11009)) == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v10807 == 1) ? 0x1 : 0x0) & v10580))
  t243 = concat(0x0, ((((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0) | (((v10807 == 1) ? 0x1 : 0x0) & v10580)))
  t244 = zext<?>(v11027)
  t245 = zext<?>(v11036)
  t246 = concat(extract<63:8>(v11037), ((v11050 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v11037), (((v11050 == 1) ? 0x1 : 0x0) & ((((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0) | (((v10807 == 1) ? 0x1 : 0x0) & v10580))))
  t248 = concat(extract<63:8>(v11037), ((((v11050 == 1) ? 0x1 : 0x0) & ((((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0) | (((v10807 == 1) ? 0x1 : 0x0) & v10580))) | (((~(v11005) & ~(v11009)) == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v11037), (((((v11050 == 1) ? 0x1 : 0x0) & ((((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0) | (((v10807 == 1) ? 0x1 : 0x0) & v10580))) | (((~(v11005) & ~(v11009)) == 1) ? 0x1 : 0x0)) ^ (((((v10978 == 1) ? 0x1 : 0x0) & ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710))) | (((~(v10942) & ~(v10946)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10926) ^ extract<7:0>(v10909)))))
  t250 = zext<?>(v11076)
  t251 = (v11077 << 0x3f)
  t252 = ((extract<0:0>((v10893 >> 0x3f)) == 0) ? v10893 : (v10893 & (v10893 - 0x8000000000000000)))
  t253 = (v11087 | v11079)
  t254 = (v11153 - v11089)
  t255 = (v11155 * v11135)
  t256 = (v11163 + v11089)
  t257 = concat(extract<63:8>(v11308), 0x0)
  t258 = zext<?>(v11714)
  t259 = zext<?>(v11802)
  t260 = (v11717 + v11762)
  t261 = (v11803 + v11803)
  t262 = (v11834 - v11842)
  t263 = zext<?>(v11858)
  t264 = zext<?>(v11861)
  t265 = zext<?>(v11869)
  t266 = (v11850 - v11870)
  t267 = (v11878 + 0xed0cf05)
  t268 = (v11886 & v11894)
  t269 = (v11911 * v11903)
  t270 = (v12128 - v12121)
  t271 = (v12138 + v12130)
  t272 = (v12140 * v12158)
  t273 = (v12150 + v12160)
  t274 = (v12192 - v12185)
  t275 = (v12202 + v12194)
  t276 = (v12204 * v12158)
  t277 = (v12218 + v12212)
  t278 = (v12249 * v12245)
  t279 = (v12257 * v12265)
  t280 = (v12247 - v12281)
  t281 = (v12291 + v12281)
  t282 = (v12295 * v12245)
  t283 = (v12279 - v12271)
  t284 = (v12303 - v12271)
  t285 = (v12347 - v12271)
  t286 = (v12399 - v12271)
  t287 = (v12496 + v12498)
  t288 = (v12502 - v12500)
  t289 = (v12532 - v12516)
  t290 = (v12556 - v12548)
  t291 = (v12570 - v12542)
  t292 = (v12598 + v12596)
  t293 = (v12608 - v12542)
  t294 = (v12646 + v12638)
  t295 = (v12672 + v12664)
  t296 = (v12802 * v12265)
  t297 = (v12816 + v12812)
  t298 = (v12830 + v12798)
  t299 = (v12852 + v12844)
  t300 = (v12810 * v12798)
  t301 = (v12798 + v12870)
  t302 = (v12898 + v12890)
  t303 = (v12920 + v12912)
  t304 = (v12866 + v2831)
  t305 = (v12990 + v12982)
  t306 = (v12992 + v9446)
  t307 = (v13174 * v13172)
  t308 = (v13180 >> 0x20)
  t309 = (v13189 >> 0x3c)
  t310 = (v13182 >> (zext<64>(extract<7:0>(v13191)) & 0x3f))
  t311 = (v13198 ^ v13176)
  t312 = (v13207 * v13172)
  t313 = (v13214 ^ v13168)
  t314 = (v13170 << 0x30)
  t315 = (v13225 | v13064)
  t316 = (v13239 * v13218)
  t317 = -(v13241)
  t318 = (v13257 * v13218)
  t319 = (v13263 ^ v13168)
  t320 = (v13265 ^ v13259)
  t321 = (v13279 * v13218)
  t322 = (v13285 - v13281)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2846)
  t408 = extract<55:48>(v2846)
  t409 = extract<47:40>(v2846)
  t410 = extract<39:32>(v2846)
  t411 = extract<31:24>(v2846)
  t412 = extract<23:16>(v2846)
  t413 = extract<15:8>(v2846)
  t414 = extract<63:56>(v4981)
  t415 = extract<55:48>(v4981)
  t416 = extract<47:40>(v4981)
  t417 = extract<39:32>(v4981)
  t418 = extract<31:24>(v4981)
  t419 = extract<23:16>(v4981)
  t420 = extract<15:8>(v4981)
  t421 = extract<63:56>(v4994)
  t422 = extract<55:48>(v4994)
  t423 = extract<47:40>(v4994)
  t424 = extract<39:32>(v4994)
  t425 = extract<31:24>(v4994)
  t426 = extract<23:16>(v4994)
  t427 = extract<15:8>(v4994)
  t428 = extract<63:56>(v5007)
  t429 = extract<55:48>(v5007)
  t430 = extract<47:40>(v5007)
  t431 = extract<39:32>(v5007)
  t432 = extract<31:24>(v5007)
  t433 = extract<23:16>(v5007)
  t434 = extract<15:8>(v5007)
  t435 = extract<63:56>(v5020)
  t436 = extract<55:48>(v5020)
  t437 = extract<47:40>(v5020)
  t438 = extract<39:32>(v5020)
  t439 = extract<31:24>(v5020)
  t440 = extract<23:16>(v5020)
  t441 = extract<15:8>(v5020)
  t442 = extract<63:56>(v5046)
  t443 = extract<55:48>(v5046)
  t444 = extract<47:40>(v5046)
  t445 = extract<39:32>(v5046)
  t446 = extract<31:24>(v5046)
  t447 = extract<23:16>(v5046)
  t448 = extract<15:8>(v5046)
  t449 = extract<63:56>(v5059)
  t450 = extract<55:48>(v5059)
  t451 = extract<47:40>(v5059)
  t452 = extract<39:32>(v5059)
  t453 = extract<31:24>(v5059)
  t454 = extract<23:16>(v5059)
  t455 = extract<15:8>(v5059)
  t456 = extract<63:56>(v5072)
  t457 = extract<55:48>(v5072)
  t458 = extract<47:40>(v5072)
  t459 = extract<39:32>(v5072)
  t460 = extract<31:24>(v5072)
  t461 = extract<23:16>(v5072)
  t462 = extract<15:8>(v5072)
  t463 = extract<63:56>(v5085)
  t464 = extract<55:48>(v5085)
  t465 = extract<47:40>(v5085)
  t466 = extract<39:32>(v5085)
  t467 = extract<31:24>(v5085)
  t468 = extract<23:16>(v5085)
  t469 = extract<15:8>(v5085)
  t470 = extract<63:56>(v5098)
  t471 = extract<55:48>(v5098)
  t472 = extract<47:40>(v5098)
  t473 = extract<39:32>(v5098)
  t474 = extract<31:24>(v5098)
  t475 = extract<23:16>(v5098)
  t476 = extract<15:8>(v5098)
  t477 = extract<31:0>(v7222)
  t478 = extract<31:0>(v7232)
  t479 = extract<63:56>(v7232)
  t480 = extract<55:48>(v7232)
  t481 = extract<47:40>(v7232)
  t482 = extract<39:32>(v7232)
  t483 = extract<31:24>(v7232)
  t484 = extract<23:16>(v7232)
  t485 = extract<15:8>(v7232)
  t486 = extract<31:0>(v7250)
  t487 = (v7292 >> 0x12)
  t488 = (v7328 & 0x3ffff)
  t489 = (v7247 & 0x3ffff)
  t490 = (v7247 & 0xc6c7)
  t491 = (v7353 + v7353)
  t492 = (0xc6c7 + v7247)
  t493 = -(v7361)
  t494 = extract<31:0>((v7275 + v7380))
  t495 = (v7388 + 0xc6c7)
  t496 = (v7370 & 0x3ffff)
  t497 = (v7341 - v7333)
  t498 = (v7391 & 0x3ffff)
  t499 = extract<63:56>(v7479)
  t500 = extract<55:48>(v7479)
  t501 = extract<47:40>(v7479)
  t502 = extract<39:32>(v7479)
  t503 = extract<31:24>(v7478)
  t504 = extract<23:16>(v7478)
  t505 = extract<15:8>(v7478)
  t506 = extract<31:0>(v7452)
  t507 = (v7497 & 0x1d50)
  t508 = (v7478 - v7410)
  t509 = (v7410 - v7402)
  t510 = extract<31:0>((v7523 + (v7501 * 0x2)))
  t511 = (extract<31:0>(v7540) - v7548)
  t512 = (v7551 << 0x12)
  t513 = extract<63:56>(v7561)
  t514 = extract<55:48>(v7561)
  t515 = extract<47:40>(v7561)
  t516 = extract<39:32>(v7561)
  t517 = extract<31:24>(v7560)
  t518 = extract<23:16>(v7560)
  t519 = extract<15:8>(v7560)
  t520 = extract<63:56>(v8171)
  t521 = extract<55:48>(v8171)
  t522 = extract<47:40>(v8171)
  t523 = extract<39:32>(v8171)
  t524 = extract<31:24>(v8171)
  t525 = extract<23:16>(v8171)
  t526 = extract<15:8>(v8171)
  t527 = (v8266 - v8273)
  t528 = (extract<31:0>(v8285) & extract<31:0>(v8213))
  t529 = extract<63:56>(v8288)
  t530 = extract<55:48>(v8288)
  t531 = extract<47:40>(v8288)
  t532 = extract<39:32>(v8288)
  t533 = extract<31:24>(v8287)
  t534 = extract<23:16>(v8287)
  t535 = extract<15:8>(v8287)
  t536 = (v9198 - v9205)
  t537 = extract<31:0>((0x75400000 + (v9241 + v9239)))
  t538 = extract<31:24>((0x75400000 + (v9241 + v9239)))
  t539 = extract<23:16>((0x75400000 + (v9241 + v9239)))
  t540 = extract<15:8>((0x75400000 + (v9241 + v9239)))
  t541 = extract<63:56>(v9328)
  t542 = extract<55:48>(v9328)
  t543 = extract<47:40>(v9328)
  t544 = extract<39:32>(v9328)
  t545 = extract<31:24>(v9328)
  t546 = extract<23:16>(v9328)
  t547 = extract<15:8>(v9328)
  t548 = extract<63:56>(v9446)
  t549 = extract<55:48>(v9446)
  t550 = extract<47:40>(v9446)
  t551 = extract<39:32>(v9446)
  t552 = extract<31:24>(v9446)
  t553 = extract<23:16>(v9446)
  t554 = extract<15:8>(v9446)
  t555 = extract<31:0>(v9634)
  t556 = (v9636 & 0x1ffffff)
  t557 = (v9649 & 0xe4b37a)
  t558 = (v9652 + v9652)
  t559 = (0xe4b37a + extract<31:0>(v9634))
  t560 = (v9669 & 0x1ffffff)
  t561 = -(v9660)
  t562 = (v9686 + extract<31:0>(v9634))
  t563 = (v9695 + 0xe4b37a)
  t564 = (v9704 & 0x1ffffff)
  t565 = extract<31:0>(v9723)
  t566 = (v9730 & 0x1ffffff)
  t567 = (extract<31:0>(v9743) & 0xa8519c)
  t568 = (v9713 - v9678)
  t569 = (v9678 - v9639)
  t570 = ((extract<31:0>(v9723) + 0x15428ce) + zext<?>(v9790))
  t571 = (v9796 - v9750)
  t572 = (v9807 - extract<31:0>(v9773))
  t573 = (v9816 & 0x1ffffff)
  t574 = (v9796 & 0x1ffffff)
  t575 = (extract<31:0>(v9868) & 0x28a1)
  t576 = (v9750 | extract<31:0>(v9773))
  t577 = -(v9883)
  t578 = (v9891 & 0x1ffffff)
  t579 = (extract<31:0>(v9914) & extract<31:0>(v9773))
  t580 = (v9841 - v9849)
  t581 = (extract<31:0>(v9939) | v9916)
  t582 = (v9958 + v9875)
  t583 = (v9849 - v9733)
  t584 = (extract<31:0>(v9983) - v9966)
  t585 = (v9991 + 0x3450)
  t586 = extract<63:56>(v10108)
  t587 = extract<55:48>(v10108)
  t588 = extract<47:40>(v10108)
  t589 = extract<39:32>(v10108)
  t590 = extract<31:24>(v10108)
  t591 = extract<23:16>(v10108)
  t592 = extract<15:8>(v10108)
  t593 = extract<63:56>(v10367)
  t594 = extract<55:48>(v10367)
  t595 = extract<47:40>(v10367)
  t596 = extract<39:32>(v10367)
  t597 = extract<31:24>(v10367)
  t598 = extract<23:16>(v10367)
  t599 = extract<15:8>(v10367)
  t600 = extract<63:56>(v10432)
  t601 = extract<55:48>(v10432)
  t602 = extract<47:40>(v10432)
  t603 = extract<39:32>(v10432)
  t604 = extract<31:24>(v10432)
  t605 = extract<23:16>(v10432)
  t606 = extract<15:8>(v10432)
  t607 = extract<31:0>(v10455)
  t608 = (v10465 & 0x1fffff)
  t609 = extract<31:0>(v10524)
  t610 = -(v10489)
  t611 = extract<31:0>(v10574)
  t612 = (v10531 + extract<31:0>(v10557))
  t613 = (v10583 - v10534)
  t614 = (v10594 - extract<31:0>(v10574))
  t615 = (v10583 & 0x1fffff)
  t616 = (v10603 & 0x1fffff)
  t617 = extract<31:0>(v10671)
  t618 = -(v10630)
  t619 = extract<31:0>(v10557)
  t620 = (extract<31:0>(v10524) + extract<31:0>(v10557))
  t621 = (v10713 & 0x1fffff)
  t622 = extract<31:0>(v10736)
  t623 = (v10738 & extract<31:0>(v10557))
  t624 = (v10741 | extract<31:0>(v10704))
  t625 = (v10638 - v10630)
  t626 = (v10534 + v10774)
  t627 = -(v10777)
  t628 = (v10786 & 0x1fffff)
  t629 = extract<31:0>(v10809)
  t630 = (v10820 & v10774)
  t631 = (v10823 | extract<31:0>(v10772))
  t632 = (v10678 + v10749)
  t633 = (v10839 & 0x1fffff)
  t634 = (v10839 - v10681)
  t635 = (v10860 - v10831)
  t636 = (0x1fffff & v10869)
  t637 = extract<31:0>(v10909)
  t638 = -(v10852)
  t639 = (v10749 + extract<31:0>(v10671))
  t640 = (v10964 & 0x1fffff)
  t641 = (v10878 - v10852)
  t642 = (v10831 + v10681)
  t643 = -(v11027)
  t644 = (v11036 & 0x1fffff)
  t645 = (((((v11050 == 1) ? 0x1 : 0x0) & ((((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0) | (((v10807 == 1) ? 0x1 : 0x0) & v10580))) | (((~(v11005) & ~(v11009)) == 1) ? 0x1 : 0x0)) ^ (((((v10978 == 1) ? 0x1 : 0x0) & ((((~(v10698) & ~(v10702)) == 1) ? 0x1 : 0x0) | (((v10734 == 1) ? 0x1 : 0x0) & v10710))) | (((~(v10942) & ~(v10946)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10926) ^ extract<7:0>(v10909))))
  t646 = zext<?>(v11075)
  t647 = extract<63:56>(v11135)
  t648 = extract<55:48>(v11135)
  t649 = extract<47:40>(v11135)
  t650 = extract<39:32>(v11135)
  t651 = extract<63:56>(v11269)
  t652 = extract<55:48>(v11269)
  t653 = extract<47:40>(v11269)
  t654 = extract<39:32>(v11269)
  t655 = extract<31:24>(v11269)
  t656 = extract<23:16>(v11269)
  t657 = extract<15:8>(v11269)
  t658 = extract<63:56>(v11282)
  t659 = extract<55:48>(v11282)
  t660 = extract<47:40>(v11282)
  t661 = extract<39:32>(v11282)
  t662 = extract<31:24>(v11282)
  t663 = extract<23:16>(v11282)
  t664 = extract<15:8>(v11282)
  t665 = extract<63:56>(v11295)
  t666 = extract<55:48>(v11295)
  t667 = extract<47:40>(v11295)
  t668 = extract<39:32>(v11295)
  t669 = extract<31:24>(v11295)
  t670 = extract<23:16>(v11295)
  t671 = extract<15:8>(v11295)
  t672 = extract<63:56>(v11308)
  t673 = extract<55:48>(v11308)
  t674 = extract<47:40>(v11308)
  t675 = extract<39:32>(v11308)
  t676 = extract<31:24>(v11308)
  t677 = extract<23:16>(v11308)
  t678 = extract<15:8>(v11308)
  t679 = extract<63:56>(v11167)
  t680 = extract<55:48>(v11167)
  t681 = extract<47:40>(v11167)
  t682 = extract<39:32>(v11167)
  t683 = extract<31:24>(v11167)
  t684 = extract<23:16>(v11167)
  t685 = extract<15:8>(v11167)
  t686 = extract<31:0>(v11712)
  t687 = (0x3f563500 & extract<31:0>(v11712))
  t688 = extract<31:0>(v11850)
  t689 = (v11858 & 0xed0cf05)
  t690 = (v11861 + v11861)
  t691 = extract<63:56>(v12164)
  t692 = extract<55:48>(v12164)
  t693 = extract<47:40>(v12164)
  t694 = extract<39:32>(v12164)
  t695 = extract<31:24>(v12164)
  t696 = extract<23:16>(v12164)
  t697 = extract<15:8>(v12164)
  t698 = extract<63:56>(v12226)
  t699 = extract<55:48>(v12226)
  t700 = extract<47:40>(v12226)
  t701 = extract<39:32>(v12226)
  t702 = extract<31:24>(v12226)
  t703 = extract<23:16>(v12226)
  t704 = extract<15:8>(v12226)
  t705 = extract<63:56>(v12477)
  t706 = extract<55:48>(v12477)
  t707 = extract<47:40>(v12477)
  t708 = extract<39:32>(v12477)
  t709 = extract<31:24>(v12477)
  t710 = extract<23:16>(v12477)
  t711 = extract<15:8>(v12477)
  t712 = extract<63:56>(v12688)
  t713 = extract<55:48>(v12688)
  t714 = extract<47:40>(v12688)
  t715 = extract<39:32>(v12688)
  t716 = extract<31:24>(v12688)
  t717 = extract<23:16>(v12688)
  t718 = extract<15:8>(v12688)
  t719 = extract<63:56>(v13046)
  t720 = extract<55:48>(v13046)
  t721 = extract<47:40>(v13046)
  t722 = extract<39:32>(v13046)
  t723 = extract<31:24>(v13046)
  t724 = extract<23:16>(v13046)
  t725 = extract<15:8>(v13046)
  t726 = extract<63:56>(v13054)
  t727 = extract<55:48>(v13054)
  t728 = extract<47:40>(v13054)
  t729 = extract<39:32>(v13054)
  t730 = extract<31:24>(v13054)
  t731 = extract<23:16>(v13054)
  t732 = extract<15:8>(v13054)
  t733 = extract<63:56>(v13086)
  t734 = extract<55:48>(v13086)
  t735 = extract<47:40>(v13086)
  t736 = extract<39:32>(v13086)
  t737 = extract<31:24>(v13086)
  t738 = extract<23:16>(v13086)
  t739 = extract<15:8>(v13086)
  t740 = extract<63:56>(v13084)
  t741 = extract<55:48>(v13084)
  t742 = extract<47:40>(v13084)
  t743 = extract<39:32>(v13084)
  t744 = extract<31:24>(v13084)
  t745 = extract<23:16>(v13084)
  t746 = extract<15:8>(v13084)
  t747 = extract<7:0>(v13232)
  t748 = (0x2 * extract<7:0>(v13232))
  t749 = (0x3 * extract<7:0>(v13232))
  t750 = (0x4 * extract<7:0>(v13232))
  t751 = (0x5 * extract<7:0>(v13232))
  t752 = (0x6 * extract<7:0>(v13232))
  t753 = (0x7 * extract<7:0>(v13232))
  t754 = (0x8 * extract<7:0>(v13232))
  t755 = (0x9 * extract<7:0>(v13232))
  t756 = (0xa * extract<7:0>(v13232))
  t757 = (0xb * extract<7:0>(v13232))
  t758 = (0xc * extract<7:0>(v13232))
  t759 = (0xd * extract<7:0>(v13232))
  t760 = (0xe * extract<7:0>(v13232))
  t761 = (0xf * extract<7:0>(v13232))
  t762 = (0x10 * extract<7:0>(v13232))
  t763 = (0x11 * extract<7:0>(v13232))
  t764 = (0x12 * extract<7:0>(v13232))
  t765 = (0x13 * extract<7:0>(v13232))
  t766 = (0x14 * extract<7:0>(v13232))
  t767 = (0x15 * extract<7:0>(v13232))
  t768 = (0x16 * extract<7:0>(v13232))
  t769 = (0x17 * extract<7:0>(v13232))
  t770 = (0x18 * extract<7:0>(v13232))
  t771 = (0x19 * extract<7:0>(v13232))
  t772 = (0x1a * extract<7:0>(v13232))
  t773 = (0x1b * extract<7:0>(v13232))
  t774 = (0x1c * extract<7:0>(v13232))
  t775 = (0x1d * extract<7:0>(v13232))
  t776 = (0x1e * extract<7:0>(v13232))
  t777 = (0x1f * extract<7:0>(v13232))
  t778 = (0x20 * extract<7:0>(v13232))
  t779 = (0x21 * extract<7:0>(v13232))
  t780 = (0x22 * extract<7:0>(v13232))
  t781 = (0x23 * extract<7:0>(v13232))
  t782 = (0x24 * extract<7:0>(v13232))
  t783 = (0x25 * extract<7:0>(v13232))
  t784 = (0x26 * extract<7:0>(v13232))
  t785 = (0x27 * extract<7:0>(v13232))
  t786 = (0x28 * extract<7:0>(v13232))
  t787 = (0x29 * extract<7:0>(v13232))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff6e5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411c983e: mov rbp, rsp
    rbp = v2809;

    // 0x1411c9848: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1411c9854: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1411c985c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1411c9864: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x1411c98c1: mov rcx, r8
    rcx = v2844;

    // 0x1411c98c7: and rax, r10
    rax = t1;

    // 0x1411c98cd: mov rdi, rax
    rdi = v2960;

    // 0x1411c98d0: mov rcx, rdx
    rcx = v2961;

    // 0x1411c98d3: mov r11, r8
    r11 = v2844;

    // 0x1411c98dd: mov rdx, r8
    rdx = v2844;

    // 0x1411c98eb: mov rax, r10
    rax = v2846;

    // 0x1411c98f1: mov r8, rax
    r8 = v3004;

    // 0x1411c98f4: mov r9, rdx
    r9 = v3005;

    // 0x1411c98f7: shr r10, 0x29
    r10 = t2;

    // 0x1411c98fb: mov rax, r10
    rax = v3013;

    // 0x1411c990a: mov r14, r15
    r14 = v2934;

    // 0x1411c9911: add rax, r8
    rax = v3009;

    // 0x1411c9920: add rax, rdi
    rax = v2965;

    // 0x1411c9938: mov r13, r14
    r13 = v3042;

    // 0x1411c993f: mov rcx, rax
    rcx = v3076;

    // 0x1411c9942: mov rbx, rax
    rbx = v3076;

    // 0x1411c994c: mov rax, rcx
    rax = v3125;

    // 0x1411c9971: mov r11, r14
    r11 = v3042;

    // 0x1411c9978: mov rsi, rdx
    rsi = v3084;

    // 0x1411c9980: mov rdi, rbx
    rdi = v3123;

    // 0x1411c99d1: mov rax, rdi
    rax = v3222;

    // 0x1411c9a22: mov rax, r8
    rax = v3448;

    // 0x1411c9a2c: mov rcx, rax
    rcx = v3466;

    // 0x1411c9a33: mov r11, rax
    r11 = v3466;

    // 0x1411c9a4a: mov r14, r8
    r14 = v3448;

    // 0x1411c9a54: mov rcx, r14
    rcx = v3513;

    // 0x1411c9a5b: mov r9, r14
    r9 = v3513;

    // 0x1411c9a8d: mov r11, r8
    r11 = v3448;

    // 0x1411c9a97: mov rcx, r11
    rcx = v3587;

    // 0x1411c9a9e: mov r14, r11
    r14 = v3587;

    // 0x1411c9ad4: mov rcx, r8
    rcx = v3655;

    // 0x1411c9adb: mov r14, r8
    r14 = v3655;

    // 0x1411c9b35: mov r13, rax
    r13 = v3771;

    // 0x1411c9b5f: mov r9, r15
    r9 = v3809;

    // 0x1411c9b74: mov rax, qword ptr [rbp - 0x50]
    rax = v3125;

    // 0x1411c9b7d: mov rsi, rax
    rsi = v3870;

    // 0x1411c9b8d: mov r12, r15
    r12 = v3809;

    // 0x1411c9c11: mov rdi, r8
    rdi = v4106;

    // 0x1411c9c1b: mov rcx, rdi
    rcx = v4124;

    // 0x1411c9c22: mov rax, rdi
    rax = v4124;

    // 0x1411c9c29: shr rax, cl
    rax = v4139;

    // 0x1411c9c36: mov r9, r8
    r9 = v4106;

    // 0x1411c9c40: mov rcx, r9
    rcx = v4164;

    // 0x1411c9c47: mov r10, r9
    r10 = v4164;

    // 0x1411c9c7c: mov rdi, r8
    rdi = v4106;

    // 0x1411c9c86: mov rcx, rdi
    rcx = v4245;

    // 0x1411c9c8d: mov r9, rdi
    r9 = v4245;

    // 0x1411c9c94: shr r9, cl
    r9 = v4260;

    // 0x1411c9cc2: mov rcx, r8
    rcx = v4313;

    // 0x1411c9cc9: mov rdi, r8
    rdi = v4313;

    // 0x1411c9d0c: or rax, r13
    rax = v3778;

    // 0x1411c9d0f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2883;

    // 0x1411c9d13: mov r9, qword ptr [rbp - 8]
    r9 = v2904;

    // 0x1411c9d1f: mov rdi, rax
    rdi = v4415;

    // 0x1411c9d30: mov r15, qword ptr [rbp - 0x58]
    r15 = v2848;

    // 0x1411c9d56: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x1411c9d5d: mov rax, r9
    rax = v4424;

    // 0x1411c9d63: sub rax, rcx
    rax = v4494;

    // 0x1411c9d66: mov r12, qword ptr [rbp - 0x38]
    r12 = v2863;

    // 0x1411c9d6d: mov r9, rdx
    r9 = v4482;

    // 0x1411c9d70: add r12, rcx
    r12 = v4512;

    // 0x1411c9d7e: add r12, rax
    r12 = v4522;

    // 0x1411c9d9b: mov rax, r10
    rax = v4422;

    // 0x1411c9da8: sub rcx, rax
    rcx = v4582;

    // 0x1411c9dae: add rdx, rax
    rdx = v4602;

    // 0x1411c9db5: add rdx, rcx
    rdx = v4610;

    // 0x1411c9dc2: mov r13, qword ptr [rbp - 0x18]
    r13 = v3027;

    // 0x1411c9dc6: mov r8, r13
    r8 = v4632;

    // 0x1411c9dd0: mov rcx, r8
    rcx = v4643;

    // 0x1411c9dd7: mov rsi, r8
    rsi = v4643;

    // 0x1411c9dee: mov r9, r13
    r9 = v4632;

    // 0x1411c9df8: mov rcx, r9
    rcx = v4690;

    // 0x1411c9dff: mov r10, r9
    r10 = v4690;

    // 0x1411c9e21: mov r8, r13
    r8 = v4632;

    // 0x1411c9e2b: mov rcx, r8
    rcx = v4752;

    // 0x1411c9e32: mov r9, r8
    r9 = v4752;

    // 0x1411c9e53: mov r14, r10
    r14 = v4730;

    // 0x1411c9e81: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x1411c9eb6: mov r10, r13
    r10 = v4632;

    // 0x1411c9ec0: mov rcx, r10
    rcx = v4911;

    // 0x1411c9ec7: mov r11, r10
    r11 = v4911;

    // 0x1411c9ee8: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x1411c9ef2: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x1411c9efd: mov r8, qword ptr [rax + 0x30]
    r8 = v2050;

    // 0x1411c9f08: mov r8, qword ptr [rax + 0x50]
    r8 = v2054;

    // 0x1411c9f13: mov r8, qword ptr [rax + 0x88]
    r8 = v2058;

    // 0x1411c9f21: mov r8, qword ptr [rax + 0xa8]
    r8 = v2315;

    // 0x1411c9f2f: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x1411c9f3d: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x1411c9f4b: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x1411c9f59: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x1411c9f64: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x1411c9f72: mov r8, qword ptr [rax + 0x198]
    r8 = v2729;

    // 0x1411c9f80: mov r8, qword ptr [rax + 0x1a0]
    r8 = v2742;

    // 0x1411c9fc9: or r14, r9
    r14 = v4877;

    // 0x1411c9ffa: sub rsi, rcx
    rsi = v5236;

    // 0x1411c9ffd: add rcx, rdi
    rcx = v4832;

    // 0x1411ca00a: imul rsi, r10
    rsi = v5244;

    // 0x1411ca04a: sub rcx, rsi
    rcx = v5323;

    // 0x1411ca04d: add rsi, rax
    rsi = v5300;

    // 0x1411ca050: imul rcx, r10
    rcx = v5331;

    // 0x1411ca090: sub rcx, rsi
    rcx = v5399;

    // 0x1411ca093: add rsi, rax
    rsi = v5376;

    // 0x1411ca096: imul rcx, r10
    rcx = v5407;

    // 0x1411ca0d6: sub rcx, rsi
    rcx = v5475;

    // 0x1411ca0d9: add rsi, rax
    rsi = v5452;

    // 0x1411ca0dc: imul rcx, r10
    rcx = v5483;

    // 0x1411ca11c: sub rcx, rsi
    rcx = v5551;

    // 0x1411ca11f: add rsi, rax
    rsi = v5528;

    // 0x1411ca122: imul rcx, r10
    rcx = v5559;

    // 0x1411ca162: sub rcx, rsi
    rcx = v5627;

    // 0x1411ca165: add rsi, rax
    rsi = v5604;

    // 0x1411ca168: imul rcx, r10
    rcx = v5635;

    // 0x1411ca19d: mov rax, r8
    rax = v5196;

    // 0x1411ca1a0: mov r12, r8
    r12 = v5196;

    // 0x1411ca1a3: mov rbx, r13
    rbx = v4632;

    // 0x1411ca1ad: mov rsi, r11
    rsi = v5234;

    // 0x1411ca1b3: sub rsi, rax
    rsi = v5717;

    // 0x1411ca1b6: add rax, r13
    rax = v4632;

    // 0x1411ca1b9: imul rsi, r10
    rsi = v5725;

    // 0x1411ca1d5: mov rcx, rbx
    rcx = v5701;

    // 0x1411ca1e2: mov r13, rcx
    r13 = v5776;

    // 0x1411ca1f4: mov rax, r12
    rax = v5699;

    // 0x1411ca202: mov rcx, r11
    rcx = v5234;

    // 0x1411ca205: mov r12, r11
    r12 = v5234;

    // 0x1411ca20b: lea rsi, [rax + r8]
    rsi = v5821;

    // 0x1411ca20f: sub rcx, rax
    rcx = v5857;

    // 0x1411ca212: imul rcx, r10
    rcx = v5867;

    // 0x1411ca244: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5437;

    // 0x1411ca24d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5361;

    // 0x1411ca25a: mov r8, rcx
    r8 = v5955;

    // 0x1411ca283: mov rdi, r12
    rdi = v5855;

    // 0x1411ca289: sub rdi, r11
    rdi = v6047;

    // 0x1411ca28c: imul rdi, r10
    rdi = v6055;

    // 0x1411ca2f2: lea rax, [r11 + rax]
    rax = v5948;

    // 0x1411ca30b: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x1411ca324: mov r12, r13
    r12 = v5793;

    // 0x1411ca336: mov r11, qword ptr [rbp - 0x20]
    r11 = v5747;

    // 0x1411ca33a: mov rax, r11
    rax = v6333;

    // 0x1411ca361: add r10, rsi
    r10 = v6366;

    // 0x1411ca364: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5513;

    // 0x1411ca37f: mov r9, r10
    r9 = v6370;

    // 0x1411ca3ad: sub r13, rax
    r13 = v6472;

    // 0x1411ca3b0: imul r13, qword ptr [rbp - 0x78]
    r13 = v6480;

    // 0x1411ca425: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x1411ca43d: mov rcx, qword ptr [rbp - 8]
    rcx = v5793;

    // 0x1411ca44b: mov r8, rcx
    r8 = v6734;

    // 0x1411ca44e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5589;

    // 0x1411ca458: mov rax, qword ptr [rbp - 0x118]
    rax = v5285;

    // 0x1411ca465: mov rdx, rax
    rdx = v6747;

    // 0x1411ca48f: mov r15, qword ptr [rbp - 0x10]
    r15 = v5189;

    // 0x1411ca4a8: sub rax, rdx
    rax = v6859;

    // 0x1411ca4ab: mov r8, qword ptr [rbp - 0x78]
    r8 = v5269;

    // 0x1411ca4af: imul rax, r8
    rax = v6867;

    // 0x1411ca52a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3027;

    // 0x1411ca543: mov rcx, qword ptr [rbp - 8]
    rcx = v5793;

    // 0x1411ca574: sub rax, rdx
    rax = v7168;

    // 0x1411ca577: imul rax, r8
    rax = v7176;

    // 0x1411ca58c: mov r15, qword ptr [rbp - 0x58]
    r15 = v2848;

    // 0x1411ca5a0: mov rax, qword ptr [rbp - 0x130]
    rax = v5059;

    // 0x1411ca5a7: shr rax, 2
    rax = t3;

    // 0x1411ca5ab: mov eax, eax
    rax = t4;

    // 0x1411ca5ad: imul rdx, rax
    rdx = t5;

    // 0x1411ca5b1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5665;

    // 0x1411ca5bc: lea r11d, [rcx + rdx]
    r11 = t6;

    // 0x1411ca5c0: mov r8, rdx
    r8 = v7232;

    // 0x1411ca5ca: mov r9, rcx
    r9 = v7236;

    // 0x1411ca5cd: mov edx, r11d
    rdx = t6;

    // 0x1411ca5d0: sub r11d, eax
    r11 = t6;

    // 0x1411ca5d3: sub r11d, eax
    r11 = t6;

    // 0x1411ca5dc: mov esi, r8d
    rsi = t7;

    // 0x1411ca5df: shr esi, 0x12
    rsi = t8;

    // 0x1411ca5e2: add esi, ecx
    rsi = t8;

    // 0x1411ca5e7: sub esi, eax
    rsi = t8;

    // 0x1411ca5e9: mov r14, rsi
    r14 = v7318;

    // 0x1411ca5ec: mov ecx, r8d
    rcx = t9;

    // 0x1411ca5f4: and ecx, esi
    rcx = t10;

    // 0x1411ca5f6: and edx, esi
    rdx = t11;

    // 0x1411ca5fd: mov ebx, r11d
    rbx = t6;

    // 0x1411ca600: and ebx, eax
    rbx = t12;

    // 0x1411ca602: add ebx, ebx
    rbx = t13;

    // 0x1411ca604: add eax, r11d
    rax = t14;

    // 0x1411ca607: neg ebx
    rbx = t15;

    // 0x1411ca609: lea r9d, [r11 + rbx]
    r9 = t16;

    // 0x1411ca60d: add r9d, 0xc6c7
    r9 = t17;

    // 0x1411ca614: mov ebx, r11d
    rbx = t6;

    // 0x1411ca617: and ebx, esi
    rbx = t18;

    // 0x1411ca619: and eax, esi
    rax = t19;

    // 0x1411ca61d: adc r14w, 0
    r14 = t20;

    // 0x1411ca622: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6455;

    // 0x1411ca629: add rcx, r12
    rcx = v6326;

    // 0x1411ca62e: sbb r14w, 0
    r14 = t20;

    // 0x1411ca633: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6625;

    // 0x1411ca643: and r9d, esi
    r9 = t21;

    // 0x1411ca64d: mov esi, r14d
    rsi = t22;

    // 0x1411ca650: and esi, 0x1d50
    rsi = t23;

    // 0x1411ca65c: seta r8b
    r8 = t24;

    // 0x1411ca667: adc r14w, 0
    r14 = t25;

    // 0x1411ca66c: lea eax, [r8 + rsi*2]
    rax = t26;

    // 0x1411ca670: sub r14d, eax
    r14 = t27;

    // 0x1411ca673: shl r14d, 0x12
    r14 = t28;

    // 0x1411ca695: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5033;

    // 0x1411ca6aa: mov r9, qword ptr [rbp - 0x50]
    r9 = v4415;

    // 0x1411ca6c7: mov rdi, qword ptr [rbp - 8]
    rdi = v5793;

    // 0x1411ca6d5: mov rdx, rsi
    rdx = v7600;

    // 0x1411ca6e6: add rdi, rdx
    rdi = v7683;

    // 0x1411ca6e9: sub rdi, r11
    rdi = v7691;

    // 0x1411ca6ec: add r11, rax
    r11 = v7581;

    // 0x1411ca6ef: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4478;

    // 0x1411ca70a: sub rax, rdi
    rax = v7730;

    // 0x1411ca71d: add r11, rdi
    r11 = v7756;

    // 0x1411ca720: mov r10, qword ptr [rbp - 0x48]
    r10 = v5221;

    // 0x1411ca728: add r11, rcx
    r11 = v7764;

    // 0x1411ca74c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x1411ca774: mov r11, r15
    r11 = v7201;

    // 0x1411ca77a: sub rcx, rdx
    rcx = v7858;

    // 0x1411ca78d: add rax, rdx
    rax = v7884;

    // 0x1411ca7a1: add rcx, rsi
    rcx = v7902;

    // 0x1411ca7b5: mov r15, qword ptr [rbp - 0x28]
    r15 = v5085;

    // 0x1411ca7b9: mov rsi, r15
    rsi = v7935;

    // 0x1411ca7bc: xor rsi, rdx
    rsi = t29;

    // 0x1411ca7bf: imul rsi, rdx
    rsi = t30;

    // 0x1411ca7c3: mov rcx, rsi
    rcx = v7946;

    // 0x1411ca7c6: shr rcx, 0x3c
    rcx = t31;

    // 0x1411ca7ca: mov rax, rsi
    rax = v7946;

    // 0x1411ca7cd: shr rax, 0x20
    rax = t32;

    // 0x1411ca7d1: shr rax, cl
    rax = t33;

    // 0x1411ca7de: mov r10, r15
    r10 = v7935;

    // 0x1411ca7e1: xor r10, r8
    r10 = t34;

    // 0x1411ca7e4: imul r10, r8
    r10 = t35;

    // 0x1411ca7e8: mov rcx, r10
    rcx = v7986;

    // 0x1411ca7eb: shr rcx, 0x3c
    rcx = t36;

    // 0x1411ca7ef: mov rdi, r10
    rdi = v7986;

    // 0x1411ca7f2: shr rdi, 0x20
    rdi = t37;

    // 0x1411ca7f6: shr rdi, cl
    rdi = t38;

    // 0x1411ca7f9: xor rax, rsi
    rax = t39;

    // 0x1411ca7fc: imul rax, rdx
    rax = t40;

    // 0x1411ca800: xor rdi, r10
    rdi = t41;

    // 0x1411ca803: imul rdi, r8
    rdi = t42;

    // 0x1411ca811: mov r8, r15
    r8 = v7935;

    // 0x1411ca814: xor r8, rsi
    r8 = t43;

    // 0x1411ca817: imul r8, rsi
    r8 = t44;

    // 0x1411ca81b: mov rcx, r8
    rcx = v8048;

    // 0x1411ca81e: shr rcx, 0x3c
    rcx = t45;

    // 0x1411ca822: mov rdx, r8
    rdx = v8048;

    // 0x1411ca825: shr rdx, 0x20
    rdx = t46;

    // 0x1411ca829: shr rdx, cl
    rdx = t47;

    // 0x1411ca82c: xor rdx, r8
    rdx = t48;

    // 0x1411ca82f: imul rdx, rsi
    rdx = t49;

    // 0x1411ca833: xor rdx, rax
    rdx = t50;

    // 0x1411ca840: mov r8, r15
    r8 = v7935;

    // 0x1411ca843: xor r8, rsi
    r8 = t51;

    // 0x1411ca846: imul r8, rsi
    r8 = t52;

    // 0x1411ca84a: mov rcx, r8
    rcx = v8106;

    // 0x1411ca84d: shr rcx, 0x3c
    rcx = t53;

    // 0x1411ca851: mov r10, r8
    r10 = v8106;

    // 0x1411ca854: shr r10, 0x20
    r10 = t54;

    // 0x1411ca858: shr r10, cl
    r10 = t55;

    // 0x1411ca865: xor rcx, rdx
    rcx = t56;

    // 0x1411ca868: xor r10, r8
    r10 = t57;

    // 0x1411ca86b: imul r10, rsi
    r10 = t58;

    // 0x1411ca86f: xor r10, rax
    r10 = t59;

    // 0x1411ca87c: xor r8, r10
    r8 = t60;

    // 0x1411ca87f: xor rdi, rax
    rdi = t61;

    // 0x1411ca893: add rdx, rdi
    rdx = t62;

    // 0x1411ca898: or r8, rcx
    r8 = t63;

    // 0x1411ca89b: sete sil
    rsi = t64;

    // 0x1411ca8a9: mov r10, r15
    r10 = v7935;

    // 0x1411ca8ac: xor r10, r8
    r10 = t65;

    // 0x1411ca8af: imul r10, r8
    r10 = t66;

    // 0x1411ca8b3: mov rcx, r10
    rcx = v8226;

    // 0x1411ca8b6: shr rcx, 0x3c
    rcx = t67;

    // 0x1411ca8ba: mov rbx, r10
    rbx = v8226;

    // 0x1411ca8bd: shr rbx, 0x20
    rbx = t68;

    // 0x1411ca8c1: shr rbx, cl
    rbx = t69;

    // 0x1411ca8c4: xor rbx, r10
    rbx = t70;

    // 0x1411ca8c7: imul rbx, r8
    rbx = t71;

    // 0x1411ca8cb: xor rbx, rax
    rbx = t72;

    // 0x1411ca8e0: sete al
    rax = t73;

    // 0x1411ca8e3: and eax, esi
    rax = t74;

    // 0x1411ca8e9: imul rdx, rax
    rdx = t75;

    // 0x1411ca8f7: sub r13, rdx
    r13 = t76;

    // 0x1411ca908: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5513;

    // 0x1411ca90f: mov r8, rdi
    r8 = v8326;

    // 0x1411ca912: xor r8, rsi
    r8 = v8324;

    // 0x1411ca919: mov rcx, r8
    rcx = v8337;

    // 0x1411ca920: mov rax, r8
    rax = v8337;

    // 0x1411ca92a: add r13, rdx
    r13 = v8306;

    // 0x1411ca93e: mov rsi, rdi
    rsi = v8326;

    // 0x1411ca941: xor rsi, rdx
    rsi = v8385;

    // 0x1411ca948: mov rcx, rsi
    rcx = v8396;

    // 0x1411ca94f: mov r8, rsi
    r8 = v8396;

    // 0x1411ca97a: mov r10, rdi
    r10 = v8326;

    // 0x1411ca97d: xor r10, r8
    r10 = v8452;

    // 0x1411ca984: mov rcx, r10
    rcx = v8463;

    // 0x1411ca98b: mov rsi, r10
    rsi = v8463;

    // 0x1411ca9a9: mov r10, rdi
    r10 = v8326;

    // 0x1411ca9ac: xor r10, r8
    r10 = v8510;

    // 0x1411ca9b3: mov rcx, r10
    rcx = v8521;

    // 0x1411ca9ba: mov rbx, r10
    rbx = v8521;

    // 0x1411ca9eb: mov r8, r11
    r8 = v7856;

    // 0x1411ca9f1: mov rsi, r12
    rsi = v7715;

    // 0x1411caa04: sub rbx, r13
    rbx = t77;

    // 0x1411caa0b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4853;

    // 0x1411caa27: mov rdi, rax
    rdi = v8671;

    // 0x1411caa3a: mov r9, qword ptr [rbp - 0x18]
    r9 = v3027;

    // 0x1411caa45: mov rcx, r9
    rcx = v8709;

    // 0x1411caa4c: mov rsi, r9
    rsi = v8709;

    // 0x1411caa6b: mov rcx, rsi
    rcx = v8767;

    // 0x1411caa7c: lea rax, [rbx + r13]
    rax = v8366;

    // 0x1411caa8a: sub r12, rax
    r12 = t78;

    // 0x1411caa91: sub rcx, r13
    rcx = t79;

    // 0x1411caa94: sub rcx, rbx
    rcx = v8814;

    // 0x1411caa97: sub rcx, r12
    rcx = v8822;

    // 0x1411caaa4: add r11, rcx
    r11 = t80;

    // 0x1411caaa7: neg rax
    rax = t81;

    // 0x1411caab6: sub rax, rcx
    rax = v8848;

    // 0x1411caac3: add r14, rax
    r14 = t82;

    // 0x1411caad0: mov rax, r15
    rax = v7935;

    // 0x1411caad3: xor r15, r10
    r15 = t83;

    // 0x1411caad6: imul r15, r10
    r15 = t84;

    // 0x1411caada: mov rcx, r15
    rcx = v8902;

    // 0x1411caadd: shr rcx, 0x3c
    rcx = t85;

    // 0x1411caae1: mov rsi, r15
    rsi = v8902;

    // 0x1411caae4: shr rsi, 0x20
    rsi = t86;

    // 0x1411caae8: shr rsi, cl
    rsi = t87;

    // 0x1411caaf5: mov rdx, rax
    rdx = v8893;

    // 0x1411caaf8: mov r9, rax
    r9 = v8893;

    // 0x1411caafb: xor rdx, rdi
    rdx = t88;

    // 0x1411caafe: imul rdx, rdi
    rdx = t89;

    // 0x1411cab02: mov rcx, rdx
    rcx = v8944;

    // 0x1411cab05: shr rcx, 0x3c
    rcx = t90;

    // 0x1411cab09: mov rax, rdx
    rax = v8944;

    // 0x1411cab0c: shr rax, 0x20
    rax = t91;

    // 0x1411cab10: shr rax, cl
    rax = t92;

    // 0x1411cab13: xor rsi, r15
    rsi = t93;

    // 0x1411cab16: imul rsi, r10
    rsi = t94;

    // 0x1411cab1a: xor rax, rdx
    rax = t95;

    // 0x1411cab1d: imul rax, rdi
    rax = t96;

    // 0x1411cab21: xor rax, rsi
    rax = t97;

    // 0x1411cab2e: xor r10, rax
    r10 = t98;

    // 0x1411cab3b: mov r15, r9
    r15 = v8935;

    // 0x1411cab3e: mov rdx, r9
    rdx = v8935;

    // 0x1411cab41: xor rdx, rax
    rdx = t99;

    // 0x1411cab44: imul rdx, rax
    rdx = t100;

    // 0x1411cab48: mov rcx, rdx
    rcx = v9024;

    // 0x1411cab4b: shr rcx, 0x3c
    rcx = t101;

    // 0x1411cab4f: mov rdi, rdx
    rdi = v9024;

    // 0x1411cab52: shr rdi, 0x20
    rdi = t102;

    // 0x1411cab56: shr rdi, cl
    rdi = t103;

    // 0x1411cab59: xor rdi, rdx
    rdi = t104;

    // 0x1411cab5c: imul rdi, rax
    rdi = t105;

    // 0x1411cab60: xor rdi, rsi
    rdi = t106;

    // 0x1411cab6d: xor rax, rdi
    rax = t107;

    // 0x1411cab73: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5221;

    // 0x1411cab84: or rax, r10
    rax = t108;

    // 0x1411cab87: mov rax, qword ptr [rbp - 0x68]
    rax = v6741;

    // 0x1411cab8b: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6842;

    // 0x1411cab92: lea r8, [rcx + rax]
    r8 = v9115;

    // 0x1411cab96: mov rax, qword ptr [rbp - 0x170]
    rax = v7009;

    // 0x1411cab9d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7067;

    // 0x1411cabab: sete r10b
    r10 = t109;

    // 0x1411cabb9: mov rax, r15
    rax = v9013;

    // 0x1411cabbc: mov rdi, r15
    rdi = v9013;

    // 0x1411cabbf: xor rax, r9
    rax = t110;

    // 0x1411cabc2: imul rax, r9
    rax = t111;

    // 0x1411cabc6: mov rcx, rax
    rcx = v9142;

    // 0x1411cabc9: shr rcx, 0x3c
    rcx = t112;

    // 0x1411cabcd: mov r15, rax
    r15 = v9142;

    // 0x1411cabd0: shr r15, 0x20
    r15 = t113;

    // 0x1411cabd4: shr r15, cl
    r15 = t114;

    // 0x1411cabd7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6877;

    // 0x1411cabdf: and r10b, dl
    r10 = t115;

    // 0x1411cabe2: xor r15, rax
    r15 = t116;

    // 0x1411cabe5: imul r15, r9
    r15 = t117;

    // 0x1411cabe9: xor r15, rsi
    r15 = t118;

    // 0x1411cabfb: mov rax, qword ptr [rbp - 0x168]
    rax = v7123;

    // 0x1411cac02: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7151;

    // 0x1411cac09: lea rax, [rdx + rax]
    rax = v9222;

    // 0x1411cac11: mov rax, qword ptr [rbp - 0x150]
    rax = v7479;

    // 0x1411cac18: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7561;

    // 0x1411cac1f: lea eax, [rdx + rax + 0x75400000]
    rax = t119;

    // 0x1411cac29: sete cl
    rcx = t120;

    // 0x1411cac2c: mov r8, rcx
    r8 = v9253;

    // 0x1411cac39: mov rdx, rdi
    rdx = v9133;

    // 0x1411cac3c: xor rdx, rax
    rdx = t121;

    // 0x1411cac3f: imul rdx, rax
    rdx = t122;

    // 0x1411cac43: mov rcx, rdx
    rcx = v9268;

    // 0x1411cac46: shr rcx, 0x3c
    rcx = t123;

    // 0x1411cac4a: mov rdi, rdx
    rdi = v9268;

    // 0x1411cac4d: shr rdi, 0x20
    rdi = t124;

    // 0x1411cac51: shr rdi, cl
    rdi = t125;

    // 0x1411cac5f: xor rdi, rdx
    rdi = t126;

    // 0x1411cac62: imul rdi, rax
    rdi = t127;

    // 0x1411cac66: xor rdi, rsi
    rdi = t128;

    // 0x1411cac70: mov rax, rdi
    rax = v9328;

    // 0x1411cac73: sub rax, r13
    rax = t129;

    // 0x1411cac76: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8627;

    // 0x1411cac7d: sub rax, rdx
    rax = v9348;

    // 0x1411cac80: sub rax, r12
    rax = v9358;

    // 0x1411cac83: sub rax, r11
    rax = v9366;

    // 0x1411cac86: sub rax, r14
    rax = v9374;

    // 0x1411cac93: add rcx, rax
    rcx = t130;

    // 0x1411cac96: add r13, qword ptr [rbp - 0x138]
    r13 = t131;

    // 0x1411cac9d: add r13, rdx
    r13 = v9400;

    // 0x1411caca0: add r13, qword ptr [rbp - 0x40]
    r13 = v9408;

    // 0x1411caca4: add r13, r14
    r13 = v9416;

    // 0x1411cacb1: add rax, r13
    rax = t132;

    // 0x1411cacb8: add rax, rcx
    rax = v9434;

    // 0x1411cacd2: mov rax, qword ptr [rbp - 0xe8]
    rax = v3791;

    // 0x1411cace6: or rax, rcx
    rax = v9478;

    // 0x1411cacf7: mov rax, qword ptr [rbp - 0x58]
    rax = v2848;

    // 0x1411cad03: mov rax, qword ptr [rbp - 0x30]
    rax = v5139;

    // 0x1411cad0a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4981;

    // 0x1411cad11: sub rsi, rax
    rsi = v9539;

    // 0x1411cad14: mov rcx, rsi
    rcx = v9541;

    // 0x1411cad17: mov r13, rsi
    r13 = v9541;

    // 0x1411cad1a: imul rcx, qword ptr [rbp - 8]
    rcx = t133;

    // 0x1411cad1f: add rax, rcx
    rax = v9553;

    // 0x1411cad22: sub r13, rcx
    r13 = t134;

    // 0x1411cad25: sub rdx, rax
    rdx = t135;

    // 0x1411cad2d: add rax, rdx
    rax = v9557;

    // 0x1411cad30: sub r13, rdx
    r13 = v9565;

    // 0x1411cad33: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8738;

    // 0x1411cad37: or rcx, qword ptr [rbp - 0x20]
    rcx = v8599;

    // 0x1411cad42: or rcx, qword ptr [rbp - 0x10]
    rcx = v8671;

    // 0x1411cad4f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5007;

    // 0x1411cad56: mov r10d, r14d
    r10 = t136;

    // 0x1411cad59: and r10d, edi
    r10 = t137;

    // 0x1411cad62: mov ecx, r14d
    rcx = t138;

    // 0x1411cad65: and ecx, r15d
    rcx = t139;

    // 0x1411cad68: add ecx, ecx
    rcx = t140;

    // 0x1411cad6a: add r15d, r14d
    r15 = t141;

    // 0x1411cad6d: and r15d, edi
    r15 = t142;

    // 0x1411cad70: neg ecx
    rcx = t143;

    // 0x1411cad72: add ecx, r14d
    rcx = t144;

    // 0x1411cad75: add ecx, 0xe4b37a
    rcx = t145;

    // 0x1411cad7b: and ecx, edi
    rcx = t146;

    // 0x1411cad7d: mov rdx, r14
    rdx = v9634;

    // 0x1411cad80: shr rdx, 0x19
    rdx = t147;

    // 0x1411cad84: mov esi, edx
    rsi = t148;

    // 0x1411cad86: and esi, edi
    rsi = t149;

    // 0x1411cad88: mov r8, r14
    r8 = v9634;

    // 0x1411cad8b: shr r8, 0x18
    r8 = t150;

    // 0x1411cad8f: and r8d, 0xa8519c
    r8 = t151;

    // 0x1411cad9b: seta bl
    rbx = t152;

    // 0x1411cad9e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7184;

    // 0x1411cada5: mov r11, qword ptr [rbp - 0x70]
    r11 = v9226;

    // 0x1411cada9: mov r12d, dword ptr [rbp - 0x68]
    r12 = t119;

    // 0x1411cadb4: adc edx, 0x15428ce
    rdx = t153;

    // 0x1411cadba: mov r10d, edx
    r10 = t153;

    // 0x1411cadbd: sub r10d, r8d
    r10 = t154;

    // 0x1411cadc0: sub r10d, ebx
    r10 = t155;

    // 0x1411cadc3: mov r9d, r10d
    r9 = t155;

    // 0x1411cadc6: shl r10, 0x19
    r10 = t156;

    // 0x1411cadca: or rcx, r10
    rcx = t157;

    // 0x1411cadcd: and r9d, edi
    r9 = t158;

    // 0x1411cadd0: and edx, edi
    rdx = t159;

    // 0x1411cadd2: mov rdi, r14
    rdi = v9634;

    // 0x1411cadd5: shr rdi, 0x32
    rdi = t160;

    // 0x1411cadd9: mov r10, r14
    r10 = v9634;

    // 0x1411caddc: shr r10, 0x31
    r10 = t161;

    // 0x1411cade0: and r10d, 0x28a1
    r10 = t162;

    // 0x1411cade7: or r8d, ebx
    r8 = t163;

    // 0x1411cadea: neg r8d
    r8 = t164;

    // 0x1411cadf7: sete r11b
    r11 = t165;

    // 0x1411cadfb: and r11d, ebx
    r11 = t166;

    // 0x1411cae03: seta bl
    rbx = t167;

    // 0x1411cae10: mov r9, qword ptr [rbp - 0x98]
    r9 = v7778;

    // 0x1411cae17: mov r15, qword ptr [rbp - 0x90]
    r15 = v7914;

    // 0x1411cae22: or ebx, r11d
    rbx = t168;

    // 0x1411cae25: add ebx, r10d
    rbx = t169;

    // 0x1411cae2a: adc di, 0
    rdi = t170;

    // 0x1411cae2e: sub edi, ebx
    rdi = t171;

    // 0x1411cae3a: and rsi, rcx
    rsi = t172;

    // 0x1411cae3d: add edi, 0x3450
    rdi = t173;

    // 0x1411cae43: shl rdi, 0x32
    rdi = t174;

    // 0x1411cae47: or rsi, rdi
    rsi = t175;

    // 0x1411cae54: imul rdx, rsi
    rdx = t176;

    // 0x1411cae58: mov rcx, rsi
    rcx = v10025;

    // 0x1411cae5b: sub rcx, rax
    rcx = t177;

    // 0x1411cae5e: sub rdx, rax
    rdx = t178;

    // 0x1411cae61: add rax, r13
    rax = v9585;

    // 0x1411cae64: sub rcx, r13
    rcx = v10040;

    // 0x1411cae67: sub rdx, r13
    rdx = v10048;

    // 0x1411cae6a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9091;

    // 0x1411cae72: add rax, rcx
    rax = v10056;

    // 0x1411cae75: sub rdx, rcx
    rdx = v10072;

    // 0x1411cae78: mov r15, qword ptr [rbp - 0x48]
    r15 = v9299;

    // 0x1411cae80: add rdx, rax
    rdx = v10086;

    // 0x1411cae94: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4994;

    // 0x1411cae9b: imul rax, r9
    rax = t179;

    // 0x1411cae9f: mov r10, qword ptr [rbp - 0x28]
    r10 = v5085;

    // 0x1411caea3: sub rax, r10
    rax = t180;

    // 0x1411caea6: mov r8, qword ptr [rbp - 8]
    r8 = v8288;

    // 0x1411caeaa: imul r8, rax
    r8 = t181;

    // 0x1411caeae: lea rcx, [r8 + r10]
    rcx = t182;

    // 0x1411caeb2: sub r9, rcx
    r9 = t183;

    // 0x1411caeb5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4415;

    // 0x1411caebd: sub rax, r8
    rax = t184;

    // 0x1411caec0: sub rax, rdx
    rax = v10167;

    // 0x1411caee5: mov rdi, r11
    rdi = v10194;

    // 0x1411caee8: sub rdi, r10
    rdi = t185;

    // 0x1411caeeb: sub rdi, r8
    rdi = t186;

    // 0x1411caeee: mov r10, rax
    r10 = v10175;

    // 0x1411caef6: sub rdi, r10
    rdi = v10223;

    // 0x1411caef9: sub rdi, rdx
    rdi = v10237;

    // 0x1411caf01: sub rax, r10
    rax = v10175;

    // 0x1411caf04: sub rax, rdi
    rax = v10257;

    // 0x1411caf07: sub r9, rdx
    r9 = v10153;

    // 0x1411caf0a: sub r9, r10
    r9 = v10273;

    // 0x1411caf0d: add r10, rcx
    r10 = v10151;

    // 0x1411caf10: add r10, rdx
    r10 = v10289;

    // 0x1411caf18: mov rcx, r9
    rcx = v10281;

    // 0x1411caf1b: sub rcx, rax
    rcx = v10309;

    // 0x1411caf1e: sub rcx, rdi
    rcx = v10311;

    // 0x1411caf21: add r10, rdi
    r10 = v10297;

    // 0x1411caf24: add r10, rax
    r10 = v10327;

    // 0x1411caf27: mov rdi, r15
    rdi = v10102;

    // 0x1411caf2a: or rdi, rbx
    rdi = v10080;

    // 0x1411caf38: add r10, rcx
    r10 = v10335;

    // 0x1411caf4c: imul rcx, rsi
    rcx = t187;

    // 0x1411caf50: sub rsi, r14
    rsi = t188;

    // 0x1411caf57: sub rcx, r14
    rcx = t189;

    // 0x1411caf5a: sub rcx, rsi
    rcx = v10404;

    // 0x1411caf61: add rcx, rsi
    rcx = v10400;

    // 0x1411caf64: add rcx, r14
    rcx = v9634;

    // 0x1411caf6e: mov r14, qword ptr [rbp - 0x30]
    r14 = v5139;

    // 0x1411caf75: mov r13, qword ptr [rbp - 0x188]
    r13 = v5020;

    // 0x1411caf7c: or eax, r13d
    rax = t190;

    // 0x1411caf7f: lea esi, [r14 + r13]
    rsi = t191;

    // 0x1411caf83: mov ebx, esi
    rbx = t191;

    // 0x1411caf91: and ebx, edx
    rbx = t192;

    // 0x1411caf95: mov rcx, r14
    rcx = v10451;

    // 0x1411cafa0: mov rdx, r13
    rdx = v10455;

    // 0x1411cafa3: shr rdx, 0x15
    rdx = t193;

    // 0x1411cafa7: lea r8d, [rcx + rdx]
    r8 = t194;

    // 0x1411cafab: or ecx, edx
    rcx = t195;

    // 0x1411cafb2: seta r15b
    r15 = t196;

    // 0x1411cafba: seta al
    rax = t197;

    // 0x1411cafc0: add r8d, r15d
    r8 = t198;

    // 0x1411cafc3: mov r9d, r8d
    r9 = t198;

    // 0x1411cafc6: sub r8d, ecx
    r8 = t199;

    // 0x1411cafc9: sub r8d, eax
    r8 = t200;

    // 0x1411cafcc: mov r10d, r8d
    r10 = t200;

    // 0x1411cafcf: shl r8, 0x15
    r8 = t201;

    // 0x1411cafd3: or rsi, r8
    rsi = v10614;

    // 0x1411cafdb: and r9d, eax
    r9 = t202;

    // 0x1411cafde: and r10d, eax
    r10 = t203;

    // 0x1411cafed: mov r12, r13
    r12 = v10455;

    // 0x1411caff0: shr r12, 0x2a
    r12 = t204;

    // 0x1411caff4: lea eax, [r14 + r12]
    rax = t205;

    // 0x1411caff8: or r14d, r12d
    r14 = t206;

    // 0x1411cb001: seta r11b
    r11 = t207;

    // 0x1411cb009: add edx, r15d
    rdx = t208;

    // 0x1411cb014: sete bl
    rbx = t209;

    // 0x1411cb017: mov edi, ebx
    rdi = t210;

    // 0x1411cb019: and edi, r15d
    rdi = t211;

    // 0x1411cb01c: or edi, r11d
    rdi = t212;

    // 0x1411cb025: seta r15b
    r15 = t213;

    // 0x1411cb029: mov edx, dword ptr [rbp - 0x28]
    rdx = t214;

    // 0x1411cb02c: add ecx, edx
    rcx = t215;

    // 0x1411cb02e: neg ecx
    rcx = t216;

    // 0x1411cb039: sete r8b
    r8 = t217;

    // 0x1411cb047: and rsi, rcx
    rsi = t218;

    // 0x1411cb04a: mov ecx, r8d
    rcx = t219;

    // 0x1411cb04d: and ecx, edx
    rcx = t220;

    // 0x1411cb04f: or ecx, r15d
    rcx = t221;

    // 0x1411cb052: add eax, edi
    rax = t222;

    // 0x1411cb054: mov r10d, eax
    r10 = t222;

    // 0x1411cb05d: and r10d, r9d
    r10 = t223;

    // 0x1411cb060: sub eax, r14d
    rax = t224;

    // 0x1411cb063: sub eax, ecx
    rax = t225;

    // 0x1411cb065: and r9d, eax
    r9 = t226;

    // 0x1411cb068: shl rax, 0x2a
    rax = t227;

    // 0x1411cb06c: or rsi, rax
    rsi = t228;

    // 0x1411cb06f: mov rax, qword ptr [rbp - 0x30]
    rax = v5139;

    // 0x1411cb077: shr r13, 0x3f
    r13 = t229;

    // 0x1411cb07b: mov edx, r13d
    rdx = t230;

    // 0x1411cb07e: xor dl, al
    rdx = t231;

    // 0x1411cb080: or r13b, al
    r13 = v10909;

    // 0x1411cb083: xor r13b, dl
    r13 = t232;

    // 0x1411cb08a: seta al
    rax = t233;

    // 0x1411cb08d: and bl, byte ptr [rbp - 0x68]
    rbx = t234;

    // 0x1411cb090: or r11b, bl
    r11 = t235;

    // 0x1411cb093: add edi, r12d
    rdi = t236;

    // 0x1411cb09c: sete dl
    rdx = t237;

    // 0x1411cb09f: and dl, r11b
    rdx = t238;

    // 0x1411cb0a2: or dl, al
    rdx = t239;

    // 0x1411cb0a4: xor dl, r13b
    rdx = t240;

    // 0x1411cb0aa: seta al
    rax = t241;

    // 0x1411cb0ad: and r8b, byte ptr [rbp - 0x28]
    r8 = t242;

    // 0x1411cb0b1: or r15b, r8b
    r15 = t243;

    // 0x1411cb0b4: add ecx, r14d
    rcx = t244;

    // 0x1411cb0b7: neg ecx
    rcx = t245;

    // 0x1411cb0bf: sete cl
    rcx = t246;

    // 0x1411cb0c2: and cl, r15b
    rcx = t247;

    // 0x1411cb0c5: or cl, al
    rcx = t248;

    // 0x1411cb0c7: xor cl, dl
    rcx = t249;

    // 0x1411cb0c9: movzx eax, cl
    rax = t250;

    // 0x1411cb0cc: shl rax, 0x3f
    rax = t251;

    // 0x1411cb0d0: btr rsi, 0x3f
    rsi = t252;

    // 0x1411cb0d5: or rsi, rax
    rsi = t253;

    // 0x1411cb0d8: mov rax, qword ptr [rbp - 0x18]
    rax = v9091;

    // 0x1411cb0dc: mov rdi, qword ptr [rbp - 8]
    rdi = v8288;

    // 0x1411cb0e0: or rax, rdi
    rax = v11098;

    // 0x1411cb0e3: or rax, qword ptr [rbp - 0x48]
    rax = v11100;

    // 0x1411cb0e7: or rax, qword ptr [rbp - 0xd0]
    rax = v11107;

    // 0x1411cb0ee: or rax, qword ptr [rbp - 0x1a0]
    rax = v11114;

    // 0x1411cb0f5: or rax, qword ptr [rbp - 0x10]
    rax = v11121;

    // 0x1411cb0f9: or rax, qword ptr [rbp - 0x1a8]
    rax = v11128;

    // 0x1411cb104: mov r8, qword ptr [rbp - 0x198]
    r8 = v5046;

    // 0x1411cb10b: sub r8, rsi
    r8 = t254;

    // 0x1411cb10e: imul r8, rax
    r8 = t255;

    // 0x1411cb112: add r8, rsi
    r8 = t256;

    // 0x1411cb123: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9485;

    // 0x1411cb153: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x1411cb15a: mov rax, qword ptr [rbp - 0x40]
    rax = v9446;

    // 0x1411cb161: mov rax, qword ptr [rbp - 0xc0]
    rax = v10108;

    // 0x1411cb16c: mov rax, qword ptr [rbp - 0xa0]
    rax = v10367;

    // 0x1411cb177: mov rax, qword ptr [rbp - 0xc8]
    rax = v10432;

    // 0x1411cb189: seta al
    rax = t257;

    // 0x1411cb18c: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3222;

    // 0x1411cb1a1: shl al, 6
    rax = t257;

    // 0x1411cb1ab: or rax, rcx
    rax = v11338;

    // 0x1411cb1b8: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v2844;

    // 0x1411cb1c6: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5111;

    // 0x1411cb1d0: imul rsi, qword ptr [rbp - 0x78]
    rsi = v11400;

    // 0x1411cb1d8: mov r8, rax
    r8 = v11369;

    // 0x1411cb202: add r8, rax
    r8 = v11369;

    // 0x1411cb213: add r11, r9
    r11 = v11428;

    // 0x1411cb216: sub r9, rax
    r9 = v11428;

    // 0x1411cb219: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5665;

    // 0x1411cb222: mov r14, qword ptr [rbp - 0x118]
    r14 = v5285;

    // 0x1411cb22c: add rax, rax
    rax = v11485;

    // 0x1411cb22f: sub r14, rax
    r14 = v11483;

    // 0x1411cb232: mov r12, qword ptr [rbp - 0x120]
    r12 = v5361;

    // 0x1411cb239: mov r10, r12
    r10 = v11508;

    // 0x1411cb23c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5437;

    // 0x1411cb243: add r10, rdx
    r10 = v11512;

    // 0x1411cb246: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5513;

    // 0x1411cb24d: add r10, r13
    r10 = v11522;

    // 0x1411cb250: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5589;

    // 0x1411cb257: add r10, rbx
    r10 = v11532;

    // 0x1411cb25a: add r10, r14
    r10 = v11500;

    // 0x1411cb263: add rax, rax
    rax = v11552;

    // 0x1411cb269: mov r15, rbx
    r15 = v11532;

    // 0x1411cb27b: mov r13, r14
    r13 = v11588;

    // 0x1411cb28c: add r10, rdi
    r10 = v11479;

    // 0x1411cb29b: add rsi, rsi
    rsi = v11624;

    // 0x1411cb2a8: add r15, r15
    r15 = v11695;

    // 0x1411cb2ab: mov rdi, qword ptr [rbp - 0x180]
    rdi = v7232;

    // 0x1411cb2b2: mov esi, edi
    rsi = t258;

    // 0x1411cb2b4: add rsi, r10
    rsi = v11715;

    // 0x1411cb2c3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6370;

    // 0x1411cb2d0: sub r13, rbx
    r13 = v11760;

    // 0x1411cb2d3: add r14, r14
    r14 = v11753;

    // 0x1411cb2df: and r10d, edi
    r10 = t259;

    // 0x1411cb2e2: add rsi, r13
    rsi = t260;

    // 0x1411cb2e5: sub rsi, rax
    rsi = v11810;

    // 0x1411cb2e8: sub rsi, r15
    rsi = v11818;

    // 0x1411cb2eb: sub rsi, r14
    rsi = v11826;

    // 0x1411cb2ee: add r10, r10
    r10 = t261;

    // 0x1411cb2f1: sub rsi, r10
    rsi = t262;

    // 0x1411cb2f4: mov eax, esi
    rax = t263;

    // 0x1411cb2f6: and eax, 0xed0cf05
    rax = t264;

    // 0x1411cb2fb: add eax, eax
    rax = t265;

    // 0x1411cb2fd: sub rsi, rax
    rsi = t266;

    // 0x1411cb300: add rsi, 0xed0cf05
    rsi = t267;

    // 0x1411cb311: and rsi, rax
    rsi = t268;

    // 0x1411cb314: add rsi, qword ptr [rbp - 0x28]
    rsi = v11896;

    // 0x1411cb322: imul rax, rsi
    rax = t269;

    // 0x1411cb326: mov r10, qword ptr [rbp - 0x50]
    r10 = v4415;

    // 0x1411cb32e: add rcx, r9
    rcx = v11471;

    // 0x1411cb331: sub rcx, r11
    rcx = v11923;

    // 0x1411cb334: mov rdx, rcx
    rdx = v11931;

    // 0x1411cb337: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8599;

    // 0x1411cb33f: add rax, r9
    rax = v11913;

    // 0x1411cb342: sub rax, r11
    rax = v11947;

    // 0x1411cb345: sub rax, rdx
    rax = v11955;

    // 0x1411cb348: mov r15, qword ptr [rbp - 0x10]
    r15 = v8671;

    // 0x1411cb350: sub rcx, rdx
    rcx = v11931;

    // 0x1411cb353: sub rcx, rax
    rcx = v11977;

    // 0x1411cb360: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2848;

    // 0x1411cb367: add rsi, r9
    rsi = v11997;

    // 0x1411cb36a: add r8, r11
    r8 = v11919;

    // 0x1411cb36d: sub rsi, r11
    rsi = v12004;

    // 0x1411cb370: add r8, rdx
    r8 = v11943;

    // 0x1411cb373: sub rsi, rdx
    rsi = v12020;

    // 0x1411cb376: mov r14, qword ptr [rbp - 0x38]
    r14 = v8738;

    // 0x1411cb37e: sub rsi, rcx
    rsi = v12036;

    // 0x1411cb381: sub rsi, rax
    rsi = v12050;

    // 0x1411cb391: add rax, r8
    rax = v12028;

    // 0x1411cb394: add rax, rcx
    rax = v12046;

    // 0x1411cb397: mov r12, qword ptr [rbp - 0xe0]
    r12 = v10345;

    // 0x1411cb3a2: add rax, rdx
    rax = v12094;

    // 0x1411cb3a5: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x1411cb3c0: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v2846;

    // 0x1411cb3c7: sub rdx, rax
    rdx = t270;

    // 0x1411cb3d4: add rcx, rdx
    rcx = t271;

    // 0x1411cb3e4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11135;

    // 0x1411cb3e8: imul rcx, rsi
    rcx = t272;

    // 0x1411cb3ec: add rdx, rcx
    rdx = t273;

    // 0x1411cb403: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v5072;

    // 0x1411cb40a: sub rdx, rax
    rdx = t274;

    // 0x1411cb417: add rcx, rdx
    rcx = t275;

    // 0x1411cb41a: imul rcx, rsi
    rcx = t276;

    // 0x1411cb42b: add rdx, rcx
    rdx = t277;

    // 0x1411cb43f: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v5098;

    // 0x1411cb446: mov rax, rsi
    rax = v12247;

    // 0x1411cb449: imul rax, rdx
    rax = t278;

    // 0x1411cb44d: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5154;

    // 0x1411cb454: sub rax, rcx
    rax = v12251;

    // 0x1411cb457: mov r9, qword ptr [rbp - 8]
    r9 = v8288;

    // 0x1411cb45b: imul rax, r9
    rax = t279;

    // 0x1411cb45f: add rax, rcx
    rax = v12267;

    // 0x1411cb462: mov rcx, rsi
    rcx = v12247;

    // 0x1411cb465: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v5124;

    // 0x1411cb46c: sub rsi, rdi
    rsi = t280;

    // 0x1411cb46f: imul rsi, qword ptr [rbp - 0x78]
    rsi = v12283;

    // 0x1411cb474: add rsi, rdi
    rsi = t281;

    // 0x1411cb477: imul rsi, rdx
    rsi = t282;

    // 0x1411cb47b: sub rcx, rax
    rcx = t283;

    // 0x1411cb47e: mov rdi, r10
    rdi = v11917;

    // 0x1411cb485: sub rsi, rax
    rsi = t284;

    // 0x1411cb488: sub rsi, rcx
    rsi = v12321;

    // 0x1411cb48b: mov rdx, rsi
    rdx = v12329;

    // 0x1411cb48e: mov r8, rsi
    r8 = v12329;

    // 0x1411cb491: mov r11, rbx
    r11 = v11941;

    // 0x1411cb498: mov r10, qword ptr [rbp - 0xe8]
    r10 = v10194;

    // 0x1411cb49f: sub r10, rax
    r10 = t285;

    // 0x1411cb4a2: sub r10, rdx
    r10 = v12349;

    // 0x1411cb4a5: sub r10, rcx
    r10 = v12357;

    // 0x1411cb4a8: mov rbx, r15
    rbx = v11971;

    // 0x1411cb4af: sub r8, rdx
    r8 = v12339;

    // 0x1411cb4b2: sub r8, r10
    r8 = v12379;

    // 0x1411cb4b9: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5059;

    // 0x1411cb4c0: sub rsi, rax
    rsi = t286;

    // 0x1411cb4c3: sub rsi, rdx
    rsi = v12401;

    // 0x1411cb4c6: sub rsi, r8
    rsi = v12409;

    // 0x1411cb4c9: sub rsi, rcx
    rsi = v12417;

    // 0x1411cb4cc: sub rsi, r10
    rsi = v12425;

    // 0x1411cb4d3: add rdx, rax
    rdx = v12271;

    // 0x1411cb4d6: add rdx, rcx
    rdx = v12445;

    // 0x1411cb4d9: add rdx, r10
    rdx = v12453;

    // 0x1411cb4dc: add rdx, r8
    rdx = v12461;

    // 0x1411cb4df: add rdx, rsi
    rdx = v12469;

    // 0x1411cb4e9: mov r8, qword ptr [rbp - 0x138]
    r8 = v4968;

    // 0x1411cb4f0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8171;

    // 0x1411cb4f7: lea rcx, [r8 + rsi]
    rcx = t287;

    // 0x1411cb505: sub rax, rcx
    rax = t288;

    // 0x1411cb50c: add rsi, rax
    rsi = v12498;

    // 0x1411cb50f: add rax, rcx
    rax = v12500;

    // 0x1411cb51c: sub rdx, rsi
    rdx = t289;

    // 0x1411cb51f: mov r10, rsi
    r10 = v12516;

    // 0x1411cb526: add rax, rdx
    rax = v12524;

    // 0x1411cb533: sub rcx, rax
    rcx = t290;

    // 0x1411cb53a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8767;

    // 0x1411cb541: sub rsi, r10
    rsi = t291;

    // 0x1411cb544: sub rsi, rdx
    rsi = v12572;

    // 0x1411cb547: sub rsi, rcx
    rsi = v12580;

    // 0x1411cb54a: mov r15, rsi
    r15 = v12588;

    // 0x1411cb557: add rsi, r15
    rsi = t292;

    // 0x1411cb55a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9328;

    // 0x1411cb561: sub r15, r10
    r15 = t293;

    // 0x1411cb564: sub r15, rdx
    r15 = v12610;

    // 0x1411cb56b: sub r15, rcx
    r15 = v12618;

    // 0x1411cb56e: sub r15, rsi
    r15 = v12630;

    // 0x1411cb57b: add rdx, r15
    rdx = t294;

    // 0x1411cb57e: add rcx, rax
    rcx = v12548;

    // 0x1411cb581: add rcx, rsi
    rcx = v12656;

    // 0x1411cb58e: add rax, rcx
    rax = t295;

    // 0x1411cb591: mov r15, qword ptr [rbp - 0x48]
    r15 = v9299;

    // 0x1411cb599: add rax, rdx
    rax = v12674;

    // 0x1411cb59c: mov r12, r13
    r12 = v12106;

    // 0x1411cb5be: add rcx, rax
    rcx = v12715;

    // 0x1411cb5e0: add rcx, rax
    rcx = v12742;

    // 0x1411cb605: add rax, rcx
    rax = v12765;

    // 0x1411cb62a: mov rdx, r9
    rdx = v12265;

    // 0x1411cb62d: imul r10, r9
    r10 = t296;

    // 0x1411cb63b: add rcx, r10
    rcx = t297;

    // 0x1411cb642: sub r10, rcx
    r10 = v12812;

    // 0x1411cb645: lea rsi, [r10 + rax]
    rsi = t298;

    // 0x1411cb64d: sub r10, rsi
    r10 = v12830;

    // 0x1411cb65a: add rdi, r10
    rdi = t299;

    // 0x1411cb661: imul rdx, rax
    rdx = t300;

    // 0x1411cb665: sub r10, rdi
    r10 = v12844;

    // 0x1411cb668: add rax, r10
    rax = t301;

    // 0x1411cb66f: sub r10, rax
    r10 = v12870;

    // 0x1411cb67c: add r8, r10
    r8 = t302;

    // 0x1411cb684: sub r10, r8
    r10 = v12890;

    // 0x1411cb691: add r9, r10
    r9 = t303;

    // 0x1411cb698: add rdx, qword ptr [rbp - 0x80]
    rdx = t304;

    // 0x1411cb69c: add rdx, rcx
    rdx = v12934;

    // 0x1411cb69f: add rdx, rsi
    rdx = v12942;

    // 0x1411cb6a2: add rdx, rdi
    rdx = v12950;

    // 0x1411cb6a5: add rdx, rax
    rdx = v12958;

    // 0x1411cb6a8: add rdx, r8
    rdx = v12966;

    // 0x1411cb6ab: add rdx, r9
    rdx = v12974;

    // 0x1411cb6b8: add rax, rdx
    rax = t305;

    // 0x1411cb6bb: add rax, qword ptr [rbp - 0x40]
    rax = t306;

    // 0x1411cb6c6: pop rbp
    rbp = v2057;

    // 0x1404554fd: mov rsp, r12
    rsp = v12696;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11282;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11295;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11308;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11167;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12098;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12164;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12226;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12477;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13040;

    // 0x14014ff7b: mov rax, rcx
    rax = v13034;

    // 0x14014ff88: mov r10, rsi
    r10 = v13168;

    // 0x14014ff8b: imul r10, r8
    r10 = t307;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13176;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t308;

    // 0x14014ff96: mov rcx, r10
    rcx = v13176;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t309;

    // 0x14014ff9d: shr rbx, cl
    rbx = t310;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13090;

    // 0x14014ffa3: xor rbx, r10
    rbx = t311;

    // 0x14014ffa6: imul rbx, r8
    rbx = t312;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t313;

    // 0x14014ffad: shl rax, 0x30
    rax = t314;

    // 0x14014ffb1: or rax, r9
    rax = t315;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t316;

    // 0x14014ffc9: neg rcx
    rcx = t317;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t318;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t319;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t320;

    // 0x14014fff8: imul rdx, rbx
    rdx = t321;

    // 0x140150003: sub r9, rdx
    r9 = t322;

    // 0x140150006: mov rdx, rax
    rdx = v13232;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x140431891: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff6e6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff6e7c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ff6e8e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140ff6ea0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140ff6eb5: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1411c983d: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411c9850: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1411c986c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x82;
    *(uint8_t*)0x7fff001fedde = 0x2a;
    *(uint8_t*)0x7fff001feddd = 0xea;
    *(uint8_t*)0x7fff001feddc = 0x25;
    *(uint8_t*)0x7fff001feddb = 0x43;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v2848;

    // 0x1411c987d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2863;

    // 0x1411c9888: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x1411c9899: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2904;

    // 0x1411c98d6: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2844;

    // 0x1411c98e4: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t407;
    *(uint8_t*)0x7fff001fec4e = t408;
    *(uint8_t*)0x7fff001fec4d = t409;
    *(uint8_t*)0x7fff001fec4c = t410;
    *(uint8_t*)0x7fff001fec4b = t411;
    *(uint8_t*)0x7fff001fec4a = t412;
    *(uint8_t*)0x7fff001fec49 = t413;
    *(uint64_t*)0x7fff001fec48 = v2846;

    // 0x1411c9906: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x1411c994f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3125;

    // 0x1411c9958: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe00400;

    // 0x1411c9983: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1411c998d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x1411c9996: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1411c999f: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x1411c99d4: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3222;

    // 0x1411c99ec: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffe00019;

    // 0x1411c99f8: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fffe7;

    // 0x1411c9a7d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x906f5d1705bc9937;

    // 0x1411c9abc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe07c552f67032d1a;

    // 0x1411c9afe: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35dbcbfd8fe992e9;

    // 0x1411c9b04: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1411c9b2d: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1411c9b38: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3771;

    // 0x1411c9b43: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3791;

    // 0x1411c9b6e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c9b9c: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c9ba5: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c9bdd: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c9be9: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c9c6c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf9db890cded7beb1;

    // 0x1411c9cab: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf349b77507461d47;

    // 0x1411c9ce9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa8a0cde2e94f6cf7;

    // 0x1411c9cf4: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1411c9cfd: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1411c9d05: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4397;

    // 0x1411c9d22: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4415;

    // 0x1411c9d34: cmp r15, rax
    *(bytes<0>*)<sym> = 0xff4cec049c9e011f;

    // 0x1411c9d48: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xff4cec049c9e0120;

    // 0x1411c9d77: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4478;

    // 0x1411c9e56: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4730;

    // 0x1411c9e93: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4853;

    // 0x1411c9ee5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xffa830641b3de805;

    // 0x1411c9eeb: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xab;
    *(uint8_t*)0x7fff001fecfe = 0xc0;
    *(uint8_t*)0x7fff001fecfd = 0x42;
    *(uint8_t*)0x7fff001fecfc = 0xcd;
    *(uint8_t*)0x7fff001fecfb = 0x8e;
    *(uint8_t*)0x7fff001fecfa = 0xfa;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v4968;

    // 0x1411c9ef6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t414;
    *(uint8_t*)0x7fff001fed76 = t415;
    *(uint8_t*)0x7fff001fed75 = t416;
    *(uint8_t*)0x7fff001fed74 = t417;
    *(uint8_t*)0x7fff001fed73 = t418;
    *(uint8_t*)0x7fff001fed72 = t419;
    *(uint8_t*)0x7fff001fed71 = t420;
    *(uint64_t*)0x7fff001fed70 = v4981;

    // 0x1411c9f01: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t421;
    *(uint8_t*)0x7fff001fed56 = t422;
    *(uint8_t*)0x7fff001fed55 = t423;
    *(uint8_t*)0x7fff001fed54 = t424;
    *(uint8_t*)0x7fff001fed53 = t425;
    *(uint8_t*)0x7fff001fed52 = t426;
    *(uint8_t*)0x7fff001fed51 = t427;
    *(uint64_t*)0x7fff001fed50 = v4994;

    // 0x1411c9f0c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t428;
    *(uint8_t*)0x7fff001fed6e = t429;
    *(uint8_t*)0x7fff001fed6d = t430;
    *(uint8_t*)0x7fff001fed6c = t431;
    *(uint8_t*)0x7fff001fed6b = t432;
    *(uint8_t*)0x7fff001fed6a = t433;
    *(uint8_t*)0x7fff001fed69 = t434;
    *(uint64_t*)0x7fff001fed68 = v5007;

    // 0x1411c9f1a: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t435;
    *(uint8_t*)0x7fff001fecae = t436;
    *(uint8_t*)0x7fff001fecad = t437;
    *(uint8_t*)0x7fff001fecac = t438;
    *(uint8_t*)0x7fff001fecab = t439;
    *(uint8_t*)0x7fff001fecaa = t440;
    *(uint8_t*)0x7fff001feca9 = t441;
    *(uint64_t*)0x7fff001feca8 = v5020;

    // 0x1411c9f28: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5033;

    // 0x1411c9f36: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t442;
    *(uint8_t*)0x7fff001fec9e = t443;
    *(uint8_t*)0x7fff001fec9d = t444;
    *(uint8_t*)0x7fff001fec9c = t445;
    *(uint8_t*)0x7fff001fec9b = t446;
    *(uint8_t*)0x7fff001fec9a = t447;
    *(uint8_t*)0x7fff001fec99 = t448;
    *(uint64_t*)0x7fff001fec98 = v5046;

    // 0x1411c9f44: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t449;
    *(uint8_t*)0x7fff001fed06 = t450;
    *(uint8_t*)0x7fff001fed05 = t451;
    *(uint8_t*)0x7fff001fed04 = t452;
    *(uint8_t*)0x7fff001fed03 = t453;
    *(uint8_t*)0x7fff001fed02 = t454;
    *(uint8_t*)0x7fff001fed01 = t455;
    *(uint64_t*)0x7fff001fed00 = v5059;

    // 0x1411c9f52: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t456;
    *(uint8_t*)0x7fff001fec7e = t457;
    *(uint8_t*)0x7fff001fec7d = t458;
    *(uint8_t*)0x7fff001fec7c = t459;
    *(uint8_t*)0x7fff001fec7b = t460;
    *(uint8_t*)0x7fff001fec7a = t461;
    *(uint8_t*)0x7fff001fec79 = t462;
    *(uint64_t*)0x7fff001fec78 = v5072;

    // 0x1411c9f60: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t463;
    *(uint8_t*)0x7fff001fee0e = t464;
    *(uint8_t*)0x7fff001fee0d = t465;
    *(uint8_t*)0x7fff001fee0c = t466;
    *(uint8_t*)0x7fff001fee0b = t467;
    *(uint8_t*)0x7fff001fee0a = t468;
    *(uint8_t*)0x7fff001fee09 = t469;
    *(uint64_t*)0x7fff001fee08 = v5085;

    // 0x1411c9f6b: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t470;
    *(uint8_t*)0x7fff001fec6e = t471;
    *(uint8_t*)0x7fff001fec6d = t472;
    *(uint8_t*)0x7fff001fec6c = t473;
    *(uint8_t*)0x7fff001fec6b = t474;
    *(uint8_t*)0x7fff001fec6a = t475;
    *(uint8_t*)0x7fff001fec69 = t476;
    *(uint64_t*)0x7fff001fec68 = v5098;

    // 0x1411c9f79: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x8a;
    *(uint8_t*)0x7fff001fec86 = 0x57;
    *(uint8_t*)0x7fff001fec85 = 0x84;
    *(uint8_t*)0x7fff001fec84 = 0x3b;
    *(uint8_t*)0x7fff001fec83 = 0xda;
    *(uint8_t*)0x7fff001fec82 = 0x6c;
    *(uint8_t*)0x7fff001fec81 = 0xdf;
    *(uint64_t*)0x7fff001fec80 = v5111;

    // 0x1411c9f87: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x81;
    *(uint8_t*)0x7fff001fec66 = 0x64;
    *(uint8_t*)0x7fff001fec65 = 0xf2;
    *(uint8_t*)0x7fff001fec64 = 0x8f;
    *(uint8_t*)0x7fff001fec63 = 0xd1;
    *(uint8_t*)0x7fff001fec62 = 0xf5;
    *(uint8_t*)0x7fff001fec61 = 0xc3;
    *(uint64_t*)0x7fff001fec60 = v5124;

    // 0x1411c9f9c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5139;

    // 0x1411c9fae: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5154;

    // 0x1411c9fc2: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5171;

    // 0x1411c9fe5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd8333a67b27570b8;

    // 0x1411c9fec: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5221;

    // 0x1411ca01e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5285;

    // 0x1411ca064: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5361;

    // 0x1411ca0aa: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5437;

    // 0x1411ca0f0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5513;

    // 0x1411ca136: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5589;

    // 0x1411ca17c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5665;

    // 0x1411ca1ca: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5747;

    // 0x1411ca1dc: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x8;

    // 0x1411ca1e9: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fedaf = 0xe3;
    *(uint8_t*)0x7fff001fedae = 0x38;
    *(uint8_t*)0x7fff001fedad = 0xa6;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v5689;

    // 0x1411ca1fe: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5189;

    // 0x1411ca216: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5269;

    // 0x1411ca230: cmp r8, 0xc
    *(bytes<0>*)<sym> = 0x400;

    // 0x1411ca2c6: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca2d4: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca2e8: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca2ef: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x30eb7;

    // 0x1411ca320: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x1411ca327: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v5793;

    // 0x1411ca382: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x4f;
    *(uint8_t*)0x7fff001feca3 = 0x3f;
    *(uint8_t*)0x7fff001feca2 = 0x56;
    *(uint8_t*)0x7fff001feca1 = 0x35;
    *(uint64_t*)0x7fff001feca0 = v6370;

    // 0x1411ca39c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6455;

    // 0x1411ca3e2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca3e9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x23500;

    // 0x1411ca408: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6625;

    // 0x1411ca40f: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x800;

    // 0x1411ca416: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xfffe3500;

    // 0x1411ca43a: cmp rax, r11
    *(bytes<0>*)<sym> = 0x14;

    // 0x1411ca488: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6741;

    // 0x1411ca497: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6842;

    // 0x1411ca4b3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6877;

    // 0x1411ca4e5: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca4f1: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca509: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x3;
    *(uint8_t*)0x7fff001fecc1 = 0x47;
    *(uint64_t*)0x7fff001fecc0 = v7009;

    // 0x1411ca510: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca517: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca523: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7067;

    // 0x1411ca53f: cmp rax, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x18;

    // 0x1411ca551: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v7123;

    // 0x1411ca563: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7151;

    // 0x1411ca57b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7184;

    // 0x1411ca5ab: mov eax, eax
    *(bytes<0>*)<sym> = t477;

    // 0x1411ca5bc: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t478;

    // 0x1411ca5c3: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t479;
    *(uint8_t*)0x7fff001fecb6 = t480;
    *(uint8_t*)0x7fff001fecb5 = t481;
    *(uint8_t*)0x7fff001fecb4 = t482;
    *(uint8_t*)0x7fff001fecb3 = t483;
    *(uint8_t*)0x7fff001fecb2 = t484;
    *(uint8_t*)0x7fff001fecb1 = t485;
    *(uint64_t*)0x7fff001fecb0 = v7232;

    // 0x1411ca5dc: mov esi, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1411ca5df: shr esi, 0x12
    *(bytes<0>*)<sym> = t487;

    // 0x1411ca5ec: mov ecx, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1411ca5f4: and ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1411ca5f6: and edx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1411ca600: and ebx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1411ca602: add ebx, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1411ca604: add eax, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x1411ca607: neg ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1411ca609: lea r9d, [r11 + rbx]
    *(bytes<0>*)<sym> = t494;

    // 0x1411ca60d: add r9d, 0xc6c7
    *(bytes<0>*)<sym> = t495;

    // 0x1411ca617: and ebx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1411ca619: and eax, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1411ca61b: cmp edx, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1411ca62c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ca643: and r9d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1411ca646: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t499;
    *(uint8_t*)0x7fff001fece6 = t500;
    *(uint8_t*)0x7fff001fece5 = t501;
    *(uint8_t*)0x7fff001fece4 = t502;
    *(uint8_t*)0x7fff001fece3 = t503;
    *(uint8_t*)0x7fff001fece2 = t504;
    *(uint8_t*)0x7fff001fece1 = t505;
    *(uint64_t*)0x7fff001fece0 = v7479;

    // 0x1411ca64d: mov esi, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1411ca650: and esi, 0x1d50
    *(bytes<0>*)<sym> = t507;

    // 0x1411ca659: cmp r9d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1411ca665: cmp eax, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1411ca66c: lea eax, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t510;

    // 0x1411ca670: sub r14d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1411ca673: shl r14d, 0x12
    *(bytes<0>*)<sym> = t512;

    // 0x1411ca677: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v7561;

    // 0x1411ca6c3: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1411ca72b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xe5;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x5c;
    *(uint8_t*)0x7fff001fed9b = 0x99;
    *(uint8_t*)0x7fff001fed9a = 0x5e;
    *(uint8_t*)0x7fff001fed99 = 0xae;
    *(uint64_t*)0x7fff001fed98 = v7778;

    // 0x1411ca7a4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x14;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v7914;

    // 0x1411ca882: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t520;
    *(uint8_t*)0x7fff001fed7e = t521;
    *(uint8_t*)0x7fff001fed7d = t522;
    *(uint8_t*)0x7fff001fed7c = t523;
    *(uint8_t*)0x7fff001fed7b = t524;
    *(uint8_t*)0x7fff001fed7a = t525;
    *(uint8_t*)0x7fff001fed79 = t526;
    *(uint64_t*)0x7fff001fed78 = v8171;

    // 0x1411ca8d8: cmp rbx, rax
    *(bytes<0>*)<sym> = t527;

    // 0x1411ca8e3: and eax, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1411ca8e5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v8288;

    // 0x1411ca9f6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8599;

    // 0x1411caa14: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8635;

    // 0x1411caa2a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8671;

    // 0x1411caa5c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8738;

    // 0x1411caa6e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x47;
    *(uint8_t*)0x7fff001fed86 = 0xe6;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0x5;
    *(uint8_t*)0x7fff001fed83 = 0x73;
    *(uint8_t*)0x7fff001fed82 = 0x5d;
    *(uint8_t*)0x7fff001fed81 = 0x3b;
    *(uint64_t*)0x7fff001fed80 = v8767;

    // 0x1411caa75: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8627;

    // 0x1411caab2: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8860;

    // 0x1411cab7c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9091;

    // 0x1411cabf8: cmp r15, rax
    *(bytes<0>*)<sym> = t536;

    // 0x1411cac0d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9226;

    // 0x1411cac1f: lea eax, [rdx + rax + 0x75400000]
    *(bytes<0>*)<sym> = t537;

    // 0x1411cac26: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t538;
    *(uint8_t*)0x7fff001fedca = t539;
    *(uint8_t*)0x7fff001fedc9 = t540;
    *(uint32_t*)0x7fff001fedc8 = v9243;

    // 0x1411cac5b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9299;

    // 0x1411cac69: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t541;
    *(uint8_t*)0x7fff001fed8e = t542;
    *(uint8_t*)0x7fff001fed8d = t543;
    *(uint8_t*)0x7fff001fed8c = t544;
    *(uint8_t*)0x7fff001fed8b = t545;
    *(uint8_t*)0x7fff001fed8a = t546;
    *(uint8_t*)0x7fff001fed89 = t547;
    *(uint64_t*)0x7fff001fed88 = v9328;

    // 0x1411cacbb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t548;
    *(uint8_t*)0x7fff001fedf6 = t549;
    *(uint8_t*)0x7fff001fedf5 = t550;
    *(uint8_t*)0x7fff001fedf4 = t551;
    *(uint8_t*)0x7fff001fedf3 = t552;
    *(uint8_t*)0x7fff001fedf2 = t553;
    *(uint8_t*)0x7fff001fedf1 = t554;
    *(uint64_t*)0x7fff001fedf0 = v9446;

    // 0x1411cacdf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9485;

    // 0x1411cad3b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9603;

    // 0x1411cad56: mov r10d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1411cad59: and r10d, edi
    *(bytes<0>*)<sym> = t556;

    // 0x1411cad62: mov ecx, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1411cad65: and ecx, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x1411cad68: add ecx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1411cad6a: add r15d, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1411cad6d: and r15d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1411cad70: neg ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1411cad72: add ecx, r14d
    *(bytes<0>*)<sym> = t562;

    // 0x1411cad75: add ecx, 0xe4b37a
    *(bytes<0>*)<sym> = t563;

    // 0x1411cad7b: and ecx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x1411cad84: mov esi, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1411cad86: and esi, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1411cad8f: and r8d, 0xa8519c
    *(bytes<0>*)<sym> = t567;

    // 0x1411cad98: cmp ecx, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x1411cadad: mov dword ptr [r9 + r11], r12d
    *(uint8_t*)0x7fff001fedab = t538;
    *(uint8_t*)0x7fff001fedaa = t539;
    *(uint8_t*)0x7fff001feda9 = t540;
    *(uint32_t*)0x7fff001feda8 = v9243;

    // 0x1411cadb1: cmp r15d, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x1411cadb4: adc edx, 0x15428ce
    *(bytes<0>*)<sym> = t570;

    // 0x1411cadbd: sub r10d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1411cadc0: sub r10d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x1411cadcd: and r9d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1411cadd0: and edx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1411cade0: and r10d, 0x28a1
    *(bytes<0>*)<sym> = t575;

    // 0x1411cade7: or r8d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1411cadea: neg r8d
    *(bytes<0>*)<sym> = t577;

    // 0x1411cadf0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t578;

    // 0x1411cadfb: and r11d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x1411cae00: cmp r9d, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1411cae1e: mov qword ptr [r8 + r9], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9945;

    // 0x1411cae22: or ebx, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x1411cae25: add ebx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x1411cae28: cmp edx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1411cae2e: sub edi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1411cae3d: add edi, 0x3450
    *(bytes<0>*)<sym> = t585;

    // 0x1411cae83: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t586;
    *(uint8_t*)0x7fff001fed76 = t587;
    *(uint8_t*)0x7fff001fed75 = t588;
    *(uint8_t*)0x7fff001fed74 = t589;
    *(uint8_t*)0x7fff001fed73 = t590;
    *(uint8_t*)0x7fff001fed72 = t591;
    *(uint8_t*)0x7fff001fed71 = t592;
    *(uint64_t*)0x7fff001fed70 = v10108;

    // 0x1411caede: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xf3;
    *(uint8_t*)0x7fff001fed4e = 0x40;
    *(uint8_t*)0x7fff001fed4d = 0x95;
    *(uint8_t*)0x7fff001fed4c = 0xa6;
    *(uint8_t*)0x7fff001fed4b = 0x53;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v10194;

    // 0x1411caf2d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10345;

    // 0x1411caf3b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t593;
    *(uint8_t*)0x7fff001fed96 = t594;
    *(uint8_t*)0x7fff001fed95 = t595;
    *(uint8_t*)0x7fff001fed94 = t596;
    *(uint8_t*)0x7fff001fed93 = t597;
    *(uint8_t*)0x7fff001fed92 = t598;
    *(uint8_t*)0x7fff001fed91 = t599;
    *(uint64_t*)0x7fff001fed90 = v10367;

    // 0x1411caf67: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t600;
    *(uint8_t*)0x7fff001fed6e = t601;
    *(uint8_t*)0x7fff001fed6d = t602;
    *(uint8_t*)0x7fff001fed6c = t603;
    *(uint8_t*)0x7fff001fed6b = t604;
    *(uint8_t*)0x7fff001fed6a = t605;
    *(uint8_t*)0x7fff001fed69 = t606;
    *(uint64_t*)0x7fff001fed68 = v10432;

    // 0x1411caf7c: or eax, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x1411caf7f: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t607;

    // 0x1411caf91: and ebx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1411cafa7: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t609;

    // 0x1411cafab: or ecx, edx
    *(bytes<0>*)<sym> = t609;

    // 0x1411cafb0: cmp eax, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x1411cafb8: cmp esi, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x1411cafbd: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = t611;

    // 0x1411cafc0: add r8d, r15d
    *(bytes<0>*)<sym> = t612;

    // 0x1411cafc6: sub r8d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1411cafc9: sub r8d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1411cafdb: and r9d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1411cafde: and r10d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1411cafea: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1411caff4: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t617;

    // 0x1411caff8: or r14d, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x1411caffe: cmp edi, r9d
    *(bytes<0>*)<sym> = t618;

    // 0x1411cb005: mov dword ptr [rbp - 0x68], r15d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t619;

    // 0x1411cb009: add edx, r15d
    *(bytes<0>*)<sym> = t620;

    // 0x1411cb00e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t621;

    // 0x1411cb017: mov edi, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x1411cb019: and edi, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x1411cb01c: or edi, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x1411cb022: cmp r10d, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x1411cb029: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t611;

    // 0x1411cb02c: add ecx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x1411cb02e: neg ecx
    *(bytes<0>*)<sym> = t627;

    // 0x1411cb033: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t628;

    // 0x1411cb04a: mov ecx, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x1411cb04d: and ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1411cb04f: or ecx, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x1411cb052: add eax, edi
    *(bytes<0>*)<sym> = t632;

    // 0x1411cb05d: and r10d, r9d
    *(bytes<0>*)<sym> = t633;

    // 0x1411cb060: sub eax, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x1411cb063: sub eax, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1411cb065: and r9d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1411cb07b: mov edx, r13d
    *(bytes<0>*)<sym> = t637;

    // 0x1411cb086: cmp dword ptr [rbp - 0x70], r10d
    *(bytes<0>*)<sym> = t638;

    // 0x1411cb093: add edi, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x1411cb096: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t640;

    // 0x1411cb0a7: cmp r9d, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x1411cb0b4: add ecx, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x1411cb0b7: neg ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1411cb0b9: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t644;

    // 0x1411cb0c9: movzx eax, cl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1411cb100: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t647;
    *(uint8_t*)0x7fff001fee06 = t648;
    *(uint8_t*)0x7fff001fee05 = t649;
    *(uint8_t*)0x7fff001fee04 = t650;
    *(uint8_t*)0x7fff001fee03 = t533;
    *(uint8_t*)0x7fff001fee02 = t534;
    *(uint8_t*)0x7fff001fee01 = t535;
    *(uint64_t*)0x7fff001fee00 = v11135;

    // 0x1411cb136: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cb13f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cb151: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411cb15e: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v11269;

    // 0x1411cb168: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v11282;

    // 0x1411cb173: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v11295;

    // 0x1411cb17e: mov qword ptr [rcx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t672;
    *(uint8_t*)0x7fff001fee96 = t673;
    *(uint8_t*)0x7fff001fee95 = t674;
    *(uint8_t*)0x7fff001fee94 = t675;
    *(uint8_t*)0x7fff001fee93 = t676;
    *(uint8_t*)0x7fff001fee92 = t677;
    *(uint8_t*)0x7fff001fee91 = t678;
    *(uint64_t*)0x7fff001fee90 = v11308;

    // 0x1411cb182: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v11167;

    // 0x1411cb1c2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11380;

    // 0x1411cb2b2: mov esi, edi
    *(bytes<0>*)<sym> = t686;

    // 0x1411cb2df: and r10d, edi
    *(bytes<0>*)<sym> = t687;

    // 0x1411cb2f4: mov eax, esi
    *(bytes<0>*)<sym> = t688;

    // 0x1411cb2f6: and eax, 0xed0cf05
    *(bytes<0>*)<sym> = t689;

    // 0x1411cb2fb: add eax, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1411cb3ac: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12098;

    // 0x1411cb3ef: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v12164;

    // 0x1411cb42e: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t698;
    *(uint8_t*)0x7fff001fef66 = t699;
    *(uint8_t*)0x7fff001fef65 = t700;
    *(uint8_t*)0x7fff001fef64 = t701;
    *(uint8_t*)0x7fff001fef63 = t702;
    *(uint8_t*)0x7fff001fef62 = t703;
    *(uint8_t*)0x7fff001fef61 = t704;
    *(uint64_t*)0x7fff001fef60 = v12226;

    // 0x1411cb4e2: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v12477;

    // 0x1411cb59f: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v12688;

    // 0x1411cb5c1: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12717;

    // 0x1411cb5e3: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12744;

    // 0x1411cb608: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v12779;

    // 0x140455500: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x140455505;

    // 0x14045550d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x140455511;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t719;
    *(uint8_t*)0x7fff001feff6 = t720;
    *(uint8_t*)0x7fff001feff5 = t721;
    *(uint8_t*)0x7fff001feff4 = t722;
    *(uint8_t*)0x7fff001feff3 = t723;
    *(uint8_t*)0x7fff001feff2 = t724;
    *(uint8_t*)0x7fff001feff1 = t725;
    *(uint64_t*)0x7fff001feff0 = v13046;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t726;
    *(uint8_t*)0x7fff001fefee = t727;
    *(uint8_t*)0x7fff001fefed = t728;
    *(uint8_t*)0x7fff001fefec = t729;
    *(uint8_t*)0x7fff001fefeb = t730;
    *(uint8_t*)0x7fff001fefea = t731;
    *(uint8_t*)0x7fff001fefe9 = t732;
    *(uint64_t*)0x7fff001fefe8 = v13054;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t733;
    *(uint8_t*)0x7fff001fefe6 = t734;
    *(uint8_t*)0x7fff001fefe5 = t735;
    *(uint8_t*)0x7fff001fefe4 = t736;
    *(uint8_t*)0x7fff001fefe3 = t737;
    *(uint8_t*)0x7fff001fefe2 = t738;
    *(uint8_t*)0x7fff001fefe1 = t739;
    *(uint64_t*)0x7fff001fefe0 = v13086;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v13084;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;
```
