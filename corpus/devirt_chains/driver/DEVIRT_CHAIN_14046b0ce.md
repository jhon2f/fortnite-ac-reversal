# Devirtualized pseudocode — chain driver_14046b0ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046b0ce` |
| seed | `0x6c8ce59c24370cb3` |
| insns_emulated | `4000` |
| expected_insns | `6773` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14231f2e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3430 |
| raw mem_writes | 3773 |
| stmts after lifting | 7203 |
| constant-only writes before fold | 3808 |
| constant-only writes after fold  | 3808 |
| byte-stores coalesced | 329 |
| stmts killed by DCE | 2757 |
| CSE duplicate RHS avoided | 254 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x25d87800
   rcx = 0x24bb0f
   rdx = 0x7ffff
   r12 = 0x3b1eb9
   r13 = 0x5e9
   rsp = 0x7fff001febd0
   rip = 0x14231f2e3
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x8 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x23)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x23)
    t7 = (v2842 | v2809)
    t8 = (v2953 - v2849)
    t9 = (v2969 ^ v2967)
   t10 = (v2971 * v2967)
   t11 = (v2982 >> 0x3c)
   t12 = (v2991 >> 0x20)
   t13 = (v2993 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
   t14 = (v3009 ^ v3007)
   t15 = (v3011 * v3007)
   t16 = (v3022 >> 0x3c)
   t17 = (v3031 >> 0x20)
   t18 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t19 = (v3000 ^ v2978)
   t20 = (v3047 * v2967)
   t21 = (v3040 ^ v3018)
   t22 = (v3058 * v3007)
   t23 = (v3065 ^ v3054)
   t24 = (v3076 + v3069)
   t25 = (v3088 ^ v3086)
   t26 = (v3090 * v3086)
   t27 = (v3101 >> 0x3c)
   t28 = (v3110 >> 0x20)
   t29 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t30 = (v3119 ^ v3097)
   t31 = (v3126 * v3086)
   t32 = (v3133 ^ v3054)
   t33 = (v3144 ^ v3137)
   t34 = (v3155 ^ v3153)
   t35 = (v3157 * v3153)
   t36 = (v3168 >> 0x3c)
   t37 = (v3177 >> 0x20)
   t38 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t39 = (v3186 ^ v3164)
   t40 = (v3193 * v3153)
   t41 = (v3200 ^ v3054)
   t42 = (v3211 ^ v3204)
   t43 = (v3213 | v3146)
   t44 = concat(0x0, ((v3232 == 1) ? 0x1 : 0x0))
   t45 = (v2792 ^ v3236)
   t46 = (v3238 * v3236)
   t47 = (v3249 >> 0x3c)
   t48 = (v3258 >> 0x20)
   t49 = (v3260 >> (zext<64>(extract<7:0>(v3251)) & 0x3f))
   t50 = (v3267 ^ v3245)
   t51 = (v3274 * v3236)
   t52 = (v3281 ^ v3054)
   t53 = concat(0x0, ((v3300 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3306)
   t55 = (v3307 * v3078)
   t56 = (v3329 + v3314)
   t57 = (v7037 >> 0x2)
   t58 = zext<?>(v7046)
   t59 = zext<?>(v7105)
   t60 = zext<?>(v7113)
   t61 = zext<?>(v7123)
   t62 = zext<?>(v7131)
   t63 = zext<?>(v7140)
   t64 = zext<?>(v7149)
   t65 = zext<?>(v7152)
   t66 = zext<?>(v7163)
   t67 = zext<?>(v7168)
   t68 = zext<?>(v7176)
   t69 = zext<?>(v7184)
   t70 = zext<?>(v7231)
   t71 = zext<?>(v7252)
   t72 = zext<?>(v7285)
   t73 = zext<?>(v7336)
   t74 = concat(0x0, ((v7361 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v7401)
   t76 = zext<?>(v7409)
   t77 = zext<?>(v7416)
   t78 = zext<?>(v7424)
   t79 = zext<?>(v7433)
   t80 = concat(0x0, (((~(v7457) & ~(v7461)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7467)
   t82 = zext<?>(v7478)
   t83 = zext<?>(v7487)
   t84 = zext<?>(v7498)
   t85 = zext<?>(v7506)
   t86 = zext<?>(v7525)
   t87 = zext<?>(v7533)
   t88 = zext<?>(v7585)
   t89 = zext<?>(v7622)
   t90 = concat(0x0, ((v7808 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v7812)
   t92 = concat(0x0, ((v7831 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7839)
   t94 = zext<?>(v7847)
   t95 = zext<?>(v7855)
   t96 = zext<?>(v7858)
   t97 = zext<?>(v7873)
   t98 = concat(extract<63:16>(v7874), (extract<15:0>(v7463) + extract<15:0>(v7433)))
   t99 = concat(0x0, ((v7882 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7886)
  t101 = concat(0x0, (((~(v7903) & ~(v7907)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7911)
  t103 = zext<?>(v7919)
  t104 = zext<?>(v7928)
  t105 = zext<?>(v7937)
  t106 = zext<?>(v7946)
  t107 = zext<?>(v7969)
  t108 = zext<?>(v8794)
  t109 = concat(extract<63:8>(v8810), extract<7:0>(v8794))
  t110 = zext<?>(v8892)
  t111 = concat(extract<63:8>(v8893), 0x0)
  t112 = zext<?>(v8926)
  t113 = concat(extract<63:8>(v8927), (extract<7:0>(v8794) & 0x1))
  t114 = concat(extract<63:8>(v8927), (0x2 * (extract<7:0>(v8794) & 0x1)))
  t115 = concat(extract<63:8>(v8810), (extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))))
  t116 = zext<?>(v8952)
  t117 = concat(extract<63:8>(v8953), (extract<7:0>((0x1 + v8944)) & 0x2))
  t118 = concat(extract<63:8>(v8810), ((extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))) - (extract<7:0>((0x1 + v8944)) & 0x2)))
  t119 = zext<?>(v9180)
  t120 = zext<?>(v9199)
  t121 = concat(extract<63:8>(v9200), (extract<7:0>((0x3 + v8962)) & 0x1f))
  t122 = concat(extract<63:8>(v8810), (((extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))) - (extract<7:0>((0x1 + v8944)) & 0x2)) + 0x2))
  t123 = concat(extract<63:8>(v8810), ((((extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))) - (extract<7:0>((0x1 + v8944)) & 0x2)) + 0x2) & 0x1f))
  t124 = concat(extract<63:8>(v9181), ((v9230 == 0) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v9181), (((v9230 == 0) ? 0x1 : 0x0) - zext<?>(v9236)))
  t126 = concat(extract<63:8>(v9181), ((((v9230 == 0) ? 0x1 : 0x0) - zext<?>(v9236)) << 0x5))
  t127 = concat(extract<63:8>(v9181), (((((v9230 == 0) ? 0x1 : 0x0) - zext<?>(v9236)) << 0x5) | (extract<7:0>((0x3 + v8962)) & 0x1f)))
  t128 = zext<?>(v9272)
  t129 = zext<?>(v9280)
  t130 = zext<?>(v9289)
  t131 = zext<?>(v9300)
  t132 = zext<?>(v9320)
  t133 = zext<?>(v9335)
  t134 = concat(0x0, (((~(v10240) & ~(v10244)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v10624)
  t136 = zext<?>(v10653)
  t137 = concat(0x0, ((v10679 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v10709) & ~(v10713)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v10927)
  t140 = zext<?>(v10943)
  t141 = zext<?>(v10954)
  t142 = concat(0x0, (((~(v10984) & ~(v10988)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v10992)
  t144 = zext<?>(v11002)
  t145 = zext<?>(v11010)
  t146 = zext<?>(v11022)
  t147 = zext<?>(v11039)
  t148 = zext<?>(v11055)
  t149 = zext<?>(v11066)
  t150 = zext<?>(v11075)
  t151 = zext<?>(v11086)
  t152 = zext<?>(v11094)
  t153 = zext<?>(v11131)
  t154 = zext<?>(v11146)
  t155 = zext<?>(v12309)
  t156 = zext<?>(v12312)
  t157 = concat(0x0, ((v12333 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v12337)
  t159 = concat(0x0, (((~(v12358) & ~(v12362)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v12366)
  t161 = concat(0x0, (((~(v12577) & ~(v12581)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, ((v12597 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v12601)
  t164 = zext<?>(v12609)
  t165 = zext<?>(v12765)
  t166 = zext<?>(v12792)
  t167 = concat(0x0, ((v12816 == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, ((v12836 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v12840)
  t170 = zext<?>(v12848)
  t171 = zext<?>(v13032)
  t172 = zext<?>(v13040)
  t173 = zext<?>(v13063)
  t174 = zext<?>(v13071)
  t175 = zext<?>(v13076)
  t176 = zext<?>(v13084)
  t177 = concat(0x0, ((v13107 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v13111)
  t179 = concat(0x0, (((~(v13128) & ~(v13132)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v13136)
  t181 = zext<?>(v13144)
  t182 = zext<?>(v13153)
  t183 = zext<?>(v13162)
  t184 = zext<?>(v13171)
  t185 = zext<?>(v13183)
  t186 = zext<?>(v13191)
  t187 = zext<?>(v13201)
  t188 = concat(extract<63:8>(v13172), (((((v9230 == 0) ? 0x1 : 0x0) - zext<?>(v9236)) << 0x5) | (extract<7:0>((0x3 + v8962)) & 0x1f)))
  t189 = zext<?>(v13212)
  t190 = zext<?>(v13222)
  t191 = zext<?>(v13225)
  t192 = zext<?>(v13233)
  t193 = zext<?>(v13244)
  t194 = zext<?>(v13255)
  t195 = zext<?>(v13263)
  t196 = zext<?>(v13275)
  t197 = zext<?>(v13283)
  t198 = zext<?>(v13295)
  t199 = zext<?>(v13303)
  t200 = zext<?>(v13312)
  t201 = zext<?>(v13321)
  t202 = zext<?>(v13324)
  t203 = zext<?>(v13333)
  t204 = zext<?>(v13340)
  t205 = zext<?>(v13348)
  t206 = zext<?>(v13356)
  t207 = zext<?>(v13366)
  t208 = zext<?>(v13376)
  t209 = zext<?>(v13386)
  t210 = concat(0x0, (((~(v13404) & ~(v13408)) == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v13421) & ~(v13425)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v13429)
  t213 = zext<?>(v13440)
  t214 = zext<?>(v13448)
  t215 = zext<?>(v13457)
  t216 = zext<?>(v13468)
  t217 = concat(0x0, ((v13485 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v13504)
  t219 = zext<?>(v13518)
  t220 = zext<?>(v13529)
  t221 = concat(0x0, (((~(v13546) & ~(v13550)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v13554)
  t223 = zext<?>(v13566)
  t224 = zext<?>(v13571)
  t225 = zext<?>(v13580)
  t226 = zext<?>(v13591)
  t227 = zext<?>(v13599)
  t228 = zext<?>(v13609)
  t229 = zext<?>(v13617)
  t230 = zext<?>(v13627)
  t231 = zext<?>(v13635)
  t232 = zext<?>(v13650)
  t233 = concat(0x0, (((~(v13667) & ~(v13671)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v13675)
  t235 = concat(0x0, ((v13696 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v13700)
  t237 = zext<?>(v13708)
  t238 = concat(0x0, (((~(v13725) & ~(v13729)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v13733)
  t240 = zext<?>(v13742)
  t241 = concat(0x0, ((v13763 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v13767)
  t243 = zext<?>(v13775)
  t244 = zext<?>(v13783)
  t245 = zext<?>(v13792)
  t246 = zext<?>(v13801)
  t247 = zext<?>(v13810)
  t248 = concat(0x0, ((v13831 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v13835)
  t250 = concat(0x0, ((v13854 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v13862)
  t252 = zext<?>(v13870)
  t253 = zext<?>(v13878)
  t254 = zext<?>(v13883)
  t255 = concat(0x0, (((~(v13900) & ~(v13904)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v13908)
  t257 = zext<?>(v13911)
  t258 = zext<?>(v13919)
  t259 = concat(0x0, ((v13940 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v13944)
  t261 = zext<?>(v13952)
  t262 = zext<?>(v13960)
  t263 = zext<?>(v13969)
  t264 = zext<?>(v13978)
  t265 = zext<?>(v13987)
  t266 = zext<?>(v13997)
  t267 = zext<?>(v14005)
  t268 = zext<?>(v14015)
  t269 = zext<?>(v14028)
  t270 = zext<?>(v14036)
  t271 = zext<?>(v14044)
  t272 = zext<?>(v14049)
  t273 = zext<?>(v14054)
  t274 = zext<?>(v14067)
  t275 = zext<?>(v14077)
  t276 = zext<?>(v14090)
  t277 = zext<?>(v14100)
  t278 = zext<?>(v14110)
  t279 = concat(extract<63:16>(v14101), (extract<15:0>(v14100) + zext<?>(v14122)))
  t280 = zext<?>(v14138)
  t281 = zext<?>(v14143)
  t282 = zext<?>(v14153)
  t283 = zext<?>(v14163)
  t284 = zext<?>(v14171)
  t285 = zext<?>(v14182)
  t286 = zext<?>(v14191)
  t287 = concat(extract<63:16>(v14192), (extract<15:0>(v14191) + zext<?>(v14201)))
  t288 = zext<?>(v14217)
  t289 = zext<?>(v14228)
  t290 = zext<?>(v14236)
  t291 = zext<?>(v14244)
  t292 = zext<?>(v14253)
  t293 = zext<?>(v14264)
  t294 = zext<?>(v14272)
  t295 = concat(0x0, (((~(v14289) & ~(v14293)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v14299)
  t297 = concat(extract<63:16>(v14314), (extract<15:0>(v14299) + extract<15:0>(v14295)))
  t298 = concat(0x0, ((v14322 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v14326)
  t300 = zext<?>(v14334)
  t301 = zext<?>(v14343)
  t302 = zext<?>(v14352)
  t303 = zext<?>(v14355)
  t304 = concat(0x0, (((~(v14372) & ~(v14376)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v14380)
  t306 = zext<?>(v14388)
  t307 = zext<?>(v14397)
  t308 = zext<?>(v14405)
  t309 = zext<?>(v14408)
  t310 = zext<?>(v14417)
  t311 = zext<?>(v14425)
  t312 = zext<?>(v14430)
  t313 = concat(0x0, (((~(v14447) & ~(v14451)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v14455)
  t315 = zext<?>(v14464)
  t316 = zext<?>(v14475)
  t317 = zext<?>(v14484)
  t318 = concat(0x0, (((~(v14501) & ~(v14505)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v14509)
  t320 = zext<?>(v14518)
  t321 = concat(0x0, ((v14539 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v14543)
  t323 = zext<?>(v14551)
  t324 = zext<?>(v14559)
  t325 = zext<?>(v14570)
  t326 = zext<?>(v14578)
  t327 = zext<?>(v14588)
  t328 = zext<?>(v14596)
  t329 = zext<?>(v14600)
  t330 = zext<?>(v14603)
  t331 = zext<?>(v14611)
  t332 = zext<?>(v14621)
  t333 = zext<?>(v14629)
  t334 = zext<?>(v14637)
  t335 = zext<?>(v14645)
  t336 = zext<?>(v14654)
  t337 = zext<?>(v14665)
  t338 = zext<?>(v14674)
  t339 = zext<?>(v14682)
  t340 = zext<?>(v14695)
  t341 = zext<?>(v14704)
  t342 = zext<?>(v14712)
  t343 = zext<?>(v14720)
  t344 = zext<?>(v14728)
  t345 = zext<?>(v14737)
  t346 = zext<?>(v14746)
  t347 = zext<?>(v14757)
  t348 = zext<?>(v14768)
  t349 = zext<?>(v14776)
  t350 = concat(extract<63:16>(v14465), ((extract<15:0>(v14464) + 0x407) + zext<?>(v14786)))
  t351 = zext<?>(v14800)
  t352 = zext<?>(v14803)
  t353 = concat(extract<63:16>(v14465), (((extract<15:0>(v14464) + 0x407) + zext<?>(v14786)) - zext<?>(v14815)))
  t354 = zext<?>(v14829)
  t355 = zext<?>(v14832)
  t356 = zext<?>(v14840)
  t357 = zext<?>(v14848)
  t358 = concat(extract<63:16>(v14683), ((extract<15:0>(v14682) + 0x3dc) + zext<?>(v14858)))
  t359 = concat(extract<63:16>(v14683), (((extract<15:0>(v14682) + 0x3dc) + zext<?>(v14858)) - zext<?>(v14874)))
  t360 = zext<?>(v14888)
  t361 = zext<?>(v14898)
  t362 = zext<?>(v14906)
  t363 = zext<?>(v14918)
  t364 = zext<?>(v14926)
  t365 = zext<?>(v14934)
  t366 = zext<?>(v14939)
  t367 = zext<?>(v14944)
  t368 = zext<?>(v14955)
  t369 = zext<?>(v14965)
  t370 = zext<?>(v14970)
  t371 = zext<?>(v14980)
  t372 = concat(0x0, ((v14997 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v15005)
  t374 = zext<?>(v15016)
  t375 = zext<?>(v15023)
  t376 = zext<?>(v15033)
  t377 = concat(extract<63:8>(v15041), (extract<7:0>(v15033) & 0x1))
  t378 = concat(extract<63:8>(v15041), (0x2 * (extract<7:0>(v15033) & 0x1)))
  t379 = zext<?>(v15058)
  t380 = concat(extract<63:8>(v15059), (extract<7:0>((0x1 + v15034)) - (0x2 * (extract<7:0>(v15033) & 0x1))))
  t381 = concat(extract<63:8>(v15071), (extract<7:0>(v15033) & 0x1f))
  t382 = concat(extract<63:8>(v15061), (extract<7:0>((0x1 + v15034)) & 0x1f))
  t383 = zext<?>(v15089)
  t384 = zext<?>(v15097)
  t385 = concat(0x0, ((v15117 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v15121)
  t387 = concat(0x0, ((v15138 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v15146)
  t389 = zext<?>(v15156)
  t390 = zext<?>(v15165)
  t391 = zext<?>(v15182)
  t392 = concat(extract<63:8>(v15090), ((extract<7:0>(v15089) + extract<7:0>((v15166 + v15166))) + zext<?>(v15176)))
  t393 = concat(extract<63:8>(v15059), ((extract<7:0>((0x1 + v15034)) - (0x2 * (extract<7:0>(v15033) & 0x1))) & 0x1f))
  t394 = concat(extract<63:8>(v15090), (((extract<7:0>(v15089) + extract<7:0>((v15166 + v15166))) + zext<?>(v15176)) - zext<?>(v15202)))
  t395 = concat(extract<63:8>(v15090), ((((extract<7:0>(v15089) + extract<7:0>((v15166 + v15166))) + zext<?>(v15176)) - zext<?>(v15202)) << 0x5))
  t396 = concat(extract<63:8>(v15090), (((((extract<7:0>(v15089) + extract<7:0>((v15166 + v15166))) + zext<?>(v15176)) - zext<?>(v15202)) << 0x5) | ((extract<7:0>((0x1 + v15034)) - (0x2 * (extract<7:0>(v15033) & 0x1))) & 0x1f)))
  t397 = zext<?>(v15332)
  t398 = zext<?>(v15340)
  t399 = zext<?>(v15350)
  t400 = zext<?>(v15358)
  t401 = zext<?>(v15366)
  t402 = zext<?>(v15376)
  t403 = zext<?>(v15384)
  t404 = zext<?>(v15392)
  t405 = zext<?>(v15400)
  t406 = zext<?>(v15403)
  t407 = zext<?>(v15413)
  t408 = zext<?>(v15421)
  t409 = zext<?>(v15429)
  t410 = zext<?>(v15439)
  t411 = zext<?>(v15447)
  t412 = zext<?>(v15457)
  t413 = zext<?>(v15482)
  t414 = zext<?>(v15490)
  t415 = zext<?>(v15497)
  t416 = zext<?>(v15516)
  t417 = zext<?>(v15533)
  t418 = zext<?>(v15541)
  t419 = zext<?>(v15551)
  t420 = concat(0x0, (((~(v15568) & ~(v15572)) == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v15578)
  t422 = zext<?>(v15586)
  t423 = zext<?>(v15594)
  t424 = concat(0x0, (((~(v15611) & ~(v15615)) == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v15619)
  t426 = zext<?>(v15628)
  t427 = zext<?>(v15636)
  t428 = zext<?>(v15644)
  t429 = zext<?>(v15647)
  t430 = zext<?>(v15657)
  t431 = zext<?>(v15665)
  t432 = zext<?>(v15676)
  t433 = zext<?>(v15687)
  t434 = zext<?>(v15707)
  t435 = zext<?>(v15715)
  t436 = concat(extract<63:8>(v15716), (extract<7:0>(v15715) | 0x2))
  t437 = zext<?>(v15732)
  t438 = zext<?>(v15740)
  t439 = concat(extract<63:16>(v15756), (extract<15:0>(v15457) + zext<?>(v15750)))
  t440 = zext<?>(v15766)
  t441 = zext<?>(v15769)
  t442 = concat(extract<63:16>(v15756), ((extract<15:0>(v15457) + zext<?>(v15750)) - zext<?>(v15781)))
  t443 = zext<?>(v15815)
  t444 = zext<?>(v15818)
  t445 = zext<?>(v15826)
  t446 = zext<?>(v15834)
  t447 = concat(extract<63:16>(v15637), ((extract<15:0>(v15636) + extract<15:0>(v15574)) + zext<?>(v15844)))
  t448 = concat(extract<63:16>(v15637), (((extract<15:0>(v15636) + extract<15:0>(v15574)) + zext<?>(v15844)) - zext<?>(v15871)))
  t449 = zext<?>(v15905)
  t450 = zext<?>(v15915)
  t451 = zext<?>(v15923)
  t452 = zext<?>(v15931)
  t453 = zext<?>(v15948)
  t454 = zext<?>(v15951)
  t455 = zext<?>(v15959)
  t456 = zext<?>(v15970)
  t457 = zext<?>(v15979)
  t458 = zext<?>(v15987)
  t459 = zext<?>(v16006)
  t460 = zext<?>(v16011)
  t461 = zext<?>(v16019)
  t462 = zext<?>(v16042)
  t463 = zext<?>(v16050)
  t464 = zext<?>(v16060)
  t465 = zext<?>(v16068)
  t466 = zext<?>(v16077)
  t467 = zext<?>(v16086)
  t468 = zext<?>(v16095)
  t469 = zext<?>(v16103)
  t470 = zext<?>(v16108)
  t471 = zext<?>(v16116)
  t472 = zext<?>(v16124)
  t473 = zext<?>(v16134)
  t474 = zext<?>(v16144)
  t475 = zext<?>(v16152)
  t476 = concat(0x0, (((~(v16170) & ~(v16174)) == 1) ? 0x1 : 0x0))
  t477 = concat(0x0, (((~(v16187) & ~(v16191)) == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v16195)
  t479 = zext<?>(v16206)
  t480 = zext<?>(v16214)
  t481 = zext<?>(v16223)
  t482 = zext<?>(v16234)
  t483 = concat(0x0, ((v16261 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v16265)
  t485 = zext<?>(v16276)
  t486 = concat(extract<63:16>(v16266), (extract<15:0>(v16265) - zext<?>(v16286)))
  t487 = zext<?>(v16300)
  t488 = zext<?>(v16303)
  t489 = zext<?>(v16311)
  t490 = zext<?>(v16321)
  t491 = zext<?>(v16329)
  t492 = zext<?>(v16339)
  t493 = zext<?>(v16346)
  t494 = zext<?>(v16354)
  t495 = zext<?>(v16362)
  t496 = zext<?>(v16372)
  t497 = concat(0x0, (((~(v16389) & ~(v16393)) == 1) ? 0x1 : 0x0))
  t498 = zext<?>(v16399)
  t499 = concat(0x0, ((v16420 == 1) ? 0x1 : 0x0))
  t500 = zext<?>(v16424)
  t501 = zext<?>(v16432)
  t502 = concat(0x0, ((v16452 == 1) ? 0x1 : 0x0))
  t503 = zext<?>(v16456)
  t504 = concat(0x0, (((~(v16473) & ~(v16477)) == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v16481)
  t506 = zext<?>(v16490)
  t507 = concat(0x0, ((v16511 == 1) ? 0x1 : 0x0))
  t508 = zext<?>(v16515)
  t509 = zext<?>(v16523)
  t510 = concat(extract<63:16>(v16524), ((extract<15:0>(v16523) + extract<15:0>(v16354)) + zext<?>(v16533)))
  t511 = zext<?>(v16547)
  t512 = zext<?>(v16556)
  t513 = zext<?>(v16565)
  t514 = zext<?>(v16574)
  t515 = zext<?>(v16583)
  t516 = zext<?>(v16593)
  t517 = zext<?>(v16601)
  t518 = zext<?>(v16613)
  t519 = zext<?>(v16621)
  t520 = zext<?>(v16629)
  t521 = zext<?>(v16634)
  t522 = zext<?>(v16639)
  t523 = zext<?>(v16652)
  t524 = zext<?>(v16662)
  t525 = zext<?>(v16673)
  t526 = zext<?>(v16683)
  t527 = zext<?>(v16693)
  t528 = concat(extract<63:16>(v16684), (extract<15:0>(v16683) + zext<?>(v16705)))
  t529 = zext<?>(v16721)
  t530 = zext<?>(v16724)
  t531 = zext<?>(v16736)
  t532 = zext<?>(v16746)
  t533 = zext<?>(v16754)
  t534 = zext<?>(v16765)
  t535 = zext<?>(v16774)
  t536 = concat(extract<63:16>(v16775), (extract<15:0>(v16774) + zext<?>(v16784)))
  t537 = zext<?>(v16800)
  t538 = zext<?>(v16805)
  t539 = zext<?>(v16813)
  t540 = zext<?>(v16821)
  t541 = zext<?>(v16830)
  t542 = zext<?>(v16841)
  t543 = zext<?>(v16849)
  t544 = concat(0x0, (((~(v16866) & ~(v16870)) == 1) ? 0x1 : 0x0))
  t545 = zext<?>(v16896)
  t546 = concat(extract<63:16>(v16911), (extract<15:0>(v16896) + extract<15:0>(v16872)))
  t547 = concat(0x0, ((v16919 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v16923)
  t549 = zext<?>(v16931)
  t550 = zext<?>(v16940)
  t551 = zext<?>(v16949)
  t552 = zext<?>(v16954)
  t553 = concat(0x0, (((~(v16971) & ~(v16975)) == 1) ? 0x1 : 0x0))
  t554 = zext<?>(v16990)
  t555 = zext<?>(v16998)
  t556 = zext<?>(v17009)
  t557 = zext<?>(v17020)
  t558 = concat(0x0, (((~(v17037) & ~(v17041)) == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v17045)
  t560 = zext<?>(v17053)
  t561 = zext<?>(v17056)
  t562 = zext<?>(v17065)
  t563 = zext<?>(v17073)
  t564 = zext<?>(v17076)
  t565 = concat(0x0, ((v17097 == 1) ? 0x1 : 0x0))
  t566 = zext<?>(v17101)
  t567 = zext<?>(v17110)
  t568 = zext<?>(v17118)
  t569 = zext<?>(v17131)
  t570 = zext<?>(v17140)
  t571 = concat(0x0, (((~(v17157) & ~(v17161)) == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v17169)
  t573 = zext<?>(v17178)
  t574 = zext<?>(v17187)
  t575 = zext<?>(v17195)
  t576 = zext<?>(v17206)
  t577 = zext<?>(v17214)
  t578 = zext<?>(v17224)
  t579 = zext<?>(v17232)
  t580 = zext<?>(v17236)
  t581 = zext<?>(v17239)
  t582 = zext<?>(v17247)
  t583 = zext<?>(v17257)
  t584 = zext<?>(v17265)
  t585 = zext<?>(v17273)
  t586 = zext<?>(v17281)
  t587 = zext<?>(v17290)
  t588 = zext<?>(v17301)
  t589 = zext<?>(v17310)
  t590 = zext<?>(v17318)
  t591 = zext<?>(v17331)
  t592 = zext<?>(v17340)
  t593 = zext<?>(v17348)
  t594 = zext<?>(v17356)
  t595 = zext<?>(v17364)
  t596 = zext<?>(v17373)
  t597 = zext<?>(v17382)
  t598 = zext<?>(v17393)
  t599 = zext<?>(v17404)
  t600 = zext<?>(v17412)
  t601 = concat(extract<63:16>(v17119), ((extract<15:0>(v17118) + 0x407) + zext<?>(v17422)))
  t602 = zext<?>(v17436)
  t603 = zext<?>(v17439)
  t604 = concat(extract<63:16>(v17119), (((extract<15:0>(v17118) + 0x407) + zext<?>(v17422)) - zext<?>(v17449)))
  t605 = zext<?>(v17472)
  t606 = zext<?>(v17475)
  t607 = zext<?>(v17483)
  t608 = zext<?>(v17491)
  t609 = concat(extract<63:16>(v17319), ((extract<15:0>(v17318) + 0x3dc) + zext<?>(v17501)))
  t610 = concat(extract<63:16>(v17319), (((extract<15:0>(v17318) + 0x3dc) + zext<?>(v17501)) - zext<?>(v17532)))
  t611 = zext<?>(v17546)
  t612 = zext<?>(v17556)
  t613 = zext<?>(v17564)
  t614 = zext<?>(v17576)
  t615 = zext<?>(v17584)
  t616 = zext<?>(v17592)
  t617 = zext<?>(v17597)
  t618 = zext<?>(v17602)
  t619 = zext<?>(v17613)
  t620 = zext<?>(v17623)
  t621 = zext<?>(v17633)
  t622 = zext<?>(v17642)
  t623 = zext<?>(v17652)
  t624 = concat(0x0, ((v17669 == 1) ? 0x1 : 0x0))
  t625 = zext<?>(v17677)
  t626 = zext<?>(v17688)
  t627 = zext<?>(v17693)
  t628 = concat(0x0, ((v17710 == 1) ? 0x1 : 0x0))
  t629 = concat(0x0, ((v17730 == 1) ? 0x1 : 0x0))
  t630 = zext<?>(v17734)
  t631 = zext<?>(v17742)
  t632 = zext<?>(v17752)
  t633 = zext<?>(v17761)
  t634 = zext<?>(v17772)
  t635 = zext<?>(v17780)
  t636 = zext<?>(v17790)
  t637 = zext<?>(v17798)
  t638 = zext<?>(v17806)
  t639 = zext<?>(v17816)
  t640 = zext<?>(v17824)
  t641 = zext<?>(v17832)
  t642 = zext<?>(v17852)
  t643 = zext<?>(v17862)
  t644 = zext<?>(v17870)
  t645 = zext<?>(v17878)
  t646 = zext<?>(v17886)
  t647 = zext<?>(v17894)
  t648 = zext<?>(v17904)
  t649 = concat(extract<63:8>(v17905), (extract<7:0>(v17904) << 0x3))
  t650 = concat(extract<63:8>(v17921), (extract<7:0>(v17761) >> 0x2))
  t651 = concat(extract<63:8>(v17921), ((extract<7:0>(v17761) >> 0x2) & 0x7))
  t652 = concat(extract<63:8>(v17921), (((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)))
  t653 = zext<?>(v17944)
  t654 = zext<?>(v17949)
  t655 = concat(extract<63:8>(v17921), ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))
  t656 = concat(extract<63:8>(v17921), (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947))))
  t657 = concat(extract<63:8>(v17950), (extract<7:0>((v17937 + v17947)) - (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))))
  t658 = zext<?>(v17977)
  t659 = concat(extract<63:8>(v17978), (extract<7:0>(v17947) >> 0x4))
  t660 = zext<?>(v17989)
  t661 = concat(extract<63:8>(v17990), (extract<7:0>(v17989) & (extract<7:0>(v17947) >> 0x4)))
  t662 = zext<?>(v18004)
  t663 = zext<?>(v18012)
  t664 = zext<?>(v18022)
  t665 = concat(extract<63:8>(v17945), ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & 0x1f))
  t666 = concat(extract<63:8>(v17967), (extract<7:0>((v17937 + v17947)) & 0x1f))
  t667 = zext<?>(v18044)
  t668 = concat(extract<63:8>(v18045), (extract<7:0>(v17947) >> 0x5))
  t669 = concat(extract<63:8>(v18054), (extract<7:0>(v18012) >> 0x2))
  t670 = concat(extract<63:8>(v18054), (((extract<7:0>(v18012) >> 0x2) + (extract<7:0>(v17947) >> 0x5)) + zext<?>(v18065)))
  t671 = concat(extract<63:8>(v17950), ((extract<7:0>((v17937 + v17947)) - (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))) & 0x1f))
  t672 = concat(extract<63:8>(v18054), ((((extract<7:0>(v18012) >> 0x2) + (extract<7:0>(v17947) >> 0x5)) + zext<?>(v18065)) - ((extract<7:0>(v17989) & (extract<7:0>(v17947) >> 0x4)) + zext<?>(v18088))))
  t673 = concat(extract<63:8>(v18054), (((((extract<7:0>(v18012) >> 0x2) + (extract<7:0>(v17947) >> 0x5)) + zext<?>(v18065)) - ((extract<7:0>(v17989) & (extract<7:0>(v17947) >> 0x4)) + zext<?>(v18088))) << 0x5))
  t674 = concat(extract<63:8>(v18054), ((((((extract<7:0>(v18012) >> 0x2) + (extract<7:0>(v17947) >> 0x5)) + zext<?>(v18065)) - ((extract<7:0>(v17989) & (extract<7:0>(v17947) >> 0x4)) + zext<?>(v18088))) << 0x5) | ((extract<7:0>((v17937 + v17947)) - (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))) & 0x1f)))
  t675 = zext<?>(v18163)
  t676 = zext<?>(v18171)
  t677 = zext<?>(v18179)
  t678 = zext<?>(v18187)
  t679 = zext<?>(v18197)
  t680 = zext<?>(v18200)
  t681 = zext<?>(v18208)
  t682 = zext<?>(v18219)
  t683 = zext<?>(v18245)
  t684 = zext<?>(v18253)
  t685 = zext<?>(v18261)
  t686 = concat(extract<63:16>(v18013), (extract<15:0>(v18012) + zext<?>(v18273)))
  t687 = zext<?>(v18287)
  t688 = zext<?>(v18290)
  t689 = concat(extract<63:16>(v18013), ((extract<15:0>(v18012) + zext<?>(v18273)) - zext<?>(v18300)))
  t690 = zext<?>(v18314)
  t691 = zext<?>(v18322)
  t692 = zext<?>(v18330)
  t693 = concat(0x0, (((~(v18347) & ~(v18351)) == 1) ? 0x1 : 0x0))
  t694 = zext<?>(v18357)
  t695 = zext<?>(v18365)
  t696 = zext<?>(v18373)
  t697 = concat(0x0, (((~(v18390) & ~(v18394)) == 1) ? 0x1 : 0x0))
  t698 = zext<?>(v18398)
  t699 = zext<?>(v18407)
  t700 = zext<?>(v18415)
  t701 = concat(extract<63:16>(v18416), ((extract<15:0>(v18415) + extract<15:0>(v18353)) + zext<?>(v18425)))
  t702 = zext<?>(v18441)
  t703 = concat(extract<63:16>(v18416), (((extract<15:0>(v18415) + extract<15:0>(v18353)) + zext<?>(v18425)) - zext<?>(v18450)))
  t704 = zext<?>(v18464)
  t705 = zext<?>(v18474)
  t706 = zext<?>(v18482)
  t707 = (v18501 ^ v18497)
  t708 = (v18503 * v18497)
  t709 = (v18514 >> 0x3c)
  t710 = (v18523 >> 0x20)
  t711 = (v18525 >> (zext<64>(extract<7:0>(v18516)) & 0x3f))
  t712 = (v18532 ^ v18510)
  t713 = (v18548 ^ v18546)
  t714 = (v18550 * v18546)
  t715 = (v18561 >> 0x3c)
  t716 = (v18570 >> 0x20)
  t717 = (v18572 >> (zext<64>(extract<7:0>(v18563)) & 0x3f))
  t718 = (v18539 * v18497)
  t719 = (v18579 ^ v18557)
  t720 = (v18590 * v18546)
  t721 = (v18586 ^ v18597)
  t722 = (v18610 ^ v18608)
  t723 = (v18612 * v18608)
  t724 = (v18623 >> 0x3c)
  t725 = (v18632 >> 0x20)
  t726 = (v18634 >> (zext<64>(extract<7:0>(v18625)) & 0x3f))
  t727 = (v18648 ^ v18601)
  t728 = (v18641 ^ v18619)
  t729 = (v18657 * v18608)
  t730 = (v18664 ^ v18597)
  t731 = (v18675 ^ v18668)
  t732 = -(v18686)
  t733 = (v18709 - v18684)
  t734 = (v18677 | v18650)
  t735 = concat(extract<63:8>(v18723), ((v18728 == 1) ? 0x1 : 0x0))
  t736 = (v18734 ^ v18732)
  t737 = (v18736 * v18732)
  t738 = (v18747 >> 0x3c)
  t739 = (v18756 >> 0x20)
  t740 = (v18758 >> (zext<64>(extract<7:0>(v18749)) & 0x3f))
  t741 = (v18765 ^ v18743)
  t742 = (v18772 * v18732)
  t743 = (v18779 ^ v18597)
  t744 = concat(0x0, ((v18807 == 1) ? 0x1 : 0x0))
  t745 = (v18837 ^ v18835)
  t746 = (v18839 * v18835)
  t747 = (v18850 >> 0x3c)
  t748 = (v18859 >> 0x20)
  t749 = (v18861 >> (zext<64>(extract<7:0>(v18852)) & 0x3f))
  t750 = (v18868 ^ v18846)
  t751 = (v18875 * v18835)
  t752 = (v18882 ^ v18597)
  t753 = (v18886 - v18684)
  t754 = (v18922 + v18914)
  t755 = concat(extract<63:8>(v18924), 0x0)
  t756 = zext<?>(v19055)
  t757 = concat(extract<63:8>(v19056), 0x0)
  t758 = (v19079 + v19071)
  t759 = (v19406 - v18684)
  t760 = (v19461 + v19453)
  t761 = (v19533 + v19483)
  t762 = (v19869 - v3314)
  t763 = (v19910 + v19902)
  t764 = (v19960 + v19952)
  t765 = zext<?>(v20203)
  t766 = zext<?>(v20211)
  t767 = zext<?>(v20222)
  t768 = zext<?>(v20232)
  t769 = zext<?>(v20240)
  t770 = (v20248 + v20241)
  t771 = zext<?>(v20252)
  t772 = (v20253 + v20253)
  t773 = (v20268 - v20260)
  t774 = zext<?>(v20295)
  t775 = (v20296 + v20296)
  t776 = -(v20303)
  t777 = (v20270 + v20311)
  t778 = (v20319 + 0x1)
  t779 = (0x1 + v20270)
  t780 = (v20270 & v20330)
  t781 = (v20328 & v20330)
  t782 = concat(0x0, ((v20358 == 1) ? 0x1 : 0x0))
  t783 = (v20321 & v20330)
  t784 = concat(0x0, (((~(v20378) & ~(v20382)) == 1) ? 0x1 : 0x0))
  t785 = concat(0x0, ((((((extract<7:0>(v18012) >> 0x2) + (extract<7:0>(v17947) >> 0x5)) + zext<?>(v18065)) - ((extract<7:0>(v17989) & (extract<7:0>(v17947) >> 0x4)) + zext<?>(v18088))) << 0x5) | ((extract<7:0>((v17937 + v17947)) - (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))) & 0x1f)))
  t786 = zext<?>(v20404)
  t787 = zext<?>(v20480)
  t788 = (v20481 << 0x21)
  t789 = (v20500 | v20362)
  t790 = (v20514 * v20507)
  t791 = (v20520 * v20507)
  t792 = (v20602 * v20604)
  t793 = (v20625 * v20619)
  t794 = (v20627 + v20606)
  t795 = (v20623 * v20604)
  t796 = (v20604 >> 0x10)
  t797 = (v20619 * v20600)
  t798 = (v20667 + v20639)
  t799 = (v20679 * v20660)
  t800 = (v20685 * v20660)
  t801 = (v20681 + v20671)
  t802 = (v20687 + v20671)
  t803 = (v20750 - v3314)
  t804 = (v20776 + v20768)
  t805 = (v20804 + v20796)
  t806 = (v20840 + v20832)
  t807 = (v20870 + v20862)
  t808 = (v20908 + v20900)
  t809 = (v20958 + v20950)
  t810 = (v21143 + v19987)
  t811 = concat(0x0, ((v21369 == 1) ? 0x1 : 0x0))
  t812 = concat(0x0, (((~(v21399) & ~(v21403)) == 1) ? 0x1 : 0x0))
  t813 = (v21418 ^ v21356)
  t814 = (v21427 + v21420)
  t815 = (v21443 * v21416)
  t816 = (v21802 * v21455)
  t817 = (v21913 * v21455)
  t818 = (v22040 * v21455)
  t819 = (v22160 * v21455)
  t820 = (v22304 * v22172)
  t821 = (v22435 * v22172)
  t822 = (v22597 * v21652)
  t823 = (v22603 ^ v22605)
  t824 = (v22607 + v22614)
  t825 = (v22616 + v22599)
  t826 = (v22624 - v22590)
  t827 = (v22640 + v22632)
  t828 = (v22642 * v22172)
  t829 = concat(0x0, (((~(v22665) & ~(v22669)) == 1) ? 0x1 : 0x0))
  t830 = (v22590 + v22650)
  t831 = (v22686 - v22650)
  t832 = (v22702 * v22671)
  t833 = (v22820 ^ v22605)
  t834 = (v22850 - v22822)
  t835 = (v22860 + v22852)
  t836 = (v22822 + v21535)
  t837 = (v23510 - v22813)
  t838 = (v23526 + v23518)
  t839 = (v23566 ^ v21356)
  t840 = (v23577 - v23568)
  t841 = (v23604 + v23596)
  t842 = (v23558 * v22172)
  t843 = (v23631 - v23625)
  t844 = (v23639 * v22671)
  t845 = (v23651 * v21678)
  t846 = zext<?>(v23657)
  t847 = zext<?>(v23660)
  t848 = zext<?>(v23670)
  t849 = zext<?>(v23673)
  t850 = zext<?>(v23681)
  t851 = zext<?>(v23684)
  t852 = concat(extract<63:16>(v23661), (extract<15:0>(v23660) + zext<?>(v23694)))
  t853 = zext<?>(v23708)
  t854 = zext<?>(v23716)
  t855 = zext<?>(v23724)
  t856 = zext<?>(v23754)
  t857 = zext<?>(v23757)
  t858 = concat(extract<63:8>(v23765), (extract<7:0>(v23757) ^ extract<7:0>(v23724)))
  t859 = zext<?>(v23774)
  t860 = (v23779 ^ v23777)
  t861 = (v23781 * v23777)
  t862 = (v23792 >> 0x3c)
  t863 = (v23801 >> 0x20)
  t864 = (v23803 >> (zext<64>(extract<7:0>(v23794)) & 0x3f))
  t865 = concat(extract<63:8>(v23765), ((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)))
  t866 = concat(extract<63:8>(v23765), (((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724)))
  t867 = (v23810 ^ v23788)
  t868 = (v23831 * v23777)
  t869 = (v23844 ^ v23842)
  t870 = (v23846 * v23842)
  t871 = (v23857 >> 0x3c)
  t872 = (v23866 >> 0x20)
  t873 = (v23868 >> (zext<64>(extract<7:0>(v23859)) & 0x3f))
  t874 = (v23875 ^ v23853)
  t875 = (v23882 * v23842)
  t876 = (v23889 ^ v23838)
  t877 = (v23902 ^ v23900)
  t878 = (v23904 * v23900)
  t879 = (v23915 >> 0x3c)
  t880 = (v23924 >> 0x20)
  t881 = (v23926 >> (zext<64>(extract<7:0>(v23917)) & 0x3f))
  t882 = (v23940 ^ v23893)
  t883 = (v23933 ^ v23911)
  t884 = (v23949 * v23900)
  t885 = (v23956 ^ v23838)
  t886 = (v23775 ^ v23967)
  t887 = (v23969 * v23967)
  t888 = (v23980 >> 0x3c)
  t889 = (v23989 >> 0x20)
  t890 = (v23991 >> (zext<64>(extract<7:0>(v23982)) & 0x3f))
  t891 = (v24005 ^ v23960)
  t892 = (v24007 | v23942)
  t893 = (v23998 ^ v23976)
  t894 = (v24021 * v23967)
  t895 = (v24028 ^ v23838)
  t896 = (v24039 ^ v24032)
  t897 = (v24041 | v24014)
  t898 = (v23625 + v22813)
  t899 = concat(extract<63:8>(v23765), ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))
  t900 = concat(0x0, ((v24053 == 0) ? 0x1 : 0x0))
  t901 = concat(0x0, (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724)))))
  t902 = concat(extract<63:8>(v24081), (extract<7:0>(v23757) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))))
  t903 = concat(extract<63:8>(v24081), ((extract<7:0>(v23757) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))) & extract<7:0>(v23757)))
  t904 = (v23568 + v24101)
  t905 = (v24128 + v24120)
  t906 = concat(extract<63:8>(v24081), (((extract<7:0>(v23757) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))) & extract<7:0>(v23757)) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))))
  t907 = zext<?>(v24146)
  t908 = (v24160 * v24147)
  t909 = (v24130 + v24162)
  t910 = (v24166 * v22671)
  t911 = zext<?>(v24189)
  t912 = zext<?>(v24194)
  t913 = concat(extract<63:8>(v24195), (extract<7:0>(v24194) | 0x2))
  t914 = zext<?>(v24211)
  t915 = zext<?>(v24232)
  t916 = zext<?>(v24240)
  t917 = zext<?>(v24263)
  t918 = zext<?>(v24281)
  t919 = zext<?>(v24307)
  t920 = zext<?>(v24315)
  t921 = zext<?>(v24325)
  t922 = zext<?>(v24335)
  t923 = zext<?>(v24345)
  t924 = zext<?>(v24355)
  t925 = concat(extract<63:16>(v24346), (extract<15:0>(v24345) + zext<?>(v24365)))
  t926 = concat(extract<63:16>(v24336), ((extract<15:0>(v24335) + extract<15:0>(v24325)) + zext<?>(v24381)))
  t927 = zext<?>(v24395)
  t928 = zext<?>(v24406)
  t929 = zext<?>(v24414)
  t930 = zext<?>(v24424)
  t931 = zext<?>(v24436)
  t932 = zext<?>(v24444)
  t933 = zext<?>(v24452)
  t934 = zext<?>(v24457)
  t935 = zext<?>(v24462)
  t936 = zext<?>(v24473)
  t937 = zext<?>(v24481)
  t938 = zext<?>(v24489)
  t939 = zext<?>(v24494)
  t940 = zext<?>(v24503)
  t941 = zext<?>(v24510)
  t942 = zext<?>(v24518)
  t943 = zext<?>(v24527)
  t944 = zext<?>(v24534)
  t945 = zext<?>(v24542)
  t946 = zext<?>(v24551)
  t947 = zext<?>(v24556)
  t948 = zext<?>(v24564)
  t949 = zext<?>(v24573)
  t950 = zext<?>(v24581)
  t951 = zext<?>(v24592)
  t952 = zext<?>(v24602)
  t953 = zext<?>(v24612)
  t954 = zext<?>(v24623)
  t955 = zext<?>(v24633)
  t956 = zext<?>(v24643)
  t957 = concat(0x0, (((~(v24660) & ~(v24664)) == 1) ? 0x1 : 0x0))
  t958 = zext<?>(v24676)
  t959 = concat(extract<63:16>(v24644), (extract<15:0>(v24643) + zext<?>(v24687)))
  t960 = zext<?>(v24701)
  t961 = zext<?>(v24706)
  t962 = zext<?>(v24711)
  t963 = zext<?>(v24719)
  t964 = zext<?>(v24729)
  t965 = zext<?>(v24739)
  t966 = zext<?>(v24748)
  t967 = zext<?>(v24759)
  t968 = zext<?>(v24768)
  t969 = zext<?>(v24778)
  t970 = zext<?>(v24786)
  t971 = zext<?>(v24794)
  t972 = zext<?>(v24797)
  t973 = zext<?>(v24806)
  t974 = zext<?>(v24816)
  t975 = zext<?>(v24826)
  t976 = zext<?>(v24838)
  t977 = zext<?>(v24846)
  t978 = zext<?>(v24856)
  t979 = zext<?>(v24864)
  t980 = zext<?>(v24872)
  t981 = zext<?>(v24880)
  t982 = zext<?>(v24888)
  t983 = concat(extract<63:16>(v24807), (extract<15:0>(v24806) + zext<?>(v24898)))
  t984 = concat(extract<63:16>(v24881), ((extract<15:0>(v24880) + extract<15:0>((v24693 + (v24677 * 0x8)))) + zext<?>(v24914)))
  t985 = zext<?>(v24928)
  t986 = zext<?>(v24937)
  t987 = zext<?>(v24945)
  t988 = zext<?>(v24954)
  t989 = zext<?>(v24957)
  t990 = zext<?>(v24965)
  t991 = zext<?>(v24976)
  t992 = zext<?>(v24985)
  t993 = zext<?>(v24993)
  t994 = zext<?>(v25003)
  t995 = zext<?>(v25011)
  t996 = zext<?>(v25020)
  t997 = zext<?>(v25031)
  t998 = zext<?>(v25040)
  t999 = concat(extract<63:16>(v24966), ((extract<15:0>(v24965) + 0x1ee4) + zext<?>(v25050)))
  t1000 = zext<?>(v25064)
  t1001 = concat(extract<63:16>(v24966), (((extract<15:0>(v24965) + 0x1ee4) + zext<?>(v25050)) - zext<?>(v25074)))
  t1002 = zext<?>(v25088)
  t1003 = zext<?>(v25096)
  t1004 = zext<?>(v25104)
  t1005 = zext<?>(v25112)
  t1006 = zext<?>(v25122)
  t1007 = zext<?>(v25130)
  t1008 = zext<?>(v25138)
  t1009 = zext<?>(v25145)
  t1010 = zext<?>(v25153)
  t1011 = zext<?>(v25160)
  t1012 = zext<?>(v25168)
  t1013 = zext<?>(v25173)
  t1014 = zext<?>(v25182)
  t1015 = zext<?>(v25185)
  t1016 = zext<?>(v25188)
  t1017 = zext<?>(v25199)
  t1018 = zext<?>(v25207)
  t1019 = zext<?>(v25217)
  t1020 = extract<63:56>(v2048)
  t1021 = extract<55:48>(v2048)
  t1022 = extract<47:40>(v2048)
  t1023 = extract<39:32>(v2048)
  t1024 = extract<31:24>(v2048)
  t1025 = extract<23:16>(v2048)
  t1026 = extract<15:8>(v2048)
  t1027 = extract<63:56>(v2050)
  t1028 = extract<55:48>(v2050)
  t1029 = extract<47:40>(v2050)
  t1030 = extract<39:32>(v2050)
  t1031 = extract<31:24>(v2050)
  t1032 = extract<23:16>(v2050)
  t1033 = extract<15:8>(v2050)
  t1034 = extract<63:56>(v2054)
  t1035 = extract<55:48>(v2054)
  t1036 = extract<47:40>(v2054)
  t1037 = extract<39:32>(v2054)
  t1038 = extract<31:24>(v2054)
  t1039 = extract<23:16>(v2054)
  t1040 = extract<15:8>(v2054)
  t1041 = extract<63:56>(v2058)
  t1042 = extract<55:48>(v2058)
  t1043 = extract<47:40>(v2058)
  t1044 = extract<39:32>(v2058)
  t1045 = extract<31:24>(v2058)
  t1046 = extract<23:16>(v2058)
  t1047 = extract<15:8>(v2058)
  t1048 = extract<63:56>(v2056)
  t1049 = extract<55:48>(v2056)
  t1050 = extract<47:40>(v2056)
  t1051 = extract<39:32>(v2056)
  t1052 = extract<31:24>(v2056)
  t1053 = extract<23:16>(v2056)
  t1054 = extract<15:8>(v2056)
  t1055 = extract<63:56>(v2051)
  t1056 = extract<55:48>(v2051)
  t1057 = extract<47:40>(v2051)
  t1058 = extract<39:32>(v2051)
  t1059 = extract<31:24>(v2051)
  t1060 = extract<23:16>(v2051)
  t1061 = extract<15:8>(v2051)
  t1062 = extract<63:56>(v2053)
  t1063 = extract<55:48>(v2053)
  t1064 = extract<47:40>(v2053)
  t1065 = extract<39:32>(v2053)
  t1066 = extract<31:24>(v2053)
  t1067 = extract<23:16>(v2053)
  t1068 = extract<15:8>(v2053)
  t1069 = extract<63:56>(v2055)
  t1070 = extract<55:48>(v2055)
  t1071 = extract<47:40>(v2055)
  t1072 = extract<39:32>(v2055)
  t1073 = extract<31:24>(v2055)
  t1074 = extract<23:16>(v2055)
  t1075 = extract<15:8>(v2055)
  t1076 = extract<63:56>(v2057)
  t1077 = extract<55:48>(v2057)
  t1078 = extract<47:40>(v2057)
  t1079 = extract<39:32>(v2057)
  t1080 = extract<31:24>(v2057)
  t1081 = extract<23:16>(v2057)
  t1082 = extract<15:8>(v2057)
  t1083 = extract<63:56>(v2403)
  t1084 = extract<55:48>(v2403)
  t1085 = extract<47:40>(v2403)
  t1086 = extract<39:32>(v2403)
  t1087 = extract<31:24>(v2403)
  t1088 = extract<23:16>(v2403)
  t1089 = extract<15:8>(v2403)
  t1090 = extract<63:56>(v2059)
  t1091 = extract<55:48>(v2059)
  t1092 = extract<47:40>(v2059)
  t1093 = extract<39:32>(v2059)
  t1094 = extract<31:24>(v2059)
  t1095 = extract<23:16>(v2059)
  t1096 = extract<15:8>(v2059)
  t1097 = extract<63:56>(v2049)
  t1098 = extract<55:48>(v2049)
  t1099 = extract<47:40>(v2049)
  t1100 = extract<39:32>(v2049)
  t1101 = extract<31:24>(v2049)
  t1102 = extract<23:16>(v2049)
  t1103 = extract<15:8>(v2049)
  t1104 = (v2809 - v2800)
  t1105 = (extract<31:0>(v2818) + zext<?>(v2827))
  t1106 = (v3285 - v3292)
  t1107 = (extract<31:0>(v3304) & extract<31:0>(v3234))
  t1108 = extract<63:56>(v3314)
  t1109 = extract<55:48>(v3314)
  t1110 = extract<47:40>(v3314)
  t1111 = extract<39:32>(v3314)
  t1112 = extract<31:24>(v3314)
  t1113 = extract<23:16>(v3314)
  t1114 = extract<15:8>(v3314)
  t1115 = extract<63:56>(v3331)
  t1116 = extract<55:48>(v3331)
  t1117 = extract<47:40>(v3331)
  t1118 = extract<39:32>(v3331)
  t1119 = extract<31:24>(v3331)
  t1120 = extract<23:16>(v3331)
  t1121 = extract<15:8>(v3331)
  t1122 = extract<63:56>(v3438)
  t1123 = extract<55:48>(v3438)
  t1124 = extract<47:40>(v3438)
  t1125 = extract<39:32>(v3438)
  t1126 = extract<31:24>(v3438)
  t1127 = extract<23:16>(v3438)
  t1128 = extract<15:8>(v3438)
  t1129 = extract<63:56>(v3466)
  t1130 = extract<55:48>(v3466)
  t1131 = extract<47:40>(v3466)
  t1132 = extract<39:32>(v3466)
  t1133 = extract<31:24>(v3466)
  t1134 = extract<23:16>(v3466)
  t1135 = extract<15:8>(v3466)
  t1136 = extract<63:56>(v3492)
  t1137 = extract<55:48>(v3492)
  t1138 = extract<47:40>(v3492)
  t1139 = extract<39:32>(v3492)
  t1140 = extract<31:24>(v3492)
  t1141 = extract<23:16>(v3492)
  t1142 = extract<15:8>(v3492)
  t1143 = extract<63:56>(v3505)
  t1144 = extract<55:48>(v3505)
  t1145 = extract<47:40>(v3505)
  t1146 = extract<39:32>(v3505)
  t1147 = extract<31:24>(v3505)
  t1148 = extract<23:16>(v3505)
  t1149 = extract<15:8>(v3505)
  t1150 = (extract<31:0>(v7039) * 0x64f9120f)
  t1151 = (v7046 & 0x7ff)
  t1152 = (v7046 & 0x2b7)
  t1153 = (v7123 + v7123)
  t1154 = -(v7131)
  t1155 = extract<31:0>((v7076 + v7141))
  t1156 = (v7149 + 0x6b7)
  t1157 = extract<31:0>((v7076 + v7161))
  t1158 = (v7163 & 0x7ff)
  t1159 = (v7152 & 0x7ff)
  t1160 = (v7046 >> 0xb)
  t1161 = extract<63:56>(v7232)
  t1162 = extract<55:48>(v7232)
  t1163 = extract<47:40>(v7232)
  t1164 = extract<39:32>(v7232)
  t1165 = extract<31:24>(v7231)
  t1166 = extract<23:16>(v7231)
  t1167 = extract<15:8>(v7231)
  t1168 = (v7231 & 0x7ff)
  t1169 = extract<31:24>(v7252)
  t1170 = extract<23:16>(v7252)
  t1171 = extract<15:8>(v7252)
  t1172 = (v7046 >> 0xa)
  t1173 = extract<31:24>(v7285)
  t1174 = extract<23:16>(v7285)
  t1175 = extract<15:8>(v7285)
  t1176 = (v7176 - 0x6b7)
  t1177 = extract<31:0>(v7367)
  t1178 = (v7168 >> 0xa)
  t1179 = extract<31:0>((v7402 + (v7393 * 0x2)))
  t1180 = (v7231 + extract<31:0>(v7367))
  t1181 = (v7409 & 0x18f)
  t1182 = extract<31:24>(v7433)
  t1183 = extract<23:16>(v7433)
  t1184 = extract<15:8>(v7433)
  t1185 = (extract<15:0>(v7184) - extract<15:0>(v7176))
  t1186 = (0x4c7 + v7424)
  t1187 = (v7467 - extract<31:0>(v7463))
  t1188 = (v7478 - v7433)
  t1189 = (v7487 << 0xb)
  t1190 = (v7498 | v7184)
  t1191 = extract<63:56>(v7507)
  t1192 = extract<55:48>(v7507)
  t1193 = extract<47:40>(v7507)
  t1194 = extract<39:32>(v7507)
  t1195 = extract<31:24>(v7506)
  t1196 = extract<23:16>(v7506)
  t1197 = extract<15:8>(v7506)
  t1198 = (v7467 & 0x7ff)
  t1199 = (v7487 & 0x7ff)
  t1200 = extract<31:24>(v7533)
  t1201 = extract<23:16>(v7533)
  t1202 = extract<15:8>(v7533)
  t1203 = extract<63:56>(v7101)
  t1204 = extract<55:48>(v7101)
  t1205 = extract<47:40>(v7101)
  t1206 = extract<39:32>(v7101)
  t1207 = extract<31:24>(v7046)
  t1208 = extract<23:16>(v7046)
  t1209 = extract<15:8>(v7046)
  t1210 = (v7046 >> 0x16)
  t1211 = extract<63:56>(v7586)
  t1212 = extract<55:48>(v7586)
  t1213 = extract<47:40>(v7586)
  t1214 = extract<39:32>(v7586)
  t1215 = extract<31:24>(v7585)
  t1216 = extract<23:16>(v7585)
  t1217 = extract<15:8>(v7585)
  t1218 = (v7046 >> 0x15)
  t1219 = extract<31:24>(v7622)
  t1220 = extract<23:16>(v7622)
  t1221 = extract<15:8>(v7622)
  t1222 = extract<7:0>(v7622)
  t1223 = (v7424 & 0x7ff)
  t1224 = (extract<31:0>(v7810) & extract<31:0>(v7367))
  t1225 = (v7525 - 0x4c7)
  t1226 = (extract<31:0>(v7837) | v7812)
  t1227 = (v7416 >> 0xa)
  t1228 = extract<31:0>((v7848 + (v7788 * 0x2)))
  t1229 = (v7855 & 0x35)
  t1230 = extract<31:0>(v7463)
  t1231 = (extract<31:0>(v7884) & extract<31:0>(v7463))
  t1232 = (extract<15:0>(v7533) - extract<15:0>(v7525))
  t1233 = (extract<31:0>(v7909) | v7886)
  t1234 = (v7911 + v7858)
  t1235 = (v7839 + v7585)
  t1236 = (v7928 - v7919)
  t1237 = (v7937 << 0x16)
  t1238 = extract<63:56>(v7947)
  t1239 = extract<55:48>(v7947)
  t1240 = extract<47:40>(v7947)
  t1241 = extract<39:32>(v7947)
  t1242 = extract<31:24>(v7946)
  t1243 = extract<23:16>(v7946)
  t1244 = extract<15:8>(v7946)
  t1245 = (v7506 & 0x3fffff)
  t1246 = extract<63:56>(v7970)
  t1247 = extract<55:48>(v7970)
  t1248 = extract<47:40>(v7970)
  t1249 = extract<39:32>(v7970)
  t1250 = extract<31:24>(v7969)
  t1251 = extract<23:16>(v7969)
  t1252 = extract<15:8>(v7969)
  t1253 = extract<63:56>(v8558)
  t1254 = extract<55:48>(v8558)
  t1255 = extract<47:40>(v8558)
  t1256 = extract<39:32>(v8558)
  t1257 = (v7046 >> 0x1f)
  t1258 = extract<31:0>(v8875)
  t1259 = extract<31:0>(v8918)
  t1260 = extract<31:0>((0x1 + v8944))
  t1261 = extract<31:24>((v7046 & 0x7ff))
  t1262 = extract<23:16>((v7046 & 0x7ff))
  t1263 = extract<15:8>((v7046 & 0x7ff))
  t1264 = extract<63:56>(v9181)
  t1265 = extract<55:48>(v9181)
  t1266 = extract<47:40>(v9181)
  t1267 = extract<39:32>(v9181)
  t1268 = extract<31:24>(v9180)
  t1269 = extract<23:16>(v9180)
  t1270 = extract<15:8>(v9180)
  t1271 = extract<31:0>((0x3 + v8962))
  t1272 = (((((extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))) - (extract<7:0>((0x1 + v8944)) & 0x2)) + 0x2) & 0x1f) - 0x1f)
  t1273 = (((((extract<7:0>(v8794) - (0x2 * (extract<7:0>(v8794) & 0x1))) - (extract<7:0>((0x1 + v8944)) & 0x2)) + 0x2) & 0x1f) - (extract<7:0>((0x3 + v8962)) & 0x1f))
  t1274 = (v7046 & 0x8c)
  t1275 = (v9272 + v9272)
  t1276 = (0x8c + v7046)
  t1277 = (v9289 - v9280)
  t1278 = (v9289 & 0x7ff)
  t1279 = extract<31:24>(v9320)
  t1280 = extract<23:16>(v9320)
  t1281 = extract<15:8>(v9320)
  t1282 = extract<7:0>(v9320)
  t1283 = (v9300 & 0x7ff)
  t1284 = extract<31:24>(v9335)
  t1285 = extract<23:16>(v9335)
  t1286 = extract<15:8>(v9335)
  t1287 = extract<7:0>(v9335)
  t1288 = -(extract<15:0>((v7046 & 0x7ff)))
  t1289 = (((~(v10240) & ~(v10244)) == 1) ? 0x1 : 0x0)
  t1290 = extract<31:0>(v10246)
  t1291 = (v7231 + extract<31:0>(v10246))
  t1292 = (v10624 & 0x7ff)
  t1293 = extract<31:24>(v10653)
  t1294 = extract<23:16>(v10653)
  t1295 = extract<15:8>(v10653)
  t1296 = extract<7:0>(v10653)
  t1297 = (v9320 - 0x8c)
  t1298 = (extract<15:0>(v9180) - extract<15:0>((v7046 & 0x7ff)))
  t1299 = extract<31:0>(v10715)
  t1300 = (v10624 - v10927)
  t1301 = (v10943 & 0x7ff)
  t1302 = extract<63:56>(v10955)
  t1303 = extract<55:48>(v10955)
  t1304 = extract<47:40>(v10955)
  t1305 = extract<39:32>(v10955)
  t1306 = extract<31:24>(v10954)
  t1307 = extract<23:16>(v10954)
  t1308 = extract<15:8>(v10954)
  t1309 = (extract<15:0>(v9335) - extract<15:0>(v9320))
  t1310 = extract<31:0>(v10990)
  t1311 = (((~(v10984) & ~(v10988)) == 1) ? 0x1 : 0x0)
  t1312 = (v9180 >> 0xa)
  t1313 = extract<31:0>((v11003 + (v10944 * 0x2)))
  t1314 = extract<31:24>((v11003 + (v10944 * 0x2)))
  t1315 = extract<23:16>((v11003 + (v10944 * 0x2)))
  t1316 = extract<15:8>((v11003 + (v10944 * 0x2)))
  t1317 = extract<7:0>((v11003 + (v10944 * 0x2)))
  t1318 = (v11010 & 0x36c)
  t1319 = extract<31:24>(v11022)
  t1320 = extract<23:16>(v11022)
  t1321 = extract<15:8>(v11022)
  t1322 = extract<31:0>((v10944 + v11037))
  t1323 = extract<63:56>(v11040)
  t1324 = extract<55:48>(v11040)
  t1325 = extract<47:40>(v11040)
  t1326 = extract<39:32>(v11040)
  t1327 = extract<31:24>((v10944 + v11037))
  t1328 = extract<23:16>((v10944 + v11037))
  t1329 = extract<15:8>((v10944 + v11037))
  t1330 = (0x5b6 + v11039)
  t1331 = (v11055 - v10992)
  t1332 = (v11066 - v11022)
  t1333 = (v11075 << 0xb)
  t1334 = (v11086 | v9335)
  t1335 = extract<63:56>(v11095)
  t1336 = extract<55:48>(v11095)
  t1337 = extract<47:40>(v11095)
  t1338 = extract<39:32>(v11095)
  t1339 = extract<31:24>(v11094)
  t1340 = extract<23:16>(v11094)
  t1341 = extract<15:8>(v11094)
  t1342 = (v11055 & 0x7ff)
  t1343 = extract<31:24>(v11131)
  t1344 = extract<23:16>(v11131)
  t1345 = extract<15:8>(v11131)
  t1346 = extract<7:0>(v11131)
  t1347 = (v11075 & 0x7ff)
  t1348 = extract<31:24>(v11146)
  t1349 = extract<23:16>(v11146)
  t1350 = extract<15:8>(v11146)
  t1351 = extract<7:0>(v11146)
  t1352 = (v7231 + v12309)
  t1353 = (v12312 & 0x7ff)
  t1354 = (extract<31:0>(v12335) & v12309)
  t1355 = -(extract<15:0>(v10653))
  t1356 = (extract<31:0>(v12364) | v12337)
  t1357 = (extract<15:0>(v10954) - extract<15:0>(v10653))
  t1358 = (v10927 & 0x7ff)
  t1359 = (extract<31:0>(v12599) & extract<31:0>(v10715))
  t1360 = (v12601 | extract<31:0>(v12583))
  t1361 = (v7585 + v12366)
  t1362 = (v12765 - v12609)
  t1363 = (v11131 - 0x5b6)
  t1364 = (extract<31:0>((v10944 + v11037)) & 0x7ff)
  t1365 = (extract<31:0>(v12838) & concat(v10692, v10693, v10694, v10695))
  t1366 = (v12840 | extract<31:0>(v12822))
  t1367 = (v10954 >> 0xa)
  t1368 = extract<31:0>((v13033 + (v13022 * 0x2)))
  t1369 = extract<31:24>((v13033 + (v13022 * 0x2)))
  t1370 = extract<23:16>((v13033 + (v13022 * 0x2)))
  t1371 = extract<15:8>((v13033 + (v13022 * 0x2)))
  t1372 = extract<63:56>(v13022)
  t1373 = extract<55:48>(v13022)
  t1374 = extract<47:40>(v13022)
  t1375 = extract<39:32>(v13022)
  t1376 = extract<31:24>(v12792)
  t1377 = extract<23:16>(v12792)
  t1378 = extract<15:8>(v12792)
  t1379 = (v13040 & 0x3a9)
  t1380 = (v11022 | v13071)
  t1381 = -(v13076)
  t1382 = (v13084 & 0x7ff)
  t1383 = (extract<31:0>(v13109) & v13071)
  t1384 = (extract<15:0>(v11146) - extract<15:0>(v11131))
  t1385 = (extract<31:0>(v13134) | v13111)
  t1386 = (v13136 + v13063)
  t1387 = (v12848 + v12792)
  t1388 = (v13153 - v13144)
  t1389 = (v13162 << 0x16)
  t1390 = (v11094 & 0x3fffff)
  t1391 = (v13183 | v13171)
  t1392 = (v13191 + 0xf5000000)
  t1393 = (v13201 >> (zext<32>((((((v9230 == 0) ? 0x1 : 0x0) - zext<?>(v9236)) << 0x5) | (extract<7:0>((0x3 + v8962)) & 0x1f))) & 0x1f))
  t1394 = extract<31:0>((v13213 + v13220))
  t1395 = (v7046 & v13212)
  t1396 = (v13225 + v13225)
  t1397 = (v13222 - v13233)
  t1398 = (v13212 >> 0xa)
  t1399 = (v13255 & v11010)
  t1400 = (v13212 & 0x7ff)
  t1401 = (v13222 & 0x7ff)
  t1402 = (v13244 & 0x8c)
  t1403 = (v13295 + v13295)
  t1404 = -(v13303)
  t1405 = extract<31:0>((v13245 + v13313))
  t1406 = (v13321 + 0x8c)
  t1407 = extract<31:0>((v13245 + v13293))
  t1408 = (v13244 & 0x7ff)
  t1409 = (v13333 & 0x7ff)
  t1410 = (v13324 & 0x7ff)
  t1411 = (v13212 >> 0xb)
  t1412 = (v13366 & 0x7ff)
  t1413 = (v13366 + v10943)
  t1414 = (extract<15:0>(v13275) - extract<15:0>(v13283))
  t1415 = (extract<15:0>(v13340) - extract<15:0>(v13283))
  t1416 = (v13386 + extract<31:0>(v13410))
  t1417 = (v13429 & 0x7ff)
  t1418 = (v13429 - v13263)
  t1419 = (v13448 - extract<31:0>(v13427))
  t1420 = (v13457 & 0x7ff)
  t1421 = (v13348 - 0x8c)
  t1422 = extract<31:0>((v13458 + v13491))
  t1423 = extract<63:56>(v13505)
  t1424 = extract<55:48>(v13505)
  t1425 = extract<47:40>(v13505)
  t1426 = extract<39:32>(v13505)
  t1427 = extract<31:24>((v13458 + v13491))
  t1428 = extract<23:16>((v13458 + v13491))
  t1429 = extract<15:8>((v13458 + v13491))
  t1430 = (v13457 + v13457)
  t1431 = (v13518 & 0x36c)
  t1432 = (extract<15:0>(v13356) - extract<15:0>(v13348))
  t1433 = extract<31:0>(v13552)
  t1434 = extract<31:0>((v13505 + v13564))
  t1435 = (v13566 - v13554)
  t1436 = (v13571 - v13529)
  t1437 = (v13580 << 0xb)
  t1438 = (v13591 | v13356)
  t1439 = (v13212 >> 0x15)
  t1440 = (v13609 & v13040)
  t1441 = (v13566 & 0x7ff)
  t1442 = (v13580 & 0x7ff)
  t1443 = extract<31:24>(v13635)
  t1444 = extract<23:16>(v13635)
  t1445 = extract<15:8>(v13635)
  t1446 = (v13212 >> 0x16)
  t1447 = (extract<15:0>(v13376) - extract<15:0>(v13440))
  t1448 = (v10943 + extract<31:0>(v13410))
  t1449 = (v13675 & 0x7ff)
  t1450 = (extract<31:0>(v13698) & extract<31:0>(v13410))
  t1451 = (v13700 | extract<31:0>(v13673))
  t1452 = (extract<15:0>(v13468) - extract<15:0>(v13440))
  t1453 = (v13263 + extract<31:0>(v13427))
  t1454 = -(v13733)
  t1455 = (v13742 & 0x7ff)
  t1456 = (extract<31:0>(v13765) & extract<31:0>(v13427))
  t1457 = (v13767 | extract<31:0>(v13731))
  t1458 = (v13775 + v13617)
  t1459 = (v13650 + v12792)
  t1460 = (v13792 + v13708)
  t1461 = (v13801 - v13783)
  t1462 = (extract<31:0>((v13458 + v13491)) & 0x7ff)
  t1463 = (extract<31:0>(v13833) & concat(v13498, v13499, v13500, v13501))
  t1464 = (v13627 - 0x5b6)
  t1465 = (extract<31:0>(v13860) | v13835)
  t1466 = (v13468 >> 0xa)
  t1467 = extract<31:0>((v13871 + (v13811 * 0x2)))
  t1468 = (v13878 & 0x3a9)
  t1469 = (extract<15:0>(v13635) - extract<15:0>(v13627))
  t1470 = (v13529 | v13908)
  t1471 = -(v13911)
  t1472 = (v13919 & 0x7ff)
  t1473 = (extract<31:0>(v13942) & v13908)
  t1474 = (v13944 | extract<31:0>(v13906))
  t1475 = (v13952 + v13883)
  t1476 = (v13862 + v13810)
  t1477 = (v13969 - v13960)
  t1478 = (v13978 << 0x16)
  t1479 = (v13599 & 0x3fffff)
  t1480 = (v13997 | v13987)
  t1481 = (v14005 + 0xf5000000)
  t1482 = (v14015 & 0xffff)
  t1483 = (v14015 >> 0x10)
  t1484 = (v14036 * 0x512f0000)
  t1485 = (v14028 * 0x2baf512f)
  t1486 = (v14049 + v14044)
  t1487 = (v14054 & 0x7ff)
  t1488 = (0x97 + v14054)
  t1489 = (v14077 & 0x7ff)
  t1490 = (v14054 >> 0xb)
  t1491 = (v14100 & 0x7ff)
  t1492 = (extract<15:0>(v14090) - extract<15:0>(v14067))
  t1493 = extract<31:0>((v14128 + v14136))
  t1494 = (v14138 & 0x7ff)
  t1495 = (v14143 >> 0x1)
  t1496 = (v14153 & v14077)
  t1497 = (v14163 + v14163)
  t1498 = (v14054 - v14171)
  t1499 = (v14054 >> 0x16)
  t1500 = (extract<15:0>(v14143) - extract<15:0>(v14110))
  t1501 = (0x3dc + extract<31:0>(v14207))
  t1502 = (v14217 << 0xa)
  t1503 = (v14228 | v14153)
  t1504 = (v14182 + v14236)
  t1505 = (v14236 + v14077)
  t1506 = (v14217 & 0x3ff)
  t1507 = (v14253 & 0x7ff)
  t1508 = (extract<15:0>(v14090) - extract<15:0>(v14272))
  t1509 = (v14264 >> 0x1)
  t1510 = (extract<31:0>(v14324) & extract<31:0>(v14295))
  t1511 = (v14299 + extract<31:0>(v14128))
  t1512 = (v14334 + extract<31:0>(v14295))
  t1513 = extract<31:0>((v14344 + v14141))
  t1514 = (v14352 & 0x7ff)
  t1515 = (extract<15:0>(v14143) - extract<15:0>(v14355))
  t1516 = (extract<31:0>(v14378) | v14326)
  t1517 = (v14380 + extract<31:0>(v14207))
  t1518 = (v14090 >> 0xa)
  t1519 = extract<31:0>((v14398 + (v14128 * 0x2)))
  t1520 = (v14405 + 0x80e)
  t1521 = (v14408 & v14264)
  t1522 = extract<31:0>((v14245 + v14086))
  t1523 = (v14425 & 0x7ff)
  t1524 = (extract<15:0>(v14430) - extract<15:0>(v14272))
  t1525 = (v14343 - v14417)
  t1526 = (v14455 - extract<31:0>(v14453))
  t1527 = (v14464 + 0x407)
  t1528 = (v14475 & 0x7ff)
  t1529 = (extract<15:0>(v14484) - extract<15:0>(v14355))
  t1530 = (v14417 + extract<31:0>(v14453))
  t1531 = -(v14509)
  t1532 = (v14518 & 0x7ff)
  t1533 = (extract<31:0>(v14541) & extract<31:0>(v14453))
  t1534 = (v14543 | extract<31:0>(v14507))
  t1535 = (v14388 - v14551)
  t1536 = (v14425 >> 0x5)
  t1537 = (v14570 & 0x1f)
  t1538 = (v14578 << 0x8)
  t1539 = extract<31:0>((v14426 * 0x8))
  t1540 = extract<7:0>((v14426 * 0x8))
  t1541 = zext<?>(v14599)
  t1542 = (v14600 | v14588)
  t1543 = (v14578 << 0x9)
  t1544 = (v14425 & 0x1f)
  t1545 = (v14621 << 0x4)
  t1546 = (v14629 | v14611)
  t1547 = (v14603 + v14559)
  t1548 = (v14559 + v14559)
  t1549 = (v14654 + 0x3b8)
  t1550 = (v14665 & v14637)
  t1551 = (v14645 - v14674)
  t1552 = (v14682 + 0x3dc)
  t1553 = (v14695 >> 0x5)
  t1554 = (v14704 & 0x1f)
  t1555 = (v14425 & v14712)
  t1556 = (v14244 + v14712)
  t1557 = (v14728 + 0x97)
  t1558 = (v14720 + v14720)
  t1559 = (v14737 - v14746)
  t1560 = (v14737 & 0x7ff)
  t1561 = (v14757 & 0x7ff)
  t1562 = (extract<15:0>(v14768) - extract<15:0>(v14430))
  t1563 = extract<31:0>(v14792)
  t1564 = (v14800 & 0x7ff)
  t1565 = (extract<15:0>(v14768) - extract<15:0>(v14776))
  t1566 = extract<31:0>(v14821)
  t1567 = (extract<31:0>(v14821) << 0xb)
  t1568 = (v14832 | v14776)
  t1569 = (v14829 & 0x7ff)
  t1570 = (extract<15:0>(v14803) - extract<15:0>(v14484))
  t1571 = (extract<15:0>(v14803) - extract<15:0>(v14848))
  t1572 = (extract<31:0>(v14880) << 0x16)
  t1573 = (v14840 & 0x3fffff)
  t1574 = (v14898 | v14888)
  t1575 = (v14906 & 0xffff)
  t1576 = (v14906 >> 0x10)
  t1577 = (v14926 * 0x4e370000)
  t1578 = (v14918 * 0x4f1d4e37)
  t1579 = (v14939 + v14934)
  t1580 = (v14944 >> 0xb)
  t1581 = extract<31:0>((v14945 + v14963))
  t1582 = (v14965 & 0xffff)
  t1583 = (v14965 & 0x7ff)
  t1584 = (v14980 - 0x2c7)
  t1585 = (v14955 + extract<31:0>(v15003))
  t1586 = extract<31:0>((v15006 + v15014))
  t1587 = (v15016 & 0x7ff)
  t1588 = (v15023 >> 0x5)
  t1589 = extract<31:0>((0x1 + v15034))
  t1590 = (v15023 >> 0xa)
  t1591 = (v14944 >> 0x16)
  t1592 = (v15005 & 0x7ff)
  t1593 = (extract<31:0>(v15119) & extract<31:0>(v15003))
  t1594 = (v15023 - 0x259)
  t1595 = (extract<31:0>(v15144) | v15121)
  t1596 = (v15097 + 0x2b1)
  t1597 = (v15156 + v15146)
  t1598 = ((extract<7:0>((0x1 + v15034)) & 0x1f) - (extract<7:0>(v15033) & 0x1f))
  t1599 = extract<31:0>((v15166 + v15166))
  t1600 = ((extract<7:0>((0x1 + v15034)) & 0x1f) - ((extract<7:0>((0x1 + v15034)) - (0x2 * (extract<7:0>(v15033) & 0x1))) & 0x1f))
  t1601 = extract<31:24>(v15089)
  t1602 = extract<23:16>(v15089)
  t1603 = extract<15:8>(v15089)
  t1604 = extract<31:0>(v15240)
  t1605 = extract<63:56>(v14966)
  t1606 = extract<55:48>(v14966)
  t1607 = extract<47:40>(v14966)
  t1608 = extract<39:32>(v14966)
  t1609 = extract<31:24>((v14945 + v14963))
  t1610 = extract<23:16>((v14945 + v14963))
  t1611 = extract<15:8>((v14945 + v14963))
  t1612 = (v14965 & 0x10)
  t1613 = (v14970 >> 0x4)
  t1614 = (v15340 & 0x3e)
  t1615 = (v15332 >> 0x4)
  t1616 = (v15358 | v15350)
  t1617 = (v15016 << 0x7)
  t1618 = (v15340 & 0x40)
  t1619 = (v15384 | v15376)
  t1620 = extract<31:0>((v15367 + v15393))
  t1621 = (v15366 << 0x9)
  t1622 = (v14965 & 0xf)
  t1623 = (v15413 << 0x5)
  t1624 = (v15421 | v15403)
  t1625 = (v15165 >> 0x5)
  t1626 = (v15439 & 0x1f)
  t1627 = (v15429 | v15447)
  t1628 = (v15165 << 0x6)
  t1629 = extract<31:0>((v15483 + v15034))
  t1630 = (v15490 & 0x7ff)
  t1631 = extract<31:24>(v15497)
  t1632 = extract<23:16>(v15497)
  t1633 = extract<15:8>(v15497)
  t1634 = (v15392 & 0x3c0)
  t1635 = (v15400 & 0x3ff)
  t1636 = (v15429 & 0x7e0)
  t1637 = (v15457 & 0x7ff)
  t1638 = (extract<15:0>(v15541) - extract<15:0>(v15551))
  t1639 = (v15533 >> 0x2)
  t1640 = (v15016 >> 0x3)
  t1641 = (v15586 & 0x3)
  t1642 = (extract<15:0>(v15516) - extract<15:0>(v15533))
  t1643 = (extract<31:0>(v15617) + v15594)
  t1644 = (v15619 << 0x8)
  t1645 = (v15628 | v15578)
  t1646 = (v15644 + 0x1)
  t1647 = (v15490 & 0x1)
  t1648 = (v15657 + v15657)
  t1649 = (v15647 - v15665)
  t1650 = (v15636 + extract<31:0>(v15574))
  t1651 = extract<63:56>(v15688)
  t1652 = extract<55:48>(v15688)
  t1653 = extract<47:40>(v15688)
  t1654 = extract<39:32>(v15688)
  t1655 = extract<31:24>(v15687)
  t1656 = extract<23:16>(v15687)
  t1657 = extract<15:8>(v15687)
  t1658 = (v15687 >> 0x9)
  t1659 = (v15707 & 0x1)
  t1660 = (v15647 & 0x7ff)
  t1661 = (v15676 & 0x7ff)
  t1662 = (extract<15:0>(v15732) - extract<15:0>(v15497))
  t1663 = extract<31:0>(v15758)
  t1664 = (v15766 & 0x7ff)
  t1665 = (extract<15:0>(v15732) - extract<15:0>(v15740))
  t1666 = extract<31:0>(v15787)
  t1667 = (extract<31:0>(v15787) << 0xb)
  t1668 = (v15818 | v15740)
  t1669 = (v15815 & 0x7ff)
  t1670 = (extract<15:0>(v15769) - extract<15:0>(v15551))
  t1671 = (extract<15:0>(v15769) - extract<15:0>(v15834))
  t1672 = (extract<31:0>(v15877) << 0x16)
  t1673 = (v15826 & 0x3fffff)
  t1674 = (v15915 | v15905)
  t1675 = (v15923 >> (zext<32>((extract<7:0>(v15715) | 0x2)) & 0x1f))
  t1676 = extract<31:0>((v15491 + v15932))
  t1677 = (v15490 & v15931)
  t1678 = (v15951 + v15951)
  t1679 = (v15948 - v15959)
  t1680 = (v15165 >> 0x4)
  t1681 = (v15979 & 0x1)
  t1682 = extract<63:56>(v15458)
  t1683 = extract<55:48>(v15458)
  t1684 = extract<47:40>(v15458)
  t1685 = extract<39:32>(v15458)
  t1686 = extract<31:24>(v15457)
  t1687 = extract<23:16>(v15457)
  t1688 = extract<15:8>(v15457)
  t1689 = extract<31:0>((v15988 + (v15458 * 0x2)))
  t1690 = (v15931 >> 0xa)
  t1691 = (v16011 & v16006)
  t1692 = extract<63:56>(v15932)
  t1693 = extract<55:48>(v15932)
  t1694 = extract<47:40>(v15932)
  t1695 = extract<39:32>(v15932)
  t1696 = extract<31:24>(v15931)
  t1697 = extract<23:16>(v15931)
  t1698 = extract<15:8>(v15931)
  t1699 = (v15931 & 0x7ff)
  t1700 = (v15948 & 0x7ff)
  t1701 = (v15970 & 0x1)
  t1702 = (v16060 + v16060)
  t1703 = -(v16068)
  t1704 = (v16077 + v15970)
  t1705 = (v16086 + 0x1)
  t1706 = extract<31:0>((0x1 + v15971))
  t1707 = (v15970 & 0x7ff)
  t1708 = (v16103 & 0x7ff)
  t1709 = (v16095 & 0x7ff)
  t1710 = (v15931 >> 0xb)
  t1711 = (v16134 & 0x7ff)
  t1712 = (v16134 + v15457)
  t1713 = (extract<15:0>(v16042) - extract<15:0>(v16050))
  t1714 = (extract<15:0>(v16108) - extract<15:0>(v16050))
  t1715 = (v16152 + extract<31:0>(v16176))
  t1716 = (v16195 & 0x7ff)
  t1717 = (v16195 - v16019)
  t1718 = (v16214 - extract<31:0>(v16193))
  t1719 = (v16223 & 0x7ff)
  t1720 = extract<31:24>(v16234)
  t1721 = extract<23:16>(v16234)
  t1722 = extract<15:8>(v16234)
  t1723 = (v16223 + extract<31:0>(v16263))
  t1724 = (v16265 & 0x7ff)
  t1725 = (extract<15:0>(v16116) - extract<15:0>(v16124))
  t1726 = extract<31:0>(v16292)
  t1727 = (extract<31:0>(v16292) << 0xb)
  t1728 = (v16303 | v16124)
  t1729 = (v14965 >> 0x5)
  t1730 = (v16321 & 0x1)
  t1731 = extract<31:0>((v16330 + (v16337 * 0x2)))
  t1732 = (v15931 >> 0x15)
  t1733 = (v16346 & v16339)
  t1734 = (v16300 & 0x7ff)
  t1735 = (v15931 >> 0x16)
  t1736 = (extract<15:0>(v16144) - extract<15:0>(v16206))
  t1737 = (v15457 + extract<31:0>(v16176))
  t1738 = (v16399 & 0x7ff)
  t1739 = (extract<31:0>(v16422) & extract<31:0>(v16176))
  t1740 = (v16424 | extract<31:0>(v16395))
  t1741 = (extract<31:0>(v16454) & extract<31:0>(v16263))
  t1742 = (extract<15:0>(v16234) - extract<15:0>(v16206))
  t1743 = (v16019 + extract<31:0>(v16193))
  t1744 = -(v16481)
  t1745 = (v16490 & 0x7ff)
  t1746 = (extract<31:0>(v16513) & extract<31:0>(v16193))
  t1747 = (v16515 | extract<31:0>(v16479))
  t1748 = (extract<15:0>(v16276) - extract<15:0>(v16362))
  t1749 = (v16372 + v15687)
  t1750 = (v16547 + v16432)
  t1751 = (v16556 + v16456)
  t1752 = (v16565 - extract<31:0>(v16539))
  t1753 = (v16574 << 0x16)
  t1754 = (v16311 & 0x3fffff)
  t1755 = (v16593 | v16583)
  t1756 = (v16601 & 0xffff)
  t1757 = (v16601 >> 0x10)
  t1758 = (v16621 * 0x512f0000)
  t1759 = (v16613 * 0x2baf512f)
  t1760 = (v16634 + v16629)
  t1761 = (v16639 & 0x7ff)
  t1762 = (0x97 + v16639)
  t1763 = (v16662 & 0x7ff)
  t1764 = (v16639 >> 0xb)
  t1765 = (v16683 & 0x7ff)
  t1766 = (extract<15:0>(v16673) - extract<15:0>(v16652))
  t1767 = extract<31:0>((v16711 + v16719))
  t1768 = (v16721 & 0x7ff)
  t1769 = (v16724 >> 0x1)
  t1770 = (v16736 & v16662)
  t1771 = (v16746 + v16746)
  t1772 = (v16639 - v16754)
  t1773 = (v16639 >> 0x16)
  t1774 = (extract<15:0>(v16724) - extract<15:0>(v16693))
  t1775 = extract<31:0>((v16790 + v16798))
  t1776 = (v16800 << 0xa)
  t1777 = (v16805 | v16736)
  t1778 = (v16765 + v16813)
  t1779 = (v16813 + v16662)
  t1780 = (v16800 & 0x3ff)
  t1781 = (v16830 & 0x7ff)
  t1782 = (extract<15:0>(v16673) - extract<15:0>(v16849))
  t1783 = (v16841 >> 0x1)
  t1784 = (extract<31:0>(v16921) & extract<31:0>(v16872))
  t1785 = (v16896 + extract<31:0>(v16711))
  t1786 = (v16931 + extract<31:0>(v16872))
  t1787 = extract<31:0>((v16941 + v16719))
  t1788 = (v16949 & 0x7ff)
  t1789 = (extract<15:0>(v16724) - extract<15:0>(v16954))
  t1790 = (extract<31:0>(v16977) | v16923)
  t1791 = (v16990 + extract<31:0>(v16790))
  t1792 = (0x97 + v16821)
  t1793 = (v17009 & 0x7ff)
  t1794 = (extract<15:0>(v17020) - extract<15:0>(v16849))
  t1795 = (v16673 >> 0xa)
  t1796 = extract<31:0>((v17046 + (v16711 * 0x2)))
  t1797 = (v17053 + 0x80e)
  t1798 = (v17056 & v16841)
  t1799 = extract<31:0>((v17066 + v17043))
  t1800 = -(v17073)
  t1801 = (v17076 & 0x7ff)
  t1802 = (v16940 - v17065)
  t1803 = (extract<31:0>(v17099) & extract<31:0>(v17043))
  t1804 = (v17101 - extract<31:0>(v17043))
  t1805 = (v17118 + 0x407)
  t1806 = (v17131 & 0x7ff)
  t1807 = (extract<15:0>(v17140) - extract<15:0>(v16954))
  t1808 = (v7969 + v7946)
  t1809 = (v17169 + 0x6800000)
  t1810 = (extract<31:0>(v17163) | v17110)
  t1811 = (v16998 - v17187)
  t1812 = (v17009 >> 0x5)
  t1813 = (v17206 & 0x1f)
  t1814 = (v17214 << 0x8)
  t1815 = extract<31:0>((v17010 * 0x8))
  t1816 = extract<7:0>((v17010 * 0x8))
  t1817 = zext<?>(v17235)
  t1818 = (v17236 | v17224)
  t1819 = (v17214 << 0x9)
  t1820 = (v17009 & 0x1f)
  t1821 = (v17257 << 0x4)
  t1822 = (v17265 | v17247)
  t1823 = (v17239 + v17195)
  t1824 = (v17195 + v17195)
  t1825 = (v17290 + 0x3b8)
  t1826 = (v17301 & v17273)
  t1827 = (v17281 - v17310)
  t1828 = (v17318 + 0x3dc)
  t1829 = (v17331 >> 0x5)
  t1830 = (v17340 & 0x1f)
  t1831 = (v17009 & v17348)
  t1832 = (v16821 + v17348)
  t1833 = (v17364 + 0x97)
  t1834 = (v17356 + v17356)
  t1835 = (v17373 - v17382)
  t1836 = (v17373 & 0x7ff)
  t1837 = (v17393 & 0x7ff)
  t1838 = (extract<15:0>(v17404) - extract<15:0>(v17020))
  t1839 = extract<31:0>(v17428)
  t1840 = (v17436 & 0x7ff)
  t1841 = (extract<15:0>(v17404) - extract<15:0>(v17412))
  t1842 = extract<31:24>(v17178)
  t1843 = extract<23:16>(v17178)
  t1844 = extract<15:8>(v17178)
  t1845 = extract<31:0>(v17455)
  t1846 = (extract<31:0>(v17455) << 0xb)
  t1847 = (v17475 | v17412)
  t1848 = (v17472 & 0x7ff)
  t1849 = (extract<15:0>(v17439) - extract<15:0>(v17140))
  t1850 = (extract<15:0>(v17439) - extract<15:0>(v17491))
  t1851 = (extract<31:0>(v17538) << 0x16)
  t1852 = (v17483 & 0x3fffff)
  t1853 = (v17556 | v17546)
  t1854 = (v17564 & 0xffff)
  t1855 = (v17564 >> 0x10)
  t1856 = (v17584 * 0x4e370000)
  t1857 = (v17576 * 0x4f1d4e37)
  t1858 = (v17597 + v17592)
  t1859 = (v17602 >> 0x16)
  t1860 = (v17602 >> 0xb)
  t1861 = (v17602 + 0x2c7)
  t1862 = (0xffff & v17633)
  t1863 = (v17633 & 0x7ff)
  t1864 = (v17652 - 0x2c7)
  t1865 = (v17623 + extract<31:0>(v17675))
  t1866 = extract<31:0>((v17678 + v17686))
  t1867 = (v17688 & 0x7ff)
  t1868 = (v17693 - 0x259)
  t1869 = (v17677 & 0x7ff)
  t1870 = (extract<31:0>(v17732) & extract<31:0>(v17675))
  t1871 = (v17734 | extract<31:0>(v17716))
  t1872 = (v17613 + 0x2b1)
  t1873 = (v17752 + v17742)
  t1874 = (v17633 & 0x10)
  t1875 = (v17642 >> 0x4)
  t1876 = (v17780 & 0x3e)
  t1877 = (v17772 >> 0x4)
  t1878 = (v17798 | v17790)
  t1879 = (v17688 << 0x7)
  t1880 = (v17780 & 0x40)
  t1881 = (v17824 | v17816)
  t1882 = extract<31:24>((0x3c0 & v17832))
  t1883 = extract<23:16>((0x3c0 & v17832))
  t1884 = extract<15:8>((0x3c0 & v17832))
  t1885 = (0x3c0 & v17832)
  t1886 = (v17832 | v17806)
  t1887 = (v17852 & 0x3ff)
  t1888 = (v17806 << 0x9)
  t1889 = (v17633 & 0xf)
  t1890 = (v17878 << 0x5)
  t1891 = (v17886 | v17870)
  t1892 = (v17761 >> 0x5)
  t1893 = extract<31:0>(v17937)
  t1894 = extract<31:0>((v17937 + v17947))
  t1895 = extract<31:0>(v17947)
  t1896 = (v17761 >> 0x6)
  t1897 = (v17904 & 0x1f)
  t1898 = (v17894 | v18004)
  t1899 = (v18012 & 0x7ff)
  t1900 = ((extract<7:0>((v17937 + v17947)) & 0x1f) - ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & 0x1f))
  t1901 = ((extract<7:0>((v17937 + v17947)) & 0x1f) - ((extract<7:0>((v17937 + v17947)) - (0x2 * ((((extract<7:0>(v17761) >> 0x2) & 0x7) | (extract<7:0>(v17904) << 0x3)) & extract<7:0>(v17947)))) & 0x1f))
  t1902 = (extract<31:0>(v17947) & 0xff)
  t1903 = (v17693 >> 0x5)
  t1904 = (v17761 << 0x6)
  t1905 = (v18179 | v18171)
  t1906 = extract<31:0>((v18188 + v18164))
  t1907 = (v18187 & v18163)
  t1908 = (v18200 + v18200)
  t1909 = (v18197 - v18208)
  t1910 = (v18187 & 0x7ff)
  t1911 = (v18197 & 0x7ff)
  t1912 = (v18219 & 0x7ff)
  t1913 = (extract<15:0>(v18253) - extract<15:0>(v18245))
  t1914 = extract<31:0>(v18279)
  t1915 = (v18287 & 0x7ff)
  t1916 = (extract<15:0>(v18253) - extract<15:0>(v18261))
  t1917 = (0x7ff & extract<31:0>(v18306))
  t1918 = (extract<31:0>(v18306) << 0xb)
  t1919 = (v18322 | v18261)
  t1920 = (extract<15:0>(v18004) - extract<15:0>(v18022))
  t1921 = (v17862 >> 0x2)
  t1922 = (v17688 >> 0x3)
  t1923 = (v18365 & 0x3)
  t1924 = (extract<15:0>((0x3c0 & v17832)) - extract<15:0>(v17862))
  t1925 = (extract<31:0>(v18396) + v18373)
  t1926 = (v18398 << 0x8)
  t1927 = (v18407 | v18357)
  t1928 = (extract<15:0>(v18290) - extract<15:0>(v18022))
  t1929 = (extract<15:0>(v18290) - extract<15:0>(v18314))
  t1930 = (extract<31:0>(v18456) << 0x16)
  t1931 = (v18330 & 0x3fffff)
  t1932 = (v18474 | v18464)
  t1933 = extract<31:24>(v18482)
  t1934 = extract<23:16>(v18482)
  t1935 = extract<15:8>(v18482)
  t1936 = extract<63:56>(v18688)
  t1937 = extract<55:48>(v18688)
  t1938 = extract<47:40>(v18688)
  t1939 = extract<39:32>(v18688)
  t1940 = extract<31:24>(v18688)
  t1941 = extract<23:16>(v18688)
  t1942 = extract<15:8>(v18688)
  t1943 = (v18792 - v18799)
  t1944 = extract<63:56>(v18893)
  t1945 = extract<55:48>(v18893)
  t1946 = extract<47:40>(v18893)
  t1947 = extract<39:32>(v18893)
  t1948 = extract<31:24>(v18893)
  t1949 = extract<23:16>(v18893)
  t1950 = extract<15:8>(v18893)
  t1951 = extract<31:0>(v19053)
  t1952 = extract<63:56>(v19413)
  t1953 = extract<55:48>(v19413)
  t1954 = extract<47:40>(v19413)
  t1955 = extract<39:32>(v19413)
  t1956 = extract<31:24>(v19413)
  t1957 = extract<23:16>(v19413)
  t1958 = extract<15:8>(v19413)
  t1959 = extract<63:56>(v19987)
  t1960 = extract<55:48>(v19987)
  t1961 = extract<47:40>(v19987)
  t1962 = extract<39:32>(v19987)
  t1963 = extract<31:24>(v19987)
  t1964 = extract<23:16>(v19987)
  t1965 = extract<15:8>(v19987)
  t1966 = (v15457 << 0xb)
  t1967 = (v20203 + v15497)
  t1968 = (v20211 & 0x3fffff)
  t1969 = (v15687 << 0x16)
  t1970 = (v20222 | v20232)
  t1971 = (v20240 & v15931)
  t1972 = (0x9fdc6993 & extract<31:0>(v20270))
  t1973 = (v20362 - v20339)
  t1974 = (v20250 - v20248)
  t1975 = (extract<31:0>(v20360) + zext<?>(v20398))
  t1976 = (v20250 - v20332)
  t1977 = extract<63:56>(v20434)
  t1978 = extract<55:48>(v20434)
  t1979 = extract<47:40>(v20434)
  t1980 = extract<39:32>(v20434)
  t1981 = extract<31:24>(v20434)
  t1982 = extract<23:16>(v20434)
  t1983 = extract<15:8>(v20434)
  t1984 = (v20404 - (extract<31:0>(v20384) + zext<?>(v20426)))
  t1985 = extract<63:56>(v20197)
  t1986 = extract<55:48>(v20197)
  t1987 = extract<47:40>(v20197)
  t1988 = extract<39:32>(v20197)
  t1989 = extract<31:24>(v20197)
  t1990 = extract<23:16>(v20197)
  t1991 = extract<15:8>(v20197)
  t1992 = extract<63:56>(v20731)
  t1993 = extract<55:48>(v20731)
  t1994 = extract<47:40>(v20731)
  t1995 = extract<39:32>(v20731)
  t1996 = extract<31:24>(v20731)
  t1997 = extract<23:16>(v20731)
  t1998 = extract<15:8>(v20731)
  t1999 = extract<63:56>(v20972)
  t2000 = extract<55:48>(v20972)
  t2001 = extract<47:40>(v20972)
  t2002 = extract<39:32>(v20972)
  t2003 = extract<31:24>(v20972)
  t2004 = extract<23:16>(v20972)
  t2005 = extract<15:8>(v20972)
  t2006 = extract<63:56>(v21169)
  t2007 = extract<55:48>(v21169)
  t2008 = extract<47:40>(v21169)
  t2009 = extract<39:32>(v21169)
  t2010 = extract<31:24>(v21169)
  t2011 = extract<23:16>(v21169)
  t2012 = extract<15:8>(v21169)
  t2013 = (v21356 - v21358)
  t2014 = (v21356 - v21388)
  t2015 = extract<63:56>(v21356)
  t2016 = extract<55:48>(v21356)
  t2017 = extract<47:40>(v21356)
  t2018 = extract<39:32>(v21356)
  t2019 = extract<31:24>(v21356)
  t2020 = extract<23:16>(v21356)
  t2021 = extract<15:8>(v21356)
  t2022 = extract<63:56>(v21457)
  t2023 = extract<55:48>(v21457)
  t2024 = extract<47:40>(v21457)
  t2025 = extract<39:32>(v21457)
  t2026 = extract<31:24>(v21457)
  t2027 = extract<23:16>(v21457)
  t2028 = extract<15:8>(v21457)
  t2029 = extract<63:56>(v21470)
  t2030 = extract<55:48>(v21470)
  t2031 = extract<47:40>(v21470)
  t2032 = extract<39:32>(v21470)
  t2033 = extract<31:24>(v21470)
  t2034 = extract<23:16>(v21470)
  t2035 = extract<15:8>(v21470)
  t2036 = extract<63:56>(v21483)
  t2037 = extract<55:48>(v21483)
  t2038 = extract<47:40>(v21483)
  t2039 = extract<39:32>(v21483)
  t2040 = extract<31:24>(v21483)
  t2041 = extract<23:16>(v21483)
  t2042 = extract<15:8>(v21483)
  t2043 = extract<63:56>(v21509)
  t2044 = extract<55:48>(v21509)
  t2045 = extract<47:40>(v21509)
  t2046 = extract<39:32>(v21509)
  t2047 = extract<31:24>(v21509)
  t2048 = extract<23:16>(v21509)
  t2049 = extract<15:8>(v21509)
  t2050 = extract<63:56>(v21522)
  t2051 = extract<55:48>(v21522)
  t2052 = extract<47:40>(v21522)
  t2053 = extract<39:32>(v21522)
  t2054 = extract<31:24>(v21522)
  t2055 = extract<23:16>(v21522)
  t2056 = extract<15:8>(v21522)
  t2057 = extract<63:56>(v21574)
  t2058 = extract<55:48>(v21574)
  t2059 = extract<47:40>(v21574)
  t2060 = extract<39:32>(v21574)
  t2061 = extract<31:24>(v21574)
  t2062 = extract<23:16>(v21574)
  t2063 = extract<15:8>(v21574)
  t2064 = extract<63:56>(v21600)
  t2065 = extract<55:48>(v21600)
  t2066 = extract<47:40>(v21600)
  t2067 = extract<39:32>(v21600)
  t2068 = extract<31:24>(v21600)
  t2069 = extract<23:16>(v21600)
  t2070 = extract<15:8>(v21600)
  t2071 = extract<63:56>(v21613)
  t2072 = extract<55:48>(v21613)
  t2073 = extract<47:40>(v21613)
  t2074 = extract<39:32>(v21613)
  t2075 = extract<31:24>(v21613)
  t2076 = extract<23:16>(v21613)
  t2077 = extract<15:8>(v21613)
  t2078 = extract<63:56>(v21626)
  t2079 = extract<55:48>(v21626)
  t2080 = extract<47:40>(v21626)
  t2081 = extract<39:32>(v21626)
  t2082 = extract<31:24>(v21626)
  t2083 = extract<23:16>(v21626)
  t2084 = extract<15:8>(v21626)
  t2085 = extract<63:56>(v21652)
  t2086 = extract<55:48>(v21652)
  t2087 = extract<47:40>(v21652)
  t2088 = extract<39:32>(v21652)
  t2089 = extract<31:24>(v21652)
  t2090 = extract<23:16>(v21652)
  t2091 = extract<15:8>(v21652)
  t2092 = extract<63:56>(v21665)
  t2093 = extract<55:48>(v21665)
  t2094 = extract<47:40>(v21665)
  t2095 = extract<39:32>(v21665)
  t2096 = extract<31:24>(v21665)
  t2097 = extract<23:16>(v21665)
  t2098 = extract<15:8>(v21665)
  t2099 = extract<63:56>(v21678)
  t2100 = extract<55:48>(v21678)
  t2101 = extract<47:40>(v21678)
  t2102 = extract<39:32>(v21678)
  t2103 = extract<31:24>(v21678)
  t2104 = extract<23:16>(v21678)
  t2105 = extract<15:8>(v21678)
  t2106 = extract<63:56>(v21429)
  t2107 = extract<55:48>(v21429)
  t2108 = extract<47:40>(v21429)
  t2109 = extract<39:32>(v21429)
  t2110 = extract<31:24>(v21429)
  t2111 = extract<23:16>(v21429)
  t2112 = extract<15:8>(v21429)
  t2113 = (v22605 - v22654)
  t2114 = extract<63:56>(v23606)
  t2115 = extract<55:48>(v23606)
  t2116 = extract<47:40>(v23606)
  t2117 = extract<39:32>(v23606)
  t2118 = extract<31:24>(v23606)
  t2119 = extract<23:16>(v23606)
  t2120 = extract<15:8>(v23606)
  t2121 = extract<31:0>(v23653)
  t2122 = (v23657 >> 0x13)
  t2123 = (v23670 & 0x7ffff)
  t2124 = extract<31:0>((0x78001 + v23653))
  t2125 = (v23681 & 0x7ffff)
  t2126 = (v23684 - v23673)
  t2127 = (extract<31:0>(v23700) - 0x1)
  t2128 = (v23708 >> 0xc)
  t2129 = (v23716 & 0x1)
  t2130 = extract<63:56>(v23653)
  t2131 = extract<55:48>(v23653)
  t2132 = extract<47:40>(v23653)
  t2133 = extract<39:32>(v23653)
  t2134 = extract<31:24>(v23653)
  t2135 = extract<23:16>(v23653)
  t2136 = extract<15:8>(v23653)
  t2137 = (v23754 >> 0x1f)
  t2138 = (((extract<7:0>(v23757) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724))))) & extract<7:0>(v23757)) ^ (((v24053 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v23757) ^ extract<7:0>(v23724)) & extract<7:0>(v23757)) ^ extract<7:0>(v23724)))))
  t2139 = zext<?>(v24145)
  t2140 = extract<63:56>(v24147)
  t2141 = extract<55:48>(v24147)
  t2142 = extract<47:40>(v24147)
  t2143 = extract<39:32>(v24147)
  t2144 = extract<31:24>(v24146)
  t2145 = extract<23:16>(v24146)
  t2146 = extract<15:8>(v24146)
  t2147 = extract<63:56>(v24174)
  t2148 = extract<55:48>(v24174)
  t2149 = extract<47:40>(v24174)
  t2150 = extract<39:32>(v24174)
  t2151 = extract<31:24>(v24174)
  t2152 = extract<23:16>(v24174)
  t2153 = extract<15:8>(v24174)
  t2154 = extract<31:0>(v18688)
  t2155 = (v24189 >> 0x1f)
  t2156 = (v24189 >> (zext<32>((extract<7:0>(v24194) | 0x2)) & 0x1f))
  t2157 = extract<63:56>(v24212)
  t2158 = extract<55:48>(v24212)
  t2159 = extract<47:40>(v24212)
  t2160 = extract<39:32>(v24212)
  t2161 = extract<31:24>(v24211)
  t2162 = extract<23:16>(v24211)
  t2163 = extract<15:8>(v24211)
  t2164 = (v24211 & v24189)
  t2165 = extract<31:0>((v24212 + v24190))
  t2166 = extract<31:24>((v24212 + v24190))
  t2167 = extract<23:16>((v24212 + v24190))
  t2168 = extract<15:8>((v24212 + v24190))
  t2169 = extract<7:0>((v24212 + v24190))
  t2170 = extract<63:56>(v24190)
  t2171 = extract<55:48>(v24190)
  t2172 = extract<47:40>(v24190)
  t2173 = extract<39:32>(v24190)
  t2174 = extract<31:0>((v24233 + v24233))
  t2175 = extract<63:56>(v24233)
  t2176 = extract<55:48>(v24233)
  t2177 = extract<47:40>(v24233)
  t2178 = extract<39:32>(v24233)
  t2179 = extract<31:24>(v24232)
  t2180 = extract<23:16>(v24232)
  t2181 = extract<15:8>(v24232)
  t2182 = (v24240 - v24263)
  t2183 = extract<63:56>(v24282)
  t2184 = extract<55:48>(v24282)
  t2185 = extract<47:40>(v24282)
  t2186 = extract<39:32>(v24282)
  t2187 = extract<31:24>(v24281)
  t2188 = extract<23:16>(v24281)
  t2189 = extract<15:8>(v24281)
  t2190 = (v24211 & 0x7ffff)
  t2191 = (v24240 & 0x7ffff)
  t2192 = (v24189 >> 0x13)
  t2193 = (v24211 >> 0x13)
  t2194 = (v24232 >> 0x12)
  t2195 = (v24281 & 0x7ffff)
  t2196 = (v24315 - v24355)
  t2197 = (v24315 - v24307)
  t2198 = (extract<31:0>(v24387) - extract<31:0>(v24371))
  t2199 = (v24395 << 0x13)
  t2200 = (v24406 | v24355)
  t2201 = (v24395 & 0x1ff8)
  t2202 = (v24414 & 0x7ff)
  t2203 = (v24424 >> 0x3)
  t2204 = (v24444 * 0x12f)
  t2205 = (v24436 * 0xae)
  t2206 = (v24457 + v24452)
  t2207 = (v24414 & 0x3ff800)
  t2208 = (v24473 >> 0xb)
  t2209 = (v24481 * 0x5ea)
  t2210 = (v24462 + v24489)
  t2211 = (v24481 * 0x12f)
  t2212 = (v24503 >> 0xb)
  t2213 = (v24510 + v24494)
  t2214 = (v24436 * 0x5ea)
  t2215 = (v24527 >> 0xb)
  t2216 = (v24534 + v24518)
  t2217 = (v24436 * 0x12f)
  t2218 = (v24527 << 0xb)
  t2219 = (v24556 + v24551)
  t2220 = (v24503 << 0xb)
  t2221 = (v24573 + v24564)
  t2222 = (v24564 & 0x3fffff)
  t2223 = (v24581 & 0x3fffff)
  t2224 = (v24581 + 0x3897)
  t2225 = (v24612 & 0x7ffff)
  t2226 = (v24623 >> 0xc)
  t2227 = (v24602 >> 0x13)
  t2228 = (v24551 - v24592)
  t2229 = (v24602 - v24592)
  t2230 = ((extract<31:0>(v24666) + v24542) + zext<?>(v24670))
  t2231 = (v24623 - 0x3897)
  t2232 = extract<31:0>((v24693 + (v24677 * 0x8)))
  t2233 = extract<31:0>((v24702 + v24704))
  t2234 = (v24706 << 0x7)
  t2235 = (v24711 | v24633)
  t2236 = (v24719 & v24612)
  t2237 = (v24719 + v24612)
  t2238 = (v24729 + v24729)
  t2239 = (v24739 - v24748)
  t2240 = (v24706 & 0x1fff)
  t2241 = (v24768 >> 0xb)
  t2242 = (v24623 >> 0x12)
  t2243 = extract<31:0>((v24787 + (v24702 * 0x2)))
  t2244 = (v24794 + 0x3dc8)
  t2245 = (v24797 & v24778)
  t2246 = (v24719 & 0x7ffff)
  t2247 = (v24759 & 0x7ffff)
  t2248 = (v24759 & 0x1ff)
  t2249 = (v24838 << 0x7)
  t2250 = (v24759 << 0x7)
  t2251 = (v24856 & 0x10000)
  t2252 = (v24864 | v24846)
  t2253 = (v24768 >> 0xc)
  t2254 = (v24739 & 0x7ffff)
  t2255 = (v24888 - v24826)
  t2256 = (v24888 - v24816)
  t2257 = (extract<31:0>(v24920) - extract<31:0>(v24904))
  t2258 = (v24872 >> 0x1)
  t2259 = (v24937 + v24928)
  t2260 = extract<31:0>((0x1dc8 + (v24929 * 0x2)))
  t2261 = (v24954 & v24846)
  t2262 = (v24945 - v24957)
  t2263 = (v24965 + 0x1ee4)
  t2264 = (v24976 >> 0x8)
  t2265 = (v24985 & 0x1f)
  t2266 = (v24993 & v24759)
  t2267 = (v24993 + v24759)
  t2268 = (v25003 + v25003)
  t2269 = (v25011 - v25020)
  t2270 = (v25011 & 0x7ffff)
  t2271 = (v25040 - v24826)
  t2272 = (v25031 & 0x7ffff)
  t2273 = (v25040 - v25064)
  t2274 = (0x1ff8 & extract<31:0>(v25080))
  t2275 = (extract<31:0>(v25080) << 0x13)
  t2276 = (v25096 | v25064)
  t2277 = (0x3ff800 & v25104)
  t2278 = (v25104 & 0x7ff)
  t2279 = (v25112 >> 0xb)
  t2280 = (v25130 * 0x637)
  t2281 = (v25138 << 0xb)
  t2282 = (v25122 * 0x3a9)
  t2283 = (v25153 << 0xb)
  t2284 = (v25122 * 0x637)
  t2285 = (v25160 + v25168)
  t2286 = extract<31:0>((v25174 + v25146))
  t2287 = extract<31:0>((v25146 + v25174))
  t2288 = (v25185 + 0x2cac7)
  t2289 = (v25173 & 0x3fffff)
  t2290 = (0x3fffff & v25182)
  t2291 = (v25182 & 0x7ffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a19968: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14241e484: mov rbp, rsp
    rbp = v2770;

    // 0x14241e48e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14241e493: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14241e4a5: mov rcx, rsi
    rcx = v2792;

    // 0x14241e4a8: and rcx, rax
    rcx = t1;

    // 0x14241e4ab: lea rdx, [rsi + 8]
    rdx = t2;

    // 0x14241e4af: and rdx, rax
    rdx = t3;

    // 0x14241e4b2: mov rax, rsi
    rax = v2792;

    // 0x14241e4b5: shr rax, 0x23
    rax = t4;

    // 0x14241e4bc: adc eax, 0
    rax = t5;

    // 0x14241e4bf: shl rax, 0x23
    rax = t6;

    // 0x14241e4c3: or rax, rdx
    rax = t7;

    // 0x14241e529: mov rdx, r15
    rdx = v2951;

    // 0x14241e52c: sub rdx, rax
    rdx = t8;

    // 0x14241e52f: imul rdx, rcx
    rdx = v2955;

    // 0x14241e53d: mov r9, rsi
    r9 = v2792;

    // 0x14241e540: xor r9, r8
    r9 = t9;

    // 0x14241e543: imul r9, r8
    r9 = t10;

    // 0x14241e547: mov rcx, r9
    rcx = v2978;

    // 0x14241e54a: shr rcx, 0x3c
    rcx = t11;

    // 0x14241e54e: mov rdi, r9
    rdi = v2978;

    // 0x14241e551: shr rdi, 0x20
    rdi = t12;

    // 0x14241e555: shr rdi, cl
    rdi = t13;

    // 0x14241e562: mov r11, rsi
    r11 = v2792;

    // 0x14241e565: xor r11, r10
    r11 = t14;

    // 0x14241e568: imul r11, r10
    r11 = t15;

    // 0x14241e56c: mov rcx, r11
    rcx = v3018;

    // 0x14241e56f: shr rcx, 0x3c
    rcx = t16;

    // 0x14241e573: mov rbx, r11
    rbx = v3018;

    // 0x14241e576: shr rbx, 0x20
    rbx = t17;

    // 0x14241e57a: shr rbx, cl
    rbx = t18;

    // 0x14241e57d: xor rdi, r9
    rdi = t19;

    // 0x14241e580: imul rdi, r8
    rdi = t20;

    // 0x14241e584: xor rbx, r11
    rbx = t21;

    // 0x14241e587: imul rbx, r10
    rbx = t22;

    // 0x14241e58b: xor rbx, rdi
    rbx = t23;

    // 0x14241e598: add r8, rbx
    r8 = t24;

    // 0x14241e5a5: mov r10, rsi
    r10 = v2792;

    // 0x14241e5a8: xor r10, r9
    r10 = t25;

    // 0x14241e5ab: imul r10, r9
    r10 = t26;

    // 0x14241e5af: mov rcx, r10
    rcx = v3097;

    // 0x14241e5b2: shr rcx, 0x3c
    rcx = t27;

    // 0x14241e5b6: mov r11, r10
    r11 = v3097;

    // 0x14241e5b9: shr r11, 0x20
    r11 = t28;

    // 0x14241e5bd: shr r11, cl
    r11 = t29;

    // 0x14241e5c0: xor r11, r10
    r11 = t30;

    // 0x14241e5c3: imul r11, r9
    r11 = t31;

    // 0x14241e5c7: xor r11, rdi
    r11 = t32;

    // 0x14241e5d4: xor r9, r11
    r9 = t33;

    // 0x14241e5e1: mov r11, rsi
    r11 = v2792;

    // 0x14241e5e4: xor r11, r10
    r11 = t34;

    // 0x14241e5e7: imul r11, r10
    r11 = t35;

    // 0x14241e5eb: mov rcx, r11
    rcx = v3164;

    // 0x14241e5ee: shr rcx, 0x3c
    rcx = t36;

    // 0x14241e5f2: mov rbx, r11
    rbx = v3164;

    // 0x14241e5f5: shr rbx, 0x20
    rbx = t37;

    // 0x14241e5f9: shr rbx, cl
    rbx = t38;

    // 0x14241e5fc: xor rbx, r11
    rbx = t39;

    // 0x14241e5ff: imul rbx, r10
    rbx = t40;

    // 0x14241e603: xor rbx, rdi
    rbx = t41;

    // 0x14241e610: xor rcx, rbx
    rcx = t42;

    // 0x14241e615: or rcx, r9
    rcx = t43;

    // 0x14241e618: sete bl
    rbx = t44;

    // 0x14241e625: xor rsi, r9
    rsi = t45;

    // 0x14241e628: imul rsi, r9
    rsi = t46;

    // 0x14241e62c: mov rcx, rsi
    rcx = v3245;

    // 0x14241e62f: shr rcx, 0x3c
    rcx = t47;

    // 0x14241e633: mov r10, rsi
    r10 = v3245;

    // 0x14241e636: shr r10, 0x20
    r10 = t48;

    // 0x14241e63a: shr r10, cl
    r10 = t49;

    // 0x14241e63d: xor r10, rsi
    r10 = t50;

    // 0x14241e640: imul r10, r9
    r10 = t51;

    // 0x14241e644: xor r10, rdi
    r10 = t52;

    // 0x14241e659: sete sil
    rsi = t53;

    // 0x14241e65d: and esi, ebx
    rsi = t54;

    // 0x14241e65f: imul rsi, r8
    rsi = t55;

    // 0x14241e66a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14241e66e: add rcx, rsi
    rcx = t56;

    // 0x14241e69a: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14241e6d2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14241e6e1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14241e6f0: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14241e6f8: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14241e716: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14241e725: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14241e7ac: mov rbx, rcx
    rbx = v3637;

    // 0x14241e7cc: mov r11, rcx
    r11 = v3666;

    // 0x14241e7ec: mov rdx, rcx
    rdx = v3695;

    // 0x14241e841: mov rax, r9
    rax = v3464;

    // 0x14241e85c: mov r11, r9
    r11 = v3464;

    // 0x14241e870: mov rcx, r9
    rcx = v3464;

    // 0x14241e873: mov r13, r9
    r13 = v3464;

    // 0x14241e886: mov r9, rcx
    r9 = v3874;

    // 0x14241e89a: add rdx, rax
    rdx = v3919;

    // 0x14241e8da: add rcx, rax
    rcx = v4019;

    // 0x14241e8dd: mov r9, rcx
    r9 = v4027;

    // 0x14241e8f2: mov r8, rcx
    r8 = v4050;

    // 0x14241e8fd: mov r11, rax
    r11 = v4052;

    // 0x14241e91e: mov r10, r8
    r10 = v4056;

    // 0x14241ea12: mov r13, qword ptr [rbp - 0x150]
    r13 = v4052;

    // 0x14241ea24: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4056;

    // 0x14241ea5b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4208;

    // 0x14241eb02: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4499;

    // 0x14241eb12: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3464;

    // 0x14241eb31: mov rax, qword ptr [rbp - 0xe8]
    rax = v3874;

    // 0x14241eb49: add rdx, rax
    rdx = v4989;

    // 0x14241eb4c: mov rsi, rdx
    rsi = v4997;

    // 0x14241eb4f: mov rax, rcx
    rax = v4949;

    // 0x14241eb70: mov rax, qword ptr [rbp - 0xd8]
    rax = v3758;

    // 0x14241ebab: mov r9, rdi
    r9 = v5042;

    // 0x14241ebfb: mov r14, rsi
    r14 = v5222;

    // 0x14241ecc4: mov r13, qword ptr [rbp - 0x20]
    r13 = v5042;

    // 0x14241ed17: mov rax, qword ptr [rbp - 0xa0]
    rax = v5222;

    // 0x14241edbb: mov rax, qword ptr [rbp - 0xd8]
    rax = v5517;

    // 0x14241edd0: mov rax, qword ptr [rbp - 0x110]
    rax = v3464;

    // 0x14241edef: mov rax, qword ptr [rbp - 0xe8]
    rax = v3874;

    // 0x14241ee07: add rdx, rax
    rdx = v6021;

    // 0x14241ee0a: mov rax, qword ptr [rbp - 8]
    rax = v3773;

    // 0x14241ee13: mov r12, qword ptr [rbp - 0x18]
    r12 = v4037;

    // 0x14241ee48: mov r13, rdi
    r13 = v6039;

    // 0x14241ee8b: mov r8, rdi
    r8 = v6209;

    // 0x14241eea5: mov r11, rdi
    r11 = v6247;

    // 0x14241ef4b: mov rbx, r12
    rbx = v6043;

    // 0x14241ef5c: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6114;

    // 0x14241ef95: mov rax, qword ptr [rbp - 8]
    rax = v6247;

    // 0x14241f03b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6510;

    // 0x14241f04b: mov rax, qword ptr [rbp - 0x110]
    rax = v3464;

    // 0x14241f067: mov rax, qword ptr [rbp - 0xe8]
    rax = v3874;

    // 0x14241f07f: add rcx, rax
    rcx = v7004;

    // 0x14241f082: mov rax, qword ptr [rbp - 0x190]
    rax = v2794;

    // 0x14241f093: mov rsi, qword ptr [rbp - 0x260]
    rsi = v3492;

    // 0x14241f09a: shr rsi, 2
    rsi = t57;

    // 0x14241f09e: imul esi, eax
    rsi = t58;

    // 0x14241f0a1: mov rax, qword ptr [rbp - 0x100]
    rax = v3788;

    // 0x14241f0b3: lea r9d, [r8 + rsi]
    r9 = t58;

    // 0x14241f0b7: mov edx, r9d
    rdx = t58;

    // 0x14241f0ba: sub r9d, eax
    r9 = t58;

    // 0x14241f0cc: mov ecx, esi
    rcx = t58;

    // 0x14241f0ce: mov r12, rsi
    r12 = v7047;

    // 0x14241f0d6: and ecx, eax
    rcx = t59;

    // 0x14241f0d8: and edx, eax
    rdx = t60;

    // 0x14241f0da: mov eax, r9d
    rax = t58;

    // 0x14241f0dd: and eax, 0x2b7
    rax = t61;

    // 0x14241f0e2: add eax, eax
    rax = t62;

    // 0x14241f0e4: neg eax
    rax = t63;

    // 0x14241f0e6: lea edi, [r9 + rax]
    rdi = t64;

    // 0x14241f0ea: add edi, 0x6b7
    rdi = t65;

    // 0x14241f0f6: lea ebx, [r9 + r13]
    rbx = t66;

    // 0x14241f0ff: and r9d, eax
    r9 = t67;

    // 0x14241f102: and ebx, eax
    rbx = t68;

    // 0x14241f104: and edi, eax
    rdi = t69;

    // 0x14241f10c: mov rsi, r8
    rsi = v7053;

    // 0x14241f11b: mov r8, rax
    r8 = v7209;

    // 0x14241f122: mov eax, r12d
    rax = t58;

    // 0x14241f125: shr eax, 0xb
    rax = t70;

    // 0x14241f128: mov r10d, eax
    r10 = t70;

    // 0x14241f132: and r10d, r11d
    r10 = t71;

    // 0x14241f147: mov esi, r12d
    rsi = t58;

    // 0x14241f14a: shr esi, 0xa
    rsi = t72;

    // 0x14241f15f: lea r14d, [r8 + rax]
    r14 = t70;

    // 0x14241f163: add r14d, esi
    r14 = t70;

    // 0x14241f166: mov r10d, r14d
    r10 = t70;

    // 0x14241f169: and r10d, r11d
    r10 = t73;

    // 0x14241f16c: sub r14d, r15d
    r14 = t70;

    // 0x14241f174: setb al
    rax = t74;

    // 0x14241f185: sub r14d, r8d
    r14 = t70;

    // 0x14241f188: shr r9d, 0xa
    r9 = t75;

    // 0x14241f18c: lea ecx, [r9 + r14*2]
    rcx = t76;

    // 0x14241f190: mov edx, r14d
    rdx = t70;

    // 0x14241f193: mov r9d, r14d
    r9 = t70;

    // 0x14241f196: and r9d, r11d
    r9 = t77;

    // 0x14241f199: add edx, eax
    rdx = t78;

    // 0x14241f19b: and ecx, 0x18f
    rcx = t79;

    // 0x14241f1aa: seta r14b
    r14 = t80;

    // 0x14241f1b3: add eax, edx
    rax = t81;

    // 0x14241f1b5: mov r13d, eax
    r13 = t81;

    // 0x14241f1b8: sub eax, r14d
    rax = t82;

    // 0x14241f1bb: sub eax, ecx
    rax = t83;

    // 0x14241f1bd: mov ecx, eax
    rcx = t83;

    // 0x14241f1bf: shl eax, 0xb
    rax = t84;

    // 0x14241f1c2: or eax, edi
    rax = t85;

    // 0x14241f1cb: and r13d, r11d
    r13 = t86;

    // 0x14241f1ce: and ecx, r11d
    rcx = t87;

    // 0x14241f1d7: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7053;

    // 0x14241f1ea: mov rcx, r12
    rcx = v7101;

    // 0x14241f1f4: mov r11d, ecx
    r11 = t58;

    // 0x14241f1f7: shr r11d, 0x16
    r11 = t88;

    // 0x14241f20d: mov eax, ecx
    rax = t58;

    // 0x14241f20f: shr eax, 0x15
    rax = t89;

    // 0x14241f225: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7209;

    // 0x14241f260: add edi, r11d
    rdi = t88;

    // 0x14241f263: sub edi, ecx
    rdi = t88;

    // 0x14241f26d: sete al
    rax = t90;

    // 0x14241f270: and eax, dword ptr [rbp - 0x38]
    rax = t91;

    // 0x14241f27d: setb sil
    rsi = t92;

    // 0x14241f281: or esi, eax
    rsi = t93;

    // 0x14241f283: shr r9d, 0xa
    r9 = t94;

    // 0x14241f287: lea eax, [r9 + rdi*2]
    rax = t95;

    // 0x14241f28b: and eax, 0x35
    rax = t96;

    // 0x14241f290: mov edx, r14d
    rdx = t97;

    // 0x14241f293: add dx, word ptr [rbp - 0x48]
    rdx = t98;

    // 0x14241f297: sete cl
    rcx = t99;

    // 0x14241f29a: and ecx, r14d
    rcx = t100;

    // 0x14241f2a7: seta dl
    rdx = t101;

    // 0x14241f2aa: or edx, ecx
    rdx = t102;

    // 0x14241f2ac: add edx, eax
    rdx = t103;

    // 0x14241f2ae: add esi, edi
    rsi = t104;

    // 0x14241f2b0: sub esi, edx
    rsi = t105;

    // 0x14241f2b2: shl esi, 0x16
    rsi = t106;

    // 0x14241f2bc: mov rax, qword ptr [rbp - 0x100]
    rax = v7507;

    // 0x14241f2c8: and eax, ecx
    rax = t107;

    // 0x14241f2d1: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3464;

    // 0x14241f2ed: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3874;

    // 0x14241f307: add rdi, rax
    rdi = v8030;

    // 0x14241f32f: mov r11, qword ptr [rbp - 0x88]
    r11 = v3423;

    // 0x14241f35b: add rdx, rax
    rdx = v8133;

    // 0x14241f362: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4056;

    // 0x14241f369: mov r15, qword ptr [rbp - 0x90]
    r15 = v5052;

    // 0x14241f37a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4037;

    // 0x14241f381: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6114;

    // 0x14241f38e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7053;

    // 0x14241f39a: mov rbx, rsi
    rbx = v8160;

    // 0x14241f3eb: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4052;

    // 0x14241f405: mov rdi, r10
    rdi = v8198;

    // 0x14241f425: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5042;

    // 0x14241f436: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7101;

    // 0x14241f43d: lea eax, [r9 + r8]
    rax = t58;

    // 0x14241f441: sub eax, ecx
    rax = t58;

    // 0x14241f458: sub eax, r9d
    rax = t58;

    // 0x14241f473: mov r9, r12
    r9 = v8608;

    // 0x14241f484: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5052;

    // 0x14241f48e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4037;

    // 0x14241f4cc: shr r8d, 0x1f
    r8 = t108;

    // 0x14241f4d2: lea eax, [rsi + r8]
    rax = t108;

    // 0x14241f4e2: sub al, dl
    rax = t109;

    // 0x14241f4e4: sub al, r9b
    rax = t109;

    // 0x14241f4e7: sub al, cl
    rax = t109;

    // 0x14241f4ec: sub al, sil
    rax = t109;

    // 0x14241f4ef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5042;

    // 0x14241f4f6: mov ecx, eax
    rcx = t110;

    // 0x14241f4f8: and cl, dl
    rcx = t111;

    // 0x14241f4fa: add al, dl
    rax = t109;

    // 0x14241f4fc: add cl, cl
    rcx = t111;

    // 0x14241f4fe: sub al, cl
    rax = t109;

    // 0x14241f500: mov ecx, eax
    rcx = t112;

    // 0x14241f502: and cl, 1
    rcx = t113;

    // 0x14241f505: add cl, cl
    rcx = t114;

    // 0x14241f507: sub al, cl
    rax = t115;

    // 0x14241f509: lea ecx, [rax + 1]
    rcx = t116;

    // 0x14241f50c: and cl, 2
    rcx = t117;

    // 0x14241f50f: sub al, cl
    rax = t118;

    // 0x14241f511: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8141;

    // 0x14241f52a: mov r11, qword ptr [rbp - 0x198]
    r11 = v8263;

    // 0x14241f53e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8309;

    // 0x14241f54f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8379;

    // 0x14241f55c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8432;

    // 0x14241f58d: mov rdi, qword ptr [rbp - 0x220]
    rdi = v8558;

    // 0x14241f594: mov edx, edi
    rdx = t58;

    // 0x14241f596: and edx, ecx
    rdx = t119;

    // 0x14241f59f: lea ecx, [rax + 3]
    rcx = t120;

    // 0x14241f5a2: and cl, 0x1f
    rcx = t121;

    // 0x14241f5a5: add al, 2
    rax = t122;

    // 0x14241f5a7: and al, 0x1f
    rax = t123;

    // 0x14241f5ab: setne dl
    rdx = t124;

    // 0x14241f5b0: sbb dl, 0
    rdx = t125;

    // 0x14241f5b3: shl dl, 5
    rdx = t126;

    // 0x14241f5b6: or dl, cl
    rdx = t127;

    // 0x14241f5c3: mov eax, edi
    rax = t58;

    // 0x14241f5c5: and eax, ecx
    rax = t128;

    // 0x14241f5c7: add eax, eax
    rax = t129;

    // 0x14241f5c9: add ecx, edi
    rcx = t130;

    // 0x14241f5cb: mov esi, ecx
    rsi = t130;

    // 0x14241f5cd: sub ecx, eax
    rcx = t131;

    // 0x14241f5dd: and esi, edx
    rsi = t132;

    // 0x14241f5e2: and ecx, edx
    rcx = t133;

    // 0x14241f5f9: mov rdi, qword ptr [rbp - 8]
    rdi = v6247;

    // 0x14241f603: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5222;

    // 0x14241f624: mov rax, qword ptr [rbp - 0x80]
    rax = v4208;

    // 0x14241f628: mov r15, qword ptr [rbp - 0x218]
    r15 = v6209;

    // 0x14241f632: mov r12, qword ptr [rbp - 0x78]
    r12 = v7209;

    // 0x14241f652: mov r14, rax
    r14 = v9481;

    // 0x14241f65e: mov rsi, r11
    rsi = v9000;

    // 0x14241f670: mov r11, qword ptr [rbp - 0x48]
    r11 = v9018;

    // 0x14241f687: mov rdx, rax
    rdx = v9560;

    // 0x14241f68d: mov rax, rdi
    rax = v9371;

    // 0x14241f6b8: mov r13, rax
    r13 = v9632;

    // 0x14241f6d1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9052;

    // 0x14241f6fa: mov rsi, r13
    rsi = v9639;

    // 0x14241f704: mov rbx, rdx
    rbx = v9562;

    // 0x14241f748: mov r13, qword ptr [rbp - 0x30]
    r13 = v9084;

    // 0x14241f766: mov rdx, rax
    rdx = v9874;

    // 0x14241f76c: mov rax, r9
    rax = v9723;

    // 0x14241f77d: mov rcx, rax
    rcx = v9913;

    // 0x14241f784: mov r15, r8
    r15 = v9706;

    // 0x14241f796: mov r8, rsi
    r8 = v9948;

    // 0x14241f7d7: mov r9, qword ptr [rbp - 0x90]
    r9 = v9114;

    // 0x14241f7f0: mov rax, rcx
    rax = v9921;

    // 0x14241f80a: mov rcx, rdx
    rcx = v9876;

    // 0x14241f849: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9158;

    // 0x14241f857: seta al
    rax = t134;

    // 0x14241f873: mov r8, qword ptr [rbp - 0x178]
    r8 = v9481;

    // 0x14241f87a: mov r13, qword ptr [rbp - 0x130]
    r13 = v9445;

    // 0x14241f89a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9562;

    // 0x14241f8a4: mov r12, qword ptr [rbp - 0x128]
    r12 = v9639;

    // 0x14241f8cb: mov rcx, qword ptr [rbp - 0x188]
    rcx = v10062;

    // 0x14241f8d9: mov r11, qword ptr [rbp - 0x90]
    r11 = v10279;

    // 0x14241f8ea: mov r11, qword ptr [rbp - 0x238]
    r11 = v7232;

    // 0x14241f8f1: mov r14, qword ptr [rbp - 0x138]
    r14 = v5260;

    // 0x14241f8f8: add r11d, r14d
    r11 = t70;

    // 0x14241f8fb: add r11d, r8d
    r11 = t70;

    // 0x14241f8fe: sub r11d, esi
    r11 = t70;

    // 0x14241f901: add r11d, r13d
    r11 = t70;

    // 0x14241f92a: add r11d, edi
    r11 = t70;

    // 0x14241f92d: sub r11d, r10d
    r11 = t70;

    // 0x14241f930: sub r11d, r12d
    r11 = t70;

    // 0x14241f93a: add r11d, r9d
    r11 = t70;

    // 0x14241f93d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9706;

    // 0x14241f941: sub r11d, edi
    r11 = t70;

    // 0x14241f944: sub r11d, dword ptr [rbp - 0x48]
    r11 = t70;

    // 0x14241f948: add r11d, edx
    r11 = t70;

    // 0x14241f94e: mov r13, qword ptr [rbp - 0x180]
    r13 = v9876;

    // 0x14241f955: sub r11d, r13d
    r11 = t70;

    // 0x14241f958: mov r12, qword ptr [rbp - 0x10]
    r12 = v9948;

    // 0x14241f95c: sub r11d, r12d
    r11 = t70;

    // 0x14241f965: add r11d, esi
    r11 = t70;

    // 0x14241f968: sub r11d, ecx
    r11 = t70;

    // 0x14241f96b: mov rax, rcx
    rax = v10404;

    // 0x14241f96e: sub r11d, dword ptr [rbp - 0x30]
    r11 = t70;

    // 0x14241f972: add r11d, dword ptr [rbp - 0x6c]
    r11 = t135;

    // 0x14241f979: sub r11d, edx
    r11 = t135;

    // 0x14241f97c: sub r11d, ebx
    r11 = t135;

    // 0x14241f97f: mov ecx, r11d
    rcx = t135;

    // 0x14241f982: and ecx, r8d
    rcx = t136;

    // 0x14241f997: setb cl
    rcx = t137;

    // 0x14241f9a3: mov r8, qword ptr [rbp - 0x278]
    r8 = v9181;

    // 0x14241f9b2: seta cl
    rcx = t138;

    // 0x14241f9bb: mov r10, qword ptr [rbp - 0x138]
    r10 = v5260;

    // 0x14241f9fc: mov rax, qword ptr [rbp - 0xf0]
    rax = v9158;

    // 0x14241fa3e: add edx, ecx
    rdx = t139;

    // 0x14241fa46: sub r11d, edx
    r11 = t140;

    // 0x14241fa49: mov ecx, r11d
    rcx = t140;

    // 0x14241fa4c: and ecx, esi
    rcx = t141;

    // 0x14241fa57: mov edi, dword ptr [rbp - 0x1c8]
    rdi = t133;

    // 0x14241fa61: seta cl
    rcx = t142;

    // 0x14241fa64: mov edx, ecx
    rdx = t143;

    // 0x14241fa69: shr r8d, 0xa
    r8 = t144;

    // 0x14241fa6d: lea ebx, [r8 + r11*2]
    rbx = t145;

    // 0x14241fa79: and ebx, ecx
    rbx = t146;

    // 0x14241fa81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10685;

    // 0x14241fa88: lea esi, [r11 + rcx]
    rsi = t147;

    // 0x14241fa98: add ecx, esi
    rcx = t148;

    // 0x14241fa9a: mov esi, ecx
    rsi = t148;

    // 0x14241fa9c: sub ecx, edx
    rcx = t149;

    // 0x14241fa9e: sub ecx, ebx
    rcx = t150;

    // 0x14241faa0: mov edx, ecx
    rdx = t150;

    // 0x14241faa2: shl ecx, 0xb
    rcx = t151;

    // 0x14241faa5: or ecx, edi
    rcx = t152;

    // 0x14241fac5: and esi, edi
    rsi = t153;

    // 0x14241facd: and edx, edi
    rdx = t154;

    // 0x14241fada: mov r14, qword ptr [rbp - 0x240]
    r14 = v4564;

    // 0x14241fae4: mov rax, qword ptr [rbp - 0x60]
    rax = v4542;

    // 0x14241faf7: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6555;

    // 0x14241fb07: mov rdi, qword ptr [rbp - 8]
    rdi = v9573;

    // 0x14241fb1a: mov r8, qword ptr [rbp - 0x140]
    r8 = v4228;

    // 0x14241fb56: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9481;

    // 0x14241fb5d: mov r10, qword ptr [rbp - 0x290]
    r10 = v9602;

    // 0x14241fb7c: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v9645;

    // 0x14241fbaa: mov rsi, qword ptr [rbp - 0x218]
    rsi = v6209;

    // 0x14241fbc5: mov rsi, qword ptr [rbp - 0x288]
    rsi = v9813;

    // 0x14241fbff: mov rdx, r8
    rdx = v11366;

    // 0x14241fc1f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7209;

    // 0x14241fc3a: mov r8, qword ptr [rbp - 0x280]
    r8 = v10001;

    // 0x14241fc77: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5548;

    // 0x14241fc7b: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6555;

    // 0x14241fcb4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4208;

    // 0x14241fccf: mov rdi, qword ptr [rbp - 0x298]
    rdi = v10211;

    // 0x14241fcef: mov r9, rdi
    r9 = v11859;

    // 0x14241fd16: mov rdx, qword ptr [rbp - 0x230]
    rdx = v6577;

    // 0x14241fd9e: mov rax, qword ptr [rbp - 0x148]
    rax = v6555;

    // 0x14241fdb4: mov rcx, qword ptr [rbp - 0x228]
    rcx = v7552;

    // 0x14241fdbf: mov rax, r9
    rax = v11902;

    // 0x14241fdc5: mov r8, qword ptr [rbp - 0x48]
    r8 = v11284;

    // 0x14241fe09: mov rcx, qword ptr [rbp - 0x238]
    rcx = v7232;

    // 0x14241fe10: mov edx, dword ptr [rbp - 0x6c]
    rdx = t155;

    // 0x14241fe13: add ecx, edx
    rcx = t156;

    // 0x14241fe1d: sete al
    rax = t157;

    // 0x14241fe20: and eax, edx
    rax = t158;

    // 0x14241fe25: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10907;

    // 0x14241fe2c: mov r15d, dword ptr [rbp - 0x1e4]
    r15 = t136;

    // 0x14241fe37: seta r13b
    r13 = t159;

    // 0x14241fe3b: or r13d, eax
    r13 = t160;

    // 0x14241fe63: mov rax, qword ptr [rbp - 0xf8]
    rax = v10496;

    // 0x14241fe6d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11209;

    // 0x14241fed0: seta al
    rax = t161;

    // 0x14241fee0: sete r15b
    r15 = t162;

    // 0x14241fee4: and r15d, dword ptr [rbp - 0x130]
    r15 = t163;

    // 0x14241feeb: or r15d, eax
    r15 = t164;

    // 0x14241feee: mov rax, qword ptr [rbp - 0x50]
    rax = v7586;

    // 0x14241fef2: add eax, dword ptr [rbp - 0x248]
    rax = t88;

    // 0x14241fef8: add eax, ecx
    rax = t88;

    // 0x14241fefa: add eax, dword ptr [rbp - 0x48]
    rax = t88;

    // 0x14241fefd: add eax, dword ptr [rbp - 8]
    rax = t88;

    // 0x14241ff06: sub eax, edi
    rax = t88;

    // 0x14241ff08: add eax, r9d
    rax = t88;

    // 0x14241ff0b: sub eax, dword ptr [rbp - 0x10]
    rax = t88;

    // 0x14241ff0e: sub eax, r8d
    rax = t88;

    // 0x14241ff11: add eax, dword ptr [rbp - 0xa8]
    rax = t88;

    // 0x14241ff17: sub eax, esi
    rax = t88;

    // 0x14241ff19: sub eax, ebx
    rax = t88;

    // 0x14241ff1b: add eax, edx
    rax = t88;

    // 0x14241ff1d: sub eax, r14d
    rax = t88;

    // 0x14241ff26: sub eax, esi
    rax = t88;

    // 0x14241ff2f: add eax, r8d
    rax = t88;

    // 0x14241ff36: sub eax, r9d
    rax = t88;

    // 0x14241ff39: sub eax, r12d
    rax = t88;

    // 0x14241ff3f: add eax, r13d
    rax = t165;

    // 0x14241ff42: sub eax, r10d
    rax = t165;

    // 0x14241ff4c: sub eax, r13d
    rax = t165;

    // 0x14241ff4f: sub eax, r15d
    rax = t166;

    // 0x14241ff52: mov r12, rax
    r12 = v12793;

    // 0x14241ff5c: mov r15d, dword ptr [rbp - 0x114]
    r15 = t153;

    // 0x14241ff66: setb al
    rax = t167;

    // 0x14241ff75: sete cl
    rcx = t168;

    // 0x14241ff78: and ecx, dword ptr [rbp - 0x90]
    rcx = t169;

    // 0x14241ff7e: or ecx, eax
    rcx = t170;

    // 0x14241ff80: mov rax, qword ptr [rbp - 0x60]
    rax = v11209;

    // 0x14241ffbc: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10907;

    // 0x14241ffcf: mov r9, r12
    r9 = v12801;

    // 0x14241ffd2: sub r9d, eax
    r9 = t166;

    // 0x14241ffd5: mov rax, qword ptr [rbp - 0xd0]
    rax = v10955;

    // 0x14241ffdc: shr eax, 0xa
    rax = t171;

    // 0x14241ffdf: lea eax, [rax + r9*2]
    rax = t172;

    // 0x14241ffef: and eax, edx
    rax = t173;

    // 0x14241fff1: mov esi, dword ptr [rbp - 0x64]
    rsi = t174;

    // 0x14241fff4: mov edx, dword ptr [rbp - 0x118]
    rdx = t146;

    // 0x14241fffa: or edx, esi
    rdx = t175;

    // 0x14241fffc: neg edx
    rdx = t176;

    // 0x14241fffe: mov edi, edx
    rdi = t176;

    // 0x142420008: sete dl
    rdx = t177;

    // 0x14242000b: and edx, esi
    rdx = t178;

    // 0x142420017: seta sil
    rsi = t179;

    // 0x14242001b: or esi, edx
    rsi = t180;

    // 0x14242001d: add esi, eax
    rsi = t181;

    // 0x14242001f: add ecx, r9d
    rcx = t182;

    // 0x142420022: sub ecx, esi
    rcx = t183;

    // 0x142420024: shl ecx, 0x16
    rcx = t184;

    // 0x14242002c: mov r14, qword ptr [rbp - 0x128]
    r14 = v11095;

    // 0x142420033: and r14d, eax
    r14 = t185;

    // 0x142420036: or r14d, ecx
    r14 = t186;

    // 0x14242003e: add r14d, eax
    r14 = t187;

    // 0x142420041: mov cl, byte ptr [rbp - 0x198]
    rcx = t188;

    // 0x142420047: shr r14d, cl
    r14 = t189;

    // 0x14242004a: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8558;

    // 0x142420051: lea eax, [r14 + rcx]
    rax = t190;

    // 0x142420055: and ecx, r14d
    rcx = t191;

    // 0x142420058: add ecx, ecx
    rcx = t192;

    // 0x14242005a: mov r12d, eax
    r12 = t190;

    // 0x14242005d: sub eax, ecx
    rax = t193;

    // 0x14242005f: mov r8d, r14d
    r8 = t189;

    // 0x142420062: shr r8d, 0xa
    r8 = t194;

    // 0x142420066: and r8d, dword ptr [rbp - 0x3c]
    r8 = t195;

    // 0x14242006a: mov edi, r14d
    rdi = t189;

    // 0x142420073: and edi, r9d
    rdi = t196;

    // 0x142420076: and r12d, r9d
    r12 = t197;

    // 0x142420079: mov ecx, eax
    rcx = t193;

    // 0x142420080: and ecx, esi
    rcx = t198;

    // 0x142420082: add ecx, ecx
    rcx = t199;

    // 0x142420084: neg ecx
    rcx = t200;

    // 0x142420086: lea r10d, [rax + rcx]
    r10 = t201;

    // 0x14242008a: add r10d, 0x8c
    r10 = t202;

    // 0x142420091: lea edx, [rax + rsi]
    rdx = t203;

    // 0x142420099: mov ebx, eax
    rbx = t193;

    // 0x14242009b: and ebx, r9d
    rbx = t204;

    // 0x14242009e: and edx, r9d
    rdx = t205;

    // 0x1424200a1: and r10d, r9d
    r10 = t206;

    // 0x1424200a4: mov ecx, r14d
    rcx = t189;

    // 0x1424200a7: shr ecx, 0xb
    rcx = t207;

    // 0x1424200aa: mov r15d, ecx
    r15 = t207;

    // 0x1424200ad: and r15d, r9d
    r15 = t208;

    // 0x1424200b5: add ecx, r11d
    rcx = t209;

    // 0x1424200bf: seta r9b
    r9 = t210;

    // 0x1424200ca: seta r13b
    r13 = t211;

    // 0x1424200ce: add ecx, r9d
    rcx = t212;

    // 0x1424200d1: mov edi, ecx
    rdi = t212;

    // 0x1424200d3: and edi, eax
    rdi = t213;

    // 0x1424200d5: sub ecx, r8d
    rcx = t214;

    // 0x1424200d8: sub ecx, r13d
    rcx = t215;

    // 0x1424200db: mov r12d, ecx
    r12 = t215;

    // 0x1424200de: and r12d, eax
    r12 = t216;

    // 0x1424200e5: setb al
    rax = t217;

    // 0x1424200ec: lea esi, [rcx + rax]
    rsi = t218;

    // 0x1424200f3: add ecx, ecx
    rcx = t219;

    // 0x1424200fa: and ecx, eax
    rcx = t220;

    // 0x142420102: seta al
    rax = t221;

    // 0x142420105: mov edx, eax
    rdx = t222;

    // 0x14242010f: lea ebx, [rsi + rax]
    rbx = t223;

    // 0x142420112: mov esi, ebx
    rsi = t223;

    // 0x142420114: sub ebx, edx
    rbx = t224;

    // 0x142420116: sub ebx, ecx
    rbx = t225;

    // 0x142420118: mov eax, ebx
    rax = t225;

    // 0x14242011a: shl ebx, 0xb
    rbx = t226;

    // 0x14242011d: or ebx, r10d
    rbx = t227;

    // 0x142420120: mov r10d, r14d
    r10 = t189;

    // 0x142420123: shr r14d, 0x15
    r14 = t228;

    // 0x142420127: and r14d, dword ptr [rbp - 0x60]
    r14 = t229;

    // 0x142420130: and esi, edx
    rsi = t230;

    // 0x142420132: and eax, edx
    rax = t231;

    // 0x142420137: shr r10d, 0x16
    r10 = t232;

    // 0x142420141: seta al
    rax = t233;

    // 0x142420144: add r11d, r9d
    r11 = t234;

    // 0x142420151: sete r15b
    r15 = t235;

    // 0x142420155: and r15d, r9d
    r15 = t236;

    // 0x142420158: or r15d, eax
    r15 = t237;

    // 0x142420161: seta al
    rax = t238;

    // 0x142420164: add r8d, r13d
    r8 = t239;

    // 0x142420167: neg r8d
    r8 = t240;

    // 0x142420173: sete dil
    rdi = t241;

    // 0x142420177: and edi, r13d
    rdi = t242;

    // 0x14242017a: or edi, eax
    rdi = t243;

    // 0x14242017c: add edi, r14d
    rdi = t244;

    // 0x14242017f: add r10d, dword ptr [rbp - 0x50]
    r10 = t245;

    // 0x142420183: add r10d, r15d
    r10 = t246;

    // 0x142420186: sub r10d, edi
    r10 = t247;

    // 0x142420192: sete dil
    rdi = t248;

    // 0x142420196: and edi, dword ptr [rbp - 8]
    rdi = t249;

    // 0x1424201a4: setb al
    rax = t250;

    // 0x1424201a7: or eax, edi
    rax = t251;

    // 0x1424201a9: shr r12d, 0xa
    r12 = t252;

    // 0x1424201ad: lea edx, [r12 + r10*2]
    rdx = t253;

    // 0x1424201b6: and edx, edi
    rdx = t254;

    // 0x1424201be: seta dil
    rdi = t255;

    // 0x1424201c2: mov r8d, dword ptr [rbp - 0x80]
    r8 = t256;

    // 0x1424201c6: or ecx, r8d
    rcx = t257;

    // 0x1424201c9: neg ecx
    rcx = t258;

    // 0x1424201d3: sete sil
    rsi = t259;

    // 0x1424201d7: and esi, r8d
    rsi = t260;

    // 0x1424201da: or esi, edi
    rsi = t261;

    // 0x1424201dc: add esi, edx
    rsi = t262;

    // 0x1424201de: add eax, r10d
    rax = t263;

    // 0x1424201e1: sub eax, esi
    rax = t264;

    // 0x1424201e3: shl eax, 0x16
    rax = t265;

    // 0x1424201eb: and ebx, ecx
    rbx = t266;

    // 0x1424201ed: or ebx, eax
    rbx = t267;

    // 0x1424201f4: add ebx, eax
    rbx = t268;

    // 0x1424201f6: mov eax, ebx
    rax = t268;

    // 0x1424201fd: and eax, ecx
    rax = t269;

    // 0x1424201ff: shr ebx, 0x10
    rbx = t270;

    // 0x142420202: imul ecx, ebx, 0x512f0000
    rcx = t271;

    // 0x142420208: imul edx, eax, 0x2baf512f
    rdx = t272;

    // 0x14242020e: add edx, ecx
    rdx = t273;

    // 0x142420210: mov ecx, edx
    rcx = t273;

    // 0x142420218: and ecx, r8d
    rcx = t274;

    // 0x142420220: add eax, edx
    rax = t275;

    // 0x142420228: mov esi, eax
    rsi = t275;

    // 0x14242022a: and esi, r8d
    rsi = t276;

    // 0x14242022d: mov edi, edx
    rdi = t273;

    // 0x14242022f: shr edi, 0xb
    rdi = t277;

    // 0x142420232: mov ebx, edi
    rbx = t277;

    // 0x142420234: and ebx, r8d
    rbx = t278;

    // 0x142420240: adc di, 0
    rdi = t279;

    // 0x142420249: lea r8d, [rdi + rcx]
    r8 = t280;

    // 0x142420253: and r8d, r14d
    r8 = t281;

    // 0x142420256: mov r9d, r8d
    r9 = t281;

    // 0x142420259: shr r9d, 1
    r9 = t282;

    // 0x14242025c: mov r10d, r9d
    r10 = t282;

    // 0x14242025f: and r10d, eax
    r10 = t283;

    // 0x142420262: add r10d, r10d
    r10 = t284;

    // 0x142420265: mov ecx, edx
    rcx = t273;

    // 0x142420267: sub ecx, r10d
    rcx = t285;

    // 0x14242026a: shr edx, 0x16
    rdx = t286;

    // 0x142420271: adc dx, 0
    rdx = t287;

    // 0x14242027b: add r10d, edx
    r10 = t288;

    // 0x14242027e: mov r11d, r10d
    r11 = t288;

    // 0x142420281: shl r10d, 0xa
    r10 = t289;

    // 0x142420285: or r10d, r9d
    r10 = t290;

    // 0x142420288: add ecx, r10d
    rcx = t291;

    // 0x14242028b: add r10d, eax
    r10 = t292;

    // 0x142420293: and r11d, eax
    r11 = t293;

    // 0x142420296: and r10d, r14d
    r10 = t294;

    // 0x14242029f: seta bl
    rbx = t295;

    // 0x1424202a2: mov eax, r11d
    rax = t293;

    // 0x1424202a5: shr eax, 1
    rax = t296;

    // 0x1424202aa: mov r9d, eax
    r9 = t296;

    // 0x1424202ad: add r9w, bx
    r9 = t297;

    // 0x1424202b1: sete r15b
    r15 = t298;

    // 0x1424202b5: and r15d, ebx
    r15 = t299;

    // 0x1424202b8: add eax, edi
    rax = t300;

    // 0x1424202ba: add eax, ebx
    rax = t301;

    // 0x1424202bc: lea r9d, [rax + r13]
    r9 = t302;

    // 0x1424202c0: and r9d, r14d
    r9 = t303;

    // 0x1424202c9: seta bl
    rbx = t304;

    // 0x1424202cc: or ebx, r15d
    rbx = t305;

    // 0x1424202cf: add ebx, edx
    rbx = t306;

    // 0x1424202d1: shr esi, 0xa
    rsi = t307;

    // 0x1424202d4: lea r8d, [rsi + rdi*2]
    r8 = t308;

    // 0x1424202d8: add r8d, 0x80e
    r8 = t309;

    // 0x1424202df: and r8d, r11d
    r8 = t310;

    // 0x1424202e2: lea edi, [rcx + r12]
    rdi = t311;

    // 0x1424202e6: mov esi, edi
    rsi = t311;

    // 0x1424202e8: and esi, r14d
    rsi = t312;

    // 0x1424202f2: seta r11b
    r11 = t313;

    // 0x1424202f6: sub eax, r8d
    rax = t314;

    // 0x1424202f9: sub eax, r11d
    rax = t315;

    // 0x1424202fc: mov edx, eax
    rdx = t315;

    // 0x1424202fe: add edx, r13d
    rdx = t316;

    // 0x142420301: and edx, r14d
    rdx = t317;

    // 0x14242030b: seta r10b
    r10 = t318;

    // 0x14242030f: add r8d, r11d
    r8 = t319;

    // 0x142420312: neg r8d
    r8 = t320;

    // 0x14242031f: sete r9b
    r9 = t321;

    // 0x142420323: and r9d, r11d
    r9 = t322;

    // 0x142420326: or r9d, r10d
    r9 = t323;

    // 0x142420329: sub ebx, r9d
    rbx = t324;

    // 0x14242032c: mov r9d, edi
    r9 = t311;

    // 0x14242032f: shr r9d, 5
    r9 = t325;

    // 0x142420333: and r9d, 0x1f
    r9 = t326;

    // 0x142420337: mov r10d, r9d
    r10 = t326;

    // 0x14242033a: shl r10d, 8
    r10 = t327;

    // 0x14242033e: lea r8d, [rdi*8]
    r8 = t328;

    // 0x142420346: movzx r8d, r8b
    r8 = t329;

    // 0x14242034a: or r8d, r10d
    r8 = t330;

    // 0x14242034d: shl r9d, 9
    r9 = t331;

    // 0x142420351: mov r10d, edi
    r10 = t311;

    // 0x142420354: and r10d, 0x1f
    r10 = t332;

    // 0x142420358: shl r10d, 4
    r10 = t333;

    // 0x14242035c: or r10d, r9d
    r10 = t334;

    // 0x14242035f: add r8d, ebx
    r8 = t335;

    // 0x142420362: add ebx, ebx
    rbx = t336;

    // 0x14242036a: add ebx, r9d
    rbx = t337;

    // 0x14242036d: and ebx, r10d
    rbx = t338;

    // 0x142420370: sub r8d, ebx
    r8 = t339;

    // 0x142420373: mov r9d, r8d
    r9 = t339;

    // 0x14242037c: add r9d, r10d
    r9 = t340;

    // 0x14242037f: shr r9d, 5
    r9 = t341;

    // 0x142420383: and r9d, 0x1f
    r9 = t342;

    // 0x142420387: and edi, r9d
    rdi = t343;

    // 0x14242038a: add ecx, r9d
    rcx = t344;

    // 0x14242038d: add ecx, 0x97
    rcx = t345;

    // 0x142420393: add edi, edi
    rdi = t346;

    // 0x142420395: mov ebx, ecx
    rbx = t345;

    // 0x142420397: sub ecx, edi
    rcx = t347;

    // 0x14242039e: and ebx, edi
    rbx = t348;

    // 0x1424203a0: and ecx, edi
    rcx = t349;

    // 0x1424203a5: adc ax, 0x407
    rax = t350;

    // 0x1424203a9: mov esi, eax
    rsi = t351;

    // 0x1424203ab: and esi, edi
    rsi = t352;

    // 0x1424203b6: sbb ax, 0
    rax = t353;

    // 0x1424203ba: mov edi, eax
    rdi = t354;

    // 0x1424203bc: shl eax, 0xb
    rax = t355;

    // 0x1424203bf: or eax, ecx
    rax = t356;

    // 0x1424203c1: and edi, r11d
    rdi = t357;

    // 0x1424203c7: adc r8w, 0x3dc
    r8 = t358;

    // 0x1424203d0: sbb r8w, 0
    r8 = t359;

    // 0x1424203d5: shl r8d, 0x16
    r8 = t360;

    // 0x1424203de: and eax, ecx
    rax = t361;

    // 0x1424203e0: or eax, r8d
    rax = t362;

    // 0x1424203e3: mov ecx, eax
    rcx = t362;

    // 0x1424203ea: and ecx, esi
    rcx = t363;

    // 0x1424203ec: shr eax, 0x10
    rax = t364;

    // 0x1424203ef: imul eax, eax, 0x4e370000
    rax = t365;

    // 0x1424203f5: imul edi, ecx, 0x4f1d4e37
    rdi = t366;

    // 0x1424203fb: add edi, eax
    rdi = t367;

    // 0x1424203fd: mov edx, edi
    rdx = t367;

    // 0x1424203ff: shr edx, 0xb
    rdx = t368;

    // 0x142420407: lea r8d, [rdi + rcx]
    r8 = t369;

    // 0x14242040b: mov r10d, r8d
    r10 = t369;

    // 0x14242040e: and r10d, esi
    r10 = t370;

    // 0x142420411: mov eax, r8d
    rax = t369;

    // 0x142420414: and eax, r11d
    rax = t371;

    // 0x14242041b: setb sil
    rsi = t372;

    // 0x14242041f: add edx, esi
    rdx = t373;

    // 0x142420426: lea r13d, [rdx + rax]
    r13 = t374;

    // 0x142420430: mov r9d, r13d
    r9 = t374;

    // 0x142420433: and r9d, r11d
    r9 = t375;

    // 0x142420436: mov ecx, r9d
    rcx = t375;

    // 0x142420439: shr ecx, 5
    rcx = t376;

    // 0x14242043c: mov r11d, ecx
    r11 = t376;

    // 0x14242043f: and r11b, 1
    r11 = t377;

    // 0x142420443: add r11b, r11b
    r11 = t378;

    // 0x142420446: lea eax, [rcx + 1]
    rax = t379;

    // 0x142420449: mov ebx, eax
    rbx = t379;

    // 0x14242044b: sub al, r11b
    rax = t380;

    // 0x14242044e: mov r15d, ecx
    r15 = t376;

    // 0x142420451: and r15b, 0x1f
    r15 = t381;

    // 0x142420455: and bl, 0x1f
    rbx = t382;

    // 0x142420458: mov r11d, r9d
    r11 = t375;

    // 0x14242045b: shr r11d, 0xa
    r11 = t383;

    // 0x14242045f: shr edi, 0x16
    rdi = t384;

    // 0x14242046b: sete r12b
    r12 = t385;

    // 0x14242046f: and r12d, esi
    r12 = t386;

    // 0x142420477: setb dl
    rdx = t387;

    // 0x14242047a: or edx, r12d
    rdx = t388;

    // 0x142420482: add edi, esi
    rdi = t389;

    // 0x142420484: add edi, edx
    rdi = t390;

    // 0x142420489: lea edx, [rdi + rdi]
    rdx = t391;

    // 0x14242048c: adc r11b, dl
    r11 = t392;

    // 0x14242048f: and al, 0x1f
    rax = t393;

    // 0x142420493: sbb r11b, 0
    r11 = t394;

    // 0x142420497: mov rdx, qword ptr [rbp - 0x300]
    rdx = v3727;

    // 0x14242049e: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v3813;

    // 0x1424204b0: shl r11b, 5
    r11 = t395;

    // 0x1424204b4: or r11b, al
    r11 = t396;

    // 0x1424204bb: mov rax, qword ptr [rbp - 0x110]
    rax = v3464;

    // 0x1424204da: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3874;

    // 0x1424204e4: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v3935;

    // 0x1424204fc: add r11, rdx
    r11 = v15303;

    // 0x142420506: mov eax, r8d
    rax = t369;

    // 0x142420509: and eax, 0x10
    rax = t397;

    // 0x14242050c: shr r10d, 4
    r10 = t398;

    // 0x142420510: mov edx, r10d
    rdx = t398;

    // 0x142420513: and edx, 0x3e
    rdx = t399;

    // 0x142420516: shr eax, 4
    rax = t400;

    // 0x142420519: or eax, edx
    rax = t401;

    // 0x14242051b: mov edx, r13d
    rdx = t374;

    // 0x14242051e: shl edx, 7
    rdx = t402;

    // 0x142420521: and r10d, 0x40
    r10 = t403;

    // 0x142420525: or r10d, edx
    r10 = t404;

    // 0x142420528: lea ebx, [rax + r10]
    rbx = t405;

    // 0x14242052c: shl eax, 9
    rax = t406;

    // 0x14242052f: mov r14d, r8d
    r14 = t369;

    // 0x142420532: and r14d, 0xf
    r14 = t407;

    // 0x142420536: shl r14d, 5
    r14 = t408;

    // 0x14242053a: or r14d, eax
    r14 = t409;

    // 0x14242053d: mov eax, edi
    rax = t390;

    // 0x14242053f: shr eax, 5
    rax = t410;

    // 0x142420542: and eax, 0x1f
    rax = t411;

    // 0x142420545: mov r12d, r14d
    r12 = t409;

    // 0x142420548: or r14d, eax
    r14 = t412;

    // 0x142420557: mov r9d, edi
    r9 = t390;

    // 0x14242055a: shl r9d, 6
    r9 = t413;

    // 0x14242055e: lea r15d, [r9 + rcx]
    r15 = t414;

    // 0x142420562: mov eax, r15d
    rax = t414;

    // 0x14242056a: and eax, edx
    rax = t415;

    // 0x14242056c: mov r11d, eax
    r11 = t415;

    // 0x142420577: and r10d, eax
    r10 = t416;

    // 0x142420586: and ebx, eax
    rbx = t417;

    // 0x142420588: and r12d, 0x7e0
    r12 = t418;

    // 0x14242058f: mov esi, r14d
    rsi = t412;

    // 0x142420592: and esi, edx
    rsi = t419;

    // 0x14242059a: seta dl
    rdx = t420;

    // 0x14242059d: mov r12d, ebx
    r12 = t417;

    // 0x1424205a0: shr r12d, 2
    r12 = t421;

    // 0x1424205a4: shr r13d, 3
    r13 = t422;

    // 0x1424205a8: and r13d, 3
    r13 = t423;

    // 0x1424205b2: seta al
    rax = t424;

    // 0x1424205b5: add eax, r13d
    rax = t425;

    // 0x1424205b8: shl eax, 8
    rax = t426;

    // 0x1424205bb: or eax, r12d
    rax = t427;

    // 0x1424205be: lea ebx, [r9 + rcx]
    rbx = t428;

    // 0x1424205c2: inc ebx
    rbx = t429;

    // 0x1424205c4: mov ecx, r15d
    rcx = t414;

    // 0x1424205c7: and ecx, 1
    rcx = t430;

    // 0x1424205ca: add ecx, ecx
    rcx = t431;

    // 0x1424205cc: mov r9d, ebx
    r9 = t429;

    // 0x1424205cf: sub ebx, ecx
    rbx = t432;

    // 0x1424205d1: mov ecx, eax
    rcx = t427;

    // 0x1424205d3: add ecx, edx
    rcx = t433;

    // 0x1424205d9: shr ecx, 9
    rcx = t434;

    // 0x1424205dc: and ecx, 1
    rcx = t435;

    // 0x1424205df: or cl, 2
    rcx = t436;

    // 0x1424205e8: and r9d, r12d
    r9 = t437;

    // 0x1424205eb: and ebx, r12d
    rbx = t438;

    // 0x1424205f2: mov r13d, r14d
    r13 = t412;

    // 0x1424205f5: adc r13w, 0
    r13 = t439;

    // 0x1424205fa: mov r10d, r13d
    r10 = t440;

    // 0x1424205fd: and r10d, r12d
    r10 = t441;

    // 0x14242060a: sbb r13w, 0
    r13 = t442;

    // 0x14242060f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4931;

    // 0x142420616: mov r11, qword ptr [rbp - 0x2e0]
    r11 = v4909;

    // 0x142420627: mov r12d, r13d
    r12 = t443;

    // 0x14242062a: shl r13d, 0xb
    r13 = t444;

    // 0x14242062e: or r13d, ebx
    r13 = t445;

    // 0x142420631: and r12d, r8d
    r12 = t446;

    // 0x142420638: adc ax, dx
    rax = t447;

    // 0x14242063b: mov rdx, qword ptr [rbp - 0x308]
    rdx = v4098;

    // 0x142420651: sbb ax, 0
    rax = t448;

    // 0x142420655: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5963;

    // 0x14242065c: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v5941;

    // 0x14242066b: shl eax, 0x16
    rax = t449;

    // 0x142420673: and r13d, esi
    r13 = t450;

    // 0x142420676: or r13d, eax
    r13 = t451;

    // 0x142420679: shr r13d, cl
    r13 = t452;

    // 0x14242067c: mov rax, qword ptr [rbp - 0x2d8]
    rax = v5083;

    // 0x142420687: lea ecx, [r15 + r13]
    rcx = t453;

    // 0x14242068b: and r15d, r13d
    r15 = t454;

    // 0x14242068e: add r15d, r15d
    r15 = t455;

    // 0x142420691: mov esi, ecx
    rsi = t453;

    // 0x142420693: sub ecx, r15d
    rcx = t456;

    // 0x142420696: shr edi, 4
    rdi = t457;

    // 0x142420699: and edi, 1
    rdi = t458;

    // 0x1424206a3: lea eax, [rdi + r14*2]
    rax = t459;

    // 0x1424206a7: mov edi, r13d
    rdi = t452;

    // 0x1424206aa: shr edi, 0xa
    rdi = t460;

    // 0x1424206ad: and edi, eax
    rdi = t461;

    // 0x1424206af: mov ebx, r13d
    rbx = t452;

    // 0x1424206be: and ebx, edx
    rbx = t462;

    // 0x1424206c0: and esi, edx
    rsi = t463;

    // 0x1424206c2: mov eax, ecx
    rax = t456;

    // 0x1424206c4: and eax, 1
    rax = t464;

    // 0x1424206c7: add eax, eax
    rax = t465;

    // 0x1424206c9: neg eax
    rax = t466;

    // 0x1424206cb: add eax, ecx
    rax = t467;

    // 0x1424206cd: inc eax
    rax = t468;

    // 0x1424206cf: lea r12d, [rcx + 1]
    r12 = t469;

    // 0x1424206d3: mov r9d, ecx
    r9 = t456;

    // 0x1424206d6: and r9d, edx
    r9 = t470;

    // 0x1424206d9: and r12d, edx
    r12 = t471;

    // 0x1424206dc: and eax, edx
    rax = t472;

    // 0x1424206de: mov ecx, r13d
    rcx = t452;

    // 0x1424206e1: shr ecx, 0xb
    rcx = t473;

    // 0x1424206e4: mov r13d, ecx
    r13 = t473;

    // 0x1424206e7: and r13d, edx
    r13 = t474;

    // 0x1424206ea: add ecx, r14d
    rcx = t475;

    // 0x1424206f3: seta r10b
    r10 = t476;

    // 0x1424206fe: seta r14b
    r14 = t477;

    // 0x142420702: add ecx, r10d
    rcx = t478;

    // 0x142420705: mov r9d, ecx
    r9 = t478;

    // 0x142420708: and r9d, edx
    r9 = t479;

    // 0x14242070b: sub ecx, edi
    rcx = t480;

    // 0x14242070d: sub ecx, r14d
    rcx = t481;

    // 0x142420710: mov esi, ecx
    rsi = t481;

    // 0x142420712: and esi, edx
    rsi = t482;

    // 0x14242071f: sete bl
    rbx = t483;

    // 0x142420722: add ecx, ebx
    rcx = t484;

    // 0x142420724: mov r11d, ecx
    r11 = t484;

    // 0x142420727: and r11d, edx
    r11 = t485;

    // 0x14242072e: sbb cx, 0
    rcx = t486;

    // 0x142420732: mov r12d, ecx
    r12 = t487;

    // 0x142420735: shl ecx, 0xb
    rcx = t488;

    // 0x142420738: or ecx, eax
    rcx = t489;

    // 0x14242073a: mov rax, qword ptr [rbp - 0xb0]
    rax = v14966;

    // 0x142420741: shr eax, 5
    rax = t490;

    // 0x142420744: and eax, 1
    rax = t491;

    // 0x142420747: mov r15, qword ptr [rbp - 0x60]
    r15 = v15688;

    // 0x14242074b: lea r8d, [rax + r15*2]
    r8 = t492;

    // 0x14242074f: mov rax, qword ptr [rbp - 0x108]
    rax = v15932;

    // 0x142420756: mov esi, eax
    rsi = t452;

    // 0x142420758: shr esi, 0x15
    rsi = t493;

    // 0x14242075b: and esi, r8d
    rsi = t494;

    // 0x14242075e: and r12d, edx
    r12 = t495;

    // 0x142420761: mov r8d, eax
    r8 = t452;

    // 0x142420764: shr r8d, 0x16
    r8 = t496;

    // 0x14242076e: seta al
    rax = t497;

    // 0x142420771: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v15458;

    // 0x142420778: add edx, r10d
    rdx = t498;

    // 0x142420784: sete r13b
    r13 = t499;

    // 0x142420788: and r13d, r10d
    r13 = t500;

    // 0x14242078b: or r13d, eax
    r13 = t501;

    // 0x142420793: sete dl
    rdx = t502;

    // 0x142420796: and edx, ebx
    rdx = t503;

    // 0x1424207a2: seta al
    rax = t504;

    // 0x1424207a5: add edi, r14d
    rdi = t505;

    // 0x1424207a8: neg edi
    rdi = t506;

    // 0x1424207b2: sete bl
    rbx = t507;

    // 0x1424207b5: and ebx, r14d
    rbx = t508;

    // 0x1424207b8: or ebx, eax
    rbx = t509;

    // 0x1424207be: adc bx, si
    rbx = t510;

    // 0x1424207c1: add r8d, r15d
    r8 = t511;

    // 0x1424207c4: add r8d, r13d
    r8 = t512;

    // 0x1424207c7: add r8d, edx
    r8 = t513;

    // 0x1424207ca: sub r8d, ebx
    r8 = t514;

    // 0x1424207cd: shl r8d, 0x16
    r8 = t515;

    // 0x1424207d6: and ecx, eax
    rcx = t516;

    // 0x1424207d8: or ecx, r8d
    rcx = t517;

    // 0x1424207db: mov eax, ecx
    rax = t517;

    // 0x1424207e2: and eax, edx
    rax = t518;

    // 0x1424207e4: shr ecx, 0x10
    rcx = t519;

    // 0x1424207e7: imul ecx, ecx, 0x512f0000
    rcx = t520;

    // 0x1424207ed: imul edi, eax, 0x2baf512f
    rdi = t521;

    // 0x1424207f3: add edi, ecx
    rdi = t522;

    // 0x1424207f5: mov ecx, edi
    rcx = t522;

    // 0x1424207fc: and ecx, esi
    rcx = t523;

    // 0x142420803: add eax, edi
    rax = t524;

    // 0x142420805: mov r10d, eax
    r10 = t524;

    // 0x142420808: and r10d, esi
    r10 = t525;

    // 0x14242080b: mov r15d, edi
    r15 = t522;

    // 0x14242080e: shr r15d, 0xb
    r15 = t526;

    // 0x142420812: mov edx, r15d
    rdx = t526;

    // 0x142420815: and edx, esi
    rdx = t527;

    // 0x142420820: adc r15w, 0
    r15 = t528;

    // 0x14242082b: lea esi, [r15 + r13]
    rsi = t529;

    // 0x14242082f: and esi, ebx
    rsi = t530;

    // 0x142420837: mov r8d, esi
    r8 = t530;

    // 0x14242083a: shr r8d, 1
    r8 = t531;

    // 0x14242083d: mov ebx, r8d
    rbx = t531;

    // 0x142420840: and ebx, eax
    rbx = t532;

    // 0x142420842: add ebx, ebx
    rbx = t533;

    // 0x142420844: mov ecx, edi
    rcx = t522;

    // 0x142420846: sub ecx, ebx
    rcx = t534;

    // 0x142420848: shr edi, 0x16
    rdi = t535;

    // 0x14242084e: adc di, 0
    rdi = t536;

    // 0x142420857: lea ebx, [rdi + rdx]
    rbx = t537;

    // 0x14242085a: mov edx, ebx
    rdx = t537;

    // 0x14242085c: shl ebx, 0xa
    rbx = t538;

    // 0x14242085f: or ebx, r8d
    rbx = t539;

    // 0x142420862: add ecx, ebx
    rcx = t540;

    // 0x142420864: add ebx, eax
    rbx = t541;

    // 0x14242086b: and edx, eax
    rdx = t542;

    // 0x14242086d: and ebx, r9d
    rbx = t543;

    // 0x142420877: seta r8b
    r8 = t544;

    // 0x14242087b: mov rax, qword ptr [rbp - 0x2c8]
    rax = v6924;

    // 0x142420882: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6946;

    // 0x142420893: mov eax, edx
    rax = t542;

    // 0x142420895: shr eax, 1
    rax = t545;

    // 0x14242089a: mov r14d, eax
    r14 = t545;

    // 0x14242089d: add r14w, r8w
    r14 = t546;

    // 0x1424208a1: sete r11b
    r11 = t547;

    // 0x1424208a5: and r11d, r8d
    r11 = t548;

    // 0x1424208a8: add eax, r15d
    rax = t549;

    // 0x1424208ab: add eax, r8d
    rax = t550;

    // 0x1424208ae: lea r8d, [rax + r13]
    r8 = t551;

    // 0x1424208b8: and r8d, r14d
    r8 = t552;

    // 0x1424208c2: seta r13b
    r13 = t553;

    // 0x1424208c6: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v6079;

    // 0x1424208d8: or r13d, r11d
    r13 = t554;

    // 0x1424208db: add r13d, edi
    r13 = t555;

    // 0x1424208e4: add r11d, ecx
    r11 = t556;

    // 0x1424208e7: mov edi, r11d
    rdi = t556;

    // 0x1424208ea: and edi, r14d
    rdi = t557;

    // 0x1424208f2: seta sil
    rsi = t558;

    // 0x1424208f6: shr r10d, 0xa
    r10 = t559;

    // 0x1424208fa: lea r9d, [r10 + r15*2]
    r9 = t560;

    // 0x1424208fe: add r9d, 0x80e
    r9 = t561;

    // 0x142420905: and r9d, edx
    r9 = t562;

    // 0x142420908: lea edx, [r9 + rsi]
    rdx = t563;

    // 0x14242090c: neg edx
    rdx = t564;

    // 0x142420916: sete bl
    rbx = t565;

    // 0x142420919: sub eax, r9d
    rax = t566;

    // 0x14242091c: and ebx, esi
    rbx = t567;

    // 0x14242091e: sub eax, esi
    rax = t568;

    // 0x142420920: mov r10d, eax
    r10 = t568;

    // 0x142420928: add r10d, edx
    r10 = t569;

    // 0x14242092b: and r10d, r14d
    r10 = t570;

    // 0x142420934: seta dl
    rdx = t571;

    // 0x142420937: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7970;

    // 0x14242093e: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v7947;

    // 0x142420945: add esi, r8d
    rsi = t572;

    // 0x142420948: add esi, 0x6800000
    rsi = t573;

    // 0x14242094e: or edx, ebx
    rdx = t574;

    // 0x142420950: sub r13d, edx
    r13 = t575;

    // 0x142420953: mov ebx, r11d
    rbx = t556;

    // 0x142420956: shr ebx, 5
    rbx = t576;

    // 0x142420959: and ebx, 0x1f
    rbx = t577;

    // 0x14242095c: mov r8d, ebx
    r8 = t577;

    // 0x14242095f: shl r8d, 8
    r8 = t578;

    // 0x142420963: lea edx, [r11*8]
    rdx = t579;

    // 0x14242096b: movzx edx, dl
    rdx = t580;

    // 0x14242096e: or edx, r8d
    rdx = t581;

    // 0x142420971: shl ebx, 9
    rbx = t582;

    // 0x142420974: mov r8d, r11d
    r8 = t556;

    // 0x142420977: and r8d, 0x1f
    r8 = t583;

    // 0x14242097b: shl r8d, 4
    r8 = t584;

    // 0x14242097f: or r8d, ebx
    r8 = t585;

    // 0x142420982: add edx, r13d
    rdx = t586;

    // 0x142420985: add r13d, r13d
    r13 = t587;

    // 0x14242098d: add r13d, ebx
    r13 = t588;

    // 0x142420990: and r13d, r8d
    r13 = t589;

    // 0x142420993: sub edx, r13d
    rdx = t590;

    // 0x142420996: mov r8d, edx
    r8 = t590;

    // 0x14242099f: add r8d, r9d
    r8 = t591;

    // 0x1424209a2: shr r8d, 5
    r8 = t592;

    // 0x1424209a6: and r8d, 0x1f
    r8 = t593;

    // 0x1424209aa: and r11d, r8d
    r11 = t594;

    // 0x1424209ad: add ecx, r8d
    rcx = t595;

    // 0x1424209b0: add ecx, 0x97
    rcx = t596;

    // 0x1424209b6: add r11d, r11d
    r11 = t597;

    // 0x1424209b9: mov ebx, ecx
    rbx = t596;

    // 0x1424209bb: sub ecx, r11d
    rcx = t598;

    // 0x1424209c4: and ebx, r8d
    rbx = t599;

    // 0x1424209c7: and ecx, r8d
    rcx = t600;

    // 0x1424209cd: adc ax, 0x407
    rax = t601;

    // 0x1424209d1: mov edi, eax
    rdi = t602;

    // 0x1424209d3: and edi, r8d
    rdi = t603;

    // 0x1424209d9: sbb ax, 0
    rax = t604;

    // 0x1424209dd: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v7084;

    // 0x1424209e8: mov esi, eax
    rsi = t605;

    // 0x1424209ea: shl eax, 0xb
    rax = t606;

    // 0x1424209ed: or eax, ecx
    rax = t607;

    // 0x1424209ef: and esi, r14d
    rsi = t608;

    // 0x1424209f6: adc dx, 0x3dc
    rdx = t609;

    // 0x1424209fb: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v8057;

    // 0x142420a02: mov r8, qword ptr [rbp - 0x2b0]
    r8 = v8078;

    // 0x142420a10: sbb dx, 0
    rdx = t610;

    // 0x142420a14: shl edx, 0x16
    rdx = t611;

    // 0x142420a1c: and eax, ecx
    rax = t612;

    // 0x142420a1e: or eax, edx
    rax = t613;

    // 0x142420a20: mov ecx, eax
    rcx = t613;

    // 0x142420a28: and ecx, r13d
    rcx = t614;

    // 0x142420a2b: shr eax, 0x10
    rax = t615;

    // 0x142420a2e: imul eax, eax, 0x4e370000
    rax = t616;

    // 0x142420a34: imul r9d, ecx, 0x4f1d4e37
    r9 = t617;

    // 0x142420a3b: add r9d, eax
    r9 = t618;

    // 0x142420a3e: mov ecx, r9d
    rcx = t618;

    // 0x142420a41: shr ecx, 0x16
    rcx = t619;

    // 0x142420a44: mov edx, r9d
    rdx = t618;

    // 0x142420a47: shr edx, 0xb
    rdx = t620;

    // 0x142420a4f: add r9d, edi
    r9 = t621;

    // 0x142420a52: and r13d, r9d
    r13 = t622;

    // 0x142420a55: mov eax, r9d
    rax = t621;

    // 0x142420a58: and eax, r14d
    rax = t623;

    // 0x142420a5f: setb sil
    rsi = t624;

    // 0x142420a63: add edx, esi
    rdx = t625;

    // 0x142420a6a: lea r15d, [rdx + rax]
    r15 = t626;

    // 0x142420a6e: mov edi, r15d
    rdi = t626;

    // 0x142420a71: and edi, r14d
    rdi = t627;

    // 0x142420a78: setb bl
    rbx = t628;

    // 0x142420a84: sete r8b
    r8 = t629;

    // 0x142420a88: and r8d, esi
    r8 = t630;

    // 0x142420a8b: or r8d, ebx
    r8 = t631;

    // 0x142420a93: add ecx, eax
    rcx = t632;

    // 0x142420a95: add ecx, r8d
    rcx = t633;

    // 0x142420a98: mov edx, r9d
    rdx = t621;

    // 0x142420a9b: and edx, 0x10
    rdx = t634;

    // 0x142420a9e: shr r13d, 4
    r13 = t635;

    // 0x142420aa2: mov esi, r13d
    rsi = t635;

    // 0x142420aa5: and esi, 0x3e
    rsi = t636;

    // 0x142420aa8: shr edx, 4
    rdx = t637;

    // 0x142420aab: or edx, esi
    rdx = t638;

    // 0x142420aad: mov esi, r15d
    rsi = t626;

    // 0x142420ab0: shl esi, 7
    rsi = t639;

    // 0x142420ab3: and r13d, 0x40
    r13 = t640;

    // 0x142420ab7: or r13d, esi
    r13 = t641;

    // 0x142420abe: or r13d, edx
    r13 = t642;

    // 0x142420ac6: and r13d, eax
    r13 = t643;

    // 0x142420ac9: shl edx, 9
    rdx = t644;

    // 0x142420acc: and r9d, 0xf
    r9 = t645;

    // 0x142420ad0: shl r9d, 5
    r9 = t646;

    // 0x142420ad4: or r9d, edx
    r9 = t647;

    // 0x142420ad7: mov esi, ecx
    rsi = t633;

    // 0x142420ad9: shr esi, 5
    rsi = t648;

    // 0x142420adc: mov edx, esi
    rdx = t648;

    // 0x142420ade: shl sil, 3
    rsi = t649;

    // 0x142420ae2: mov r8d, ecx
    r8 = t633;

    // 0x142420ae5: shr r8b, 2
    r8 = t650;

    // 0x142420ae9: and r8b, 7
    r8 = t651;

    // 0x142420aed: or r8b, sil
    r8 = t652;

    // 0x142420af0: mov ebx, r8d
    rbx = t653;

    // 0x142420af3: mov r12, qword ptr [rbp - 0x310]
    r12 = v3438;

    // 0x142420afa: lea esi, [r8 + r12]
    rsi = t654;

    // 0x142420afe: and r8b, r12b
    r8 = t655;

    // 0x142420b01: add r8b, r8b
    r8 = t656;

    // 0x142420b04: mov r10d, esi
    r10 = t654;

    // 0x142420b07: sub sil, r8b
    rsi = t657;

    // 0x142420b0a: mov r8d, r12d
    r8 = t658;

    // 0x142420b0d: shr r8b, 4
    r8 = t659;

    // 0x142420b11: mov r11d, ecx
    r11 = t633;

    // 0x142420b14: shr r11d, 6
    r11 = t660;

    // 0x142420b18: and r11b, r8b
    r11 = t661;

    // 0x142420b1b: and edx, 0x1f
    rdx = t662;

    // 0x142420b1e: or r9d, edx
    r9 = t663;

    // 0x142420b21: mov r8d, r9d
    r8 = t663;

    // 0x142420b24: and r8d, r14d
    r8 = t664;

    // 0x142420b27: and bl, 0x1f
    rbx = t665;

    // 0x142420b2a: and r10b, 0x1f
    r10 = t666;

    // 0x142420b2e: mov r14d, r12d
    r14 = t667;

    // 0x142420b31: shr r14b, 5
    r14 = t668;

    // 0x142420b35: mov eax, r9d
    rax = t663;

    // 0x142420b38: shr al, 2
    rax = t669;

    // 0x142420b3e: adc al, r14b
    rax = t670;

    // 0x142420b41: and sil, 0x1f
    rsi = t671;

    // 0x142420b48: sbb al, r11b
    rax = t672;

    // 0x142420b4b: shl al, 5
    rax = t673;

    // 0x142420b4e: or al, sil
    rax = t674;

    // 0x142420b61: mov r14, qword ptr [rbp - 0x190]
    r14 = v2794;

    // 0x142420b6b: mov r10, qword ptr [rbp - 0x258]
    r10 = v3451;

    // 0x142420b91: and r12d, esi
    r12 = t675;

    // 0x142420b94: shr edi, 5
    rdi = t676;

    // 0x142420b97: shl ecx, 6
    rcx = t677;

    // 0x142420b9a: or ecx, edi
    rcx = t678;

    // 0x142420b9c: mov edi, ecx
    rdi = t678;

    // 0x142420b9e: lea esi, [rcx + r12]
    rsi = t679;

    // 0x142420ba2: and ecx, r12d
    rcx = t680;

    // 0x142420ba5: add ecx, ecx
    rcx = t681;

    // 0x142420ba7: mov ebx, esi
    rbx = t679;

    // 0x142420ba9: sub esi, ecx
    rsi = t682;

    // 0x142420bbf: and edi, eax
    rdi = t683;

    // 0x142420bc1: and ebx, eax
    rbx = t684;

    // 0x142420bc3: and esi, eax
    rsi = t685;

    // 0x142420bce: adc r9w, 0
    r9 = t686;

    // 0x142420bd3: mov ecx, r9d
    rcx = t687;

    // 0x142420bd6: and ecx, r10d
    rcx = t688;

    // 0x142420bdc: sbb r9w, 0
    r9 = t689;

    // 0x142420be1: and r10d, r9d
    r10 = t690;

    // 0x142420be4: shl r9d, 0xb
    r9 = t691;

    // 0x142420be8: or r9d, esi
    r9 = t692;

    // 0x142420bf1: seta sil
    rsi = t693;

    // 0x142420bf5: mov edx, r13d
    rdx = t643;

    // 0x142420bf8: shr edx, 2
    rdx = t694;

    // 0x142420bfb: shr r15d, 3
    r15 = t695;

    // 0x142420bff: and r15d, 3
    r15 = t696;

    // 0x142420c0a: seta dil
    rdi = t697;

    // 0x142420c0e: add edi, r15d
    rdi = t698;

    // 0x142420c11: shl edi, 8
    rdi = t699;

    // 0x142420c14: or edi, edx
    rdi = t700;

    // 0x142420c1a: adc di, si
    rdi = t701;

    // 0x142420c1d: mov rax, qword ptr [rbp - 0x38]
    rax = v8972;

    // 0x142420c21: mov edx, dword ptr [rbp - 0x50]
    rdx = t702;

    // 0x142420c2c: sbb di, 0
    rdi = t703;

    // 0x142420c30: shl edi, 0x16
    rdi = t704;

    // 0x142420c38: and r9d, eax
    r9 = t705;

    // 0x142420c3b: or r9d, edi
    r9 = t706;

    // 0x142420c4c: mov r11, qword ptr [rbp - 0x318]
    r11 = v3505;

    // 0x142420c53: mov rax, r11
    rax = v18499;

    // 0x142420c56: xor rax, rsi
    rax = t707;

    // 0x142420c59: imul rax, rsi
    rax = t708;

    // 0x142420c5d: mov rcx, rax
    rcx = v18510;

    // 0x142420c60: shr rcx, 0x3c
    rcx = t709;

    // 0x142420c64: mov rdx, rax
    rdx = v18510;

    // 0x142420c67: shr rdx, 0x20
    rdx = t710;

    // 0x142420c6b: shr rdx, cl
    rdx = t711;

    // 0x142420c6e: xor rdx, rax
    rdx = t712;

    // 0x142420c7b: mov r8, r11
    r8 = v18499;

    // 0x142420c7e: xor r8, rdi
    r8 = t713;

    // 0x142420c81: imul r8, rdi
    r8 = t714;

    // 0x142420c85: mov rcx, r8
    rcx = v18557;

    // 0x142420c88: shr rcx, 0x3c
    rcx = t715;

    // 0x142420c8c: mov rax, r8
    rax = v18557;

    // 0x142420c8f: shr rax, 0x20
    rax = t716;

    // 0x142420c93: shr rax, cl
    rax = t717;

    // 0x142420c96: imul rdx, rsi
    rdx = t718;

    // 0x142420c9a: xor rax, r8
    rax = t719;

    // 0x142420c9d: imul rax, rdi
    rax = t720;

    // 0x142420ca1: xor rdx, rax
    rdx = t721;

    // 0x142420cae: mov rdi, r11
    rdi = v18499;

    // 0x142420cb1: xor rdi, rsi
    rdi = t722;

    // 0x142420cb4: imul rdi, rsi
    rdi = t723;

    // 0x142420cb8: mov rcx, rdi
    rcx = v18619;

    // 0x142420cbb: shr rcx, 0x3c
    rcx = t724;

    // 0x142420cbf: mov r8, rdi
    r8 = v18619;

    // 0x142420cc2: shr r8, 0x20
    r8 = t725;

    // 0x142420cc6: shr r8, cl
    r8 = t726;

    // 0x142420cd3: xor rcx, rdx
    rcx = t727;

    // 0x142420cd6: xor r8, rdi
    r8 = t728;

    // 0x142420cd9: imul r8, rsi
    r8 = t729;

    // 0x142420cdd: xor r8, rax
    r8 = t730;

    // 0x142420cea: xor rdx, r8
    rdx = t731;

    // 0x142420ced: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3314;

    // 0x142420cf4: mov rdi, r12
    rdi = v18684;

    // 0x142420cf7: neg rdi
    rdi = t732;

    // 0x142420cfa: mov r13, rdi
    r13 = v18688;

    // 0x142420d0e: sub r10, r12
    r10 = t733;

    // 0x142420d19: or rdx, rcx
    rdx = t734;

    // 0x142420d1c: sete dl
    rdx = t735;

    // 0x142420d29: mov rdi, r11
    rdi = v18499;

    // 0x142420d2c: xor rdi, rsi
    rdi = t736;

    // 0x142420d2f: imul rdi, rsi
    rdi = t737;

    // 0x142420d33: mov rcx, rdi
    rcx = v18743;

    // 0x142420d36: shr rcx, 0x3c
    rcx = t738;

    // 0x142420d3a: mov r8, rdi
    r8 = v18743;

    // 0x142420d3d: shr r8, 0x20
    r8 = t739;

    // 0x142420d41: shr r8, cl
    r8 = t740;

    // 0x142420d44: xor r8, rdi
    r8 = t741;

    // 0x142420d47: imul r8, rsi
    r8 = t742;

    // 0x142420d54: xor r8, rax
    r8 = t743;

    // 0x142420d69: sete dl
    rdx = t744;

    // 0x142420d72: mov r15, rdx
    r15 = v18815;

    // 0x142420d83: mov rsi, r11
    rsi = v18499;

    // 0x142420d86: xor rsi, rdx
    rsi = t745;

    // 0x142420d89: imul rsi, rdx
    rsi = t746;

    // 0x142420d8d: mov rcx, rsi
    rcx = v18846;

    // 0x142420d90: shr rcx, 0x3c
    rcx = t747;

    // 0x142420d94: mov rdi, rsi
    rdi = v18846;

    // 0x142420d97: shr rdi, 0x20
    rdi = t748;

    // 0x142420d9b: shr rdi, cl
    rdi = t749;

    // 0x142420d9e: xor rdi, rsi
    rdi = t750;

    // 0x142420da1: imul rdi, rdx
    rdi = t751;

    // 0x142420da5: xor rdi, rax
    rdi = t752;

    // 0x142420da8: sub rdi, r12
    rdi = t753;

    // 0x142420daf: mov rax, rdi
    rax = v18893;

    // 0x142420db2: sub rax, r10
    rax = v18912;

    // 0x142420dbf: add rbx, rax
    rbx = t754;

    // 0x142420dcc: mov r9, qword ptr [rbp - 0x110]
    r9 = v3464;

    // 0x142420dd3: mov rdi, r9
    rdi = v18934;

    // 0x142420dd6: xor rdi, rsi
    rdi = v18932;

    // 0x142420ddd: mov rcx, rdi
    rcx = v18945;

    // 0x142420de4: mov rdx, rdi
    rdx = v18945;

    // 0x142420deb: shr rdx, cl
    rdx = v18960;

    // 0x142420df8: mov r11, r9
    r11 = v18934;

    // 0x142420dfb: xor r11, r8
    r11 = v18974;

    // 0x142420e02: mov rcx, r11
    rcx = v18985;

    // 0x142420e09: mov rax, r11
    rax = v18985;

    // 0x142420e21: mov rsi, rbx
    rsi = v18924;

    // 0x142420e2c: mov bl, byte ptr [rbp - 0x21]
    rbx = t755;

    // 0x142420e2f: mov ecx, ebx
    rcx = t756;

    // 0x142420e31: and cl, r14b
    rcx = t757;

    // 0x142420e34: mov r15, r14
    r15 = v18122;

    // 0x142420e3b: mov r11, r13
    r11 = v18696;

    // 0x142420e3e: sub r11, r14
    r11 = v19069;

    // 0x142420e4b: add r13, r11
    r13 = t758;

    // 0x142420e82: mov rdi, r9
    rdi = v18934;

    // 0x142420e85: xor rdi, rdx
    rdi = v19142;

    // 0x142420e8c: mov rcx, rdi
    rcx = v19153;

    // 0x142420e93: mov r8, rdi
    r8 = v19153;

    // 0x142420ecd: mov rdi, r9
    rdi = v18934;

    // 0x142420ed0: xor rdi, rsi
    rdi = v19238;

    // 0x142420ed7: mov rcx, rdi
    rcx = v19249;

    // 0x142420ede: mov r8, rdi
    r8 = v19249;

    // 0x142420f2a: xor r9, rdx
    r9 = v19357;

    // 0x142420f31: mov rcx, r9
    rcx = v19366;

    // 0x142420f38: mov rdi, r9
    rdi = v19366;

    // 0x142420f4c: sub rdi, r12
    rdi = t759;

    // 0x142420f56: add r14, r13
    r14 = v19102;

    // 0x142420f5d: mov rax, rdi
    rax = v19413;

    // 0x142420f60: sub rax, r14
    rax = v19451;

    // 0x142420f6d: add r8, rax
    r8 = t760;

    // 0x142420f74: sub r11, r13
    r11 = v19071;

    // 0x142420f77: sub r11, r8
    r11 = v19475;

    // 0x142420f84: mov r14, qword ptr [rbp - 0x150]
    r14 = v4052;

    // 0x142420f8b: mov rdx, r14
    rdx = v19493;

    // 0x142420f8e: xor rdx, rax
    rdx = v19491;

    // 0x142420f95: mov rcx, rdx
    rcx = v19504;

    // 0x142420f9c: mov rbx, rdx
    rbx = v19504;

    // 0x142420fb0: add rdi, r11
    rdi = t761;

    // 0x142420fc4: mov r11, r14
    r11 = v19493;

    // 0x142420fc7: xor r11, rax
    r11 = v19554;

    // 0x142420fce: mov rcx, r11
    rcx = v19565;

    // 0x142420fd5: mov rdx, r11
    rdx = v19565;

    // 0x142420ff3: mov rax, r14
    rax = v19493;

    // 0x142420ff6: xor rax, rsi
    rax = v19612;

    // 0x142420ffd: mov rcx, rax
    rcx = v19623;

    // 0x142421004: mov r11, rax
    r11 = v19623;

    // 0x142421035: mov r9, qword ptr [rbp - 0x88]
    r9 = v3423;

    // 0x14242105b: mov r11, r14
    r11 = v19493;

    // 0x14242105e: xor r11, rsi
    r11 = v19725;

    // 0x142421065: mov rcx, r11
    rcx = v19736;

    // 0x14242106c: mov rbx, r11
    rbx = v19736;

    // 0x142421096: mov r11, rsi
    r11 = v19807;

    // 0x1424210a3: xor r14, rsi
    r14 = v19811;

    // 0x1424210aa: mov rcx, r14
    rcx = v19820;

    // 0x1424210b1: mov r9, r14
    r9 = v19820;

    // 0x1424210cb: sub r9, qword ptr [rbp - 0x1b0]
    r9 = t762;

    // 0x1424210d2: mov rax, r9
    rax = v19876;

    // 0x1424210d5: sub rax, qword ptr [rbp - 0x10]
    rax = v19884;

    // 0x1424210d9: sub rax, rdi
    rax = v19886;

    // 0x1424210dc: sub rax, r8
    rax = v19894;

    // 0x1424210e9: add rcx, rax
    rcx = t763;

    // 0x1424210ec: add r10, qword ptr [rbp - 0x268]
    r10 = v3331;

    // 0x1424210f3: add r10, qword ptr [rbp - 0x18]
    r10 = v19920;

    // 0x1424210f7: add r10, r13
    r10 = v19928;

    // 0x1424210fa: add r10, r8
    r10 = v19936;

    // 0x1424210fd: add r10, rdi
    r10 = v19944;

    // 0x14242110a: add rax, r10
    rax = t764;

    // 0x14242110d: mov r10, r11
    r10 = v19851;

    // 0x14242111b: add rax, rcx
    rax = v19962;

    // 0x142421125: mov rcx, r15
    rcx = v19065;

    // 0x142421132: mov rdx, rax
    rdx = v20014;

    // 0x142421139: or r10, r12
    r10 = v19699;

    // 0x14242113c: mov rax, qword ptr [rbp - 0xe0]
    rax = v19089;

    // 0x142421143: or rax, qword ptr [rbp - 0x1a8]
    rax = v3361;

    // 0x14242114a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v19339;

    // 0x142421151: or rax, rdi
    rax = v20050;

    // 0x142421154: or rax, qword ptr [rbp - 8]
    rax = v18815;

    // 0x142421158: or rax, r10
    rax = v20034;

    // 0x14242115b: or r10, qword ptr [rbp - 0x270]
    r10 = v2873;

    // 0x142421162: or rdx, rdi
    rdx = v20050;

    // 0x142421165: or rdx, r10
    rdx = v20073;

    // 0x142421172: imul rsi, rdx
    rsi = v20094;

    // 0x142421183: imul r15, qword ptr [rbp - 0x320]
    r15 = v3425;

    // 0x1424211a3: add rbx, rdi
    rbx = v20120;

    // 0x1424211c6: add rdi, r8
    rdi = v20140;

    // 0x1424211d1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v19320;

    // 0x1424211dc: mov rax, qword ptr [rbp - 0x20]
    rax = v19216;

    // 0x1424211e6: mov rdx, rax
    rdx = v20172;

    // 0x1424211f3: imul rax, rdx
    rax = v20181;

    // 0x142421204: imul r14, qword ptr [rbp - 0x328]
    r14 = v3466;

    // 0x14242120c: mov rax, qword ptr [rbp - 0xe8]
    rax = v15458;

    // 0x142421213: shl eax, 0xb
    rax = t765;

    // 0x142421216: add eax, dword ptr [rbp - 0x58]
    rax = t766;

    // 0x14242121e: and eax, edx
    rax = t767;

    // 0x142421220: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15688;

    // 0x142421224: shl edx, 0x16
    rdx = t768;

    // 0x142421227: or eax, edx
    rax = t769;

    // 0x142421229: mov r11, qword ptr [rbp - 0x108]
    r11 = v15932;

    // 0x142421230: lea r10, [r11 + rax]
    r10 = t770;

    // 0x142421234: and eax, r11d
    rax = t771;

    // 0x142421237: add rax, rax
    rax = t772;

    // 0x14242123a: mov r8, r10
    r8 = v20250;

    // 0x14242123d: sub r8, rax
    r8 = t773;

    // 0x14242124c: and eax, r8d
    rax = t774;

    // 0x14242124f: add rax, rax
    rax = t775;

    // 0x142421252: neg rax
    rax = t776;

    // 0x142421255: lea rdx, [r8 + rax]
    rdx = t777;

    // 0x142421259: inc rdx
    rdx = t778;

    // 0x14242125c: lea rax, [r8 + 1]
    rax = t779;

    // 0x14242126a: and r8, rcx
    r8 = t780;

    // 0x14242126d: and rax, rcx
    rax = t781;

    // 0x142421276: sete r13b
    r13 = t782;

    // 0x14242127a: and rdx, rcx
    rdx = t783;

    // 0x142421282: seta cl
    rcx = t784;

    // 0x142421285: mov rax, qword ptr [rbp - 0x80]
    rax = v15465;

    // 0x142421290: mov r12b, byte ptr [rbp - 0xb8]
    r12 = t785;

    // 0x14242129e: adc r13d, 0
    r13 = t786;

    // 0x1424212a2: mov rax, qword ptr [rbp - 0x100]
    rax = v18228;

    // 0x1424212a9: mov r11d, dword ptr [rbp - 0x38]
    r11 = t706;

    // 0x1424212b4: mov r11, qword ptr [rbp - 0x250]
    r11 = v2673;

    // 0x1424212bb: mov rax, qword ptr [rbp - 0x88]
    rax = v19987;

    // 0x1424212d7: sbb r13d, ecx
    r13 = t787;

    // 0x1424212e1: shl r13, 0x21
    r13 = t788;

    // 0x1424212e5: or r13, rdx
    r13 = t789;

    // 0x1424212f2: imul rax, r13
    rax = t790;

    // 0x142421300: imul rcx, r13
    rcx = t791;

    // 0x142421304: mov rdx, qword ptr [rbp - 0x330]
    rdx = v3479;

    // 0x14242130b: sub rax, rdx
    rax = v20516;

    // 0x14242130e: mov r12, qword ptr [rbp - 0x30]
    r12 = v19699;

    // 0x142421316: sub rcx, rdx
    rcx = v20522;

    // 0x142421319: add rdx, rax
    rdx = v20538;

    // 0x14242131c: sub rcx, rax
    rcx = v20542;

    // 0x14242131f: mov r13, qword ptr [rbp - 0x150]
    r13 = v19851;

    // 0x14242132a: add rcx, rdx
    rcx = v20550;

    // 0x142421334: mov rdi, qword ptr [rbp - 0x270]
    rdi = v2873;

    // 0x14242133b: or rdi, qword ptr [rbp - 0x18]
    rdi = v20591;

    // 0x14242134d: mov r8, qword ptr [rbp - 0x260]
    r8 = v3492;

    // 0x142421354: imul rcx, r8
    rcx = t792;

    // 0x142421358: mov r10, qword ptr [rbp - 0xd8]
    r10 = v19339;

    // 0x14242135f: or rdi, r10
    rdi = v20593;

    // 0x142421362: imul rdi, r8
    rdi = v20604;

    // 0x142421374: imul rdx, rdi
    rdx = t793;

    // 0x142421378: add rdx, rcx
    rdx = t794;

    // 0x14242137b: imul rsi, r8
    rsi = t795;

    // 0x14242137f: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2794;

    // 0x14242138c: shr r8, cl
    r8 = t796;

    // 0x14242138f: imul rdi, rax
    rdi = t797;

    // 0x142421393: add rdi, rsi
    rdi = t798;

    // 0x1424213a0: imul rax, r8
    rax = t799;

    // 0x1424213ae: imul rcx, r8
    rcx = t800;

    // 0x1424213b2: add rax, rdi
    rax = t801;

    // 0x1424213b5: add rcx, rdi
    rcx = t802;

    // 0x1424213bc: sub rcx, rax
    rcx = v20699;

    // 0x1424213bf: add rax, rdx
    rax = v20631;

    // 0x1424213c6: add rax, rcx
    rax = v20719;

    // 0x1424213da: sub rcx, qword ptr [rbp - 0x1b0]
    rcx = t803;

    // 0x1424213e1: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3361;

    // 0x1424213ec: mov rax, qword ptr [rbp - 0x50]
    rax = v18893;

    // 0x1424213f0: sub rax, rcx
    rax = v20766;

    // 0x1424213fd: add rdx, rax
    rdx = t804;

    // 0x142421400: mov r14, qword ptr [rbp - 8]
    r14 = v18815;

    // 0x14242140c: mov rax, qword ptr [rbp - 0xb0]
    rax = v18688;

    // 0x142421413: sub rax, rdi
    rax = v20794;

    // 0x142421420: add rsi, rax
    rsi = t805;

    // 0x142421423: mov r11, rax
    r11 = v20796;

    // 0x142421426: mov r15, qword ptr [rbp - 0xe0]
    r15 = v19089;

    // 0x142421431: add rdi, rsi
    rdi = v20818;

    // 0x142421434: mov r8, qword ptr [rbp - 0x148]
    r8 = v19413;

    // 0x14242143b: sub r8, rdi
    r8 = v20830;

    // 0x142421448: add rax, r8
    rax = t806;

    // 0x14242144f: sub r11, rsi
    r11 = v20814;

    // 0x142421452: sub r11, rax
    r11 = v20854;

    // 0x14242145f: add r8, r11
    r8 = t807;

    // 0x142421462: sub r9, rdi
    r9 = v19876;

    // 0x142421469: sub r9, r8
    r9 = v20880;

    // 0x14242146c: sub r9, rax
    r9 = v20892;

    // 0x142421479: add rdi, r9
    rdi = t808;

    // 0x14242147c: add rcx, qword ptr [rbp - 0x268]
    rcx = v3331;

    // 0x142421483: add rcx, rdx
    rcx = v20918;

    // 0x142421486: add rcx, rsi
    rcx = v20926;

    // 0x142421489: add rcx, rax
    rcx = v20934;

    // 0x14242148c: add rcx, r8
    rcx = v20942;

    // 0x142421499: add rax, rcx
    rax = t809;

    // 0x1424214a0: add rax, rdi
    rax = v20960;

    // 0x1424214a3: mov r9, qword ptr [rbp - 0x250]
    r9 = v2673;

    // 0x1424214d0: add rcx, r8
    rcx = v21007;

    // 0x1424214d7: sub r8, rcx
    r8 = v21003;

    // 0x1424214e4: add rax, r8
    rax = v21029;

    // 0x1424214eb: sub r8, rax
    r8 = v21021;

    // 0x1424214f8: lea rsi, [r8 + rdx]
    rsi = v21051;

    // 0x142421500: sub r8, rsi
    r8 = v21043;

    // 0x14242150d: add rdi, r8
    rdi = v21067;

    // 0x142421514: sub r8, rdi
    r8 = v21059;

    // 0x142421517: add r8, rdx
    r8 = v21051;

    // 0x14242151e: add rcx, qword ptr [rbp - 0x338]
    rcx = v3385;

    // 0x142421525: add rcx, rax
    rcx = v21101;

    // 0x142421528: add rcx, rsi
    rcx = v21109;

    // 0x14242152b: add rcx, rdi
    rcx = v21117;

    // 0x14242152e: add rcx, r8
    rcx = v21125;

    // 0x14242153e: add rax, qword ptr [rbp - 0x88]
    rax = t810;

    // 0x142421545: mov r12, r9
    r12 = v20980;

    // 0x14242154f: pop rbp
    rbp = v2057;

    // 0x14231e788: mov rbp, rsp
    rbp = v21174;

    // 0x14231e78b: sub rsp, 0x260
    rsp = 0x7fff001febd0;

    // 0x14231e792: mov rax, qword ptr [r12 + 0xa8]
    rax = v20130;

    // 0x14231e7bc: mov rdx, rcx
    rdx = v21211;

    // 0x14231e7bf: mov rsi, rcx
    rsi = v21211;

    // 0x14231e7cf: mov r14, rdx
    r14 = v21239;

    // 0x14231e7e6: mov rdi, rsi
    rdi = v21237;

    // 0x14231e7e9: mov r9, rsi
    r9 = v21237;

    // 0x14231e7f4: mov r13, rdi
    r13 = v21304;

    // 0x14231e80f: or rax, rcx
    rax = v21342;

    // 0x14231e812: mov rdx, qword ptr [r12 + 0x198]
    rdx = v20972;

    // 0x14231e829: setb sil
    rsi = t811;

    // 0x14231e844: seta sil
    rsi = t812;

    // 0x14231e852: xor rcx, rdx
    rcx = t813;

    // 0x14231e85f: add rdx, rcx
    rdx = t814;

    // 0x14231e869: mov rcx, rdi
    rcx = v21437;

    // 0x14231e86c: mov r8, rdi
    r8 = v21437;

    // 0x14231e872: imul rcx, rsi
    rcx = t815;

    // 0x14231e876: mov rdi, rsi
    rdi = v21416;

    // 0x14231e879: mov rsi, qword ptr [r12]
    rsi = v20434;

    // 0x14231e884: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14231e88d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14231e899: mov rsi, qword ptr [r12 + 0x48]
    rsi = v20110;

    // 0x14231e8a2: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14231e8ae: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14231e8bd: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14231e8ea: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14231e8f9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v20150;

    // 0x14231e908: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14231e917: mov rsi, qword ptr [r12 + 0x100]
    rsi = v20197;

    // 0x14231e926: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14231e935: mov rsi, qword ptr [r12 + 0x128]
    rsi = v20572;

    // 0x14231e944: mov rsi, qword ptr [r12 + 0x150]
    rsi = v20731;

    // 0x14231e953: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14231e962: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14231e98c: mov rsi, rcx
    rsi = v21730;

    // 0x14231e9ae: or rax, rsi
    rax = v21786;

    // 0x14231e9b1: mov rcx, r8
    rcx = v21441;

    // 0x14231e9b7: imul rcx, rdi
    rcx = t816;

    // 0x14231e9bb: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x14231e9f5: mov r10, r11
    r10 = v21340;

    // 0x14231e9f8: or rax, rcx
    rax = v21895;

    // 0x14231e9fb: mov rcx, r8
    rcx = v21441;

    // 0x14231ea01: imul rcx, rdi
    rcx = t817;

    // 0x14231ea2c: mov rsi, rcx
    rsi = v21968;

    // 0x14231ea4e: or rax, rsi
    rax = v22024;

    // 0x14231ea51: mov rcx, r8
    rcx = v21441;

    // 0x14231ea57: imul rcx, rdi
    rcx = t818;

    // 0x14231ea66: mov rsi, r9
    rsi = v21302;

    // 0x14231ea9b: or rax, rcx
    rax = v22144;

    // 0x14231ea9e: mov rdx, r8
    rdx = v21441;

    // 0x14231eaa4: imul rdx, rdi
    rdx = t819;

    // 0x14231eaa8: mov r9, rdi
    r9 = v21455;

    // 0x14231eab1: mov r8, rsi
    r8 = v22065;

    // 0x14231eb01: or rcx, rax
    rcx = v22286;

    // 0x14231eb0b: mov rax, rdi
    rax = v22300;

    // 0x14231eb11: imul rax, r9
    rax = t820;

    // 0x14231eb25: mov r15, r8
    r15 = v22176;

    // 0x14231eb3e: mov rsi, rcx
    rsi = v22361;

    // 0x14231eb5d: mov r8, rbx
    r8 = v22284;

    // 0x14231eb63: or rax, rsi
    rax = v22419;

    // 0x14231eb66: mov rdx, rdi
    rdx = v22300;

    // 0x14231eb6c: imul rdx, r9
    rdx = t821;

    // 0x14231ebca: or rcx, rax
    rcx = v22583;

    // 0x14231ebd7: imul rax, qword ptr [rbp - 0x168]
    rax = t822;

    // 0x14231ebe9: mov r10, qword ptr [rbp - 0x38]
    r10 = v21356;

    // 0x14231ebed: xor rdx, r10
    rdx = t823;

    // 0x14231ebf0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v21535;

    // 0x14231ebf7: add rdx, rdi
    rdx = t824;

    // 0x14231ebfa: add rdx, rax
    rdx = t825;

    // 0x14231ebfd: sub rdx, rcx
    rdx = t826;

    // 0x14231ec0a: add rax, rdx
    rax = t827;

    // 0x14231ec0d: imul rax, r9
    rax = t828;

    // 0x14231ec20: seta sil
    rsi = t829;

    // 0x14231ec32: add rcx, rax
    rcx = t830;

    // 0x14231ec35: sub rdx, rax
    rdx = t831;

    // 0x14231ec38: imul rdx, rsi
    rdx = t832;

    // 0x14231ec57: mov rdx, rax
    rdx = v22750;

    // 0x14231ec77: or r15, rdx
    r15 = v22806;

    // 0x14231ec84: xor rax, r10
    rax = t833;

    // 0x14231ec95: mov rcx, rdx
    rcx = v22831;

    // 0x14231ec98: sub rcx, rax
    rcx = t834;

    // 0x14231eca5: add r10, rcx
    r10 = t835;

    // 0x14231ecad: mov rdx, rsi
    rdx = v22714;

    // 0x14231ecba: mov r9, rdx
    r9 = v22874;

    // 0x14231ecc4: mov r8, rcx
    r8 = v22881;

    // 0x14231eccb: mov rdx, rsi
    rdx = v22714;

    // 0x14231ecce: mov r11, rsi
    r11 = v22714;

    // 0x14231ece6: mov r14, rdx
    r14 = v22929;

    // 0x14231eced: mov r13, rdi
    r13 = v22936;

    // 0x14231ecfb: add r13, rsi
    r13 = v22962;

    // 0x14231ecfe: mov rdx, r13
    rdx = v22966;

    // 0x14231ed01: add r13, r8
    r13 = v22900;

    // 0x14231ed19: add r9, r8
    r9 = v22995;

    // 0x14231ed20: add rdi, r9
    rdi = v23003;

    // 0x14231ed36: add r8, rcx
    r8 = v23026;

    // 0x14231ed39: add r8, rdi
    r8 = v23018;

    // 0x14231ed49: mov rdi, r13
    rdi = v22976;

    // 0x14231ed6f: or rcx, rdi
    rcx = v23082;

    // 0x14231ed7c: mov rsi, rcx
    rsi = v23151;

    // 0x14231ed7f: mov r8, rcx
    r8 = v23151;

    // 0x14231ed82: xor rsi, rdx
    rsi = v23158;

    // 0x14231ed89: mov rcx, rsi
    rcx = v23171;

    // 0x14231ed90: mov rdi, rsi
    rdi = v23171;

    // 0x14231ed9d: mov r11, rdi
    r11 = v23200;

    // 0x14231edaa: mov rdi, r8
    rdi = v23162;

    // 0x14231edad: mov r9, r8
    r9 = v23162;

    // 0x14231edb0: xor rdi, rsi
    rdi = v23209;

    // 0x14231edb7: mov rcx, rdi
    rcx = v23222;

    // 0x14231edbe: mov r8, rdi
    r8 = v23222;

    // 0x14231edd6: mov rbx, r11
    rbx = v23251;

    // 0x14231edfe: mov rsi, r9
    rsi = v23213;

    // 0x14231ee01: mov r11, r9
    r11 = v23213;

    // 0x14231ee08: xor rsi, rdx
    rsi = v23303;

    // 0x14231ee0f: mov rcx, rsi
    rcx = v23327;

    // 0x14231ee16: mov rdi, rsi
    rdi = v23327;

    // 0x14231ee53: mov rsi, r11
    rsi = v23307;

    // 0x14231ee56: xor rsi, rdx
    rsi = v23413;

    // 0x14231ee5d: mov rcx, rsi
    rcx = v23424;

    // 0x14231ee64: mov rdi, rsi
    rdi = v23424;

    // 0x14231ee97: add rax, qword ptr [rbp - 0x98]
    rax = t836;

    // 0x14231ee9e: sub rax, r15
    rax = t837;

    // 0x14231eeab: add r14, rax
    r14 = t838;

    // 0x14231eeb8: add r14, r10
    r14 = v23528;

    // 0x14231eec5: xor r11, qword ptr [rbp - 0x38]
    r11 = t839;

    // 0x14231eed8: sub rax, r11
    rax = t840;

    // 0x14231eee5: add rcx, rax
    rcx = t841;

    // 0x14231eeef: imul r14, qword ptr [rbp - 0x108]
    r14 = t842;

    // 0x14231ef01: sub rdi, r14
    rdi = t843;

    // 0x14231ef04: imul rdi, qword ptr [rbp - 8]
    rdi = t844;

    // 0x14231ef13: imul rdx, qword ptr [rbp - 0x158]
    rdx = t845;

    // 0x14231ef1b: mov ebx, edx
    rbx = t846;

    // 0x14231ef1d: shr ebx, 0x13
    rbx = t847;

    // 0x14231ef25: mov eax, edx
    rax = t848;

    // 0x14231ef27: and eax, esi
    rax = t849;

    // 0x14231ef29: lea ecx, [rdx + 0x78001]
    rcx = t850;

    // 0x14231ef2f: and ecx, esi
    rcx = t851;

    // 0x14231ef33: adc bx, 0
    rbx = t852;

    // 0x14231ef37: dec ebx
    rbx = t853;

    // 0x14231ef39: shr ebx, 0xc
    rbx = t854;

    // 0x14231ef3c: and ebx, 1
    rbx = t855;

    // 0x14231ef4d: mov r12d, edx
    r12 = t856;

    // 0x14231ef50: shr r12d, 0x1f
    r12 = t857;

    // 0x14231ef54: mov r13d, r12d
    r13 = t857;

    // 0x14231ef57: xor r13b, bl
    r13 = t858;

    // 0x14231ef5a: mov edx, edx
    rdx = t859;

    // 0x14231ef66: mov r9, rdx
    r9 = v23775;

    // 0x14231ef69: xor r9, r8
    r9 = t860;

    // 0x14231ef6c: imul r9, r8
    r9 = t861;

    // 0x14231ef70: mov rcx, r9
    rcx = v23788;

    // 0x14231ef73: shr rcx, 0x3c
    rcx = t862;

    // 0x14231ef77: mov rax, r9
    rax = v23788;

    // 0x14231ef7a: shr rax, 0x20
    rax = t863;

    // 0x14231ef7e: shr rax, cl
    rax = t864;

    // 0x14231ef81: and r13b, r12b
    r13 = t865;

    // 0x14231ef84: xor r13b, bl
    r13 = t866;

    // 0x14231ef87: xor rax, r9
    rax = t867;

    // 0x14231ef8a: imul rax, r8
    rax = t868;

    // 0x14231ef98: mov r10, rdx
    r10 = v23775;

    // 0x14231ef9b: xor r10, r8
    r10 = t869;

    // 0x14231ef9e: imul r10, r8
    r10 = t870;

    // 0x14231efa2: mov rcx, r10
    rcx = v23853;

    // 0x14231efa5: shr rcx, 0x3c
    rcx = t871;

    // 0x14231efa9: mov r9, r10
    r9 = v23853;

    // 0x14231efac: shr r9, 0x20
    r9 = t872;

    // 0x14231efb0: shr r9, cl
    r9 = t873;

    // 0x14231efb3: xor r9, r10
    r9 = t874;

    // 0x14231efb6: imul r9, r8
    r9 = t875;

    // 0x14231efba: xor r9, rax
    r9 = t876;

    // 0x14231efc7: mov rbx, rdx
    rbx = v23775;

    // 0x14231efca: xor rbx, r10
    rbx = t877;

    // 0x14231efcd: imul rbx, r10
    rbx = t878;

    // 0x14231efd1: mov rcx, rbx
    rcx = v23911;

    // 0x14231efd4: shr rcx, 0x3c
    rcx = t879;

    // 0x14231efd8: mov r8, rbx
    r8 = v23911;

    // 0x14231efdb: shr r8, 0x20
    r8 = t880;

    // 0x14231efdf: shr r8, cl
    r8 = t881;

    // 0x14231efec: xor rsi, r9
    rsi = t882;

    // 0x14231efef: xor r8, rbx
    r8 = t883;

    // 0x14231eff2: imul r8, r10
    r8 = t884;

    // 0x14231eff6: xor r8, rax
    r8 = t885;

    // 0x14231f003: xor rdx, r9
    rdx = t886;

    // 0x14231f006: imul rdx, r9
    rdx = t887;

    // 0x14231f00a: mov rcx, rdx
    rcx = v23976;

    // 0x14231f00d: shr rcx, 0x3c
    rcx = t888;

    // 0x14231f011: mov r10, rdx
    r10 = v23976;

    // 0x14231f014: shr r10, 0x20
    r10 = t889;

    // 0x14231f018: shr r10, cl
    r10 = t890;

    // 0x14231f025: xor rcx, r8
    rcx = t891;

    // 0x14231f028: or rcx, rsi
    rcx = t892;

    // 0x14231f02b: xor r10, rdx
    r10 = t893;

    // 0x14231f02e: imul r10, r9
    r10 = t894;

    // 0x14231f032: xor r10, rax
    r10 = t895;

    // 0x14231f03f: xor rax, r10
    rax = t896;

    // 0x14231f042: or rax, rcx
    rax = t897;

    // 0x14231f045: lea rax, [r14 + r15]
    rax = t898;

    // 0x14231f054: not r13b
    r13 = t899;

    // 0x14231f057: setne al
    rax = t900;

    // 0x14231f05a: and al, r13b
    rax = t901;

    // 0x14231f05d: mov ecx, r12d
    rcx = t857;

    // 0x14231f060: xor cl, al
    rcx = t902;

    // 0x14231f062: and cl, r12b
    rcx = t903;

    // 0x14231f065: mov rsi, qword ptr [rbp - 0x28]
    rsi = v21196;

    // 0x14231f07a: add r11, rsi
    r11 = t904;

    // 0x14231f087: add rsi, r11
    rsi = t905;

    // 0x14231f08a: xor cl, al
    rcx = t906;

    // 0x14231f08c: movzx eax, cl
    rax = t907;

    // 0x14231f096: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v23606;

    // 0x14231f09d: imul rcx, rax
    rcx = t908;

    // 0x14231f0a1: add rsi, rcx
    rsi = t909;

    // 0x14231f0a4: imul rsi, qword ptr [rbp - 8]
    rsi = t910;

    // 0x14231f0b0: mov eax, dword ptr [rsi + rdx]
    rax = t911;

    // 0x14231f0b3: mov ecx, eax
    rcx = t911;

    // 0x14231f0b5: shr ecx, 0x1f
    rcx = t912;

    // 0x14231f0b8: or cl, 2
    rcx = t913;

    // 0x14231f0bb: mov edi, eax
    rdi = t911;

    // 0x14231f0bd: shr edi, cl
    rdi = t914;

    // 0x14231f0c6: mov ecx, edi
    rcx = t914;

    // 0x14231f0c8: and ecx, eax
    rcx = t915;

    // 0x14231f0ca: lea edx, [rdi + rax]
    rdx = t916;

    // 0x14231f0d3: mov rsi, rax
    rsi = v24190;

    // 0x14231f0dd: lea eax, [rcx + rcx]
    rax = t917;

    // 0x14231f0e0: mov r8, rcx
    r8 = v24233;

    // 0x14231f0ea: mov ecx, edx
    rcx = t916;

    // 0x14231f0ec: sub ecx, eax
    rcx = t918;

    // 0x14231f0ee: mov r9, rcx
    r9 = v24282;

    // 0x14231f0f8: mov ecx, edi
    rcx = t914;

    // 0x14231f0ff: and ecx, eax
    rcx = t919;

    // 0x14231f101: and edx, eax
    rdx = t920;

    // 0x14231f109: shr esi, 0x13
    rsi = t921;

    // 0x14231f10c: mov eax, edi
    rax = t914;

    // 0x14231f10e: shr eax, 0x13
    rax = t922;

    // 0x14231f111: mov edi, r8d
    rdi = t915;

    // 0x14231f114: shr edi, 0x12
    rdi = t923;

    // 0x14231f117: mov ebx, r9d
    rbx = t918;

    // 0x14231f11a: and ebx, r12d
    rbx = t924;

    // 0x14231f11f: adc di, 0
    rdi = t925;

    // 0x14231f125: adc ax, si
    rax = t926;

    // 0x14231f128: sub eax, edi
    rax = t927;

    // 0x14231f12a: mov edx, eax
    rdx = t927;

    // 0x14231f12c: shl eax, 0x13
    rax = t928;

    // 0x14231f12f: or eax, ebx
    rax = t929;

    // 0x14231f137: and edx, r14d
    rdx = t930;

    // 0x14231f13a: mov ecx, eax
    rcx = t929;

    // 0x14231f141: and eax, esi
    rax = t931;

    // 0x14231f143: shr edx, 3
    rdx = t932;

    // 0x14231f146: imul edx, edx, 0x12f
    rdx = t933;

    // 0x14231f14c: imul edi, eax, 0xae
    rdi = t934;

    // 0x14231f152: add edi, edx
    rdi = t935;

    // 0x14231f15a: and ecx, r13d
    rcx = t936;

    // 0x14231f15d: shr ecx, 0xb
    rcx = t937;

    // 0x14231f160: imul edx, ecx, 0x5ea
    rdx = t938;

    // 0x14231f166: add edi, edx
    rdi = t939;

    // 0x14231f168: imul edx, ecx, 0x12f
    rdx = t940;

    // 0x14231f16e: mov esi, edx
    rsi = t940;

    // 0x14231f170: shr edx, 0xb
    rdx = t941;

    // 0x14231f173: add edx, edi
    rdx = t942;

    // 0x14231f175: imul ecx, eax, 0x5ea
    rcx = t943;

    // 0x14231f17b: mov edi, ecx
    rdi = t943;

    // 0x14231f17d: shr ecx, 0xb
    rcx = t944;

    // 0x14231f180: add ecx, edx
    rcx = t945;

    // 0x14231f182: imul r8d, eax, 0x12f
    r8 = t946;

    // 0x14231f189: shl edi, 0xb
    rdi = t947;

    // 0x14231f18c: add edi, r8d
    rdi = t948;

    // 0x14231f18f: shl esi, 0xb
    rsi = t949;

    // 0x14231f192: add esi, edi
    rsi = t950;

    // 0x14231f19a: and edi, r11d
    rdi = t951;

    // 0x14231f19d: mov ebx, esi
    rbx = t950;

    // 0x14231f19f: and ebx, r11d
    rbx = t952;

    // 0x14231f1a8: add esi, r9d
    rsi = t953;

    // 0x14231f1ab: mov r10d, esi
    r10 = t953;

    // 0x14231f1ae: and r10d, r12d
    r10 = t954;

    // 0x14231f1b1: mov edx, r10d
    rdx = t954;

    // 0x14231f1b4: shr edx, 0xc
    rdx = t955;

    // 0x14231f1b7: mov r12d, ebx
    r12 = t952;

    // 0x14231f1ba: shr r12d, 0x13
    r12 = t956;

    // 0x14231f1c3: seta al
    rax = t957;

    // 0x14231f1c8: adc eax, ecx
    rax = t958;

    // 0x14231f1cd: adc r12w, 0
    r12 = t959;

    // 0x14231f1d2: lea r12d, [r12 + rax*8]
    r12 = t960;

    // 0x14231f1dc: lea edi, [r12 + r15]
    rdi = t961;

    // 0x14231f1e0: mov ecx, edi
    rcx = t961;

    // 0x14231f1e2: shl edi, 7
    rdi = t962;

    // 0x14231f1e5: or edi, edx
    rdi = t963;

    // 0x14231f1e7: mov eax, edi
    rax = t963;

    // 0x14231f1e9: and eax, esi
    rax = t964;

    // 0x14231f1eb: mov ebx, edi
    rbx = t963;

    // 0x14231f1ed: add edi, esi
    rdi = t965;

    // 0x14231f1ef: add eax, eax
    rax = t966;

    // 0x14231f1f1: mov edx, edi
    rdx = t965;

    // 0x14231f1f3: sub edx, eax
    rdx = t967;

    // 0x14231f1f5: and ecx, 0x1fff
    rcx = t968;

    // 0x14231f1fb: mov eax, ecx
    rax = t968;

    // 0x14231f1fd: shr ecx, 0xb
    rcx = t969;

    // 0x14231f200: shr r10d, 0x12
    r10 = t970;

    // 0x14231f204: lea r8d, [r10 + r12*2]
    r8 = t971;

    // 0x14231f208: add r8d, 0x3dc8
    r8 = t972;

    // 0x14231f20f: and r8d, ecx
    r8 = t973;

    // 0x14231f217: and ebx, ecx
    rbx = t974;

    // 0x14231f219: mov r10d, edx
    r10 = t967;

    // 0x14231f21c: and r10d, ecx
    r10 = t975;

    // 0x14231f225: mov ecx, edx
    rcx = t967;

    // 0x14231f227: and ecx, 0x1ff
    rcx = t976;

    // 0x14231f22d: shl ecx, 7
    rcx = t977;

    // 0x14231f230: mov esi, edx
    rsi = t967;

    // 0x14231f232: shl esi, 7
    rsi = t978;

    // 0x14231f235: and esi, 0x10000
    rsi = t979;

    // 0x14231f23b: or esi, ecx
    rsi = t980;

    // 0x14231f23d: shr eax, 0xc
    rax = t981;

    // 0x14231f240: and edi, r9d
    rdi = t982;

    // 0x14231f246: adc r8w, 0
    r8 = t983;

    // 0x14231f24d: adc ax, r12w
    rax = t984;

    // 0x14231f251: sub eax, r8d
    rax = t985;

    // 0x14231f254: shr esi, 1
    rsi = t986;

    // 0x14231f256: add esi, eax
    rsi = t987;

    // 0x14231f258: lea eax, [rax*2 + 0x1dc8]
    rax = t988;

    // 0x14231f25f: and eax, ecx
    rax = t989;

    // 0x14231f261: sub esi, eax
    rsi = t990;

    // 0x14231f263: mov eax, esi
    rax = t990;

    // 0x14231f265: add eax, r15d
    rax = t991;

    // 0x14231f268: shr eax, 8
    rax = t992;

    // 0x14231f26b: and eax, 0x1f
    rax = t993;

    // 0x14231f26e: mov ecx, eax
    rcx = t993;

    // 0x14231f270: and ecx, edx
    rcx = t994;

    // 0x14231f272: add eax, edx
    rax = t995;

    // 0x14231f274: add ecx, ecx
    rcx = t996;

    // 0x14231f276: mov edx, eax
    rdx = t995;

    // 0x14231f278: sub eax, ecx
    rax = t997;

    // 0x14231f27a: and edx, r9d
    rdx = t998;

    // 0x14231f280: adc si, 0x1ee4
    rsi = t999;

    // 0x14231f285: and eax, r9d
    rax = t1000;

    // 0x14231f28a: sbb si, 0
    rsi = t1001;

    // 0x14231f28e: and r14d, esi
    r14 = t1002;

    // 0x14231f291: shl esi, 0x13
    rsi = t1003;

    // 0x14231f294: or esi, eax
    rsi = t1004;

    // 0x14231f296: and r13d, esi
    r13 = t1005;

    // 0x14231f29e: and esi, eax
    rsi = t1006;

    // 0x14231f2a0: shr r13d, 0xb
    r13 = t1007;

    // 0x14231f2a4: imul ecx, r13d, 0x637
    rcx = t1008;

    // 0x14231f2ab: mov eax, ecx
    rax = t1008;

    // 0x14231f2ad: shl eax, 0xb
    rax = t1009;

    // 0x14231f2b0: imul edi, esi, 0x3a9
    rdi = t1010;

    // 0x14231f2b6: mov edx, edi
    rdx = t1010;

    // 0x14231f2b8: shl edx, 0xb
    rdx = t1011;

    // 0x14231f2bb: imul ebx, esi, 0x637
    rbx = t1012;

    // 0x14231f2c1: add edx, ebx
    rdx = t1013;

    // 0x14231f2c3: lea r9d, [rdx + rax]
    r9 = t1014;

    // 0x14231f2c7: lea r15d, [rax + rdx]
    r15 = t1015;

    // 0x14231f2cb: add r15d, 0x2cac7
    r15 = t1016;

    // 0x14231f2d2: mov r12d, edx
    r12 = t1013;

    // 0x14231f2d5: and r12d, r11d
    r12 = t1017;

    // 0x14231f2d8: and r11d, r9d
    r11 = t1018;

    // 0x14231f2db: mov edx, 0x7ffff
    rdx = 0x7ffff;

    // 0x14231f2e0: and r9d, edx
    r9 = t1019;

    // 0x14046b0d6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14046b0db;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1020;
    *(uint8_t*)0x7fff001fee4e = t1021;
    *(uint8_t*)0x7fff001fee4d = t1022;
    *(uint8_t*)0x7fff001fee4c = t1023;
    *(uint8_t*)0x7fff001fee4b = t1024;
    *(uint8_t*)0x7fff001fee4a = t1025;
    *(uint8_t*)0x7fff001fee49 = t1026;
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
    *(uint8_t*)0x7fff001fee77 = t1027;
    *(uint8_t*)0x7fff001fee76 = t1028;
    *(uint8_t*)0x7fff001fee75 = t1029;
    *(uint8_t*)0x7fff001fee74 = t1030;
    *(uint8_t*)0x7fff001fee73 = t1031;
    *(uint8_t*)0x7fff001fee72 = t1032;
    *(uint8_t*)0x7fff001fee71 = t1033;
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
    *(uint8_t*)0x7fff001fee97 = t1034;
    *(uint8_t*)0x7fff001fee96 = t1035;
    *(uint8_t*)0x7fff001fee95 = t1036;
    *(uint8_t*)0x7fff001fee94 = t1037;
    *(uint8_t*)0x7fff001fee93 = t1038;
    *(uint8_t*)0x7fff001fee92 = t1039;
    *(uint8_t*)0x7fff001fee91 = t1040;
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
    *(uint8_t*)0x7fff001feecf = t1041;
    *(uint8_t*)0x7fff001feece = t1042;
    *(uint8_t*)0x7fff001feecd = t1043;
    *(uint8_t*)0x7fff001feecc = t1044;
    *(uint8_t*)0x7fff001feecb = t1045;
    *(uint8_t*)0x7fff001feeca = t1046;
    *(uint8_t*)0x7fff001feec9 = t1047;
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
    *(uint8_t*)0x7fff001fee27 = t1048;
    *(uint8_t*)0x7fff001fee26 = t1049;
    *(uint8_t*)0x7fff001fee25 = t1050;
    *(uint8_t*)0x7fff001fee24 = t1051;
    *(uint8_t*)0x7fff001fee23 = t1052;
    *(uint8_t*)0x7fff001fee22 = t1053;
    *(uint8_t*)0x7fff001fee21 = t1054;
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
    *(uint8_t*)0x7fff001fef2f = t1055;
    *(uint8_t*)0x7fff001fef2e = t1056;
    *(uint8_t*)0x7fff001fef2d = t1057;
    *(uint8_t*)0x7fff001fef2c = t1058;
    *(uint8_t*)0x7fff001fef2b = t1059;
    *(uint8_t*)0x7fff001fef2a = t1060;
    *(uint8_t*)0x7fff001fef29 = t1061;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1062;
    *(uint8_t*)0x7fff001fef3e = t1063;
    *(uint8_t*)0x7fff001fef3d = t1064;
    *(uint8_t*)0x7fff001fef3c = t1065;
    *(uint8_t*)0x7fff001fef3b = t1066;
    *(uint8_t*)0x7fff001fef3a = t1067;
    *(uint8_t*)0x7fff001fef39 = t1068;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1069;
    *(uint8_t*)0x7fff001fef46 = t1070;
    *(uint8_t*)0x7fff001fef45 = t1071;
    *(uint8_t*)0x7fff001fef44 = t1072;
    *(uint8_t*)0x7fff001fef43 = t1073;
    *(uint8_t*)0x7fff001fef42 = t1074;
    *(uint8_t*)0x7fff001fef41 = t1075;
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
    *(uint8_t*)0x7fff001fef67 = t1076;
    *(uint8_t*)0x7fff001fef66 = t1077;
    *(uint8_t*)0x7fff001fef65 = t1078;
    *(uint8_t*)0x7fff001fef64 = t1079;
    *(uint8_t*)0x7fff001fef63 = t1080;
    *(uint8_t*)0x7fff001fef62 = t1081;
    *(uint8_t*)0x7fff001fef61 = t1082;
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
    *(uint8_t*)0x7fff001fef97 = t1083;
    *(uint8_t*)0x7fff001fef96 = t1084;
    *(uint8_t*)0x7fff001fef95 = t1085;
    *(uint8_t*)0x7fff001fef94 = t1086;
    *(uint8_t*)0x7fff001fef93 = t1087;
    *(uint8_t*)0x7fff001fef92 = t1088;
    *(uint8_t*)0x7fff001fef91 = t1089;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1090;
    *(uint8_t*)0x7fff001fef9e = t1091;
    *(uint8_t*)0x7fff001fef9d = t1092;
    *(uint8_t*)0x7fff001fef9c = t1093;
    *(uint8_t*)0x7fff001fef9b = t1094;
    *(uint8_t*)0x7fff001fef9a = t1095;
    *(uint8_t*)0x7fff001fef99 = t1096;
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
    *(uint8_t*)0x7fff001fefb7 = t1097;
    *(uint8_t*)0x7fff001fefb6 = t1098;
    *(uint8_t*)0x7fff001fefb5 = t1099;
    *(uint8_t*)0x7fff001fefb4 = t1100;
    *(uint8_t*)0x7fff001fefb3 = t1101;
    *(uint8_t*)0x7fff001fefb2 = t1102;
    *(uint8_t*)0x7fff001fefb1 = t1103;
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

    // 0x14046b0e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a19979: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a1998a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14241e483: push rbp
    *(uint8_t*)0x7fff001fee37 = t1076;
    *(uint8_t*)0x7fff001fee36 = t1077;
    *(uint8_t*)0x7fff001fee35 = t1078;
    *(uint8_t*)0x7fff001fee34 = t1079;
    *(uint8_t*)0x7fff001fee33 = t1080;
    *(uint8_t*)0x7fff001fee32 = t1081;
    *(uint8_t*)0x7fff001fee31 = t1082;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14241e4b9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1104;

    // 0x14241e4bc: adc eax, 0
    *(bytes<0>*)<sym> = t1105;

    // 0x14241e4d2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb619ae615bd8bdff;

    // 0x14241e4d8: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v2873;

    // 0x14241e4e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb619ae615bd8be00;

    // 0x14241e4fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec39d232420e8bc0;

    // 0x14241e507: mov dword ptr [rbp - 0x20c], ebx
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x14241e517: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec39d232420e8bbf;

    // 0x14241e651: cmp r10, rcx
    *(bytes<0>*)<sym> = t1106;

    // 0x14241e65d: and esi, ebx
    *(bytes<0>*)<sym> = t1107;

    // 0x14241e663: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t1108;
    *(uint8_t*)0x7fff001fec86 = t1109;
    *(uint8_t*)0x7fff001fec85 = t1110;
    *(uint8_t*)0x7fff001fec84 = t1111;
    *(uint8_t*)0x7fff001fec83 = t1112;
    *(uint8_t*)0x7fff001fec82 = t1113;
    *(uint8_t*)0x7fff001fec81 = t1114;
    *(uint64_t*)0x7fff001fec80 = v3314;

    // 0x14241e671: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t1115;
    *(uint8_t*)0x7fff001febce = t1116;
    *(uint8_t*)0x7fff001febcd = t1117;
    *(uint8_t*)0x7fff001febcc = t1118;
    *(uint8_t*)0x7fff001febcb = t1119;
    *(uint8_t*)0x7fff001febca = t1120;
    *(uint8_t*)0x7fff001febc9 = t1121;
    *(uint64_t*)0x7fff001febc8 = v3331;

    // 0x14241e685: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3361;

    // 0x14241e6a2: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint8_t*)0x7fff001feafb = 0x40;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x3d;
    *(uint64_t*)0x7fff001feaf8 = v3385;

    // 0x14241e6b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb42e253b3b8d5424;

    // 0x14241e6cb: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x60;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x4;
    *(uint64_t*)0x7fff001feb10 = v3425;

    // 0x14241e6da: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = t1122;
    *(uint8_t*)0x7fff001feb26 = t1123;
    *(uint8_t*)0x7fff001feb25 = t1124;
    *(uint8_t*)0x7fff001feb24 = t1125;
    *(uint8_t*)0x7fff001feb23 = t1126;
    *(uint8_t*)0x7fff001feb22 = t1127;
    *(uint8_t*)0x7fff001feb21 = t1128;
    *(uint64_t*)0x7fff001feb20 = v3438;

    // 0x14241e6e9: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v3451;

    // 0x14241e700: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t1129;
    *(uint8_t*)0x7fff001feb0e = t1130;
    *(uint8_t*)0x7fff001feb0d = t1131;
    *(uint8_t*)0x7fff001feb0c = t1132;
    *(uint8_t*)0x7fff001feb0b = t1133;
    *(uint8_t*)0x7fff001feb0a = t1134;
    *(uint8_t*)0x7fff001feb09 = t1135;
    *(uint64_t*)0x7fff001feb08 = v3466;

    // 0x14241e70f: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3479;

    // 0x14241e71e: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t1136;
    *(uint8_t*)0x7fff001febd6 = t1137;
    *(uint8_t*)0x7fff001febd5 = t1138;
    *(uint8_t*)0x7fff001febd4 = t1139;
    *(uint8_t*)0x7fff001febd3 = t1140;
    *(uint8_t*)0x7fff001febd2 = t1141;
    *(uint8_t*)0x7fff001febd1 = t1142;
    *(uint64_t*)0x7fff001febd0 = v3492;

    // 0x14241e72d: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t1143;
    *(uint8_t*)0x7fff001feb1e = t1144;
    *(uint8_t*)0x7fff001feb1d = t1145;
    *(uint8_t*)0x7fff001feb1c = t1146;
    *(uint8_t*)0x7fff001feb1b = t1147;
    *(uint8_t*)0x7fff001feb1a = t1148;
    *(uint8_t*)0x7fff001feb19 = t1149;
    *(uint64_t*)0x7fff001feb18 = v3505;

    // 0x14241e734: movups xmmword ptr [rdx + rax], xmm0
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14241e7fc: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x41;
    *(uint8_t*)0x7fff001feca6 = 0x10;
    *(uint8_t*)0x7fff001feca5 = 0x72;
    *(uint8_t*)0x7fff001feca4 = 0xce;
    *(uint8_t*)0x7fff001feca3 = 0x59;
    *(uint8_t*)0x7fff001feca2 = 0xb4;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2794;

    // 0x14241e810: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0xec;
    *(uint8_t*)0x7fff001feb36 = 0x13;
    *(uint8_t*)0x7fff001feb35 = 0xba;
    *(uint8_t*)0x7fff001feb34 = 0x9b;
    *(uint8_t*)0x7fff001feb33 = 0xd6;
    *(uint8_t*)0x7fff001feb32 = 0xe2;
    *(uint8_t*)0x7fff001feb31 = 0x13;
    *(uint64_t*)0x7fff001feb30 = v3727;

    // 0x14241e827: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3758;

    // 0x14241e832: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3773;

    // 0x14241e83a: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3788;

    // 0x14241e84b: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3813;

    // 0x14241e862: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3832;

    // 0x14241e876: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v3464;

    // 0x14241e881: cmp rdx, r11
    *(bytes<0>*)<sym> = v3852;

    // 0x14241e889: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3874;

    // 0x14241e8a1: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3935;

    // 0x14241e8a8: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3423;

    // 0x14241e8bc: mov dword ptr [rbp - 0x208], eax
    *(uint32_t*)0x7fff001fec28 = 0x34b63fb3;

    // 0x14241e8c9: cmp rcx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241e8e4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4037;

    // 0x14241e900: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v4052;

    // 0x14241e90f: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v4098;

    // 0x14241e921: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4056;

    // 0x14241e95f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4208;

    // 0x14241e96d: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v4228;

    // 0x14241e98e: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241e998: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241e9af: mov qword ptr [rbp - 0x250], r12
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x14241e9c3: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241e9c9: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4398;

    // 0x14241e9d2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4411;

    // 0x14241e9e0: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ea01: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4499;

    // 0x14241ea20: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4542;

    // 0x14241ea32: mov qword ptr [rbp - 0x240], r8
    *(uint64_t*)0x7fff001febf0 = v4564;

    // 0x14241ea3d: mov dword ptr [rbp - 0x204], r13d
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x14241ea54: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ea65: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ea77: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ea85: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eaa6: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eaaf: test dword ptr [rbp - 0x58], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ead2: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eadf: cmp word ptr [rbp - 0x38], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eaf6: mov qword ptr [rbp - 0x2e0], r10
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v4909;

    // 0x14241eb0b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4931;

    // 0x14241eb2a: cmp rdx, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v4955;

    // 0x14241eb92: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v5083;

    // 0x14241ebae: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5042;

    // 0x14241ebb7: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14241ebfe: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5222;

    // 0x14241ec08: mov dword ptr [rbp - 0x1fc], edx
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x14241ec16: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v5260;

    // 0x14241ec20: mov dword ptr [rbp - 0x154], edx
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x14241ec2c: mov dword ptr [rbp - 0x180], ebx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14241ec43: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ec5f: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ec69: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ec7e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5435;

    // 0x14241ec8d: cmp r13w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ecac: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5517;

    // 0x14241ecb3: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5052;

    // 0x14241ecc0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5548;

    // 0x14241ecce: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v5570;

    // 0x14241ecd9: mov dword ptr [rbp - 0x1f8], r8d
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14241ece6: mov dword ptr [rbp - 0x200], ecx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x14241ed00: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0x756;

    // 0x14241ed0c: cmp word ptr [rbp - 0x154], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed24: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed38: test dword ptr [rbp - 0x50], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed4d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed59: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed67: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed8d: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ed9c: cmp word ptr [rbp - 0xb8], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241edb4: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5941;

    // 0x14241edc9: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5963;

    // 0x14241ede8: cmp rdx, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v5987;

    // 0x14241ee2f: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6079;

    // 0x14241ee40: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14241ee7b: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v6114;

    // 0x14241ee8e: mov qword ptr [rbp - 0x218], rdi
    *(uint64_t*)0x7fff001fec18 = v6209;

    // 0x14241eea8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6247;

    // 0x14241eeaf: mov dword ptr [rbp - 0x1ec], r10d
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x14241eed6: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eeef: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eef5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6381;

    // 0x14241eefb: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ef0d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6428;

    // 0x14241ef19: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ef37: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6510;

    // 0x14241ef55: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v6555;

    // 0x14241ef69: mov qword ptr [rbp - 0x230], rsi
    *(uint64_t*)0x7fff001fec00 = v6577;

    // 0x14241ef81: mov dword ptr [rbp - 0x1f0], ebx
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x14241ef8c: cmp word ptr [rbp - 0x50], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241ef9e: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241efae: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241efbe: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241efdc: test dword ptr [rbp - 0x10], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241eff1: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f018: cmp word ptr [rbp - 0x78], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f02f: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6924;

    // 0x14241f044: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v6946;

    // 0x14241f063: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f09e: imul esi, eax
    *(bytes<0>*)<sym> = t1150;

    // 0x14241f0c5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7084;

    // 0x14241f0d6: and ecx, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x14241f0d8: and edx, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x14241f0dd: and eax, 0x2b7
    *(bytes<0>*)<sym> = t1152;

    // 0x14241f0e2: add eax, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x14241f0e4: neg eax
    *(bytes<0>*)<sym> = t1154;

    // 0x14241f0e6: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t1155;

    // 0x14241f0ea: add edi, 0x6b7
    *(bytes<0>*)<sym> = t1156;

    // 0x14241f0f6: lea ebx, [r9 + r13]
    *(bytes<0>*)<sym> = t1157;

    // 0x14241f0ff: and r9d, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x14241f102: and ebx, eax
    *(bytes<0>*)<sym> = t1158;

    // 0x14241f104: and edi, eax
    *(bytes<0>*)<sym> = t1159;

    // 0x14241f10f: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v7053;

    // 0x14241f11e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7209;

    // 0x14241f125: shr eax, 0xb
    *(bytes<0>*)<sym> = t1160;

    // 0x14241f12b: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t1161;
    *(uint8_t*)0x7fff001febfe = t1162;
    *(uint8_t*)0x7fff001febfd = t1163;
    *(uint8_t*)0x7fff001febfc = t1164;
    *(uint8_t*)0x7fff001febfb = t1165;
    *(uint8_t*)0x7fff001febfa = t1166;
    *(uint8_t*)0x7fff001febf9 = t1167;
    *(uint64_t*)0x7fff001febf8 = v7232;

    // 0x14241f132: and r10d, r11d
    *(bytes<0>*)<sym> = t1168;

    // 0x14241f135: mov dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001fee23 = t1169;
    *(uint8_t*)0x7fff001fee22 = t1170;
    *(uint8_t*)0x7fff001fee21 = t1171;
    *(uint32_t*)0x7fff001fee20 = v7252;

    // 0x14241f14a: shr esi, 0xa
    *(bytes<0>*)<sym> = t1172;

    // 0x14241f14d: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = t1173;
    *(uint8_t*)0x7fff001fec92 = t1174;
    *(uint8_t*)0x7fff001fec91 = t1175;
    *(uint32_t*)0x7fff001fec90 = v7285;

    // 0x14241f158: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f169: and r10d, r11d
    *(bytes<0>*)<sym> = t1168;

    // 0x14241f171: cmp ebx, r13d
    *(bytes<0>*)<sym> = t1176;

    // 0x14241f177: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = t1177;

    // 0x14241f17d: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f188: shr r9d, 0xa
    *(bytes<0>*)<sym> = t1178;

    // 0x14241f18c: lea ecx, [r9 + r14*2]
    *(bytes<0>*)<sym> = t1179;

    // 0x14241f196: and r9d, r11d
    *(bytes<0>*)<sym> = t1168;

    // 0x14241f199: add edx, eax
    *(bytes<0>*)<sym> = t1180;

    // 0x14241f19b: and ecx, 0x18f
    *(bytes<0>*)<sym> = t1181;

    // 0x14241f1a1: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t1182;
    *(uint8_t*)0x7fff001fedea = t1183;
    *(uint8_t*)0x7fff001fede9 = t1184;
    *(uint32_t*)0x7fff001fede8 = v7433;

    // 0x14241f1a7: cmp di, bx
    *(bytes<0>*)<sym> = t1185;

    // 0x14241f1b3: add eax, edx
    *(bytes<0>*)<sym> = t1186;

    // 0x14241f1b8: sub eax, r14d
    *(bytes<0>*)<sym> = t1187;

    // 0x14241f1bb: sub eax, ecx
    *(bytes<0>*)<sym> = t1188;

    // 0x14241f1bf: shl eax, 0xb
    *(bytes<0>*)<sym> = t1189;

    // 0x14241f1c2: or eax, edi
    *(bytes<0>*)<sym> = t1190;

    // 0x14241f1c4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1191;
    *(uint8_t*)0x7fff001fed36 = t1192;
    *(uint8_t*)0x7fff001fed35 = t1193;
    *(uint8_t*)0x7fff001fed34 = t1194;
    *(uint8_t*)0x7fff001fed33 = t1195;
    *(uint8_t*)0x7fff001fed32 = t1196;
    *(uint8_t*)0x7fff001fed31 = t1197;
    *(uint64_t*)0x7fff001fed30 = v7507;

    // 0x14241f1cb: and r13d, r11d
    *(bytes<0>*)<sym> = t1198;

    // 0x14241f1ce: and ecx, r11d
    *(bytes<0>*)<sym> = t1199;

    // 0x14241f1d1: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = t1200;
    *(uint8_t*)0x7fff001fed62 = t1201;
    *(uint8_t*)0x7fff001fed61 = t1202;
    *(uint32_t*)0x7fff001fed60 = v7533;

    // 0x14241f1e3: mov qword ptr [rbp - 0x228], rbx
    *(uint64_t*)0x7fff001fec08 = v7552;

    // 0x14241f1ed: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t1203;
    *(uint8_t*)0x7fff001fed46 = t1204;
    *(uint8_t*)0x7fff001fed45 = t1205;
    *(uint8_t*)0x7fff001fed44 = t1206;
    *(uint8_t*)0x7fff001fed43 = t1207;
    *(uint8_t*)0x7fff001fed42 = t1208;
    *(uint8_t*)0x7fff001fed41 = t1209;
    *(uint64_t*)0x7fff001fed40 = v7101;

    // 0x14241f1f7: shr r11d, 0x16
    *(bytes<0>*)<sym> = t1210;

    // 0x14241f1fb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t1211;
    *(uint8_t*)0x7fff001fede6 = t1212;
    *(uint8_t*)0x7fff001fede5 = t1213;
    *(uint8_t*)0x7fff001fede4 = t1214;
    *(uint8_t*)0x7fff001fede3 = t1215;
    *(uint8_t*)0x7fff001fede2 = t1216;
    *(uint8_t*)0x7fff001fede1 = t1217;
    *(uint64_t*)0x7fff001fede0 = v7586;

    // 0x14241f206: mov dword ptr [rbp - 0x1e8], r12d
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14241f20f: shr eax, 0x15
    *(bytes<0>*)<sym> = t1218;

    // 0x14241f212: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = t1219;
    *(uint8_t*)0x7fff001fec3e = t1220;
    *(uint8_t*)0x7fff001fec3d = t1221;
    *(uint8_t*)0x7fff001fec3c = t1222;
    *(uint32_t*)0x7fff001fec3c = v7622;

    // 0x14241f21d: cmp word ptr [rbp - 0x10], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f22d: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f23d: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f24c: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f267: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1223;

    // 0x14241f270: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1224;

    // 0x14241f27a: cmp r13d, ecx
    *(bytes<0>*)<sym> = t1225;

    // 0x14241f281: or esi, eax
    *(bytes<0>*)<sym> = t1226;

    // 0x14241f283: shr r9d, 0xa
    *(bytes<0>*)<sym> = t1227;

    // 0x14241f287: lea eax, [r9 + rdi*2]
    *(bytes<0>*)<sym> = t1228;

    // 0x14241f28b: and eax, 0x35
    *(bytes<0>*)<sym> = t1229;

    // 0x14241f290: mov edx, r14d
    *(bytes<0>*)<sym> = t1230;

    // 0x14241f29a: and ecx, r14d
    *(bytes<0>*)<sym> = t1231;

    // 0x14241f29f: cmp word ptr [rbp - 0xd0], r13w
    *(bytes<0>*)<sym> = t1232;

    // 0x14241f2aa: or edx, ecx
    *(bytes<0>*)<sym> = t1233;

    // 0x14241f2ac: add edx, eax
    *(bytes<0>*)<sym> = t1234;

    // 0x14241f2ae: add esi, edi
    *(bytes<0>*)<sym> = t1235;

    // 0x14241f2b0: sub esi, edx
    *(bytes<0>*)<sym> = t1236;

    // 0x14241f2b2: shl esi, 0x16
    *(bytes<0>*)<sym> = t1237;

    // 0x14241f2b5: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = t1238;
    *(uint8_t*)0x7fff001feb8e = t1239;
    *(uint8_t*)0x7fff001feb8d = t1240;
    *(uint8_t*)0x7fff001feb8c = t1241;
    *(uint8_t*)0x7fff001feb8b = t1242;
    *(uint8_t*)0x7fff001feb8a = t1243;
    *(uint8_t*)0x7fff001feb89 = t1244;
    *(uint64_t*)0x7fff001feb88 = v7947;

    // 0x14241f2c8: and eax, ecx
    *(bytes<0>*)<sym> = t1245;

    // 0x14241f2ca: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1246;
    *(uint8_t*)0x7fff001fed36 = t1247;
    *(uint8_t*)0x7fff001fed35 = t1248;
    *(uint8_t*)0x7fff001fed34 = t1249;
    *(uint8_t*)0x7fff001fed33 = t1250;
    *(uint8_t*)0x7fff001fed32 = t1251;
    *(uint8_t*)0x7fff001fed31 = t1252;
    *(uint64_t*)0x7fff001fed30 = v7970;

    // 0x14241f2e9: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f328: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0x4d;
    *(uint8_t*)0x7fff001feb7e = 0xbb;
    *(uint8_t*)0x7fff001feb7d = 0x3;
    *(uint8_t*)0x7fff001feb7c = 0x64;
    *(uint8_t*)0x7fff001feb7b = 0xf;
    *(uint8_t*)0x7fff001feb7a = 0xe7;
    *(uint8_t*)0x7fff001feb79 = 0xbb;
    *(uint64_t*)0x7fff001feb78 = v8057;

    // 0x14241f33a: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8078;

    // 0x14241f348: cmp rdx, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v8101;

    // 0x14241f35e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8141;

    // 0x14241f3a8: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14241f3ba: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8263;

    // 0x14241f3d4: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8309;

    // 0x14241f3fe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8379;

    // 0x14241f414: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8432;

    // 0x14241f452: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t1207;
    *(uint8_t*)0x7fff001fed62 = t1208;
    *(uint8_t*)0x7fff001fed61 = t1209;
    *(uint32_t*)0x7fff001fed60 = v7046;

    // 0x14241f45b: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t1253;
    *(uint8_t*)0x7fff001fec16 = t1254;
    *(uint8_t*)0x7fff001fec15 = t1255;
    *(uint8_t*)0x7fff001fec14 = t1256;
    *(uint8_t*)0x7fff001fec13 = t1207;
    *(uint8_t*)0x7fff001fec12 = t1208;
    *(uint8_t*)0x7fff001fec11 = t1209;
    *(uint64_t*)0x7fff001fec10 = v8558;

    // 0x14241f4cc: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t1257;

    // 0x14241f4f6: mov ecx, eax
    *(bytes<0>*)<sym> = t1258;

    // 0x14241f500: mov ecx, eax
    *(bytes<0>*)<sym> = t1259;

    // 0x14241f509: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t1260;

    // 0x14241f519: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8972;

    // 0x14241f544: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9018;

    // 0x14241f555: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9052;

    // 0x14241f562: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9084;

    // 0x14241f56c: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v9114;

    // 0x14241f573: and dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = t1261;
    *(uint8_t*)0x7fff001fed62 = t1262;
    *(uint8_t*)0x7fff001fed61 = t1263;
    *(uint32_t*)0x7fff001fed60 = t1151;

    // 0x14241f57c: mov dword ptr [rbp - 0xf8], r14d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14241f586: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v9158;

    // 0x14241f596: and edx, ecx
    *(bytes<0>*)<sym> = t1151;

    // 0x14241f598: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = t1264;
    *(uint8_t*)0x7fff001febbe = t1265;
    *(uint8_t*)0x7fff001febbd = t1266;
    *(uint8_t*)0x7fff001febbc = t1267;
    *(uint8_t*)0x7fff001febbb = t1268;
    *(uint8_t*)0x7fff001febba = t1269;
    *(uint8_t*)0x7fff001febb9 = t1270;
    *(uint64_t*)0x7fff001febb8 = v9181;

    // 0x14241f59f: lea ecx, [rax + 3]
    *(bytes<0>*)<sym> = t1271;

    // 0x14241f5a9: cmp al, 0x1f
    *(bytes<0>*)<sym> = t1272;

    // 0x14241f5ae: cmp al, cl
    *(bytes<0>*)<sym> = t1273;

    // 0x14241f5c5: and eax, ecx
    *(bytes<0>*)<sym> = t1274;

    // 0x14241f5c7: add eax, eax
    *(bytes<0>*)<sym> = t1275;

    // 0x14241f5c9: add ecx, edi
    *(bytes<0>*)<sym> = t1276;

    // 0x14241f5cd: sub ecx, eax
    *(bytes<0>*)<sym> = t1277;

    // 0x14241f5dd: and esi, edx
    *(bytes<0>*)<sym> = t1278;

    // 0x14241f5df: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = t1279;
    *(uint8_t*)0x7fff001fedf6 = t1280;
    *(uint8_t*)0x7fff001fedf5 = t1281;
    *(uint8_t*)0x7fff001fedf4 = t1282;
    *(uint32_t*)0x7fff001fedf4 = v9320;

    // 0x14241f5e2: and ecx, edx
    *(bytes<0>*)<sym> = t1283;

    // 0x14241f5e4: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = t1284;
    *(uint8_t*)0x7fff001fec6a = t1285;
    *(uint8_t*)0x7fff001fec69 = t1286;
    *(uint8_t*)0x7fff001fec68 = t1287;
    *(uint32_t*)0x7fff001fec68 = v9335;

    // 0x14241f5ec: cmp word ptr [rbp - 0x178], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f61e: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x14241f63c: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v9445;

    // 0x14241f648: cmp word ptr [rbp - 0xc0], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f655: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9481;

    // 0x14241f661: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f674: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f680: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f693: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9573;

    // 0x14241f69e: mov qword ptr [rbp - 0x290], rdi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v9602;

    // 0x14241f6c4: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9645;

    // 0x14241f6d5: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f6e5: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f6fd: mov qword ptr [rbp - 0x128], r13
    *(uint64_t*)0x7fff001fed08 = v9639;

    // 0x14241f707: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v9562;

    // 0x14241f72e: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14241f736: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14241f73f: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v9813;

    // 0x14241f750: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f757: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x14241f75f: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f787: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9706;

    // 0x14241f799: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9948;

    // 0x14241f7a6: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14241f7ae: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14241f7b6: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10001;

    // 0x14241f7c5: cmp word ptr [rbp - 0x188], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f7cf: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x14241f7de: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f7e5: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10062;

    // 0x14241f804: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v9773;

    // 0x14241f80d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9876;

    // 0x14241f822: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10162;

    // 0x14241f82f: mov dword ptr [rbp - 0x1b8], esi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14241f837: mov dword ptr [rbp - 0x1dc], edx
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14241f840: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10211;

    // 0x14241f850: cmp dx, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1288;

    // 0x14241f85a: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc4 = t1289;
    *(uint32_t*)0x7fff001fedc4 = t1290;

    // 0x14241f85f: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241f865: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14241f86c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v10279;

    // 0x14241f90d: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14241f916: mov dword ptr [rbp - 0x1d0], r9d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14241f923: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v10496;

    // 0x14241f972: add r11d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t1291;

    // 0x14241f982: and ecx, r8d
    *(bytes<0>*)<sym> = t1292;

    // 0x14241f985: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = t1293;
    *(uint8_t*)0x7fff001fec4e = t1294;
    *(uint8_t*)0x7fff001fec4d = t1295;
    *(uint8_t*)0x7fff001fec4c = t1296;
    *(uint32_t*)0x7fff001fec4c = v10653;

    // 0x14241f993: cmp dword ptr [rbp - 0x3c], r8d
    *(bytes<0>*)<sym> = t1297;

    // 0x14241f99a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10685;

    // 0x14241f9aa: cmp r8w, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1298;

    // 0x14241f9b5: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = t1299;

    // 0x14241fa21: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x14241fa29: mov dword ptr [rbp - 0x1c4], edi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x14241fa32: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v10907;

    // 0x14241fa3e: add edx, ecx
    *(bytes<0>*)<sym> = t1299;

    // 0x14241fa40: mov dword ptr [rbp - 0x1e0], edx
    *(uint32_t*)0x7fff001fec50 = v10927;

    // 0x14241fa46: sub r11d, edx
    *(bytes<0>*)<sym> = t1300;

    // 0x14241fa4c: and ecx, esi
    *(bytes<0>*)<sym> = t1301;

    // 0x14241fa4e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t1302;
    *(uint8_t*)0x7fff001fed66 = t1303;
    *(uint8_t*)0x7fff001fed65 = t1304;
    *(uint8_t*)0x7fff001fed64 = t1305;
    *(uint8_t*)0x7fff001fed63 = t1306;
    *(uint8_t*)0x7fff001fed62 = t1307;
    *(uint8_t*)0x7fff001fed61 = t1308;
    *(uint64_t*)0x7fff001fed60 = v10955;

    // 0x14241fa5d: cmp di, word ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t1309;

    // 0x14241fa64: mov edx, ecx
    *(bytes<0>*)<sym> = t1310;

    // 0x14241fa66: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcc = t1311;
    *(uint32_t*)0x7fff001fedcc = t1310;

    // 0x14241fa69: shr r8d, 0xa
    *(bytes<0>*)<sym> = t1312;

    // 0x14241fa6d: lea ebx, [r8 + r11*2]
    *(bytes<0>*)<sym> = t1313;

    // 0x14241fa71: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = t1314;
    *(uint8_t*)0x7fff001fedf6 = t1315;
    *(uint8_t*)0x7fff001fedf5 = t1316;
    *(uint8_t*)0x7fff001fedf4 = t1317;
    *(uint32_t*)0x7fff001fedf4 = v11010;

    // 0x14241fa79: and ebx, ecx
    *(bytes<0>*)<sym> = t1318;

    // 0x14241fa7b: mov dword ptr [rbp - 0x118], ebx
    *(uint8_t*)0x7fff001fed1b = t1319;
    *(uint8_t*)0x7fff001fed1a = t1320;
    *(uint8_t*)0x7fff001fed19 = t1321;
    *(uint32_t*)0x7fff001fed18 = v11022;

    // 0x14241fa88: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t1322;

    // 0x14241fa8c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t1323;
    *(uint8_t*)0x7fff001fec96 = t1324;
    *(uint8_t*)0x7fff001fec95 = t1325;
    *(uint8_t*)0x7fff001fec94 = t1326;
    *(uint8_t*)0x7fff001fec93 = t1327;
    *(uint8_t*)0x7fff001fec92 = t1328;
    *(uint8_t*)0x7fff001fec91 = t1329;
    *(uint64_t*)0x7fff001fec90 = v11040;

    // 0x14241fa98: add ecx, esi
    *(bytes<0>*)<sym> = t1330;

    // 0x14241fa9c: sub ecx, edx
    *(bytes<0>*)<sym> = t1331;

    // 0x14241fa9e: sub ecx, ebx
    *(bytes<0>*)<sym> = t1332;

    // 0x14241faa2: shl ecx, 0xb
    *(bytes<0>*)<sym> = t1333;

    // 0x14241faa5: or ecx, edi
    *(bytes<0>*)<sym> = t1334;

    // 0x14241faa7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t1335;
    *(uint8_t*)0x7fff001fed0e = t1336;
    *(uint8_t*)0x7fff001fed0d = t1337;
    *(uint8_t*)0x7fff001fed0c = t1338;
    *(uint8_t*)0x7fff001fed0b = t1339;
    *(uint8_t*)0x7fff001fed0a = t1340;
    *(uint8_t*)0x7fff001fed09 = t1341;
    *(uint64_t*)0x7fff001fed08 = v11095;

    // 0x14241fac5: and esi, edi
    *(bytes<0>*)<sym> = t1342;

    // 0x14241fac7: mov dword ptr [rbp - 0x114], esi
    *(uint8_t*)0x7fff001fed1f = t1343;
    *(uint8_t*)0x7fff001fed1e = t1344;
    *(uint8_t*)0x7fff001fed1d = t1345;
    *(uint8_t*)0x7fff001fed1c = t1346;
    *(uint32_t*)0x7fff001fed1c = v11131;

    // 0x14241facd: and edx, edi
    *(bytes<0>*)<sym> = t1347;

    // 0x14241fad4: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = t1348;
    *(uint8_t*)0x7fff001fed16 = t1349;
    *(uint8_t*)0x7fff001fed15 = t1350;
    *(uint8_t*)0x7fff001fed14 = t1351;
    *(uint32_t*)0x7fff001fed14 = v11146;

    // 0x14241fb03: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11209;

    // 0x14241fb0f: cmp word ptr [rbp - 0x1ec], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fb2a: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fb4a: cmp word ptr [rbp - 0x1fc], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fb69: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fb83: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fb9d: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fbb8: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fbd3: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fbdc: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14241fbe1: test dword ptr [rbp - 0x1d4], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fbf6: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fc08: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v11284;

    // 0x14241fc0e: mov dword ptr [rbp - 0x140], ebx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14241fc2d: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fc48: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fc51: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14241fc59: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fc62: test dword ptr [rbp - 0x1d8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fc74: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14241fc9c: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14241fca2: mov dword ptr [rbp - 0x18], r13d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14241fcc2: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fcdd: cmp di, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fceb: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fcf7: test dword ptr [rbp - 0x1dc], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fd0c: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14241fd40: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14241fd4e: cmp word ptr [rbp - 0x154], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fd63: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fd71: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14241fd79: cmp word ptr [rbp - 0xf8], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fd86: test dword ptr [rbp - 0x1d0], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fd9b: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14241fe10: mov edx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t1290;

    // 0x14241fe13: add ecx, edx
    *(bytes<0>*)<sym> = t1352;

    // 0x14241fe17: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t1353;

    // 0x14241fe20: and eax, edx
    *(bytes<0>*)<sym> = t1354;

    // 0x14241fe33: cmp cx, r15w
    *(bytes<0>*)<sym> = t1355;

    // 0x14241fe3b: or r13d, eax
    *(bytes<0>*)<sym> = t1356;

    // 0x14241fe40: cmp cx, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fe4e: test dword ptr [rbp - 0x1c4], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14241fec0: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14241fec8: cmp word ptr [rbp - 0xd0], r15w
    *(bytes<0>*)<sym> = t1357;

    // 0x14241fed6: test dword ptr [rbp - 0x1e0], 0x7ff
    *(bytes<0>*)<sym> = t1358;

    // 0x14241fee4: and r15d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1359;

    // 0x14241feeb: or r15d, eax
    *(bytes<0>*)<sym> = t1360;

    // 0x14241ff3f: add eax, r13d
    *(bytes<0>*)<sym> = t1361;

    // 0x14241ff4f: sub eax, r15d
    *(bytes<0>*)<sym> = t1362;

    // 0x14241ff63: cmp r15d, ecx
    *(bytes<0>*)<sym> = t1363;

    // 0x14241ff6b: test dword ptr [rbp - 0x1a0], 0x7ff
    *(bytes<0>*)<sym> = t1364;

    // 0x14241ff78: and ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1365;

    // 0x14241ff7e: or ecx, eax
    *(bytes<0>*)<sym> = t1366;

    // 0x14241ffdc: shr eax, 0xa
    *(bytes<0>*)<sym> = t1367;

    // 0x14241ffdf: lea eax, [rax + r9*2]
    *(bytes<0>*)<sym> = t1368;

    // 0x14241ffe3: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t1369;
    *(uint8_t*)0x7fff001fedd2 = t1370;
    *(uint8_t*)0x7fff001fedd1 = t1371;
    *(uint32_t*)0x7fff001fedd0 = v13040;

    // 0x14241ffe6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t1372;
    *(uint8_t*)0x7fff001fede6 = t1373;
    *(uint8_t*)0x7fff001fede5 = t1374;
    *(uint8_t*)0x7fff001fede4 = t1375;
    *(uint8_t*)0x7fff001fede3 = t1376;
    *(uint8_t*)0x7fff001fede2 = t1377;
    *(uint8_t*)0x7fff001fede1 = t1378;
    *(uint64_t*)0x7fff001fede0 = v13022;

    // 0x14241ffef: and eax, edx
    *(bytes<0>*)<sym> = t1379;

    // 0x14241fff1: mov esi, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t1310;

    // 0x14241fffa: or edx, esi
    *(bytes<0>*)<sym> = t1380;

    // 0x14241fffc: neg edx
    *(bytes<0>*)<sym> = t1381;

    // 0x142420002: test edi, 0x7ff
    *(bytes<0>*)<sym> = t1382;

    // 0x14242000b: and edx, esi
    *(bytes<0>*)<sym> = t1383;

    // 0x14242000f: cmp word ptr [rbp - 0x11c], r15w
    *(bytes<0>*)<sym> = t1384;

    // 0x14242001b: or esi, edx
    *(bytes<0>*)<sym> = t1385;

    // 0x14242001d: add esi, eax
    *(bytes<0>*)<sym> = t1386;

    // 0x14242001f: add ecx, r9d
    *(bytes<0>*)<sym> = t1387;

    // 0x142420022: sub ecx, esi
    *(bytes<0>*)<sym> = t1388;

    // 0x142420024: shl ecx, 0x16
    *(bytes<0>*)<sym> = t1389;

    // 0x142420033: and r14d, eax
    *(bytes<0>*)<sym> = t1390;

    // 0x142420036: or r14d, ecx
    *(bytes<0>*)<sym> = t1391;

    // 0x14242003e: add r14d, eax
    *(bytes<0>*)<sym> = t1392;

    // 0x142420047: shr r14d, cl
    *(bytes<0>*)<sym> = t1393;

    // 0x142420051: lea eax, [r14 + rcx]
    *(bytes<0>*)<sym> = t1394;

    // 0x142420055: and ecx, r14d
    *(bytes<0>*)<sym> = t1395;

    // 0x142420058: add ecx, ecx
    *(bytes<0>*)<sym> = t1396;

    // 0x14242005d: sub eax, ecx
    *(bytes<0>*)<sym> = t1397;

    // 0x142420062: shr r8d, 0xa
    *(bytes<0>*)<sym> = t1398;

    // 0x142420066: and r8d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t1399;

    // 0x142420073: and edi, r9d
    *(bytes<0>*)<sym> = t1400;

    // 0x142420076: and r12d, r9d
    *(bytes<0>*)<sym> = t1401;

    // 0x142420080: and ecx, esi
    *(bytes<0>*)<sym> = t1402;

    // 0x142420082: add ecx, ecx
    *(bytes<0>*)<sym> = t1403;

    // 0x142420084: neg ecx
    *(bytes<0>*)<sym> = t1404;

    // 0x142420086: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t1405;

    // 0x14242008a: add r10d, 0x8c
    *(bytes<0>*)<sym> = t1406;

    // 0x142420091: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t1407;

    // 0x14242009b: and ebx, r9d
    *(bytes<0>*)<sym> = t1408;

    // 0x14242009e: and edx, r9d
    *(bytes<0>*)<sym> = t1409;

    // 0x1424200a1: and r10d, r9d
    *(bytes<0>*)<sym> = t1410;

    // 0x1424200a7: shr ecx, 0xb
    *(bytes<0>*)<sym> = t1411;

    // 0x1424200ad: and r15d, r9d
    *(bytes<0>*)<sym> = t1412;

    // 0x1424200b5: add ecx, r11d
    *(bytes<0>*)<sym> = t1413;

    // 0x1424200bb: cmp di, r12w
    *(bytes<0>*)<sym> = t1414;

    // 0x1424200c6: cmp bx, r12w
    *(bytes<0>*)<sym> = t1415;

    // 0x1424200ce: add ecx, r9d
    *(bytes<0>*)<sym> = t1416;

    // 0x1424200d3: and edi, eax
    *(bytes<0>*)<sym> = t1417;

    // 0x1424200d5: sub ecx, r8d
    *(bytes<0>*)<sym> = t1418;

    // 0x1424200d8: sub ecx, r13d
    *(bytes<0>*)<sym> = t1419;

    // 0x1424200de: and r12d, eax
    *(bytes<0>*)<sym> = t1420;

    // 0x1424200e3: cmp edx, esi
    *(bytes<0>*)<sym> = t1421;

    // 0x1424200e8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13491;

    // 0x1424200ec: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t1422;

    // 0x1424200ef: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t1423;
    *(uint8_t*)0x7fff001fedde = t1424;
    *(uint8_t*)0x7fff001feddd = t1425;
    *(uint8_t*)0x7fff001feddc = t1426;
    *(uint8_t*)0x7fff001feddb = t1427;
    *(uint8_t*)0x7fff001fedda = t1428;
    *(uint8_t*)0x7fff001fedd9 = t1429;
    *(uint64_t*)0x7fff001fedd8 = v13505;

    // 0x1424200f3: add ecx, ecx
    *(bytes<0>*)<sym> = t1430;

    // 0x1424200fa: and ecx, eax
    *(bytes<0>*)<sym> = t1431;

    // 0x1424200fe: cmp r10w, dx
    *(bytes<0>*)<sym> = t1432;

    // 0x142420105: mov edx, eax
    *(bytes<0>*)<sym> = t1433;

    // 0x142420107: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = t1433;

    // 0x14242010f: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t1434;

    // 0x142420114: sub ebx, edx
    *(bytes<0>*)<sym> = t1435;

    // 0x142420116: sub ebx, ecx
    *(bytes<0>*)<sym> = t1436;

    // 0x14242011a: shl ebx, 0xb
    *(bytes<0>*)<sym> = t1437;

    // 0x14242011d: or ebx, r10d
    *(bytes<0>*)<sym> = t1438;

    // 0x142420123: shr r14d, 0x15
    *(bytes<0>*)<sym> = t1439;

    // 0x142420127: and r14d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1440;

    // 0x142420130: and esi, edx
    *(bytes<0>*)<sym> = t1441;

    // 0x142420132: and eax, edx
    *(bytes<0>*)<sym> = t1442;

    // 0x142420134: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t1443;
    *(uint8_t*)0x7fff001fedd2 = t1444;
    *(uint8_t*)0x7fff001fedd1 = t1445;
    *(uint32_t*)0x7fff001fedd0 = v13635;

    // 0x142420137: shr r10d, 0x16
    *(bytes<0>*)<sym> = t1446;

    // 0x14242013d: cmp r15w, di
    *(bytes<0>*)<sym> = t1447;

    // 0x142420144: add r11d, r9d
    *(bytes<0>*)<sym> = t1448;

    // 0x14242014a: test r11d, 0x7ff
    *(bytes<0>*)<sym> = t1449;

    // 0x142420155: and r15d, r9d
    *(bytes<0>*)<sym> = t1450;

    // 0x142420158: or r15d, eax
    *(bytes<0>*)<sym> = t1451;

    // 0x14242015d: cmp r12w, di
    *(bytes<0>*)<sym> = t1452;

    // 0x142420164: add r8d, r13d
    *(bytes<0>*)<sym> = t1453;

    // 0x142420167: neg r8d
    *(bytes<0>*)<sym> = t1454;

    // 0x14242016c: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t1455;

    // 0x142420177: and edi, r13d
    *(bytes<0>*)<sym> = t1456;

    // 0x14242017a: or edi, eax
    *(bytes<0>*)<sym> = t1457;

    // 0x14242017c: add edi, r14d
    *(bytes<0>*)<sym> = t1458;

    // 0x14242017f: add r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1459;

    // 0x142420183: add r10d, r15d
    *(bytes<0>*)<sym> = t1460;

    // 0x142420186: sub r10d, edi
    *(bytes<0>*)<sym> = t1461;

    // 0x14242018b: test dword ptr [rbp - 0x58], 0x7ff
    *(bytes<0>*)<sym> = t1462;

    // 0x142420196: and edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1463;

    // 0x1424201a1: cmp esi, r8d
    *(bytes<0>*)<sym> = t1464;

    // 0x1424201a7: or eax, edi
    *(bytes<0>*)<sym> = t1465;

    // 0x1424201a9: shr r12d, 0xa
    *(bytes<0>*)<sym> = t1466;

    // 0x1424201ad: lea edx, [r12 + r10*2]
    *(bytes<0>*)<sym> = t1467;

    // 0x1424201b6: and edx, edi
    *(bytes<0>*)<sym> = t1468;

    // 0x1424201ba: cmp word ptr [rbp - 0x60], si
    *(bytes<0>*)<sym> = t1469;

    // 0x1424201c2: mov r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1433;

    // 0x1424201c6: or ecx, r8d
    *(bytes<0>*)<sym> = t1470;

    // 0x1424201c9: neg ecx
    *(bytes<0>*)<sym> = t1471;

    // 0x1424201cd: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t1472;

    // 0x1424201d7: and esi, r8d
    *(bytes<0>*)<sym> = t1473;

    // 0x1424201da: or esi, edi
    *(bytes<0>*)<sym> = t1474;

    // 0x1424201dc: add esi, edx
    *(bytes<0>*)<sym> = t1475;

    // 0x1424201de: add eax, r10d
    *(bytes<0>*)<sym> = t1476;

    // 0x1424201e1: sub eax, esi
    *(bytes<0>*)<sym> = t1477;

    // 0x1424201e3: shl eax, 0x16
    *(bytes<0>*)<sym> = t1478;

    // 0x1424201eb: and ebx, ecx
    *(bytes<0>*)<sym> = t1479;

    // 0x1424201ed: or ebx, eax
    *(bytes<0>*)<sym> = t1480;

    // 0x1424201f4: add ebx, eax
    *(bytes<0>*)<sym> = t1481;

    // 0x1424201fd: and eax, ecx
    *(bytes<0>*)<sym> = t1482;

    // 0x1424201ff: shr ebx, 0x10
    *(bytes<0>*)<sym> = t1483;

    // 0x142420202: imul ecx, ebx, 0x512f0000
    *(bytes<0>*)<sym> = t1484;

    // 0x142420208: imul edx, eax, 0x2baf512f
    *(bytes<0>*)<sym> = t1485;

    // 0x14242020e: add edx, ecx
    *(bytes<0>*)<sym> = t1486;

    // 0x142420218: and ecx, r8d
    *(bytes<0>*)<sym> = t1487;

    // 0x142420220: add eax, edx
    *(bytes<0>*)<sym> = t1488;

    // 0x14242022a: and esi, r8d
    *(bytes<0>*)<sym> = t1489;

    // 0x14242022f: shr edi, 0xb
    *(bytes<0>*)<sym> = t1490;

    // 0x142420234: and ebx, r8d
    *(bytes<0>*)<sym> = t1491;

    // 0x14242023d: cmp si, cx
    *(bytes<0>*)<sym> = t1492;

    // 0x142420249: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t1493;

    // 0x142420253: and r8d, r14d
    *(bytes<0>*)<sym> = t1494;

    // 0x142420259: shr r9d, 1
    *(bytes<0>*)<sym> = t1495;

    // 0x14242025f: and r10d, eax
    *(bytes<0>*)<sym> = t1496;

    // 0x142420262: add r10d, r10d
    *(bytes<0>*)<sym> = t1497;

    // 0x142420267: sub ecx, r10d
    *(bytes<0>*)<sym> = t1498;

    // 0x14242026a: shr edx, 0x16
    *(bytes<0>*)<sym> = t1499;

    // 0x14242026d: cmp r8w, bx
    *(bytes<0>*)<sym> = t1500;

    // 0x14242027b: add r10d, edx
    *(bytes<0>*)<sym> = t1501;

    // 0x142420281: shl r10d, 0xa
    *(bytes<0>*)<sym> = t1502;

    // 0x142420285: or r10d, r9d
    *(bytes<0>*)<sym> = t1503;

    // 0x142420288: add ecx, r10d
    *(bytes<0>*)<sym> = t1504;

    // 0x14242028b: add r10d, eax
    *(bytes<0>*)<sym> = t1505;

    // 0x142420293: and r11d, eax
    *(bytes<0>*)<sym> = t1506;

    // 0x142420296: and r10d, r14d
    *(bytes<0>*)<sym> = t1507;

    // 0x14242029b: cmp si, r10w
    *(bytes<0>*)<sym> = t1508;

    // 0x1424202a5: shr eax, 1
    *(bytes<0>*)<sym> = t1509;

    // 0x1424202b5: and r15d, ebx
    *(bytes<0>*)<sym> = t1510;

    // 0x1424202b8: add eax, edi
    *(bytes<0>*)<sym> = t1511;

    // 0x1424202ba: add eax, ebx
    *(bytes<0>*)<sym> = t1512;

    // 0x1424202bc: lea r9d, [rax + r13]
    *(bytes<0>*)<sym> = t1513;

    // 0x1424202c0: and r9d, r14d
    *(bytes<0>*)<sym> = t1514;

    // 0x1424202c5: cmp r8w, r9w
    *(bytes<0>*)<sym> = t1515;

    // 0x1424202cc: or ebx, r15d
    *(bytes<0>*)<sym> = t1516;

    // 0x1424202cf: add ebx, edx
    *(bytes<0>*)<sym> = t1517;

    // 0x1424202d1: shr esi, 0xa
    *(bytes<0>*)<sym> = t1518;

    // 0x1424202d4: lea r8d, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t1519;

    // 0x1424202d8: add r8d, 0x80e
    *(bytes<0>*)<sym> = t1520;

    // 0x1424202df: and r8d, r11d
    *(bytes<0>*)<sym> = t1521;

    // 0x1424202e2: lea edi, [rcx + r12]
    *(bytes<0>*)<sym> = t1522;

    // 0x1424202e8: and esi, r14d
    *(bytes<0>*)<sym> = t1523;

    // 0x1424202ee: cmp si, r10w
    *(bytes<0>*)<sym> = t1524;

    // 0x1424202f6: sub eax, r8d
    *(bytes<0>*)<sym> = t1525;

    // 0x1424202f9: sub eax, r11d
    *(bytes<0>*)<sym> = t1526;

    // 0x1424202fe: add edx, r13d
    *(bytes<0>*)<sym> = t1527;

    // 0x142420301: and edx, r14d
    *(bytes<0>*)<sym> = t1528;

    // 0x142420307: cmp dx, r9w
    *(bytes<0>*)<sym> = t1529;

    // 0x14242030f: add r8d, r11d
    *(bytes<0>*)<sym> = t1530;

    // 0x142420312: neg r8d
    *(bytes<0>*)<sym> = t1531;

    // 0x142420318: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t1532;

    // 0x142420323: and r9d, r11d
    *(bytes<0>*)<sym> = t1533;

    // 0x142420326: or r9d, r10d
    *(bytes<0>*)<sym> = t1534;

    // 0x142420329: sub ebx, r9d
    *(bytes<0>*)<sym> = t1535;

    // 0x14242032f: shr r9d, 5
    *(bytes<0>*)<sym> = t1536;

    // 0x142420333: and r9d, 0x1f
    *(bytes<0>*)<sym> = t1537;

    // 0x14242033a: shl r10d, 8
    *(bytes<0>*)<sym> = t1538;

    // 0x14242033e: lea r8d, [rdi*8]
    *(bytes<0>*)<sym> = t1539;

    // 0x142420346: movzx r8d, r8b
    *(bytes<0>*)<sym> = t1540;
    *(bytes<0>*)<sym> = t1541;

    // 0x14242034a: or r8d, r10d
    *(bytes<0>*)<sym> = t1542;

    // 0x14242034d: shl r9d, 9
    *(bytes<0>*)<sym> = t1543;

    // 0x142420354: and r10d, 0x1f
    *(bytes<0>*)<sym> = t1544;

    // 0x142420358: shl r10d, 4
    *(bytes<0>*)<sym> = t1545;

    // 0x14242035c: or r10d, r9d
    *(bytes<0>*)<sym> = t1546;

    // 0x14242035f: add r8d, ebx
    *(bytes<0>*)<sym> = t1547;

    // 0x142420362: add ebx, ebx
    *(bytes<0>*)<sym> = t1548;

    // 0x14242036a: add ebx, r9d
    *(bytes<0>*)<sym> = t1549;

    // 0x14242036d: and ebx, r10d
    *(bytes<0>*)<sym> = t1550;

    // 0x142420370: sub r8d, ebx
    *(bytes<0>*)<sym> = t1551;

    // 0x14242037c: add r9d, r10d
    *(bytes<0>*)<sym> = t1552;

    // 0x14242037f: shr r9d, 5
    *(bytes<0>*)<sym> = t1553;

    // 0x142420383: and r9d, 0x1f
    *(bytes<0>*)<sym> = t1554;

    // 0x142420387: and edi, r9d
    *(bytes<0>*)<sym> = t1555;

    // 0x14242038a: add ecx, r9d
    *(bytes<0>*)<sym> = t1556;

    // 0x14242038d: add ecx, 0x97
    *(bytes<0>*)<sym> = t1557;

    // 0x142420393: add edi, edi
    *(bytes<0>*)<sym> = t1558;

    // 0x142420397: sub ecx, edi
    *(bytes<0>*)<sym> = t1559;

    // 0x14242039e: and ebx, edi
    *(bytes<0>*)<sym> = t1560;

    // 0x1424203a0: and ecx, edi
    *(bytes<0>*)<sym> = t1561;

    // 0x1424203a2: cmp bx, si
    *(bytes<0>*)<sym> = t1562;

    // 0x1424203a9: mov esi, eax
    *(bytes<0>*)<sym> = t1563;

    // 0x1424203ab: and esi, edi
    *(bytes<0>*)<sym> = t1564;

    // 0x1424203b3: cmp bx, cx
    *(bytes<0>*)<sym> = t1565;

    // 0x1424203ba: mov edi, eax
    *(bytes<0>*)<sym> = t1566;

    // 0x1424203bc: shl eax, 0xb
    *(bytes<0>*)<sym> = t1567;

    // 0x1424203bf: or eax, ecx
    *(bytes<0>*)<sym> = t1568;

    // 0x1424203c1: and edi, r11d
    *(bytes<0>*)<sym> = t1569;

    // 0x1424203c4: cmp si, dx
    *(bytes<0>*)<sym> = t1570;

    // 0x1424203cd: cmp si, di
    *(bytes<0>*)<sym> = t1571;

    // 0x1424203d5: shl r8d, 0x16
    *(bytes<0>*)<sym> = t1572;

    // 0x1424203de: and eax, ecx
    *(bytes<0>*)<sym> = t1573;

    // 0x1424203e0: or eax, r8d
    *(bytes<0>*)<sym> = t1574;

    // 0x1424203ea: and ecx, esi
    *(bytes<0>*)<sym> = t1575;

    // 0x1424203ec: shr eax, 0x10
    *(bytes<0>*)<sym> = t1576;

    // 0x1424203ef: imul eax, eax, 0x4e370000
    *(bytes<0>*)<sym> = t1577;

    // 0x1424203f5: imul edi, ecx, 0x4f1d4e37
    *(bytes<0>*)<sym> = t1578;

    // 0x1424203fb: add edi, eax
    *(bytes<0>*)<sym> = t1579;

    // 0x1424203ff: shr edx, 0xb
    *(bytes<0>*)<sym> = t1580;

    // 0x142420407: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t1581;

    // 0x14242040e: and r10d, esi
    *(bytes<0>*)<sym> = t1582;

    // 0x142420414: and eax, r11d
    *(bytes<0>*)<sym> = t1583;

    // 0x142420419: cmp eax, ecx
    *(bytes<0>*)<sym> = t1584;

    // 0x14242041f: add edx, esi
    *(bytes<0>*)<sym> = t1585;

    // 0x142420426: lea r13d, [rdx + rax]
    *(bytes<0>*)<sym> = t1586;

    // 0x142420433: and r9d, r11d
    *(bytes<0>*)<sym> = t1587;

    // 0x142420439: shr ecx, 5
    *(bytes<0>*)<sym> = t1588;

    // 0x142420446: lea eax, [rcx + 1]
    *(bytes<0>*)<sym> = t1589;

    // 0x14242045b: shr r11d, 0xa
    *(bytes<0>*)<sym> = t1590;

    // 0x14242045f: shr edi, 0x16
    *(bytes<0>*)<sym> = t1591;

    // 0x142420465: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1592;

    // 0x14242046f: and r12d, esi
    *(bytes<0>*)<sym> = t1593;

    // 0x142420474: cmp r9d, r14d
    *(bytes<0>*)<sym> = t1594;

    // 0x14242047a: or edx, r12d
    *(bytes<0>*)<sym> = t1595;

    // 0x142420482: add edi, esi
    *(bytes<0>*)<sym> = t1596;

    // 0x142420484: add edi, edx
    *(bytes<0>*)<sym> = t1597;

    // 0x142420486: cmp bl, r15b
    *(bytes<0>*)<sym> = t1598;

    // 0x142420489: lea edx, [rdi + rdi]
    *(bytes<0>*)<sym> = t1599;

    // 0x142420491: cmp bl, al
    *(bytes<0>*)<sym> = t1600;

    // 0x1424204ac: mov qword ptr [rsi + r9], rdx
    *(uint64_t*)0x7fff001fecc0 = v15216;

    // 0x1424204b7: mov dword ptr [rbp - 0x50], r11d
    *(uint8_t*)0x7fff001fede3 = t1601;
    *(uint8_t*)0x7fff001fede2 = t1602;
    *(uint8_t*)0x7fff001fede1 = t1603;
    *(uint32_t*)0x7fff001fede0 = t1604;

    // 0x1424204d3: cmp r11, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v15260;

    // 0x1424204ff: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t1605;
    *(uint8_t*)0x7fff001fed86 = t1606;
    *(uint8_t*)0x7fff001fed85 = t1607;
    *(uint8_t*)0x7fff001fed84 = t1608;
    *(uint8_t*)0x7fff001fed83 = t1609;
    *(uint8_t*)0x7fff001fed82 = t1610;
    *(uint8_t*)0x7fff001fed81 = t1611;
    *(uint64_t*)0x7fff001fed80 = v14966;

    // 0x142420509: and eax, 0x10
    *(bytes<0>*)<sym> = t1612;

    // 0x14242050c: shr r10d, 4
    *(bytes<0>*)<sym> = t1613;

    // 0x142420513: and edx, 0x3e
    *(bytes<0>*)<sym> = t1614;

    // 0x142420516: shr eax, 4
    *(bytes<0>*)<sym> = t1615;

    // 0x142420519: or eax, edx
    *(bytes<0>*)<sym> = t1616;

    // 0x14242051e: shl edx, 7
    *(bytes<0>*)<sym> = t1617;

    // 0x142420521: and r10d, 0x40
    *(bytes<0>*)<sym> = t1618;

    // 0x142420525: or r10d, edx
    *(bytes<0>*)<sym> = t1619;

    // 0x142420528: lea ebx, [rax + r10]
    *(bytes<0>*)<sym> = t1620;

    // 0x14242052c: shl eax, 9
    *(bytes<0>*)<sym> = t1621;

    // 0x142420532: and r14d, 0xf
    *(bytes<0>*)<sym> = t1622;

    // 0x142420536: shl r14d, 5
    *(bytes<0>*)<sym> = t1623;

    // 0x14242053a: or r14d, eax
    *(bytes<0>*)<sym> = t1624;

    // 0x14242053f: shr eax, 5
    *(bytes<0>*)<sym> = t1625;

    // 0x142420542: and eax, 0x1f
    *(bytes<0>*)<sym> = t1626;

    // 0x142420548: or r14d, eax
    *(bytes<0>*)<sym> = t1627;

    // 0x142420553: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v15465;

    // 0x14242055a: shl r9d, 6
    *(bytes<0>*)<sym> = t1628;

    // 0x14242055e: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t1629;

    // 0x14242056a: and eax, edx
    *(bytes<0>*)<sym> = t1630;

    // 0x14242056f: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t1631;
    *(uint8_t*)0x7fff001fedda = t1632;
    *(uint8_t*)0x7fff001fedd9 = t1633;
    *(uint32_t*)0x7fff001fedd8 = v15497;

    // 0x142420577: and r10d, eax
    *(bytes<0>*)<sym> = t1634;

    // 0x142420586: and ebx, eax
    *(bytes<0>*)<sym> = t1635;

    // 0x142420588: and r12d, 0x7e0
    *(bytes<0>*)<sym> = t1636;

    // 0x142420592: and esi, edx
    *(bytes<0>*)<sym> = t1637;

    // 0x142420596: cmp r12w, si
    *(bytes<0>*)<sym> = t1638;

    // 0x1424205a0: shr r12d, 2
    *(bytes<0>*)<sym> = t1639;

    // 0x1424205a4: shr r13d, 3
    *(bytes<0>*)<sym> = t1640;

    // 0x1424205a8: and r13d, 3
    *(bytes<0>*)<sym> = t1641;

    // 0x1424205ae: cmp r10w, bx
    *(bytes<0>*)<sym> = t1642;

    // 0x1424205b5: add eax, r13d
    *(bytes<0>*)<sym> = t1643;

    // 0x1424205b8: shl eax, 8
    *(bytes<0>*)<sym> = t1644;

    // 0x1424205bb: or eax, r12d
    *(bytes<0>*)<sym> = t1645;

    // 0x1424205be: lea ebx, [r9 + rcx]
    *(bytes<0>*)<sym> = t1629;

    // 0x1424205c2: inc ebx
    *(bytes<0>*)<sym> = t1646;

    // 0x1424205c7: and ecx, 1
    *(bytes<0>*)<sym> = t1647;

    // 0x1424205ca: add ecx, ecx
    *(bytes<0>*)<sym> = t1648;

    // 0x1424205cf: sub ebx, ecx
    *(bytes<0>*)<sym> = t1649;

    // 0x1424205d3: add ecx, edx
    *(bytes<0>*)<sym> = t1650;

    // 0x1424205d5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1651;
    *(uint8_t*)0x7fff001fedd6 = t1652;
    *(uint8_t*)0x7fff001fedd5 = t1653;
    *(uint8_t*)0x7fff001fedd4 = t1654;
    *(uint8_t*)0x7fff001fedd3 = t1655;
    *(uint8_t*)0x7fff001fedd2 = t1656;
    *(uint8_t*)0x7fff001fedd1 = t1657;
    *(uint64_t*)0x7fff001fedd0 = v15688;

    // 0x1424205d9: shr ecx, 9
    *(bytes<0>*)<sym> = t1658;

    // 0x1424205dc: and ecx, 1
    *(bytes<0>*)<sym> = t1659;

    // 0x1424205e8: and r9d, r12d
    *(bytes<0>*)<sym> = t1660;

    // 0x1424205eb: and ebx, r12d
    *(bytes<0>*)<sym> = t1661;

    // 0x1424205ee: cmp r9w, r11w
    *(bytes<0>*)<sym> = t1662;

    // 0x1424205fa: mov r10d, r13d
    *(bytes<0>*)<sym> = t1663;

    // 0x1424205fd: and r10d, r12d
    *(bytes<0>*)<sym> = t1664;

    // 0x142420606: cmp r9w, bx
    *(bytes<0>*)<sym> = t1665;

    // 0x142420627: mov r12d, r13d
    *(bytes<0>*)<sym> = t1666;

    // 0x14242062a: shl r13d, 0xb
    *(bytes<0>*)<sym> = t1667;

    // 0x14242062e: or r13d, ebx
    *(bytes<0>*)<sym> = t1668;

    // 0x142420631: and r12d, r8d
    *(bytes<0>*)<sym> = t1669;

    // 0x142420634: cmp r10w, si
    *(bytes<0>*)<sym> = t1670;

    // 0x14242064d: cmp r10w, r12w
    *(bytes<0>*)<sym> = t1671;

    // 0x14242066b: shl eax, 0x16
    *(bytes<0>*)<sym> = t1672;

    // 0x142420673: and r13d, esi
    *(bytes<0>*)<sym> = t1673;

    // 0x142420676: or r13d, eax
    *(bytes<0>*)<sym> = t1674;

    // 0x142420679: shr r13d, cl
    *(bytes<0>*)<sym> = t1675;

    // 0x142420687: lea ecx, [r15 + r13]
    *(bytes<0>*)<sym> = t1676;

    // 0x14242068b: and r15d, r13d
    *(bytes<0>*)<sym> = t1677;

    // 0x14242068e: add r15d, r15d
    *(bytes<0>*)<sym> = t1678;

    // 0x142420693: sub ecx, r15d
    *(bytes<0>*)<sym> = t1679;

    // 0x142420696: shr edi, 4
    *(bytes<0>*)<sym> = t1680;

    // 0x142420699: and edi, 1
    *(bytes<0>*)<sym> = t1681;

    // 0x14242069c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t1682;
    *(uint8_t*)0x7fff001fed4e = t1683;
    *(uint8_t*)0x7fff001fed4d = t1684;
    *(uint8_t*)0x7fff001fed4c = t1685;
    *(uint8_t*)0x7fff001fed4b = t1686;
    *(uint8_t*)0x7fff001fed4a = t1687;
    *(uint8_t*)0x7fff001fed49 = t1688;
    *(uint64_t*)0x7fff001fed48 = v15458;

    // 0x1424206a3: lea eax, [rdi + r14*2]
    *(bytes<0>*)<sym> = t1689;

    // 0x1424206aa: shr edi, 0xa
    *(bytes<0>*)<sym> = t1690;

    // 0x1424206ad: and edi, eax
    *(bytes<0>*)<sym> = t1691;

    // 0x1424206b2: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t1692;
    *(uint8_t*)0x7fff001fed2e = t1693;
    *(uint8_t*)0x7fff001fed2d = t1694;
    *(uint8_t*)0x7fff001fed2c = t1695;
    *(uint8_t*)0x7fff001fed2b = t1696;
    *(uint8_t*)0x7fff001fed2a = t1697;
    *(uint8_t*)0x7fff001fed29 = t1698;
    *(uint64_t*)0x7fff001fed28 = v15932;

    // 0x1424206be: and ebx, edx
    *(bytes<0>*)<sym> = t1699;

    // 0x1424206c0: and esi, edx
    *(bytes<0>*)<sym> = t1700;

    // 0x1424206c4: and eax, 1
    *(bytes<0>*)<sym> = t1701;

    // 0x1424206c7: add eax, eax
    *(bytes<0>*)<sym> = t1702;

    // 0x1424206c9: neg eax
    *(bytes<0>*)<sym> = t1703;

    // 0x1424206cb: add eax, ecx
    *(bytes<0>*)<sym> = t1704;

    // 0x1424206cd: inc eax
    *(bytes<0>*)<sym> = t1705;

    // 0x1424206cf: lea r12d, [rcx + 1]
    *(bytes<0>*)<sym> = t1706;

    // 0x1424206d6: and r9d, edx
    *(bytes<0>*)<sym> = t1707;

    // 0x1424206d9: and r12d, edx
    *(bytes<0>*)<sym> = t1708;

    // 0x1424206dc: and eax, edx
    *(bytes<0>*)<sym> = t1709;

    // 0x1424206e1: shr ecx, 0xb
    *(bytes<0>*)<sym> = t1710;

    // 0x1424206e7: and r13d, edx
    *(bytes<0>*)<sym> = t1711;

    // 0x1424206ea: add ecx, r14d
    *(bytes<0>*)<sym> = t1712;

    // 0x1424206f0: cmp bx, si
    *(bytes<0>*)<sym> = t1713;

    // 0x1424206fa: cmp r9w, si
    *(bytes<0>*)<sym> = t1714;

    // 0x142420702: add ecx, r10d
    *(bytes<0>*)<sym> = t1715;

    // 0x142420708: and r9d, edx
    *(bytes<0>*)<sym> = t1716;

    // 0x14242070b: sub ecx, edi
    *(bytes<0>*)<sym> = t1717;

    // 0x14242070d: sub ecx, r14d
    *(bytes<0>*)<sym> = t1718;

    // 0x142420712: and esi, edx
    *(bytes<0>*)<sym> = t1719;

    // 0x142420714: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = t1720;
    *(uint8_t*)0x7fff001fed52 = t1721;
    *(uint8_t*)0x7fff001fed51 = t1722;
    *(uint32_t*)0x7fff001fed50 = v16234;

    // 0x14242071c: test r12d, r12d
    *(bytes<0>*)<sym> = v16116;

    // 0x142420722: add ecx, ebx
    *(bytes<0>*)<sym> = t1723;

    // 0x142420727: and r11d, edx
    *(bytes<0>*)<sym> = t1724;

    // 0x14242072a: cmp r12w, ax
    *(bytes<0>*)<sym> = t1725;

    // 0x142420732: mov r12d, ecx
    *(bytes<0>*)<sym> = t1726;

    // 0x142420735: shl ecx, 0xb
    *(bytes<0>*)<sym> = t1727;

    // 0x142420738: or ecx, eax
    *(bytes<0>*)<sym> = t1728;

    // 0x142420741: shr eax, 5
    *(bytes<0>*)<sym> = t1729;

    // 0x142420744: and eax, 1
    *(bytes<0>*)<sym> = t1730;

    // 0x14242074b: lea r8d, [rax + r15*2]
    *(bytes<0>*)<sym> = t1731;

    // 0x142420758: shr esi, 0x15
    *(bytes<0>*)<sym> = t1732;

    // 0x14242075b: and esi, r8d
    *(bytes<0>*)<sym> = t1733;

    // 0x14242075e: and r12d, edx
    *(bytes<0>*)<sym> = t1734;

    // 0x142420764: shr r8d, 0x16
    *(bytes<0>*)<sym> = t1735;

    // 0x14242076a: cmp r13w, r9w
    *(bytes<0>*)<sym> = t1736;

    // 0x142420778: add edx, r10d
    *(bytes<0>*)<sym> = t1737;

    // 0x14242077e: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1738;

    // 0x142420788: and r13d, r10d
    *(bytes<0>*)<sym> = t1739;

    // 0x14242078b: or r13d, eax
    *(bytes<0>*)<sym> = t1740;

    // 0x142420790: test r11d, r11d
    *(bytes<0>*)<sym> = v16276;

    // 0x142420796: and edx, ebx
    *(bytes<0>*)<sym> = t1741;

    // 0x14242079a: cmp word ptr [rbp - 0xe0], r9w
    *(bytes<0>*)<sym> = t1742;

    // 0x1424207a5: add edi, r14d
    *(bytes<0>*)<sym> = t1743;

    // 0x1424207a8: neg edi
    *(bytes<0>*)<sym> = t1744;

    // 0x1424207ac: test edi, 0x7ff
    *(bytes<0>*)<sym> = t1745;

    // 0x1424207b5: and ebx, r14d
    *(bytes<0>*)<sym> = t1746;

    // 0x1424207b8: or ebx, eax
    *(bytes<0>*)<sym> = t1747;

    // 0x1424207ba: cmp r11w, r12w
    *(bytes<0>*)<sym> = t1748;

    // 0x1424207c1: add r8d, r15d
    *(bytes<0>*)<sym> = t1749;

    // 0x1424207c4: add r8d, r13d
    *(bytes<0>*)<sym> = t1750;

    // 0x1424207c7: add r8d, edx
    *(bytes<0>*)<sym> = t1751;

    // 0x1424207ca: sub r8d, ebx
    *(bytes<0>*)<sym> = t1752;

    // 0x1424207cd: shl r8d, 0x16
    *(bytes<0>*)<sym> = t1753;

    // 0x1424207d6: and ecx, eax
    *(bytes<0>*)<sym> = t1754;

    // 0x1424207d8: or ecx, r8d
    *(bytes<0>*)<sym> = t1755;

    // 0x1424207e2: and eax, edx
    *(bytes<0>*)<sym> = t1756;

    // 0x1424207e4: shr ecx, 0x10
    *(bytes<0>*)<sym> = t1757;

    // 0x1424207e7: imul ecx, ecx, 0x512f0000
    *(bytes<0>*)<sym> = t1758;

    // 0x1424207ed: imul edi, eax, 0x2baf512f
    *(bytes<0>*)<sym> = t1759;

    // 0x1424207f3: add edi, ecx
    *(bytes<0>*)<sym> = t1760;

    // 0x1424207fc: and ecx, esi
    *(bytes<0>*)<sym> = t1761;

    // 0x142420803: add eax, edi
    *(bytes<0>*)<sym> = t1762;

    // 0x142420808: and r10d, esi
    *(bytes<0>*)<sym> = t1763;

    // 0x14242080e: shr r15d, 0xb
    *(bytes<0>*)<sym> = t1764;

    // 0x142420815: and edx, esi
    *(bytes<0>*)<sym> = t1765;

    // 0x14242081c: cmp r10w, cx
    *(bytes<0>*)<sym> = t1766;

    // 0x14242082b: lea esi, [r15 + r13]
    *(bytes<0>*)<sym> = t1767;

    // 0x14242082f: and esi, ebx
    *(bytes<0>*)<sym> = t1768;

    // 0x14242083a: shr r8d, 1
    *(bytes<0>*)<sym> = t1769;

    // 0x142420840: and ebx, eax
    *(bytes<0>*)<sym> = t1770;

    // 0x142420842: add ebx, ebx
    *(bytes<0>*)<sym> = t1771;

    // 0x142420846: sub ecx, ebx
    *(bytes<0>*)<sym> = t1772;

    // 0x142420848: shr edi, 0x16
    *(bytes<0>*)<sym> = t1773;

    // 0x14242084b: cmp si, dx
    *(bytes<0>*)<sym> = t1774;

    // 0x142420857: lea ebx, [rdi + rdx]
    *(bytes<0>*)<sym> = t1775;

    // 0x14242085c: shl ebx, 0xa
    *(bytes<0>*)<sym> = t1776;

    // 0x14242085f: or ebx, r8d
    *(bytes<0>*)<sym> = t1777;

    // 0x142420862: add ecx, ebx
    *(bytes<0>*)<sym> = t1778;

    // 0x142420864: add ebx, eax
    *(bytes<0>*)<sym> = t1779;

    // 0x14242086b: and edx, eax
    *(bytes<0>*)<sym> = t1780;

    // 0x14242086d: and ebx, r9d
    *(bytes<0>*)<sym> = t1781;

    // 0x142420873: cmp r10w, bx
    *(bytes<0>*)<sym> = t1782;

    // 0x142420895: shr eax, 1
    *(bytes<0>*)<sym> = t1783;

    // 0x1424208a5: and r11d, r8d
    *(bytes<0>*)<sym> = t1784;

    // 0x1424208a8: add eax, r15d
    *(bytes<0>*)<sym> = t1785;

    // 0x1424208ab: add eax, r8d
    *(bytes<0>*)<sym> = t1786;

    // 0x1424208ae: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t1787;

    // 0x1424208b8: and r8d, r14d
    *(bytes<0>*)<sym> = t1788;

    // 0x1424208be: cmp si, r8w
    *(bytes<0>*)<sym> = t1789;

    // 0x1424208d8: or r13d, r11d
    *(bytes<0>*)<sym> = t1790;

    // 0x1424208db: add r13d, edi
    *(bytes<0>*)<sym> = t1791;

    // 0x1424208e4: add r11d, ecx
    *(bytes<0>*)<sym> = t1792;

    // 0x1424208ea: and edi, r14d
    *(bytes<0>*)<sym> = t1793;

    // 0x1424208ef: cmp di, bx
    *(bytes<0>*)<sym> = t1794;

    // 0x1424208f6: shr r10d, 0xa
    *(bytes<0>*)<sym> = t1795;

    // 0x1424208fa: lea r9d, [r10 + r15*2]
    *(bytes<0>*)<sym> = t1796;

    // 0x1424208fe: add r9d, 0x80e
    *(bytes<0>*)<sym> = t1797;

    // 0x142420905: and r9d, edx
    *(bytes<0>*)<sym> = t1798;

    // 0x142420908: lea edx, [r9 + rsi]
    *(bytes<0>*)<sym> = t1799;

    // 0x14242090c: neg edx
    *(bytes<0>*)<sym> = t1800;

    // 0x142420910: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1801;

    // 0x142420919: sub eax, r9d
    *(bytes<0>*)<sym> = t1802;

    // 0x14242091c: and ebx, esi
    *(bytes<0>*)<sym> = t1803;

    // 0x14242091e: sub eax, esi
    *(bytes<0>*)<sym> = t1804;

    // 0x142420928: add r10d, edx
    *(bytes<0>*)<sym> = t1805;

    // 0x14242092b: and r10d, r14d
    *(bytes<0>*)<sym> = t1806;

    // 0x142420930: cmp r10w, r8w
    *(bytes<0>*)<sym> = t1807;

    // 0x142420945: add esi, r8d
    *(bytes<0>*)<sym> = t1808;

    // 0x142420948: add esi, 0x6800000
    *(bytes<0>*)<sym> = t1809;

    // 0x14242094e: or edx, ebx
    *(bytes<0>*)<sym> = t1810;

    // 0x142420950: sub r13d, edx
    *(bytes<0>*)<sym> = t1811;

    // 0x142420956: shr ebx, 5
    *(bytes<0>*)<sym> = t1812;

    // 0x142420959: and ebx, 0x1f
    *(bytes<0>*)<sym> = t1813;

    // 0x14242095f: shl r8d, 8
    *(bytes<0>*)<sym> = t1814;

    // 0x142420963: lea edx, [r11*8]
    *(bytes<0>*)<sym> = t1815;

    // 0x14242096b: movzx edx, dl
    *(bytes<0>*)<sym> = t1816;
    *(bytes<0>*)<sym> = t1817;

    // 0x14242096e: or edx, r8d
    *(bytes<0>*)<sym> = t1818;

    // 0x142420971: shl ebx, 9
    *(bytes<0>*)<sym> = t1819;

    // 0x142420977: and r8d, 0x1f
    *(bytes<0>*)<sym> = t1820;

    // 0x14242097b: shl r8d, 4
    *(bytes<0>*)<sym> = t1821;

    // 0x14242097f: or r8d, ebx
    *(bytes<0>*)<sym> = t1822;

    // 0x142420982: add edx, r13d
    *(bytes<0>*)<sym> = t1823;

    // 0x142420985: add r13d, r13d
    *(bytes<0>*)<sym> = t1824;

    // 0x14242098d: add r13d, ebx
    *(bytes<0>*)<sym> = t1825;

    // 0x142420990: and r13d, r8d
    *(bytes<0>*)<sym> = t1826;

    // 0x142420993: sub edx, r13d
    *(bytes<0>*)<sym> = t1827;

    // 0x14242099f: add r8d, r9d
    *(bytes<0>*)<sym> = t1828;

    // 0x1424209a2: shr r8d, 5
    *(bytes<0>*)<sym> = t1829;

    // 0x1424209a6: and r8d, 0x1f
    *(bytes<0>*)<sym> = t1830;

    // 0x1424209aa: and r11d, r8d
    *(bytes<0>*)<sym> = t1831;

    // 0x1424209ad: add ecx, r8d
    *(bytes<0>*)<sym> = t1832;

    // 0x1424209b0: add ecx, 0x97
    *(bytes<0>*)<sym> = t1833;

    // 0x1424209b6: add r11d, r11d
    *(bytes<0>*)<sym> = t1834;

    // 0x1424209bb: sub ecx, r11d
    *(bytes<0>*)<sym> = t1835;

    // 0x1424209c4: and ebx, r8d
    *(bytes<0>*)<sym> = t1836;

    // 0x1424209c7: and ecx, r8d
    *(bytes<0>*)<sym> = t1837;

    // 0x1424209ca: cmp bx, di
    *(bytes<0>*)<sym> = t1838;

    // 0x1424209d1: mov edi, eax
    *(bytes<0>*)<sym> = t1839;

    // 0x1424209d3: and edi, r8d
    *(bytes<0>*)<sym> = t1840;

    // 0x1424209d6: cmp bx, cx
    *(bytes<0>*)<sym> = t1841;

    // 0x1424209e4: mov dword ptr [r8 + r12], esi
    *(uint8_t*)0x7fff001fecc3 = t1842;
    *(uint8_t*)0x7fff001fecc2 = t1843;
    *(uint8_t*)0x7fff001fecc1 = t1844;
    *(uint32_t*)0x7fff001fecc0 = v17178;

    // 0x1424209e8: mov esi, eax
    *(bytes<0>*)<sym> = t1845;

    // 0x1424209ea: shl eax, 0xb
    *(bytes<0>*)<sym> = t1846;

    // 0x1424209ed: or eax, ecx
    *(bytes<0>*)<sym> = t1847;

    // 0x1424209ef: and esi, r14d
    *(bytes<0>*)<sym> = t1848;

    // 0x1424209f2: cmp di, r10w
    *(bytes<0>*)<sym> = t1849;

    // 0x142420a09: mov qword ptr [r8 + r12], rcx
    *(uint64_t*)0x7fff001fecc0 = v17515;

    // 0x142420a0d: cmp di, si
    *(bytes<0>*)<sym> = t1850;

    // 0x142420a14: shl edx, 0x16
    *(bytes<0>*)<sym> = t1851;

    // 0x142420a1c: and eax, ecx
    *(bytes<0>*)<sym> = t1852;

    // 0x142420a1e: or eax, edx
    *(bytes<0>*)<sym> = t1853;

    // 0x142420a28: and ecx, r13d
    *(bytes<0>*)<sym> = t1854;

    // 0x142420a2b: shr eax, 0x10
    *(bytes<0>*)<sym> = t1855;

    // 0x142420a2e: imul eax, eax, 0x4e370000
    *(bytes<0>*)<sym> = t1856;

    // 0x142420a34: imul r9d, ecx, 0x4f1d4e37
    *(bytes<0>*)<sym> = t1857;

    // 0x142420a3b: add r9d, eax
    *(bytes<0>*)<sym> = t1858;

    // 0x142420a41: shr ecx, 0x16
    *(bytes<0>*)<sym> = t1859;

    // 0x142420a47: shr edx, 0xb
    *(bytes<0>*)<sym> = t1860;

    // 0x142420a4f: add r9d, edi
    *(bytes<0>*)<sym> = t1861;

    // 0x142420a52: and r13d, r9d
    *(bytes<0>*)<sym> = t1862;

    // 0x142420a58: and eax, r14d
    *(bytes<0>*)<sym> = t1863;

    // 0x142420a5d: cmp eax, edi
    *(bytes<0>*)<sym> = t1864;

    // 0x142420a63: add edx, esi
    *(bytes<0>*)<sym> = t1865;

    // 0x142420a6a: lea r15d, [rdx + rax]
    *(bytes<0>*)<sym> = t1866;

    // 0x142420a71: and edi, r14d
    *(bytes<0>*)<sym> = t1867;

    // 0x142420a76: cmp edi, eax
    *(bytes<0>*)<sym> = t1868;

    // 0x142420a7e: test edx, 0x7ff
    *(bytes<0>*)<sym> = t1869;

    // 0x142420a88: and r8d, esi
    *(bytes<0>*)<sym> = t1870;

    // 0x142420a8b: or r8d, ebx
    *(bytes<0>*)<sym> = t1871;

    // 0x142420a93: add ecx, eax
    *(bytes<0>*)<sym> = t1872;

    // 0x142420a95: add ecx, r8d
    *(bytes<0>*)<sym> = t1873;

    // 0x142420a9b: and edx, 0x10
    *(bytes<0>*)<sym> = t1874;

    // 0x142420a9e: shr r13d, 4
    *(bytes<0>*)<sym> = t1875;

    // 0x142420aa5: and esi, 0x3e
    *(bytes<0>*)<sym> = t1876;

    // 0x142420aa8: shr edx, 4
    *(bytes<0>*)<sym> = t1877;

    // 0x142420aab: or edx, esi
    *(bytes<0>*)<sym> = t1878;

    // 0x142420ab0: shl esi, 7
    *(bytes<0>*)<sym> = t1879;

    // 0x142420ab3: and r13d, 0x40
    *(bytes<0>*)<sym> = t1880;

    // 0x142420ab7: or r13d, esi
    *(bytes<0>*)<sym> = t1881;

    // 0x142420aba: and dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t1882;
    *(uint8_t*)0x7fff001fee2a = t1883;
    *(uint8_t*)0x7fff001fee29 = t1884;
    *(uint32_t*)0x7fff001fee28 = t1885;

    // 0x142420abe: or r13d, edx
    *(bytes<0>*)<sym> = t1886;

    // 0x142420ac6: and r13d, eax
    *(bytes<0>*)<sym> = t1887;

    // 0x142420ac9: shl edx, 9
    *(bytes<0>*)<sym> = t1888;

    // 0x142420acc: and r9d, 0xf
    *(bytes<0>*)<sym> = t1889;

    // 0x142420ad0: shl r9d, 5
    *(bytes<0>*)<sym> = t1890;

    // 0x142420ad4: or r9d, edx
    *(bytes<0>*)<sym> = t1891;

    // 0x142420ad9: shr esi, 5
    *(bytes<0>*)<sym> = t1892;

    // 0x142420af0: mov ebx, r8d
    *(bytes<0>*)<sym> = t1893;

    // 0x142420afa: lea esi, [r8 + r12]
    *(bytes<0>*)<sym> = t1894;

    // 0x142420b0a: mov r8d, r12d
    *(bytes<0>*)<sym> = t1895;

    // 0x142420b14: shr r11d, 6
    *(bytes<0>*)<sym> = t1896;

    // 0x142420b1b: and edx, 0x1f
    *(bytes<0>*)<sym> = t1897;

    // 0x142420b1e: or r9d, edx
    *(bytes<0>*)<sym> = t1898;

    // 0x142420b24: and r8d, r14d
    *(bytes<0>*)<sym> = t1899;

    // 0x142420b2e: mov r14d, r12d
    *(bytes<0>*)<sym> = t1895;

    // 0x142420b3b: cmp r10b, bl
    *(bytes<0>*)<sym> = t1900;

    // 0x142420b45: cmp r10b, sil
    *(bytes<0>*)<sym> = t1901;

    // 0x142420b91: and r12d, esi
    *(bytes<0>*)<sym> = t1902;

    // 0x142420b94: shr edi, 5
    *(bytes<0>*)<sym> = t1903;

    // 0x142420b97: shl ecx, 6
    *(bytes<0>*)<sym> = t1904;

    // 0x142420b9a: or ecx, edi
    *(bytes<0>*)<sym> = t1905;

    // 0x142420b9e: lea esi, [rcx + r12]
    *(bytes<0>*)<sym> = t1906;

    // 0x142420ba2: and ecx, r12d
    *(bytes<0>*)<sym> = t1907;

    // 0x142420ba5: add ecx, ecx
    *(bytes<0>*)<sym> = t1908;

    // 0x142420ba9: sub esi, ecx
    *(bytes<0>*)<sym> = t1909;

    // 0x142420bb3: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v18228;

    // 0x142420bbf: and edi, eax
    *(bytes<0>*)<sym> = t1910;

    // 0x142420bc1: and ebx, eax
    *(bytes<0>*)<sym> = t1911;

    // 0x142420bc3: and esi, eax
    *(bytes<0>*)<sym> = t1912;

    // 0x142420bcb: cmp bx, di
    *(bytes<0>*)<sym> = t1913;

    // 0x142420bd3: mov ecx, r9d
    *(bytes<0>*)<sym> = t1914;

    // 0x142420bd6: and ecx, r10d
    *(bytes<0>*)<sym> = t1915;

    // 0x142420bd9: cmp bx, si
    *(bytes<0>*)<sym> = t1916;

    // 0x142420be1: and r10d, r9d
    *(bytes<0>*)<sym> = t1917;

    // 0x142420be4: shl r9d, 0xb
    *(bytes<0>*)<sym> = t1918;

    // 0x142420be8: or r9d, esi
    *(bytes<0>*)<sym> = t1919;

    // 0x142420bed: cmp dx, r8w
    *(bytes<0>*)<sym> = t1920;

    // 0x142420bf8: shr edx, 2
    *(bytes<0>*)<sym> = t1921;

    // 0x142420bfb: shr r15d, 3
    *(bytes<0>*)<sym> = t1922;

    // 0x142420bff: and r15d, 3
    *(bytes<0>*)<sym> = t1923;

    // 0x142420c05: cmp word ptr [rbp - 8], r13w
    *(bytes<0>*)<sym> = t1924;

    // 0x142420c0e: add edi, r15d
    *(bytes<0>*)<sym> = t1925;

    // 0x142420c11: shl edi, 8
    *(bytes<0>*)<sym> = t1926;

    // 0x142420c14: or edi, edx
    *(bytes<0>*)<sym> = t1927;

    // 0x142420c16: cmp cx, r8w
    *(bytes<0>*)<sym> = t1928;

    // 0x142420c21: mov edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1604;

    // 0x142420c28: cmp cx, r10w
    *(bytes<0>*)<sym> = t1929;

    // 0x142420c30: shl edi, 0x16
    *(bytes<0>*)<sym> = t1930;

    // 0x142420c38: and r9d, eax
    *(bytes<0>*)<sym> = t1931;

    // 0x142420c3b: or r9d, edi
    *(bytes<0>*)<sym> = t1932;

    // 0x142420c3e: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = t1933;
    *(uint8_t*)0x7fff001fedfa = t1934;
    *(uint8_t*)0x7fff001fedf9 = t1935;
    *(uint32_t*)0x7fff001fedf8 = v18482;

    // 0x142420cfd: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t1936;
    *(uint8_t*)0x7fff001fed86 = t1937;
    *(uint8_t*)0x7fff001fed85 = t1938;
    *(uint8_t*)0x7fff001fed84 = t1939;
    *(uint8_t*)0x7fff001fed83 = t1940;
    *(uint8_t*)0x7fff001fed82 = t1941;
    *(uint8_t*)0x7fff001fed81 = t1942;
    *(uint64_t*)0x7fff001fed80 = v18688;

    // 0x142420d61: cmp r8, rcx
    *(bytes<0>*)<sym> = t1943;

    // 0x142420d75: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v18815;

    // 0x142420dab: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1944;
    *(uint8_t*)0x7fff001fede6 = t1945;
    *(uint8_t*)0x7fff001fede5 = t1946;
    *(uint8_t*)0x7fff001fede4 = t1947;
    *(uint8_t*)0x7fff001fede3 = t1948;
    *(uint8_t*)0x7fff001fede2 = t1949;
    *(uint8_t*)0x7fff001fede1 = t1950;
    *(uint64_t*)0x7fff001fede0 = v18893;

    // 0x142420e28: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v19038;

    // 0x142420e2f: mov ecx, ebx
    *(bytes<0>*)<sym> = t1951;

    // 0x142420e51: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v19089;

    // 0x142420e71: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19129;

    // 0x142420eb9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v19216;

    // 0x142420f00: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xecce5bf4d1f02c68;

    // 0x142420f07: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v19320;

    // 0x142420f19: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v19339;

    // 0x142420f4f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t1952;
    *(uint8_t*)0x7fff001fecee = t1953;
    *(uint8_t*)0x7fff001feced = t1954;
    *(uint8_t*)0x7fff001fecec = t1955;
    *(uint8_t*)0x7fff001feceb = t1956;
    *(uint8_t*)0x7fff001fecea = t1957;
    *(uint8_t*)0x7fff001fece9 = t1958;
    *(uint64_t*)0x7fff001fece8 = v19413;

    // 0x142420f59: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v19432;

    // 0x142421047: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v19699;

    // 0x14242108f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe55ddd6c0914dce0;

    // 0x142421110: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v19851;

    // 0x14242111e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1959;
    *(uint8_t*)0x7fff001fedae = t1960;
    *(uint8_t*)0x7fff001fedad = t1961;
    *(uint8_t*)0x7fff001fedac = t1962;
    *(uint8_t*)0x7fff001fedab = t1963;
    *(uint8_t*)0x7fff001fedaa = t1964;
    *(uint8_t*)0x7fff001feda9 = t1965;
    *(uint64_t*)0x7fff001feda8 = v19987;

    // 0x142421135: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20014;

    // 0x142421213: shl eax, 0xb
    *(bytes<0>*)<sym> = t1966;

    // 0x142421216: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1967;

    // 0x14242121e: and eax, edx
    *(bytes<0>*)<sym> = t1968;

    // 0x142421224: shl edx, 0x16
    *(bytes<0>*)<sym> = t1969;

    // 0x142421227: or eax, edx
    *(bytes<0>*)<sym> = t1970;

    // 0x142421234: and eax, r11d
    *(bytes<0>*)<sym> = t1971;

    // 0x14242124c: and eax, r8d
    *(bytes<0>*)<sym> = t1972;

    // 0x142421273: test rax, rax
    *(bytes<0>*)<sym> = v20339;

    // 0x14242127f: cmp rdx, rax
    *(bytes<0>*)<sym> = t1973;

    // 0x14242129b: cmp r10, r11
    *(bytes<0>*)<sym> = t1974;

    // 0x14242129e: adc r13d, 0
    *(bytes<0>*)<sym> = t1975;

    // 0x1424212ad: mov dword ptr [rax + rsi], r11d
    *(uint8_t*)0x7fff001fecc3 = t1933;
    *(uint8_t*)0x7fff001fecc2 = t1934;
    *(uint8_t*)0x7fff001fecc1 = t1935;
    *(uint32_t*)0x7fff001fecc0 = v18482;

    // 0x1424212b1: cmp r10, r8
    *(bytes<0>*)<sym> = t1976;

    // 0x1424212c2: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t1977;
    *(uint8_t*)0x7fff001fee46 = t1978;
    *(uint8_t*)0x7fff001fee45 = t1979;
    *(uint8_t*)0x7fff001fee44 = t1980;
    *(uint8_t*)0x7fff001fee43 = t1981;
    *(uint8_t*)0x7fff001fee42 = t1982;
    *(uint8_t*)0x7fff001fee41 = t1983;
    *(uint64_t*)0x7fff001fee40 = v20434;

    // 0x1424212c5: mov qword ptr [r11 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v20110;

    // 0x1424212c9: mov qword ptr [r11 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x5e;
    *(uint8_t*)0x7fff001feeee = 0x56;
    *(uint8_t*)0x7fff001feeed = 0xb;
    *(uint8_t*)0x7fff001feeec = 0x2d;
    *(uint8_t*)0x7fff001feeeb = 0x9;
    *(uint8_t*)0x7fff001feeea = 0xc7;
    *(uint8_t*)0x7fff001feee9 = 0xb0;
    *(uint64_t*)0x7fff001feee8 = v20130;

    // 0x1424212d0: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20150;

    // 0x1424212d7: sbb r13d, ecx
    *(bytes<0>*)<sym> = t1984;

    // 0x1424212da: mov qword ptr [r11 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t1985;
    *(uint8_t*)0x7fff001fef46 = t1986;
    *(uint8_t*)0x7fff001fef45 = t1987;
    *(uint8_t*)0x7fff001fef44 = t1988;
    *(uint8_t*)0x7fff001fef43 = t1989;
    *(uint8_t*)0x7fff001fef42 = t1990;
    *(uint8_t*)0x7fff001fef41 = t1991;
    *(uint64_t*)0x7fff001fef40 = v20197;

    // 0x14242132d: mov qword ptr [r11 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20572;

    // 0x1424213c9: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1992;
    *(uint8_t*)0x7fff001fef96 = t1993;
    *(uint8_t*)0x7fff001fef95 = t1994;
    *(uint8_t*)0x7fff001fef94 = t1995;
    *(uint8_t*)0x7fff001fef93 = t1996;
    *(uint8_t*)0x7fff001fef92 = t1997;
    *(uint8_t*)0x7fff001fef91 = t1998;
    *(uint64_t*)0x7fff001fef90 = v20731;

    // 0x1424214aa: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1999;
    *(uint8_t*)0x7fff001fefde = t2000;
    *(uint8_t*)0x7fff001fefdd = t2001;
    *(uint8_t*)0x7fff001fefdc = t2002;
    *(uint8_t*)0x7fff001fefdb = t2003;
    *(uint8_t*)0x7fff001fefda = t2004;
    *(uint8_t*)0x7fff001fefd9 = t2005;
    *(uint64_t*)0x7fff001fefd8 = v20972;

    // 0x14231e787: push rbp
    *(uint8_t*)0x7fff001fee37 = t2006;
    *(uint8_t*)0x7fff001fee36 = t2007;
    *(uint8_t*)0x7fff001fee35 = t2008;
    *(uint8_t*)0x7fff001fee34 = t2009;
    *(uint8_t*)0x7fff001fee33 = t2010;
    *(uint8_t*)0x7fff001fee32 = t2011;
    *(uint8_t*)0x7fff001fee31 = t2012;
    *(uint64_t*)0x7fff001fee30 = v21169;

    // 0x14231e79a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x5e;
    *(uint8_t*)0x7fff001fee0e = 0x56;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x2d;
    *(uint8_t*)0x7fff001fee0b = 0x9;
    *(uint8_t*)0x7fff001fee0a = 0xc7;
    *(uint8_t*)0x7fff001fee09 = 0xb0;
    *(uint64_t*)0x7fff001fee08 = v21196;

    // 0x14231e7ca: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x78;

    // 0x14231e7f0: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231e826: cmp rdx, rcx
    *(bytes<0>*)<sym> = t2013;

    // 0x14231e82d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21375;

    // 0x14231e83d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t2014;

    // 0x14231e840: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t2015;
    *(uint8_t*)0x7fff001fedfe = t2016;
    *(uint8_t*)0x7fff001fedfd = t2017;
    *(uint8_t*)0x7fff001fedfc = t2018;
    *(uint8_t*)0x7fff001fedfb = t2019;
    *(uint8_t*)0x7fff001fedfa = t2020;
    *(uint8_t*)0x7fff001fedf9 = t2021;
    *(uint64_t*)0x7fff001fedf8 = v21356;

    // 0x14231e87d: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t2022;
    *(uint8_t*)0x7fff001fecc6 = t2023;
    *(uint8_t*)0x7fff001fecc5 = t2024;
    *(uint8_t*)0x7fff001fecc4 = t2025;
    *(uint8_t*)0x7fff001fecc3 = t2026;
    *(uint8_t*)0x7fff001fecc2 = t2027;
    *(uint8_t*)0x7fff001fecc1 = t2028;
    *(uint64_t*)0x7fff001fecc0 = v21457;

    // 0x14231e889: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t2029;
    *(uint8_t*)0x7fff001fedbe = t2030;
    *(uint8_t*)0x7fff001fedbd = t2031;
    *(uint8_t*)0x7fff001fedbc = t2032;
    *(uint8_t*)0x7fff001fedbb = t2033;
    *(uint8_t*)0x7fff001fedba = t2034;
    *(uint8_t*)0x7fff001fedb9 = t2035;
    *(uint64_t*)0x7fff001fedb8 = v21470;

    // 0x14231e892: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t2036;
    *(uint8_t*)0x7fff001feda6 = t2037;
    *(uint8_t*)0x7fff001feda5 = t2038;
    *(uint8_t*)0x7fff001feda4 = t2039;
    *(uint8_t*)0x7fff001feda3 = t2040;
    *(uint8_t*)0x7fff001feda2 = t2041;
    *(uint8_t*)0x7fff001feda1 = t2042;
    *(uint64_t*)0x7fff001feda0 = v21483;

    // 0x14231e89e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v21496;

    // 0x14231e8a7: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t2043;
    *(uint8_t*)0x7fff001fecd6 = t2044;
    *(uint8_t*)0x7fff001fecd5 = t2045;
    *(uint8_t*)0x7fff001fecd4 = t2046;
    *(uint8_t*)0x7fff001fecd3 = t2047;
    *(uint8_t*)0x7fff001fecd2 = t2048;
    *(uint8_t*)0x7fff001fecd1 = t2049;
    *(uint64_t*)0x7fff001fecd0 = v21509;

    // 0x14231e8b6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t2050;
    *(uint8_t*)0x7fff001fed26 = t2051;
    *(uint8_t*)0x7fff001fed25 = t2052;
    *(uint8_t*)0x7fff001fed24 = t2053;
    *(uint8_t*)0x7fff001fed23 = t2054;
    *(uint8_t*)0x7fff001fed22 = t2055;
    *(uint8_t*)0x7fff001fed21 = t2056;
    *(uint64_t*)0x7fff001fed20 = v21522;

    // 0x14231e8c5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v21535;

    // 0x14231e8d4: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v21548;

    // 0x14231e8e3: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v21561;

    // 0x14231e8f2: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = t2057;
    *(uint8_t*)0x7fff001fec06 = t2058;
    *(uint8_t*)0x7fff001fec05 = t2059;
    *(uint8_t*)0x7fff001fec04 = t2060;
    *(uint8_t*)0x7fff001fec03 = t2061;
    *(uint8_t*)0x7fff001fec02 = t2062;
    *(uint8_t*)0x7fff001fec01 = t2063;
    *(uint64_t*)0x7fff001fec00 = v21574;

    // 0x14231e901: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21587;

    // 0x14231e910: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = t2064;
    *(uint8_t*)0x7fff001febf6 = t2065;
    *(uint8_t*)0x7fff001febf5 = t2066;
    *(uint8_t*)0x7fff001febf4 = t2067;
    *(uint8_t*)0x7fff001febf3 = t2068;
    *(uint8_t*)0x7fff001febf2 = t2069;
    *(uint8_t*)0x7fff001febf1 = t2070;
    *(uint64_t*)0x7fff001febf0 = v21600;

    // 0x14231e91f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t2071;
    *(uint8_t*)0x7fff001fed1e = t2072;
    *(uint8_t*)0x7fff001fed1d = t2073;
    *(uint8_t*)0x7fff001fed1c = t2074;
    *(uint8_t*)0x7fff001fed1b = t2075;
    *(uint8_t*)0x7fff001fed1a = t2076;
    *(uint8_t*)0x7fff001fed19 = t2077;
    *(uint64_t*)0x7fff001fed18 = v21613;

    // 0x14231e92e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t2078;
    *(uint8_t*)0x7fff001fed16 = t2079;
    *(uint8_t*)0x7fff001fed15 = t2080;
    *(uint8_t*)0x7fff001fed14 = t2081;
    *(uint8_t*)0x7fff001fed13 = t2082;
    *(uint8_t*)0x7fff001fed12 = t2083;
    *(uint8_t*)0x7fff001fed11 = t2084;
    *(uint64_t*)0x7fff001fed10 = v21626;

    // 0x14231e93d: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v21639;

    // 0x14231e94c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t2085;
    *(uint8_t*)0x7fff001fecce = t2086;
    *(uint8_t*)0x7fff001feccd = t2087;
    *(uint8_t*)0x7fff001feccc = t2088;
    *(uint8_t*)0x7fff001feccb = t2089;
    *(uint8_t*)0x7fff001fecca = t2090;
    *(uint8_t*)0x7fff001fecc9 = t2091;
    *(uint64_t*)0x7fff001fecc8 = v21652;

    // 0x14231e95b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t2092;
    *(uint8_t*)0x7fff001fece6 = t2093;
    *(uint8_t*)0x7fff001fece5 = t2094;
    *(uint8_t*)0x7fff001fece4 = t2095;
    *(uint8_t*)0x7fff001fece3 = t2096;
    *(uint8_t*)0x7fff001fece2 = t2097;
    *(uint8_t*)0x7fff001fece1 = t2098;
    *(uint64_t*)0x7fff001fece0 = v21665;

    // 0x14231e96a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t2099;
    *(uint8_t*)0x7fff001fecde = t2100;
    *(uint8_t*)0x7fff001fecdd = t2101;
    *(uint8_t*)0x7fff001fecdc = t2102;
    *(uint8_t*)0x7fff001fecdb = t2103;
    *(uint8_t*)0x7fff001fecda = t2104;
    *(uint8_t*)0x7fff001fecd9 = t2105;
    *(uint64_t*)0x7fff001fecd8 = v21678;

    // 0x14231e971: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff07f = t2106;
    *(uint8_t*)0x7fff001ff07e = t2107;
    *(uint8_t*)0x7fff001ff07d = t2108;
    *(uint8_t*)0x7fff001ff07c = t2109;
    *(uint8_t*)0x7fff001ff07b = t2110;
    *(uint8_t*)0x7fff001ff07a = t2111;
    *(uint8_t*)0x7fff001ff079 = t2112;
    *(uint64_t*)0x7fff001ff078 = v21429;

    // 0x14231e983: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14231e998: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x14231e9ce: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x98;

    // 0x14231e9e2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231ea09: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v21925;

    // 0x14231ea23: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14231ea38: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x14231ea5f: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v22052;

    // 0x14231ea73: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xa8;

    // 0x14231ea88: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231eab7: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xb0;

    // 0x14231eabd: mov dword ptr [rbp - 0x60], r15d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint32_t*)0x7fff001fedd0 = 0x1ff000;

    // 0x14231ead3: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231ead8: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint32_t*)0x7fff001fedd8 = 0x3fff80;

    // 0x14231eae6: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v22262;

    // 0x14231eb19: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v22316;

    // 0x14231eb35: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14231eb4a: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x14231eb70: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22172;

    // 0x14231eb7e: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v22331;

    // 0x14231eb8c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x14231eb92: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x3f;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v21265;

    // 0x14231eba7: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231ebad: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21321;

    // 0x14231ebb9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22561;

    // 0x14231ec1d: cmp r10, rdx
    *(bytes<0>*)<sym> = t2113;

    // 0x14231ec24: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22671;

    // 0x14231ec4d: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14231ec63: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x14231ec91: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xfd;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xaf;
    *(uint64_t*)0x7fff001fedb0 = v22831;

    // 0x14231ecbd: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22874;

    // 0x14231ecd1: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22714;

    // 0x14231ece9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22929;

    // 0x14231ed04: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22976;

    // 0x14231ed2b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23033;

    // 0x14231ed4f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23082;

    // 0x14231ed58: cmp rsi, rdx
    *(bytes<0>*)<sym> = v22962;

    // 0x14231ed5e: cmp rdi, rdx
    *(bytes<0>*)<sym> = v23082;

    // 0x14231ed64: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v23125;

    // 0x14231ede5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x163d846c057166e6;

    // 0x14231edee: mov dword ptr [rbp - 0x134], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x14231ee04: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23213;

    // 0x14231ee2a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xdb;
    *(uint8_t*)0x7fff001fee16 = 0x35;
    *(uint8_t*)0x7fff001fee15 = 0x20;
    *(uint8_t*)0x7fff001fee14 = 0x5;
    *(uint8_t*)0x7fff001fee13 = 0xd7;
    *(uint8_t*)0x7fff001fee12 = 0x2b;
    *(uint8_t*)0x7fff001fee11 = 0xea;
    *(uint64_t*)0x7fff001fee10 = v23273;

    // 0x14231ee3a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8572bf12f931d7f2;

    // 0x14231ee43: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14231ee8a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe38c6feaf35da907;

    // 0x14231ee90: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v23497;

    // 0x14231eeb0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23536;

    // 0x14231eed4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa1;
    *(uint8_t*)0x7fff001fee26 = 0xaa;
    *(uint8_t*)0x7fff001fee25 = 0x74;
    *(uint8_t*)0x7fff001fee24 = 0xd1;
    *(uint8_t*)0x7fff001fee23 = 0xf6;
    *(uint8_t*)0x7fff001fee22 = 0x58;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v23577;

    // 0x14231eee8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t2114;
    *(uint8_t*)0x7fff001fed4e = t2115;
    *(uint8_t*)0x7fff001fed4d = t2116;
    *(uint8_t*)0x7fff001fed4c = t2117;
    *(uint8_t*)0x7fff001fed4b = t2118;
    *(uint8_t*)0x7fff001fed4a = t2119;
    *(uint8_t*)0x7fff001fed49 = t2120;
    *(uint64_t*)0x7fff001fed48 = v23606;

    // 0x14231ef1b: mov ebx, edx
    *(bytes<0>*)<sym> = t2121;

    // 0x14231ef1d: shr ebx, 0x13
    *(bytes<0>*)<sym> = t2122;

    // 0x14231ef25: mov eax, edx
    *(bytes<0>*)<sym> = t2121;

    // 0x14231ef27: and eax, esi
    *(bytes<0>*)<sym> = t2123;

    // 0x14231ef29: lea ecx, [rdx + 0x78001]
    *(bytes<0>*)<sym> = t2124;

    // 0x14231ef2f: and ecx, esi
    *(bytes<0>*)<sym> = t2125;

    // 0x14231ef31: cmp ecx, eax
    *(bytes<0>*)<sym> = t2126;

    // 0x14231ef37: dec ebx
    *(bytes<0>*)<sym> = t2127;

    // 0x14231ef39: shr ebx, 0xc
    *(bytes<0>*)<sym> = t2128;

    // 0x14231ef3c: and ebx, 1
    *(bytes<0>*)<sym> = t2129;

    // 0x14231ef3f: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v21159;

    // 0x14231ef46: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t2130;
    *(uint8_t*)0x7fff001fecee = t2131;
    *(uint8_t*)0x7fff001feced = t2132;
    *(uint8_t*)0x7fff001fecec = t2133;
    *(uint8_t*)0x7fff001feceb = t2134;
    *(uint8_t*)0x7fff001fecea = t2135;
    *(uint8_t*)0x7fff001fece9 = t2136;
    *(uint64_t*)0x7fff001fece8 = v23653;

    // 0x14231ef4d: mov r12d, edx
    *(bytes<0>*)<sym> = t2121;

    // 0x14231ef50: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t2137;

    // 0x14231ef5a: mov edx, edx
    *(bytes<0>*)<sym> = t2121;

    // 0x14231f04d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v24057;

    // 0x14231f073: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0x55;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0x2e;
    *(uint8_t*)0x7fff001fed73 = 0x9;
    *(uint8_t*)0x7fff001fed72 = 0xa7;
    *(uint8_t*)0x7fff001fed71 = 0xc2;
    *(uint64_t*)0x7fff001fed70 = v24101;

    // 0x14231f08c: movzx eax, cl
    *(bytes<0>*)<sym> = t2138;
    *(bytes<0>*)<sym> = t2139;

    // 0x14231f08f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t2140;
    *(uint8_t*)0x7fff001fed3e = t2141;
    *(uint8_t*)0x7fff001fed3d = t2142;
    *(uint8_t*)0x7fff001fed3c = t2143;
    *(uint8_t*)0x7fff001fed3b = t2144;
    *(uint8_t*)0x7fff001fed3a = t2145;
    *(uint8_t*)0x7fff001fed39 = t2146;
    *(uint64_t*)0x7fff001fed38 = v24147;

    // 0x14231f0a9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t2147;
    *(uint8_t*)0x7fff001fed7e = t2148;
    *(uint8_t*)0x7fff001fed7d = t2149;
    *(uint8_t*)0x7fff001fed7c = t2150;
    *(uint8_t*)0x7fff001fed7b = t2151;
    *(uint8_t*)0x7fff001fed7a = t2152;
    *(uint8_t*)0x7fff001fed79 = t2153;
    *(uint64_t*)0x7fff001fed78 = v24174;

    // 0x14231f0b0: mov eax, dword ptr [rsi + rdx]
    *(bytes<0>*)<sym> = t2154;

    // 0x14231f0b5: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t2155;

    // 0x14231f0bd: shr edi, cl
    *(bytes<0>*)<sym> = t2156;

    // 0x14231f0bf: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = t2157;
    *(uint8_t*)0x7fff001fec3e = t2158;
    *(uint8_t*)0x7fff001fec3d = t2159;
    *(uint8_t*)0x7fff001fec3c = t2160;
    *(uint8_t*)0x7fff001fec3b = t2161;
    *(uint8_t*)0x7fff001fec3a = t2162;
    *(uint8_t*)0x7fff001fec39 = t2163;
    *(uint64_t*)0x7fff001fec38 = v24212;

    // 0x14231f0c8: and ecx, eax
    *(bytes<0>*)<sym> = t2164;

    // 0x14231f0ca: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t2165;

    // 0x14231f0cd: mov dword ptr [rbp - 0x12c], edx
    *(uint8_t*)0x7fff001fed07 = t2166;
    *(uint8_t*)0x7fff001fed06 = t2167;
    *(uint8_t*)0x7fff001fed05 = t2168;
    *(uint8_t*)0x7fff001fed04 = t2169;
    *(uint32_t*)0x7fff001fed04 = v24240;

    // 0x14231f0d6: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t2170;
    *(uint8_t*)0x7fff001fec46 = t2171;
    *(uint8_t*)0x7fff001fec45 = t2172;
    *(uint8_t*)0x7fff001fec44 = t2173;
    *(uint8_t*)0x7fff001fec43 = t1940;
    *(uint8_t*)0x7fff001fec42 = t1941;
    *(uint8_t*)0x7fff001fec41 = t1942;
    *(uint64_t*)0x7fff001fec40 = v24190;

    // 0x14231f0dd: lea eax, [rcx + rcx]
    *(bytes<0>*)<sym> = t2174;

    // 0x14231f0e3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t2175;
    *(uint8_t*)0x7fff001fed4e = t2176;
    *(uint8_t*)0x7fff001fed4d = t2177;
    *(uint8_t*)0x7fff001fed4c = t2178;
    *(uint8_t*)0x7fff001fed4b = t2179;
    *(uint8_t*)0x7fff001fed4a = t2180;
    *(uint8_t*)0x7fff001fed49 = t2181;
    *(uint64_t*)0x7fff001fed48 = v24233;

    // 0x14231f0ec: sub ecx, eax
    *(bytes<0>*)<sym> = t2182;

    // 0x14231f0f1: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t2183;
    *(uint8_t*)0x7fff001fec4e = t2184;
    *(uint8_t*)0x7fff001fec4d = t2185;
    *(uint8_t*)0x7fff001fec4c = t2186;
    *(uint8_t*)0x7fff001fec4b = t2187;
    *(uint8_t*)0x7fff001fec4a = t2188;
    *(uint8_t*)0x7fff001fec49 = t2189;
    *(uint64_t*)0x7fff001fec48 = v24282;

    // 0x14231f0ff: and ecx, eax
    *(bytes<0>*)<sym> = t2190;

    // 0x14231f101: and edx, eax
    *(bytes<0>*)<sym> = t2191;

    // 0x14231f109: shr esi, 0x13
    *(bytes<0>*)<sym> = t2192;

    // 0x14231f10e: shr eax, 0x13
    *(bytes<0>*)<sym> = t2193;

    // 0x14231f114: shr edi, 0x12
    *(bytes<0>*)<sym> = t2194;

    // 0x14231f11a: and ebx, r12d
    *(bytes<0>*)<sym> = t2195;

    // 0x14231f11d: cmp edx, ebx
    *(bytes<0>*)<sym> = t2196;

    // 0x14231f123: cmp edx, ecx
    *(bytes<0>*)<sym> = t2197;

    // 0x14231f128: sub eax, edi
    *(bytes<0>*)<sym> = t2198;

    // 0x14231f12c: shl eax, 0x13
    *(bytes<0>*)<sym> = t2199;

    // 0x14231f12f: or eax, ebx
    *(bytes<0>*)<sym> = t2200;

    // 0x14231f137: and edx, r14d
    *(bytes<0>*)<sym> = t2201;

    // 0x14231f141: and eax, esi
    *(bytes<0>*)<sym> = t2202;

    // 0x14231f143: shr edx, 3
    *(bytes<0>*)<sym> = t2203;

    // 0x14231f146: imul edx, edx, 0x12f
    *(bytes<0>*)<sym> = t2204;

    // 0x14231f14c: imul edi, eax, 0xae
    *(bytes<0>*)<sym> = t2205;

    // 0x14231f152: add edi, edx
    *(bytes<0>*)<sym> = t2206;

    // 0x14231f15a: and ecx, r13d
    *(bytes<0>*)<sym> = t2207;

    // 0x14231f15d: shr ecx, 0xb
    *(bytes<0>*)<sym> = t2208;

    // 0x14231f160: imul edx, ecx, 0x5ea
    *(bytes<0>*)<sym> = t2209;

    // 0x14231f166: add edi, edx
    *(bytes<0>*)<sym> = t2210;

    // 0x14231f168: imul edx, ecx, 0x12f
    *(bytes<0>*)<sym> = t2211;

    // 0x14231f170: shr edx, 0xb
    *(bytes<0>*)<sym> = t2212;

    // 0x14231f173: add edx, edi
    *(bytes<0>*)<sym> = t2213;

    // 0x14231f175: imul ecx, eax, 0x5ea
    *(bytes<0>*)<sym> = t2214;

    // 0x14231f17d: shr ecx, 0xb
    *(bytes<0>*)<sym> = t2215;

    // 0x14231f180: add ecx, edx
    *(bytes<0>*)<sym> = t2216;

    // 0x14231f182: imul r8d, eax, 0x12f
    *(bytes<0>*)<sym> = t2217;

    // 0x14231f189: shl edi, 0xb
    *(bytes<0>*)<sym> = t2218;

    // 0x14231f18c: add edi, r8d
    *(bytes<0>*)<sym> = t2219;

    // 0x14231f18f: shl esi, 0xb
    *(bytes<0>*)<sym> = t2220;

    // 0x14231f192: add esi, edi
    *(bytes<0>*)<sym> = t2221;

    // 0x14231f19a: and edi, r11d
    *(bytes<0>*)<sym> = t2222;

    // 0x14231f19f: and ebx, r11d
    *(bytes<0>*)<sym> = t2223;

    // 0x14231f1a8: add esi, r9d
    *(bytes<0>*)<sym> = t2224;

    // 0x14231f1ae: and r10d, r12d
    *(bytes<0>*)<sym> = t2225;

    // 0x14231f1b4: shr edx, 0xc
    *(bytes<0>*)<sym> = t2226;

    // 0x14231f1ba: shr r12d, 0x13
    *(bytes<0>*)<sym> = t2227;

    // 0x14231f1c0: cmp r8d, edi
    *(bytes<0>*)<sym> = t2228;

    // 0x14231f1c6: cmp ebx, edi
    *(bytes<0>*)<sym> = t2229;

    // 0x14231f1c8: adc eax, ecx
    *(bytes<0>*)<sym> = t2230;

    // 0x14231f1ca: cmp r10d, r9d
    *(bytes<0>*)<sym> = t2231;

    // 0x14231f1d2: lea r12d, [r12 + rax*8]
    *(bytes<0>*)<sym> = t2232;

    // 0x14231f1dc: lea edi, [r12 + r15]
    *(bytes<0>*)<sym> = t2233;

    // 0x14231f1e2: shl edi, 7
    *(bytes<0>*)<sym> = t2234;

    // 0x14231f1e5: or edi, edx
    *(bytes<0>*)<sym> = t2235;

    // 0x14231f1e9: and eax, esi
    *(bytes<0>*)<sym> = t2236;

    // 0x14231f1ed: add edi, esi
    *(bytes<0>*)<sym> = t2237;

    // 0x14231f1ef: add eax, eax
    *(bytes<0>*)<sym> = t2238;

    // 0x14231f1f3: sub edx, eax
    *(bytes<0>*)<sym> = t2239;

    // 0x14231f1f5: and ecx, 0x1fff
    *(bytes<0>*)<sym> = t2240;

    // 0x14231f1fd: shr ecx, 0xb
    *(bytes<0>*)<sym> = t2241;

    // 0x14231f200: shr r10d, 0x12
    *(bytes<0>*)<sym> = t2242;

    // 0x14231f204: lea r8d, [r10 + r12*2]
    *(bytes<0>*)<sym> = t2243;

    // 0x14231f208: add r8d, 0x3dc8
    *(bytes<0>*)<sym> = t2244;

    // 0x14231f20f: and r8d, ecx
    *(bytes<0>*)<sym> = t2245;

    // 0x14231f217: and ebx, ecx
    *(bytes<0>*)<sym> = t2246;

    // 0x14231f21c: and r10d, ecx
    *(bytes<0>*)<sym> = t2247;

    // 0x14231f227: and ecx, 0x1ff
    *(bytes<0>*)<sym> = t2248;

    // 0x14231f22d: shl ecx, 7
    *(bytes<0>*)<sym> = t2249;

    // 0x14231f232: shl esi, 7
    *(bytes<0>*)<sym> = t2250;

    // 0x14231f235: and esi, 0x10000
    *(bytes<0>*)<sym> = t2251;

    // 0x14231f23b: or esi, ecx
    *(bytes<0>*)<sym> = t2252;

    // 0x14231f23d: shr eax, 0xc
    *(bytes<0>*)<sym> = t2253;

    // 0x14231f240: and edi, r9d
    *(bytes<0>*)<sym> = t2254;

    // 0x14231f243: cmp edi, r10d
    *(bytes<0>*)<sym> = t2255;

    // 0x14231f24b: cmp edi, ebx
    *(bytes<0>*)<sym> = t2256;

    // 0x14231f251: sub eax, r8d
    *(bytes<0>*)<sym> = t2257;

    // 0x14231f254: shr esi, 1
    *(bytes<0>*)<sym> = t2258;

    // 0x14231f256: add esi, eax
    *(bytes<0>*)<sym> = t2259;

    // 0x14231f258: lea eax, [rax*2 + 0x1dc8]
    *(bytes<0>*)<sym> = t2260;

    // 0x14231f25f: and eax, ecx
    *(bytes<0>*)<sym> = t2261;

    // 0x14231f261: sub esi, eax
    *(bytes<0>*)<sym> = t2262;

    // 0x14231f265: add eax, r15d
    *(bytes<0>*)<sym> = t2263;

    // 0x14231f268: shr eax, 8
    *(bytes<0>*)<sym> = t2264;

    // 0x14231f26b: and eax, 0x1f
    *(bytes<0>*)<sym> = t2265;

    // 0x14231f270: and ecx, edx
    *(bytes<0>*)<sym> = t2266;

    // 0x14231f272: add eax, edx
    *(bytes<0>*)<sym> = t2267;

    // 0x14231f274: add ecx, ecx
    *(bytes<0>*)<sym> = t2268;

    // 0x14231f278: sub eax, ecx
    *(bytes<0>*)<sym> = t2269;

    // 0x14231f27a: and edx, r9d
    *(bytes<0>*)<sym> = t2270;

    // 0x14231f27d: cmp edx, r10d
    *(bytes<0>*)<sym> = t2271;

    // 0x14231f285: and eax, r9d
    *(bytes<0>*)<sym> = t2272;

    // 0x14231f288: cmp edx, eax
    *(bytes<0>*)<sym> = t2273;

    // 0x14231f28e: and r14d, esi
    *(bytes<0>*)<sym> = t2274;

    // 0x14231f291: shl esi, 0x13
    *(bytes<0>*)<sym> = t2275;

    // 0x14231f294: or esi, eax
    *(bytes<0>*)<sym> = t2276;

    // 0x14231f296: and r13d, esi
    *(bytes<0>*)<sym> = t2277;

    // 0x14231f29e: and esi, eax
    *(bytes<0>*)<sym> = t2278;

    // 0x14231f2a0: shr r13d, 0xb
    *(bytes<0>*)<sym> = t2279;

    // 0x14231f2a4: imul ecx, r13d, 0x637
    *(bytes<0>*)<sym> = t2280;

    // 0x14231f2ad: shl eax, 0xb
    *(bytes<0>*)<sym> = t2281;

    // 0x14231f2b0: imul edi, esi, 0x3a9
    *(bytes<0>*)<sym> = t2282;

    // 0x14231f2b8: shl edx, 0xb
    *(bytes<0>*)<sym> = t2283;

    // 0x14231f2bb: imul ebx, esi, 0x637
    *(bytes<0>*)<sym> = t2284;

    // 0x14231f2c1: add edx, ebx
    *(bytes<0>*)<sym> = t2285;

    // 0x14231f2c3: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t2286;

    // 0x14231f2c7: lea r15d, [rax + rdx]
    *(bytes<0>*)<sym> = t2287;

    // 0x14231f2cb: add r15d, 0x2cac7
    *(bytes<0>*)<sym> = t2288;

    // 0x14231f2d5: and r12d, r11d
    *(bytes<0>*)<sym> = t2289;

    // 0x14231f2d8: and r11d, r9d
    *(bytes<0>*)<sym> = t2290;

    // 0x14231f2e0: and r9d, edx
    *(bytes<0>*)<sym> = t2291;
```
