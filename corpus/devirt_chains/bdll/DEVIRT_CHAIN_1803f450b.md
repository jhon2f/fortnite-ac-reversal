# Devirtualized pseudocode — chain bdll_1803f450b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f450b` |
| seed | `0xc2534ca327e98b0a` |
| insns_emulated | `4000` |
| expected_insns | `1992` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808580` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1850 |
| raw mem_writes | 5784 |
| stmts after lifting | 7634 |
| constant-only writes before fold | 6002 |
| constant-only writes after fold  | 6002 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 5186 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808582
```

## CSE common sub-expressions

```
    t1 = (v3437 - v2886)
    t2 = (v3455 & v3453)
    t3 = (v3475 >> 0x25)
    t4 = (0x8 + v3435)
    t5 = (v3484 & v3453)
    t6 = zext<?>(v3514)
    t7 = zext<?>(v3530)
    t8 = (v3531 << 0x25)
    t9 = (v3499 - v2886)
   t10 = (v3546 + v3539)
   t11 = (0xc + v3486)
   t12 = (v3596 & v3453)
   t13 = zext<?>(v3613)
   t14 = zext<?>(v3616)
   t15 = (v3617 << 0x25)
   t16 = (v3598 - v2886)
   t17 = (v3632 + v3625)
   t18 = (0x10 + v4037)
   t19 = (v4039 & v4041)
   t20 = zext<?>(v4060)
   t21 = zext<?>(v4063)
   t22 = (v4064 << 0x25)
   t23 = (v4043 - v2886)
   t24 = (v4079 + v4072)
   t25 = (v4097 & v4095)
   t26 = (v4099 >> 0x2)
   t27 = (v4115 & v4113)
   t28 = zext<?>(v4135)
   t29 = zext<?>(v4149)
   t30 = (v4170 * v4168)
   t31 = (v4117 * 0x6aeac709)
   t32 = (v4176 + v4172)
   t33 = zext<?>(v4207)
   t34 = (v4244 >> 0x12)
   t35 = zext<?>(v4277)
   t36 = zext<?>(v4287)
   t37 = zext<?>(v4297)
   t38 = zext<?>(v4305)
   t39 = zext<?>(v4314)
   t40 = zext<?>(v4317)
   t41 = zext<?>(v4325)
   t42 = (v4210 >> 0x13)
   t43 = zext<?>(v4372)
   t44 = concat(extract<63:16>(v4341), (extract<15:0>(v4341) + zext<?>(v4366)))
   t45 = zext<?>(v4383)
   t46 = zext<?>(v4394)
   t47 = zext<?>(v4402)
   t48 = zext<?>(v4405)
   t49 = zext<?>(v4413)
   t50 = concat(extract<63:16>(v4406), (extract<15:0>(v4405) + zext<?>(v4434)))
   t51 = concat(extract<63:16>(v4384), ((extract<15:0>(v4341) + zext<?>(v4366)) + zext<?>(v4450)))
   t52 = zext<?>(v4464)
   t53 = zext<?>(v4473)
   t54 = (0x14 + v4037)
   t55 = (v4481 & v4483)
   t56 = zext<?>(v4500)
   t57 = zext<?>(v4503)
   t58 = (v4504 << 0x25)
   t59 = (v4485 - v4519)
   t60 = (v4521 + v4512)
   t61 = zext<?>(v4755)
   t62 = (0x18 + v4807)
   t63 = (v4809 & v4811)
   t64 = zext<?>(v4830)
   t65 = zext<?>(v4833)
   t66 = (v4834 << 0x25)
   t67 = (v4813 - v4766)
   t68 = (v4849 + v4842)
   t69 = (0x1c + v4807)
   t70 = (v5292 & v5294)
   t71 = zext<?>(v5311)
   t72 = (v5312 << 0x25)
   t73 = (v5296 - v5268)
   t74 = (v5327 + v5320)
   t75 = (v5345 - v5354)
   t76 = (v5364 + v5356)
   t77 = zext<?>(v5423)
   t78 = zext<?>(v5426)
   t79 = zext<?>(v5443)
   t80 = zext<?>(v5446)
   t81 = (v5454 >> 0x1d)
   t82 = concat(0x0, ((v5485 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5493)
   t84 = zext<?>(v5496)
   t85 = (v5499 << 0x1d)
   t86 = (v5447 | v5501)
   t87 = (v5515 >> 0x3a)
   t88 = zext<?>(v5524)
   t89 = concat(extract<63:8>(v5525), ((v5532 == 0) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v5494), ((v5541 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v5485 == 1) ? 0x1 : 0x0) & ((v5541 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v5485 == 1) ? 0x1 : 0x0) & ((v5541 == 1) ? 0x1 : 0x0)) | ((v5532 == 0) ? 0x1 : 0x0)))
   t93 = concat(0x0, (((((v5485 == 1) ? 0x1 : 0x0) & ((v5541 == 1) ? 0x1 : 0x0)) | ((v5532 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5517)))
   t94 = concat(0x0, ((((((v5485 == 1) ? 0x1 : 0x0) & ((v5541 == 1) ? 0x1 : 0x0)) | ((v5532 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5517)) - 0x1))
   t95 = zext<?>(v5575)
   t96 = (v5576 << 0x3a)
   t97 = (v5508 & v5585)
   t98 = (v5587 | v5578)
   t99 = (v5862 - v5636)
  t100 = (v6159 + v5636)
  t101 = (v6203 - v6174)
  t102 = (v6193 + v6205)
  t103 = (v6227 - v6174)
  t104 = (v6827 ^ v6823)
  t105 = (v6829 * v6823)
  t106 = (v6840 >> 0x3c)
  t107 = (v6849 >> 0x20)
  t108 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
  t109 = (v6867 ^ v6865)
  t110 = (v6869 * v6865)
  t111 = (v6880 >> 0x3c)
  t112 = (v6889 >> 0x20)
  t113 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t114 = (v6858 ^ v6836)
  t115 = (v6905 * v6823)
  t116 = (v6898 ^ v6876)
  t117 = (v6916 * v6865)
  t118 = (v6923 ^ v6912)
  t119 = (v6934 ^ v6927)
  t120 = (v6958 ^ v6956)
  t121 = (v6960 * v6956)
  t122 = (v6971 >> 0x3c)
  t123 = (v6980 >> 0x20)
  t124 = (v6982 >> (zext<64>(extract<7:0>(v6973)) & 0x3f))
  t125 = (v6989 ^ v6967)
  t126 = (v6996 * v6956)
  t127 = (v7003 ^ v6912)
  t128 = (v7014 ^ v7007)
  t129 = (v7038 ^ v7036)
  t130 = (v7040 * v7036)
  t131 = (v7051 >> 0x3c)
  t132 = (v7060 >> 0x20)
  t133 = (v7062 >> (zext<64>(extract<7:0>(v7053)) & 0x3f))
  t134 = (v7069 ^ v7047)
  t135 = (v7076 * v7036)
  t136 = (v7083 ^ v6912)
  t137 = (v7094 ^ v7087)
  t138 = (v7167 | v6943)
  t139 = (v7169 | v7103)
  t140 = concat(0x0, ((v7188 == 1) ? 0x1 : 0x0))
  t141 = (v7196 ^ v7194)
  t142 = (v7198 * v7194)
  t143 = (v7209 >> 0x3c)
  t144 = (v7205 >> 0x20)
  t145 = (v7220 >> (zext<64>(extract<7:0>(v7213)) & 0x3f))
  t146 = (v7227 ^ v7211)
  t147 = (v7252 * v7194)
  t148 = (v7259 ^ v6912)
  t149 = (v7281 - v6821)
  t150 = (v7310 + v7302)
  t151 = (v8532 >> 0x9)
  t152 = -(v8601)
  t153 = (v8536 - v8601)
  t154 = zext<?>(v8979)
  t155 = zext<?>(v8982)
  t156 = zext<?>(v8990)
  t157 = zext<?>(v9001)
  t158 = zext<?>(v9009)
  t159 = zext<?>(v9018)
  t160 = zext<?>(v9021)
  t161 = zext<?>(v9030)
  t162 = concat(0x0, (((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v9072)
  t165 = zext<?>(v9075)
  t166 = (v9084 << 0x1d)
  t167 = (v9031 | v9086)
  t168 = zext<?>(v9102)
  t169 = zext<?>(v9110)
  t170 = concat(extract<63:8>(v9076), (((~(v9121) & ~(v9125)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v9129)
  t172 = zext<?>(v9132)
  t173 = concat(extract<63:8>(v9133), ((v9139 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, ((((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0) & ((v9139 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0) & ((v9139 == 1) ? 0x1 : 0x0)) | (((~(v9121) & ~(v9125)) == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0) & ((v9139 == 1) ? 0x1 : 0x0)) | (((~(v9121) & ~(v9125)) == 1) ? 0x1 : 0x0)) - zext<?>(v9159)))
  t177 = concat(0x0, -(((((((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0) & ((v9139 == 1) ? 0x1 : 0x0)) | (((~(v9121) & ~(v9125)) == 1) ? 0x1 : 0x0)) - zext<?>(v9159))))
  t178 = zext<?>(v9182)
  t179 = (v9183 << 0x3a)
  t180 = (v9093 & v8926)
  t181 = (v9201 + v9185)
  t182 = (v9242 - v9252)
  t183 = (v9264 + v9256)
  t184 = (v9278 - v9252)
  t185 = (v9302 + v9294)
  t186 = (v9312 * v8942)
  t187 = (v9318 - v9252)
  t188 = (v9403 | v7016)
  t189 = concat(extract<63:8>(v9252), 0x9e)
  t190 = concat(extract<63:8>(v9252), 0x9f)
  t191 = (v9405 | v6936)
  t192 = concat(extract<63:8>(v9435), ((v9440 == 0) ? 0x1 : 0x0))
  t193 = concat(extract<63:8>(v9435), (((v9440 == 0) ? 0x1 : 0x0) | 0x1))
  t194 = zext<?>(v9461)
  t195 = zext<?>(v9464)
  t196 = (v9634 - v9627)
  t197 = zext<?>(v9683)
  t198 = zext<?>(v9686)
  t199 = (v9694 >> 0x1f)
  t200 = concat(0x0, (((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v9740)
  t202 = zext<?>(v9757)
  t203 = (v9749 << 0x1f)
  t204 = (v9687 | v9765)
  t205 = (v8977 >> 0x3e)
  t206 = concat(0x0, extract<7:0>(v9779))
  t207 = concat(extract<63:8>(v9758), (((~(v9805) & ~(v9809)) == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v9741), ((v9818 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0) & ((v9818 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0) & ((v9818 == 1) ? 0x1 : 0x0)) | (((~(v9805) & ~(v9809)) == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0) & ((v9818 == 1) ? 0x1 : 0x0)) | (((~(v9805) & ~(v9809)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9779)))
  t212 = (v9844 & v9772)
  t213 = zext<?>(v9854)
  t214 = (v9855 << 0x3e)
  t215 = (v9846 | v9857)
  t216 = (v9871 * v9864)
  t217 = (v9864 - v9648)
  t218 = (v9877 - v9666)
  t219 = (v9873 - v9648)
  t220 = (v9897 - v9666)
  t221 = (v10361 * v10363)
  t222 = (v10371 - v10407)
  t223 = (v10365 - v10427)
  t224 = (v10446 - v10427)
  t225 = (v10504 + v10496)
  t226 = (v10831 + v3076)
  t227 = (v10852 + v10825)
  t228 = -(v11060)
  t229 = (v11400 - v11074)
  t230 = -(v11074)
  t231 = zext<?>(v11793)
  t232 = zext<?>(v11996)
  t233 = (v11997 + v11997)
  t234 = (v12012 + v11986)
  t235 = (v12014 - v12004)
  t236 = (v12033 & v12041)
  t237 = (v12068 * v12061)
  t238 = (v12105 * v4117)
  t239 = (v11143 * v4150)
  t240 = (v11184 * v4136)
  t241 = (v12115 + v12111)
  t242 = (v12119 << 0x12)
  t243 = (v12127 + v12107)
  t244 = zext<?>(v12209)
  t245 = (v12210 + v12193)
  t246 = zext<?>(v12240)
  t247 = (v12241 + v12241)
  t248 = (v12220 - v12248)
  t249 = (v11986 & v12268)
  t250 = (v12256 & v12268)
  t251 = (v12258 & v12821)
  t252 = zext<?>(v12840)
  t253 = zext<?>(v12905)
  t254 = zext<?>(v12914)
  t255 = (v12915 << 0x25)
  t256 = (v12923 | v12823)
  t257 = (v12937 * v12930)
  t258 = (v11931 & v12268)
  t259 = concat(0x0, (((~(v12970) & ~(v12974)) == 1) ? 0x1 : 0x0))
  t260 = (v11887 & v12268)
  t261 = concat(0x0, (((~(v12989) & ~(v12993)) == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, (((~(v13008) & ~(v13012)) == 1) ? 0x1 : 0x0))
  t263 = (v12014 & v12268)
  t264 = zext<?>(v13026)
  t265 = zext<?>(v13043)
  t266 = zext<?>(v13179)
  t267 = zext<?>(v13201)
  t268 = (v13202 << 0x25)
  t269 = (v13217 + v13210)
  t270 = (v13274 - v13276)
  t271 = (v13300 - v13292)
  t272 = (v13310 + v13302)
  t273 = (v13292 + v2792)
  t274 = (v13328 + v13320)
  t275 = (v13739 << 0x9)
  t276 = (v13798 | v13575)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2247)
  t334 = extract<55:48>(v2247)
  t335 = extract<47:40>(v2247)
  t336 = extract<39:32>(v2247)
  t337 = extract<31:24>(v2247)
  t338 = extract<23:16>(v2247)
  t339 = extract<15:8>(v2247)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2805)
  t362 = extract<55:48>(v2805)
  t363 = extract<47:40>(v2805)
  t364 = extract<39:32>(v2805)
  t365 = extract<31:24>(v2805)
  t366 = extract<23:16>(v2805)
  t367 = extract<15:8>(v2805)
  t368 = extract<63:56>(v2994)
  t369 = extract<55:48>(v2994)
  t370 = extract<47:40>(v2994)
  t371 = extract<39:32>(v2994)
  t372 = extract<31:24>(v2994)
  t373 = extract<23:16>(v2994)
  t374 = extract<15:8>(v2994)
  t375 = extract<63:56>(v3022)
  t376 = extract<55:48>(v3022)
  t377 = extract<47:40>(v3022)
  t378 = extract<39:32>(v3022)
  t379 = extract<31:24>(v3022)
  t380 = extract<23:16>(v3022)
  t381 = extract<15:8>(v3022)
  t382 = extract<63:56>(v3035)
  t383 = extract<55:48>(v3035)
  t384 = extract<47:40>(v3035)
  t385 = extract<39:32>(v3035)
  t386 = extract<31:24>(v3035)
  t387 = extract<23:16>(v3035)
  t388 = extract<15:8>(v3035)
  t389 = extract<63:56>(v3063)
  t390 = extract<55:48>(v3063)
  t391 = extract<47:40>(v3063)
  t392 = extract<39:32>(v3063)
  t393 = extract<31:24>(v3063)
  t394 = extract<23:16>(v3063)
  t395 = extract<15:8>(v3063)
  t396 = extract<63:56>(v3076)
  t397 = extract<55:48>(v3076)
  t398 = extract<47:40>(v3076)
  t399 = extract<39:32>(v3076)
  t400 = extract<31:24>(v3076)
  t401 = extract<23:16>(v3076)
  t402 = extract<15:8>(v3076)
  t403 = extract<63:56>(v3102)
  t404 = extract<55:48>(v3102)
  t405 = extract<47:40>(v3102)
  t406 = extract<39:32>(v3102)
  t407 = extract<31:24>(v3102)
  t408 = extract<23:16>(v3102)
  t409 = extract<15:8>(v3102)
  t410 = extract<63:56>(v3457)
  t411 = extract<55:48>(v3457)
  t412 = extract<47:40>(v3457)
  t413 = extract<39:32>(v3457)
  t414 = extract<31:24>(v3457)
  t415 = extract<23:16>(v3457)
  t416 = extract<15:8>(v3457)
  t417 = extract<63:56>(v3435)
  t418 = extract<55:48>(v3435)
  t419 = extract<47:40>(v3435)
  t420 = extract<39:32>(v3435)
  t421 = extract<31:24>(v3435)
  t422 = extract<23:16>(v3435)
  t423 = extract<15:8>(v3435)
  t424 = (v3499 - 0x8)
  t425 = extract<31:0>(v3477)
  t426 = extract<63:56>(v3477)
  t427 = extract<55:48>(v3477)
  t428 = extract<47:40>(v3477)
  t429 = extract<39:32>(v3477)
  t430 = extract<31:24>(v3477)
  t431 = extract<23:16>(v3477)
  t432 = extract<15:8>(v3477)
  t433 = (v3514 + zext<?>(v3508))
  t434 = (v3598 - 0xc)
  t435 = extract<31:0>(v3517)
  t436 = (v3613 + zext<?>(v3607))
  t437 = (v4043 - v3457)
  t438 = extract<31:0>(v4058)
  t439 = (v4060 + zext<?>(v4052))
  t440 = extract<63:56>(v4117)
  t441 = extract<55:48>(v4117)
  t442 = extract<47:40>(v4117)
  t443 = extract<39:32>(v4117)
  t444 = extract<31:24>(v4117)
  t445 = extract<23:16>(v4117)
  t446 = extract<15:8>(v4117)
  t447 = extract<31:0>(v4106)
  t448 = extract<63:56>(v4136)
  t449 = extract<55:48>(v4136)
  t450 = extract<47:40>(v4136)
  t451 = extract<39:32>(v4136)
  t452 = extract<31:24>(v4106)
  t453 = extract<23:16>(v4106)
  t454 = extract<15:8>(v4106)
  t455 = (extract<31:0>(v4106) >> 0x12)
  t456 = extract<63:56>(v4150)
  t457 = extract<55:48>(v4150)
  t458 = extract<47:40>(v4150)
  t459 = extract<39:32>(v4150)
  t460 = extract<31:24>(v4149)
  t461 = extract<23:16>(v4149)
  t462 = extract<15:8>(v4149)
  t463 = extract<31:0>(v4180)
  t464 = extract<63:56>(v4180)
  t465 = extract<55:48>(v4180)
  t466 = extract<47:40>(v4180)
  t467 = extract<39:32>(v4180)
  t468 = extract<31:24>(v4180)
  t469 = extract<23:16>(v4180)
  t470 = extract<15:8>(v4180)
  t471 = (v4207 & 0x7ffff)
  t472 = (v4207 & 0x34e85)
  t473 = (v4297 + v4297)
  t474 = extract<31:0>((0x74e85 + v4227))
  t475 = (v4314 & 0x7ffff)
  t476 = -(v4305)
  t477 = extract<31:0>((0x74e85 + (v4227 + v4326)))
  t478 = extract<31:0>(v4375)
  t479 = (v4287 >> 0x12)
  t480 = extract<31:0>((v4395 + (v4384 * 0x2)))
  t481 = (v4402 & 0x23b)
  t482 = (v4372 & 0x7ffff)
  t483 = extract<63:56>(v4414)
  t484 = extract<55:48>(v4414)
  t485 = extract<47:40>(v4414)
  t486 = extract<39:32>(v4414)
  t487 = extract<31:24>(v4413)
  t488 = extract<23:16>(v4413)
  t489 = extract<15:8>(v4413)
  t490 = (v4317 - v4413)
  t491 = (v4317 - v4287)
  t492 = (extract<31:0>(v4456) - extract<31:0>(v4440))
  t493 = (v4464 << 0x13)
  t494 = (v4485 - v3457)
  t495 = (v4500 + zext<?>(v4494))
  t496 = extract<31:0>((0xffffffff88e80000 + (v4474 + v4753)))
  t497 = extract<31:24>((0xffffffff88e80000 + (v4474 + v4753)))
  t498 = extract<23:16>((0xffffffff88e80000 + (v4474 + v4753)))
  t499 = extract<15:8>((0xffffffff88e80000 + (v4474 + v4753)))
  t500 = (v4813 - 0x18)
  t501 = extract<31:0>(v4828)
  t502 = (v4830 + zext<?>(v4822))
  t503 = (v5296 - 0x1c)
  t504 = (extract<31:0>(v4828) + zext<?>(v5305))
  t505 = extract<63:56>(v5402)
  t506 = extract<55:48>(v5402)
  t507 = extract<47:40>(v5402)
  t508 = extract<39:32>(v5402)
  t509 = extract<31:24>(v5402)
  t510 = extract<23:16>(v5402)
  t511 = extract<15:8>(v5402)
  t512 = extract<31:0>(v5400)
  t513 = (v5423 & 0x1fffffff)
  t514 = extract<31:24>(v5426)
  t515 = extract<23:16>(v5426)
  t516 = extract<15:8>(v5426)
  t517 = extract<7:0>(v5426)
  t518 = extract<31:0>((v5400 + v5441))
  t519 = (v5443 & 0x1fffffff)
  t520 = extract<63:56>(v5458)
  t521 = extract<55:48>(v5458)
  t522 = extract<47:40>(v5458)
  t523 = extract<39:32>(v5458)
  t524 = extract<31:24>(v5458)
  t525 = extract<23:16>(v5458)
  t526 = extract<15:8>(v5458)
  t527 = (v5446 - 0x1ffffff8)
  t528 = extract<31:0>((v5491 + v5458))
  t529 = extract<31:0>((v5494 + v5421))
  t530 = ~(v5496)
  t531 = (v5524 & 0x1fffffff)
  t532 = (v5493 & 0x1fffffff)
  t533 = ((((((v5485 == 1) ? 0x1 : 0x0) & ((v5541 == 1) ? 0x1 : 0x0)) | ((v5532 == 0) ? 0x1 : 0x0)) + extract<7:0>(v5517)) - 0x1)
  t534 = zext<?>(v5574)
  t535 = extract<63:56>(v6936)
  t536 = extract<55:48>(v6936)
  t537 = extract<47:40>(v6936)
  t538 = extract<39:32>(v6936)
  t539 = extract<31:24>(v6936)
  t540 = extract<23:16>(v6936)
  t541 = extract<15:8>(v6936)
  t542 = extract<63:56>(v7016)
  t543 = extract<55:48>(v7016)
  t544 = extract<47:40>(v7016)
  t545 = extract<39:32>(v7016)
  t546 = extract<31:24>(v7016)
  t547 = extract<23:16>(v7016)
  t548 = extract<15:8>(v7016)
  t549 = extract<63:56>(v7096)
  t550 = extract<55:48>(v7096)
  t551 = extract<47:40>(v7096)
  t552 = extract<39:32>(v7096)
  t553 = extract<31:24>(v7096)
  t554 = extract<23:16>(v7096)
  t555 = extract<15:8>(v7096)
  t556 = extract<63:56>(v7263)
  t557 = extract<55:48>(v7263)
  t558 = extract<47:40>(v7263)
  t559 = extract<39:32>(v7263)
  t560 = extract<31:24>(v7263)
  t561 = extract<23:16>(v7263)
  t562 = extract<15:8>(v7263)
  t563 = extract<63:56>(v8705)
  t564 = extract<55:48>(v8705)
  t565 = extract<47:40>(v8705)
  t566 = extract<39:32>(v8705)
  t567 = extract<31:24>(v8705)
  t568 = extract<23:16>(v8705)
  t569 = extract<15:8>(v8705)
  t570 = extract<31:0>(v8977)
  t571 = (v8979 | 0x1ff)
  t572 = (0x1ff + extract<31:0>(v8977))
  t573 = (v8990 & 0x1fffffff)
  t574 = -(v8982)
  t575 = extract<31:0>((v8977 + v9010))
  t576 = (v9018 + 0x1ff)
  t577 = (v9021 & 0x1fffffff)
  t578 = (v5426 - v9001)
  t579 = (v9030 - v9001)
  t580 = extract<31:0>(v9053)
  t581 = (v9072 - extract<31:0>(v9070))
  t582 = (extract<31:0>(v9100) & 0x7)
  t583 = (extract<31:0>(v9053) + v9102)
  t584 = (v9075 - v9110)
  t585 = extract<31:0>(v9070)
  t586 = (v9129 + v9102)
  t587 = (v9110 - v9102)
  t588 = -(((((((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0) & ((v9139 == 1) ? 0x1 : 0x0)) | (((~(v9121) & ~(v9125)) == 1) ? 0x1 : 0x0)) - zext<?>(v9159)))
  t589 = zext<?>(v9181)
  t590 = extract<63:56>(v9384)
  t591 = extract<55:48>(v9384)
  t592 = extract<47:40>(v9384)
  t593 = extract<39:32>(v9384)
  t594 = extract<31:24>(v9384)
  t595 = extract<23:16>(v9384)
  t596 = extract<15:8>(v9384)
  t597 = (((v9440 == 0) ? 0x1 : 0x0) | 0x1)
  t598 = zext<?>(v9460)
  t599 = (v9461 & 0x9f)
  t600 = (v9683 & 0x7fffffff)
  t601 = -(v9686)
  t602 = (extract<31:0>(v9696) + extract<31:0>(v9738))
  t603 = (0x7fffffff & v9740)
  t604 = -(v9757)
  t605 = (v9740 & 0x7fffffff)
  t606 = ((((((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0) & ((v9818 == 1) ? 0x1 : 0x0)) | (((~(v9805) & ~(v9809)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9779))
  t607 = zext<?>(v9853)
  t608 = extract<63:56>(v10556)
  t609 = extract<55:48>(v10556)
  t610 = extract<47:40>(v10556)
  t611 = extract<39:32>(v10556)
  t612 = extract<31:24>(v10556)
  t613 = extract<23:16>(v10556)
  t614 = extract<15:8>(v10556)
  t615 = extract<63:56>(v10856)
  t616 = extract<55:48>(v10856)
  t617 = extract<47:40>(v10856)
  t618 = extract<39:32>(v10856)
  t619 = extract<31:24>(v10856)
  t620 = extract<23:16>(v10856)
  t621 = extract<15:8>(v10856)
  t622 = extract<63:56>(v11446)
  t623 = extract<55:48>(v11446)
  t624 = extract<47:40>(v11446)
  t625 = extract<39:32>(v11446)
  t626 = extract<31:24>(v11446)
  t627 = extract<23:16>(v11446)
  t628 = extract<15:8>(v11446)
  t629 = extract<31:0>(v11791)
  t630 = extract<63:56>(v11794)
  t631 = extract<55:48>(v11794)
  t632 = extract<47:40>(v11794)
  t633 = extract<39:32>(v11794)
  t634 = extract<31:24>(v11791)
  t635 = extract<23:16>(v11791)
  t636 = extract<15:8>(v11791)
  t637 = extract<63:56>(v11887)
  t638 = extract<55:48>(v11887)
  t639 = extract<47:40>(v11887)
  t640 = extract<39:32>(v11887)
  t641 = extract<63:56>(v11941)
  t642 = extract<55:48>(v11941)
  t643 = extract<47:40>(v11941)
  t644 = extract<39:32>(v11941)
  t645 = extract<63:56>(v11931)
  t646 = extract<55:48>(v11931)
  t647 = extract<47:40>(v11931)
  t648 = extract<39:32>(v11931)
  t649 = (v11793 & 0xf4d85eb0)
  t650 = extract<63:56>(v12014)
  t651 = extract<55:48>(v12014)
  t652 = extract<47:40>(v12014)
  t653 = extract<39:32>(v12014)
  t654 = extract<31:24>(v12014)
  t655 = extract<23:16>(v12014)
  t656 = extract<15:8>(v12014)
  t657 = extract<31:0>(v12134)
  t658 = (0xf4d85eb0 & extract<31:0>(v12134))
  t659 = extract<63:56>((v11931 & v12268))
  t660 = extract<55:48>((v11931 & v12268))
  t661 = extract<47:40>((v11931 & v12268))
  t662 = extract<39:32>((v11931 & v12268))
  t663 = extract<31:24>((v11931 & v12268))
  t664 = extract<23:16>((v11931 & v12268))
  t665 = extract<15:8>((v11931 & v12268))
  t666 = extract<63:56>((v11887 & v12268))
  t667 = extract<55:48>((v11887 & v12268))
  t668 = extract<47:40>((v11887 & v12268))
  t669 = extract<39:32>((v11887 & v12268))
  t670 = extract<31:24>((v11887 & v12268))
  t671 = extract<23:16>((v11887 & v12268))
  t672 = extract<15:8>((v11887 & v12268))
  t673 = extract<63:56>((v11941 & v12268))
  t674 = extract<55:48>((v11941 & v12268))
  t675 = extract<47:40>((v11941 & v12268))
  t676 = extract<39:32>((v11941 & v12268))
  t677 = extract<31:24>((v11941 & v12268))
  t678 = extract<23:16>((v11941 & v12268))
  t679 = extract<15:8>((v11941 & v12268))
  t680 = (v11941 & v12268)
  t681 = extract<63:56>(v12391)
  t682 = extract<55:48>(v12391)
  t683 = extract<47:40>(v12391)
  t684 = extract<39:32>(v12391)
  t685 = extract<31:24>(v12391)
  t686 = extract<23:16>(v12391)
  t687 = extract<15:8>(v12391)
  t688 = extract<63:56>((v12014 & v12268))
  t689 = extract<55:48>((v12014 & v12268))
  t690 = extract<47:40>((v12014 & v12268))
  t691 = extract<39:32>((v12014 & v12268))
  t692 = extract<31:24>((v12014 & v12268))
  t693 = extract<23:16>((v12014 & v12268))
  t694 = extract<15:8>((v12014 & v12268))
  t695 = extract<63:56>(v12483)
  t696 = extract<55:48>(v12483)
  t697 = extract<47:40>(v12483)
  t698 = extract<39:32>(v12483)
  t699 = extract<31:24>(v12483)
  t700 = extract<23:16>(v12483)
  t701 = extract<15:8>(v12483)
  t702 = (v12830 - v12823)
  t703 = zext<?>(v12834)
  t704 = (v12830 - v12791)
  t705 = zext<?>(v12899)
  t706 = (v12905 - v12840)
  t707 = -(v12966)
  t708 = ((v11941 & v12268) - v12985)
  t709 = (v13004 - v12966)
  t710 = (v13016 - v12043)
  t711 = ((extract<31:0>(v13014) + extract<31:0>(v12995)) + zext<?>(v13020))
  t712 = (v12985 - v11794)
  t713 = zext<?>(v13037)
  t714 = (v13016 - v13004)
  t715 = extract<63:56>(v13075)
  t716 = extract<55:48>(v13075)
  t717 = extract<47:40>(v13075)
  t718 = extract<39:32>(v13075)
  t719 = extract<31:24>(v13075)
  t720 = extract<23:16>(v13075)
  t721 = extract<15:8>(v13075)
  t722 = extract<63:56>(v13088)
  t723 = extract<55:48>(v13088)
  t724 = extract<47:40>(v13088)
  t725 = extract<39:32>(v13088)
  t726 = extract<31:24>(v13088)
  t727 = extract<23:16>(v13088)
  t728 = extract<15:8>(v13088)
  t729 = extract<63:56>(v13140)
  t730 = extract<55:48>(v13140)
  t731 = extract<47:40>(v13140)
  t732 = extract<39:32>(v13140)
  t733 = extract<31:24>(v13140)
  t734 = extract<23:16>(v13140)
  t735 = extract<15:8>(v13140)
  t736 = extract<63:56>(v13153)
  t737 = extract<55:48>(v13153)
  t738 = extract<47:40>(v13153)
  t739 = extract<39:32>(v13153)
  t740 = extract<31:24>(v13153)
  t741 = extract<23:16>(v13153)
  t742 = extract<15:8>(v13153)
  t743 = ((v13043 + extract<31:0>(v12976)) + zext<?>(v13054))
  t744 = extract<63:56>(v13188)
  t745 = extract<55:48>(v13188)
  t746 = extract<47:40>(v13188)
  t747 = extract<39:32>(v13188)
  t748 = extract<31:24>(v13188)
  t749 = extract<23:16>(v13188)
  t750 = extract<15:8>(v13188)
  t751 = (v13179 - v13026)
  t752 = extract<63:56>(v13342)
  t753 = extract<55:48>(v13342)
  t754 = extract<47:40>(v13342)
  t755 = extract<39:32>(v13342)
  t756 = extract<31:24>(v13342)
  t757 = extract<23:16>(v13342)
  t758 = extract<15:8>(v13342)
  t759 = extract<63:56>(v13591)
  t760 = extract<55:48>(v13591)
  t761 = extract<47:40>(v13591)
  t762 = extract<39:32>(v13591)
  t763 = extract<31:24>(v13591)
  t764 = extract<23:16>(v13591)
  t765 = extract<15:8>(v13591)
  t766 = extract<63:56>(v13595)
  t767 = extract<55:48>(v13595)
  t768 = extract<47:40>(v13595)
  t769 = extract<39:32>(v13595)
  t770 = extract<31:24>(v13595)
  t771 = extract<23:16>(v13595)
  t772 = extract<15:8>(v13595)
  t773 = extract<63:56>(v13615)
  t774 = extract<55:48>(v13615)
  t775 = extract<47:40>(v13615)
  t776 = extract<39:32>(v13615)
  t777 = extract<31:24>(v13615)
  t778 = extract<23:16>(v13615)
  t779 = extract<15:8>(v13615)
  t780 = extract<63:56>(v13611)
  t781 = extract<55:48>(v13611)
  t782 = extract<47:40>(v13611)
  t783 = extract<39:32>(v13611)
  t784 = extract<31:24>(v13611)
  t785 = extract<23:16>(v13611)
  t786 = extract<15:8>(v13611)
  t787 = extract<63:56>(v13569)
  t788 = extract<55:48>(v13569)
  t789 = extract<47:40>(v13569)
  t790 = extract<39:32>(v13569)
  t791 = extract<31:24>(v13569)
  t792 = extract<23:16>(v13569)
  t793 = extract<15:8>(v13569)
  t794 = extract<63:56>(v13603)
  t795 = extract<55:48>(v13603)
  t796 = extract<47:40>(v13603)
  t797 = extract<39:32>(v13603)
  t798 = extract<31:24>(v13603)
  t799 = extract<23:16>(v13603)
  t800 = extract<15:8>(v13603)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013e291: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810f438f: mov rbp, rsp
    rbp = v2770;

    // 0x1810f4399: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810f43a4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810f43ad: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1810f43b9: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1810f4400: mov rcx, r9
    rcx = v2886;

    // 0x1810f4424: add rax, rdx
    rax = v2931;

    // 0x1810f444f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1810f445e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810f446a: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1810f4476: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1810f4491: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810f4499: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1810f44a8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1810f44c6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1810f44d5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1810f4559: mov r10, rdi
    r10 = v3229;

    // 0x1810f4579: mov r11, rdi
    r11 = v3258;

    // 0x1810f4599: mov rbx, rdi
    rbx = v3287;

    // 0x1810f45cd: mov rdi, r8
    rdi = v2831;

    // 0x1810f460c: mov rcx, rsi
    rcx = v3061;

    // 0x1810f460f: mov r15, rsi
    r15 = v3061;

    // 0x1810f4612: sub r15, r9
    r15 = t1;

    // 0x1810f4619: mov rsi, rdx
    rsi = v3007;

    // 0x1810f4626: mov r8, rcx
    r8 = v3435;

    // 0x1810f4629: and r8, rdx
    r8 = t2;

    // 0x1810f4630: mov r10, rcx
    r10 = v3435;

    // 0x1810f4633: shr r10, 0x25
    r10 = t3;

    // 0x1810f4637: lea r8, [rcx + 8]
    r8 = t4;

    // 0x1810f463b: mov rbx, rcx
    rbx = v3435;

    // 0x1810f4642: and r8, rdx
    r8 = t5;

    // 0x1810f4649: mov ecx, r10d
    rcx = t6;

    // 0x1810f464c: mov r11, r10
    r11 = v3477;

    // 0x1810f4653: adc ecx, 0
    rcx = t7;

    // 0x1810f4656: shl rcx, 0x25
    rcx = t8;

    // 0x1810f465a: sub r8, r9
    r8 = t9;

    // 0x1810f465d: add r8, rcx
    r8 = t10;

    // 0x1810f4664: mov r10, rsi
    r10 = v3451;

    // 0x1810f467c: lea rdi, [rbx + 0xc]
    rdi = t11;

    // 0x1810f4680: and rdi, rdx
    rdi = t12;

    // 0x1810f4687: mov esi, r11d
    rsi = t13;

    // 0x1810f468a: adc esi, 0
    rsi = t14;

    // 0x1810f468d: shl rsi, 0x25
    rsi = t15;

    // 0x1810f4691: sub rdi, r9
    rdi = t16;

    // 0x1810f4694: add rdi, rsi
    rdi = t17;

    // 0x1810f46a7: mov r13, rcx
    r13 = v3648;

    // 0x1810f4709: mov rax, qword ptr [rbp - 0x80]
    rax = v3386;

    // 0x1810f4715: mov rax, qword ptr [rbp - 0xa0]
    rax = v3401;

    // 0x1810f4727: mov rax, qword ptr [rbp - 0x30]
    rax = v3416;

    // 0x1810f4746: mov rax, qword ptr [rbp - 0x10]
    rax = v3359;

    // 0x1810f4793: mov r11, qword ptr [rbp - 0x28]
    r11 = v3435;

    // 0x1810f4797: lea r14, [r11 + 0x10]
    r14 = t18;

    // 0x1810f47a5: and r14, rax
    r14 = t19;

    // 0x1810f47ac: mov r12, qword ptr [rbp - 0x68]
    r12 = v3477;

    // 0x1810f47b0: mov eax, r12d
    rax = t20;

    // 0x1810f47b3: adc eax, 0
    rax = t21;

    // 0x1810f47b6: shl rax, 0x25
    rax = t22;

    // 0x1810f47ba: sub r14, r9
    r14 = t23;

    // 0x1810f47bd: add r14, rax
    r14 = t24;

    // 0x1810f47ca: mov rcx, r11
    rcx = v4037;

    // 0x1810f47cd: and rcx, rax
    rcx = t25;

    // 0x1810f47d0: shr rcx, 2
    rcx = t26;

    // 0x1810f47d9: mov rdx, rcx
    rdx = v4106;

    // 0x1810f47dc: and rdx, rax
    rdx = t27;

    // 0x1810f47e6: mov eax, ecx
    rax = t28;

    // 0x1810f47ef: shr ecx, 0x12
    rcx = t29;

    // 0x1810f4803: mov rax, rcx
    rax = v4150;

    // 0x1810f4806: imul rax, rsi
    rax = t30;

    // 0x1810f480a: imul rsi, rdx, 0x6aeac709
    rsi = t31;

    // 0x1810f4811: add rsi, rax
    rsi = t32;

    // 0x1810f4814: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3838;

    // 0x1810f481e: lea eax, [rcx + rsi]
    rax = t33;

    // 0x1810f4821: mov r15, rsi
    r15 = v4180;

    // 0x1810f482b: mov r10, rcx
    r10 = v4188;

    // 0x1810f482e: mov ecx, eax
    rcx = t33;

    // 0x1810f4830: sub eax, edx
    rax = t33;

    // 0x1810f4838: mov rdi, rsi
    rdi = v4180;

    // 0x1810f483b: shr rdi, 0x12
    rdi = t34;

    // 0x1810f4841: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3451;

    // 0x1810f4855: and ecx, r13d
    rcx = t35;

    // 0x1810f4858: mov edx, eax
    rdx = t33;

    // 0x1810f485a: and edx, r13d
    rdx = t36;

    // 0x1810f485d: mov r9d, eax
    r9 = t33;

    // 0x1810f4860: and r9d, 0x34e85
    r9 = t37;

    // 0x1810f4867: add r9d, r9d
    r9 = t38;

    // 0x1810f486a: lea esi, [rax + 0x74e85]
    rsi = t39;

    // 0x1810f4870: and esi, r13d
    rsi = t40;

    // 0x1810f4873: neg r9d
    r9 = t41;

    // 0x1810f487a: shr r15, 0x13
    r15 = t42;

    // 0x1810f4887: lea ecx, [rax + r9 + 0x74e85]
    rcx = t43;

    // 0x1810f488f: adc r15w, r10w
    r15 = t44;

    // 0x1810f4893: sub r15d, edi
    r15 = t45;

    // 0x1810f4896: mov eax, edx
    rax = t36;

    // 0x1810f4898: shr eax, 0x12
    rax = t46;

    // 0x1810f489b: lea eax, [rax + r15*2]
    rax = t47;

    // 0x1810f489f: and eax, 0x23b
    rax = t48;

    // 0x1810f48a4: and ecx, r13d
    rcx = t49;

    // 0x1810f48ad: adc ax, 0
    rax = t50;

    // 0x1810f48b3: adc r15w, 0
    r15 = t51;

    // 0x1810f48b8: sub r15d, eax
    r15 = t52;

    // 0x1810f48bb: shl r15d, 0x13
    r15 = t53;

    // 0x1810f48bf: lea rcx, [r11 + 0x14]
    rcx = t54;

    // 0x1810f48cd: and rcx, rax
    rcx = t55;

    // 0x1810f48d4: mov eax, r12d
    rax = t56;

    // 0x1810f48d7: adc eax, 0
    rax = t57;

    // 0x1810f48da: shl rax, 0x25
    rax = t58;

    // 0x1810f48e5: sub rcx, rdx
    rcx = t59;

    // 0x1810f48e8: add rcx, rax
    rcx = t60;

    // 0x1810f48eb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3868;

    // 0x1810f48f4: mov r11, qword ptr [rbp - 0x158]
    r11 = v3853;

    // 0x1810f4984: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4414;

    // 0x1810f4988: lea edx, [r15 + rdx - 0x77180000]
    rdx = t61;

    // 0x1810f49b1: mov r12, qword ptr [rbp - 0x28]
    r12 = v3435;

    // 0x1810f49b5: lea r8, [r12 + 0x18]
    r8 = t62;

    // 0x1810f49c4: and r8, rax
    r8 = t63;

    // 0x1810f49cb: mov r13, qword ptr [rbp - 0x68]
    r13 = v3477;

    // 0x1810f49cf: mov eax, r13d
    rax = t64;

    // 0x1810f49d2: adc eax, 0
    rax = t65;

    // 0x1810f49d5: shl rax, 0x25
    rax = t66;

    // 0x1810f49d9: sub r8, r15
    r8 = t67;

    // 0x1810f49dc: add r8, rax
    r8 = t68;

    // 0x1810f49f8: mov rcx, rax
    rcx = v4874;

    // 0x1810f4a26: add rsi, rdx
    rsi = v4934;

    // 0x1810f4a29: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3881;

    // 0x1810f4a39: mov r9, rcx
    r9 = v4950;

    // 0x1810f4a46: mov rdi, rsi
    rdi = v4942;

    // 0x1810f4a49: mov r14, rsi
    r14 = v4942;

    // 0x1810f4a5e: mov rdx, r9
    rdx = v4971;

    // 0x1810f4a95: mov rdx, r14
    rdx = v4994;

    // 0x1810f4af0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2831;

    // 0x1810f4af7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x1810f4afe: mov r8, rdx
    r8 = v5238;

    // 0x1810f4b16: lea rcx, [r12 + 0x1c]
    rcx = t69;

    // 0x1810f4b25: and rcx, rdx
    rcx = t70;

    // 0x1810f4b2c: adc r13d, 0
    r13 = t71;

    // 0x1810f4b30: shl r13, 0x25
    r13 = t72;

    // 0x1810f4b34: sub rcx, r8
    rcx = t73;

    // 0x1810f4b37: add rcx, r13
    rcx = t74;

    // 0x1810f4b47: mov r12, r15
    r12 = v5249;

    // 0x1810f4b4a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x1810f4b4e: sub rdx, rdi
    rdx = t75;

    // 0x1810f4b5b: add rsi, rdx
    rsi = t76;

    // 0x1810f4b5e: sub rcx, rax
    rcx = v5335;

    // 0x1810f4b61: add rax, r8
    rax = v5268;

    // 0x1810f4b64: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3451;

    // 0x1810f4b70: mov rdx, rdi
    rdx = v5354;

    // 0x1810f4b73: add rsi, rdi
    rsi = v5354;

    // 0x1810f4b7f: mov eax, edx
    rax = t77;

    // 0x1810f4b81: and eax, edi
    rax = t78;

    // 0x1810f4b8e: lea esi, [rdx + rcx]
    rsi = t79;

    // 0x1810f4b91: and esi, edi
    rsi = t80;

    // 0x1810f4b93: mov r8, rdx
    r8 = v5400;

    // 0x1810f4b96: mov r9, rdx
    r9 = v5400;

    // 0x1810f4b99: shr r8, 0x1d
    r8 = t81;

    // 0x1810f4ba8: setb al
    rax = t82;

    // 0x1810f4bab: lea ecx, [rax + r8]
    rcx = t83;

    // 0x1810f4baf: lea edx, [rcx + rdi]
    rdx = t84;

    // 0x1810f4bb2: mov rdi, rdx
    rdi = v5497;

    // 0x1810f4bb5: shl rdi, 0x1d
    rdi = t85;

    // 0x1810f4bb9: or rsi, rdi
    rsi = t86;

    // 0x1810f4bbc: mov rdi, r9
    rdi = v5456;

    // 0x1810f4bbf: shr rdi, 0x3a
    rdi = t87;

    // 0x1810f4bc3: not edx
    rdx = t88;

    // 0x1810f4bcb: setne dl
    rdx = t89;

    // 0x1810f4bd4: sete cl
    rcx = t90;

    // 0x1810f4bd7: and al, cl
    rax = t91;

    // 0x1810f4bd9: or al, dl
    rax = t92;

    // 0x1810f4bdb: add al, dil
    rax = t93;

    // 0x1810f4bde: dec al
    rax = t94;

    // 0x1810f4be0: movzx eax, al
    rax = t95;

    // 0x1810f4be3: shl rax, 0x3a
    rax = t96;

    // 0x1810f4bf1: and rsi, rcx
    rsi = t97;

    // 0x1810f4bfe: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3143;

    // 0x1810f4c05: mov r8, r11
    r8 = v5596;

    // 0x1810f4c08: xor r8, rdx
    r8 = v5594;

    // 0x1810f4c0f: mov rcx, r8
    rcx = v5607;

    // 0x1810f4c16: mov rdi, r8
    rdi = v5607;

    // 0x1810f4c20: or rsi, rax
    rsi = t98;

    // 0x1810f4c34: mov r8, r11
    r8 = v5596;

    // 0x1810f4c37: xor r8, rdx
    r8 = v5654;

    // 0x1810f4c3e: mov rcx, r8
    rcx = v5665;

    // 0x1810f4c45: mov rax, r8
    rax = v5665;

    // 0x1810f4c70: mov r9, r11
    r9 = v5596;

    // 0x1810f4c73: xor r9, r8
    r9 = v5721;

    // 0x1810f4c7a: mov rcx, r9
    rcx = v5732;

    // 0x1810f4c81: mov rdi, r9
    rdi = v5732;

    // 0x1810f4c9f: mov r9, r11
    r9 = v5596;

    // 0x1810f4ca2: xor r9, r8
    r9 = v5779;

    // 0x1810f4ca9: mov rcx, r9
    rcx = v5790;

    // 0x1810f4cb0: mov r10, r9
    r10 = v5790;

    // 0x1810f4ce8: sub rax, rsi
    rax = t99;

    // 0x1810f4cf1: mov rdx, r11
    rdx = v5596;

    // 0x1810f4cf4: mov rdi, r11
    rdi = v5596;

    // 0x1810f4cfb: mov r11, rdi
    r11 = v5885;

    // 0x1810f4d05: mov rdi, rdx
    rdi = v5881;

    // 0x1810f4d0c: mov r9, rdi
    r9 = v5907;

    // 0x1810f4d2a: mov r10, rdx
    r10 = v5881;

    // 0x1810f4d76: mov rdi, r10
    rdi = v5956;

    // 0x1810f4d92: imul rax, r15
    rax = v5864;

    // 0x1810f4d9a: add rax, rsi
    rax = t100;

    // 0x1810f4db7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2818;

    // 0x1810f4dbb: mov rcx, rsi
    rcx = v6201;

    // 0x1810f4dbe: sub rcx, rax
    rcx = t101;

    // 0x1810f4dc1: add rdx, rcx
    rdx = t102;

    // 0x1810f4dc4: mov r10, qword ptr [rbp - 0x48]
    r10 = v2873;

    // 0x1810f4dd3: sub rcx, rax
    rcx = t103;

    // 0x1810f4dd6: sub rcx, rdx
    rcx = v6229;

    // 0x1810f4dd9: add rdx, rax
    rdx = v6174;

    // 0x1810f4ddc: mov r8, qword ptr [rbp - 0x20]
    r8 = v3451;

    // 0x1810f4e09: mov r14, r12
    r14 = v5352;

    // 0x1810f4e20: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2890;

    // 0x1810f4e2a: sub rcx, rdx
    rcx = v6316;

    // 0x1810f4e2d: mov rdi, rcx
    rdi = v6324;

    // 0x1810f4e40: add rax, rdx
    rax = v6344;

    // 0x1810f4e47: mov r12, r8
    r12 = v6253;

    // 0x1810f4e4a: add rax, rcx
    rax = v6352;

    // 0x1810f4e65: mov rsi, rcx
    rsi = v6376;

    // 0x1810f4e68: mov r11, rcx
    r11 = v6376;

    // 0x1810f4e6b: xor rsi, rax
    rsi = v6378;

    // 0x1810f4e72: mov rcx, rsi
    rcx = v6391;

    // 0x1810f4e79: mov rdx, rsi
    rdx = v6391;

    // 0x1810f4e80: shr rdx, cl
    rdx = v6406;

    // 0x1810f4e94: mov rdi, r11
    rdi = v6382;

    // 0x1810f4e97: xor rdi, rsi
    rdi = v6431;

    // 0x1810f4e9e: mov rcx, rdi
    rcx = v6442;

    // 0x1810f4ea5: mov rax, rdi
    rax = v6442;

    // 0x1810f4ebc: mov r8, r11
    r8 = v6382;

    // 0x1810f4ebf: xor r8, rdi
    r8 = v6478;

    // 0x1810f4ec6: mov rcx, r8
    rcx = v6489;

    // 0x1810f4ecd: mov r9, r8
    r9 = v6489;

    // 0x1810f4f1f: mov rdi, r11
    rdi = v6382;

    // 0x1810f4f22: xor rdi, rsi
    rdi = v6585;

    // 0x1810f4f29: mov rcx, rdi
    rcx = v6607;

    // 0x1810f4f30: mov r9, rdi
    r9 = v6607;

    // 0x1810f4f6b: mov r9, r11
    r9 = v6382;

    // 0x1810f4f6e: xor r9, rsi
    r9 = v6682;

    // 0x1810f4f75: mov rcx, r9
    rcx = v6693;

    // 0x1810f4f7c: mov r11, r9
    r11 = v6693;

    // 0x1810f4fc2: imul r8, rax
    r8 = v6542;

    // 0x1810f4fc9: mov r13, r8
    r13 = v6813;

    // 0x1810f4fd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v3435;

    // 0x1810f4fda: mov rdi, r8
    rdi = v6825;

    // 0x1810f4fdd: xor rdi, rdx
    rdi = t104;

    // 0x1810f4fe0: imul rdi, rdx
    rdi = t105;

    // 0x1810f4fe4: mov rcx, rdi
    rcx = v6836;

    // 0x1810f4fe7: shr rcx, 0x3c
    rcx = t106;

    // 0x1810f4feb: mov rax, rdi
    rax = v6836;

    // 0x1810f4fee: shr rax, 0x20
    rax = t107;

    // 0x1810f4ff2: shr rax, cl
    rax = t108;

    // 0x1810f4fff: mov r9, r8
    r9 = v6825;

    // 0x1810f5002: xor r9, rsi
    r9 = t109;

    // 0x1810f5005: imul r9, rsi
    r9 = t110;

    // 0x1810f5009: mov rcx, r9
    rcx = v6876;

    // 0x1810f500c: shr rcx, 0x3c
    rcx = t111;

    // 0x1810f5010: mov r11, r9
    r11 = v6876;

    // 0x1810f5013: shr r11, 0x20
    r11 = t112;

    // 0x1810f5017: shr r11, cl
    r11 = t113;

    // 0x1810f501a: xor rax, rdi
    rax = t114;

    // 0x1810f501d: imul rax, rdx
    rax = t115;

    // 0x1810f5021: xor r11, r9
    r11 = t116;

    // 0x1810f5024: imul r11, rsi
    r11 = t117;

    // 0x1810f5028: xor r11, rax
    r11 = t118;

    // 0x1810f5035: xor rcx, r11
    rcx = t119;

    // 0x1810f5038: mov r11, rcx
    r11 = v6936;

    // 0x1810f504c: mov rsi, r8
    rsi = v6825;

    // 0x1810f504f: xor rsi, rdx
    rsi = t120;

    // 0x1810f5052: imul rsi, rdx
    rsi = t121;

    // 0x1810f5056: mov rcx, rsi
    rcx = v6967;

    // 0x1810f5059: shr rcx, 0x3c
    rcx = t122;

    // 0x1810f505d: mov rdi, rsi
    rdi = v6967;

    // 0x1810f5060: shr rdi, 0x20
    rdi = t123;

    // 0x1810f5064: shr rdi, cl
    rdi = t124;

    // 0x1810f5067: xor rdi, rsi
    rdi = t125;

    // 0x1810f506a: imul rdi, rdx
    rdi = t126;

    // 0x1810f506e: xor rdi, rax
    rdi = t127;

    // 0x1810f507b: xor rcx, rdi
    rcx = t128;

    // 0x1810f507e: mov r15, rcx
    r15 = v7016;

    // 0x1810f5092: mov rsi, r8
    rsi = v6825;

    // 0x1810f5095: xor rsi, rdx
    rsi = t129;

    // 0x1810f5098: imul rsi, rdx
    rsi = t130;

    // 0x1810f509c: mov rcx, rsi
    rcx = v7047;

    // 0x1810f509f: shr rcx, 0x3c
    rcx = t131;

    // 0x1810f50a3: mov rdi, rsi
    rdi = v7047;

    // 0x1810f50a6: shr rdi, 0x20
    rdi = t132;

    // 0x1810f50aa: shr rdi, cl
    rdi = t133;

    // 0x1810f50ad: xor rdi, rsi
    rdi = t134;

    // 0x1810f50b0: imul rdi, rdx
    rdi = t135;

    // 0x1810f50b4: xor rdi, rax
    rdi = t136;

    // 0x1810f50c1: xor rcx, rdi
    rcx = t137;

    // 0x1810f50c4: mov rsi, rcx
    rsi = v7096;

    // 0x1810f50ce: mov rcx, r14
    rcx = v6290;

    // 0x1810f50db: mov r9, r14
    r9 = v6290;

    // 0x1810f50f6: mov rcx, r15
    rcx = v7023;

    // 0x1810f50f9: or rcx, r11
    rcx = t138;

    // 0x1810f50fe: or rcx, rsi
    rcx = t139;

    // 0x1810f5101: sete dl
    rdx = t140;

    // 0x1810f5104: mov rsi, rdx
    rsi = v7190;

    // 0x1810f5111: mov rdi, r8
    rdi = v6825;

    // 0x1810f5114: xor rdi, rdx
    rdi = t141;

    // 0x1810f5117: imul rdi, rdx
    rdi = t142;

    // 0x1810f511b: mov rcx, rdi
    rcx = v7205;

    // 0x1810f511e: mov r8, rdi
    r8 = v7205;

    // 0x1810f5121: shr rcx, 0x3c
    rcx = t143;

    // 0x1810f5125: shr rdi, 0x20
    rdi = t144;

    // 0x1810f5129: shr rdi, cl
    rdi = t145;

    // 0x1810f5133: xor rdi, r8
    rdi = t146;

    // 0x1810f5136: imul rdi, rdx
    rdi = t147;

    // 0x1810f513a: xor rdi, rax
    rdi = t148;

    // 0x1810f5144: mov rax, rdi
    rax = v7263;

    // 0x1810f514e: sub rax, r13
    rax = t149;

    // 0x1810f5151: sub rax, rbx
    rax = v7294;

    // 0x1810f515e: add r14, rax
    r14 = t150;

    // 0x1810f5165: mov r10, r12
    r10 = v6364;

    // 0x1810f5172: add r15, r13
    r15 = v6821;

    // 0x1810f518d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3048;

    // 0x1810f5191: mov rax, rsi
    rax = v7372;

    // 0x1810f51a1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3128;

    // 0x1810f51a5: mov rcx, rdx
    rcx = v7385;

    // 0x1810f51b2: mov rcx, rdx
    rcx = v7385;

    // 0x1810f51bb: mov r9, rsi
    r9 = v7372;

    // 0x1810f51be: sub r9, rdx
    r9 = v7424;

    // 0x1810f51c1: mov rdi, rsi
    rdi = v7372;

    // 0x1810f51cf: mov rsi, rdx
    rsi = v7385;

    // 0x1810f51f0: or rdi, r9
    rdi = v7474;

    // 0x1810f51fd: mov r11, rdi
    r11 = v7528;

    // 0x1810f5200: xor r11, rax
    r11 = v7535;

    // 0x1810f5207: mov rcx, r11
    rcx = v7546;

    // 0x1810f520e: mov r9, r11
    r9 = v7546;

    // 0x1810f5229: mov r11, rdi
    r11 = v7528;

    // 0x1810f522c: xor r11, rax
    r11 = v7586;

    // 0x1810f5233: mov rcx, r11
    rcx = v7597;

    // 0x1810f523a: mov r12, r11
    r12 = v7597;

    // 0x1810f5271: mov rdx, rdi
    rdx = v7528;

    // 0x1810f5274: xor rdx, rax
    rdx = v7673;

    // 0x1810f527b: mov rcx, rdx
    rcx = v7684;

    // 0x1810f5282: mov r12, rdx
    r12 = v7684;

    // 0x1810f52af: or rax, r11
    rax = v7653;

    // 0x1810f52c0: mov rdx, rdi
    rdx = v7528;

    // 0x1810f52ca: xor rdx, rax
    rdx = v7769;

    // 0x1810f52d1: mov rcx, rdx
    rcx = v7791;

    // 0x1810f52d8: mov r12, rdx
    r12 = v7791;

    // 0x1810f5319: mov rdx, rdi
    rdx = v7528;

    // 0x1810f531c: xor rdx, rax
    rdx = v7884;

    // 0x1810f5323: mov rcx, rdx
    rcx = v7895;

    // 0x1810f532a: mov rdi, rdx
    rdi = v7895;

    // 0x1810f534c: mov rax, rdi
    rax = v7944;

    // 0x1810f5356: sub rax, rbx
    rax = v7964;

    // 0x1810f5359: sub rax, r14
    rax = v7972;

    // 0x1810f535c: sub rax, r13
    rax = v7980;

    // 0x1810f5376: mov r8, qword ptr [rbp - 0x80]
    r8 = v3838;

    // 0x1810f537a: mov r9, r8
    r9 = v8008;

    // 0x1810f537d: xor r9, r11
    r9 = v8006;

    // 0x1810f5384: mov rcx, r9
    rcx = v8019;

    // 0x1810f538b: mov rsi, r9
    rsi = v8019;

    // 0x1810f539f: mov rdx, r8
    rdx = v8008;

    // 0x1810f53a2: xor rdx, rdi
    rdx = v8048;

    // 0x1810f53a9: mov rcx, rdx
    rcx = v8059;

    // 0x1810f53b0: mov rax, rdx
    rax = v8059;

    // 0x1810f53e2: mov rdi, r8
    rdi = v8008;

    // 0x1810f53e5: xor rdi, rax
    rdi = v8126;

    // 0x1810f53ec: mov rcx, rdi
    rcx = v8137;

    // 0x1810f53f3: mov r9, rdi
    r9 = v8137;

    // 0x1810f5434: mov rdx, r8
    rdx = v8008;

    // 0x1810f5437: xor rdx, rax
    rdx = v8224;

    // 0x1810f543e: mov rcx, rdx
    rcx = v8235;

    // 0x1810f5445: mov rdi, rdx
    rdi = v8235;

    // 0x1810f546b: mov r9, rcx
    r9 = v8299;

    // 0x1810f5478: xor r8, rax
    r8 = v8303;

    // 0x1810f547f: mov rcx, r8
    rcx = v8312;

    // 0x1810f5486: mov rdi, r8
    rdi = v8312;

    // 0x1810f54a8: sub rdi, rbx
    rdi = v8368;

    // 0x1810f54ab: sub rdi, r14
    rdi = v8376;

    // 0x1810f54ae: sub rdi, r13
    rdi = v8384;

    // 0x1810f54b1: sub rdi, r12
    rdi = v8392;

    // 0x1810f54c8: add r15, r13
    r15 = v8418;

    // 0x1810f54cb: add r15, r12
    r15 = v8426;

    // 0x1810f54df: mov r11, r9
    r11 = v8343;

    // 0x1810f54e6: add rcx, rax
    rcx = v8444;

    // 0x1810f54fc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2831;

    // 0x1810f5506: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v6259;

    // 0x1810f550d: mov rdi, rdx
    rdi = v8521;

    // 0x1810f5513: mov r15, qword ptr [rbp - 0x60]
    r15 = v2805;

    // 0x1810f5517: mov r9, r15
    r9 = v8532;

    // 0x1810f551a: sub r9, rdi
    r9 = v8534;

    // 0x1810f5527: shr r15, cl
    r15 = t151;

    // 0x1810f552a: mov rax, r14
    rax = v8546;

    // 0x1810f5531: mov rsi, rdi
    rsi = v8525;

    // 0x1810f553b: sub r15, rdi
    r15 = v8553;

    // 0x1810f553e: mov rcx, r15
    rcx = v8579;

    // 0x1810f5541: sub rcx, rax
    rcx = v8587;

    // 0x1810f5544: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8589;

    // 0x1810f5549: add rcx, rax
    rcx = v8597;

    // 0x1810f554c: mov rax, rdx
    rax = v8521;

    // 0x1810f554f: sub rax, rcx
    rax = t152;

    // 0x1810f5552: sub r9, rcx
    r9 = t153;

    // 0x1810f5555: add rdi, rcx
    rdi = v8601;

    // 0x1810f5558: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7234;

    // 0x1810f555c: mov r13, qword ptr [rbp - 0x68]
    r13 = v7135;

    // 0x1810f5560: or rcx, r13
    rcx = v8637;

    // 0x1810f556a: sub rax, rsi
    rax = v8611;

    // 0x1810f5571: add rdi, rax
    rdi = v8627;

    // 0x1810f5574: sub r9, rax
    r9 = v8619;

    // 0x1810f5577: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7355;

    // 0x1810f557b: or rsi, r10
    rsi = v7926;

    // 0x1810f557e: or rsi, r11
    rsi = v8456;

    // 0x1810f5585: add r9, rdi
    r9 = v8669;

    // 0x1810f558f: mov rcx, rdx
    rcx = v8521;

    // 0x1810f55d2: mov r10, rax
    r10 = v8818;

    // 0x1810f55d9: or r9, r10
    r9 = v8828;

    // 0x1810f5614: or r9, rax
    r9 = v8919;

    // 0x1810f5617: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2994;

    // 0x1810f561e: mov rdi, r12
    rdi = v8942;

    // 0x1810f5621: sub rdi, r9
    rdi = v8944;

    // 0x1810f562f: add rdi, r9
    rdi = v8935;

    // 0x1810f5632: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x1810f5636: mov eax, r8d
    rax = t154;

    // 0x1810f5639: or eax, r11d
    rax = t155;

    // 0x1810f563c: add r11d, r8d
    r11 = t156;

    // 0x1810f5645: and r11d, r10d
    r11 = t157;

    // 0x1810f5648: neg eax
    rax = t158;

    // 0x1810f564a: lea r9d, [r8 + rax]
    r9 = t159;

    // 0x1810f564e: add r9d, 0x1ff
    r9 = t160;

    // 0x1810f5655: and r9d, r10d
    r9 = t161;

    // 0x1810f5662: seta r10b
    r10 = t162;

    // 0x1810f566b: seta bl
    rbx = t163;

    // 0x1810f566e: mov eax, r10d
    rax = t164;

    // 0x1810f5671: sub eax, ebx
    rax = t165;

    // 0x1810f5673: mov r11, rax
    r11 = v9076;

    // 0x1810f5676: shl r11, 0x1d
    r11 = t166;

    // 0x1810f567a: or r9, r11
    r9 = t167;

    // 0x1810f567d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v5458;

    // 0x1810f5684: and edx, 7
    rdx = t168;

    // 0x1810f5687: add r10d, edx
    r10 = t169;

    // 0x1810f568d: seta al
    rax = t170;

    // 0x1810f5690: mov r11d, ebx
    r11 = t171;

    // 0x1810f5693: add r11d, edx
    r11 = t172;

    // 0x1810f5696: sete r11b
    r11 = t173;

    // 0x1810f569a: and bl, r11b
    rbx = t174;

    // 0x1810f569d: or bl, al
    rbx = t175;

    // 0x1810f56a2: sbb bl, 0
    rbx = t176;

    // 0x1810f56a5: neg bl
    rbx = t177;

    // 0x1810f56a7: movzx eax, bl
    rax = t178;

    // 0x1810f56aa: shl rax, 0x3a
    rax = t179;

    // 0x1810f56ae: and r9, rcx
    r9 = t180;

    // 0x1810f56b1: mov rdx, rcx
    rdx = v8926;

    // 0x1810f56b4: sub r9, rdi
    r9 = v9192;

    // 0x1810f56b7: add r9, rax
    r9 = t181;

    // 0x1810f56d2: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x1810f56da: sub r11, rdi
    r11 = v9228;

    // 0x1810f56e0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6157;

    // 0x1810f56e4: imul r9, rcx
    r9 = v9209;

    // 0x1810f56e8: sub r11, r9
    r11 = t182;

    // 0x1810f56f5: add rax, r11
    rax = t183;

    // 0x1810f56fc: sub r10, rdi
    r10 = v9230;

    // 0x1810f56ff: sub r10, r9
    r10 = t184;

    // 0x1810f5702: sub r10, rax
    r10 = v9286;

    // 0x1810f570f: add r11, r10
    r11 = t185;

    // 0x1810f571c: imul r10, r12
    r10 = t186;

    // 0x1810f5720: sub r10, rdi
    r10 = v9314;

    // 0x1810f5723: add rdi, r9
    rdi = v9252;

    // 0x1810f5726: sub r10, r9
    r10 = t187;

    // 0x1810f5729: add rdi, rax
    rdi = v9326;

    // 0x1810f572c: sub r10, rax
    r10 = v9334;

    // 0x1810f572f: mov r12, qword ptr [rbp - 0x48]
    r12 = v7234;

    // 0x1810f5737: add rdi, r11
    rdi = v9342;

    // 0x1810f573a: sub r10, r11
    r10 = v9350;

    // 0x1810f5741: add r10, rdi
    r10 = v9364;

    // 0x1810f574b: mov rax, qword ptr [rbp - 0x190]
    rax = v7096;

    // 0x1810f5752: or rax, qword ptr [rbp - 0x198]
    rax = t188;

    // 0x1810f5759: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3022;

    // 0x1810f5760: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v6382;

    // 0x1810f5767: sub rdi, r11
    rdi = v9412;

    // 0x1810f5770: mov r9b, byte ptr [rbp - 1]
    r9 = t189;

    // 0x1810f5774: or r9b, bl
    r9 = t190;

    // 0x1810f5777: or rax, qword ptr [rbp - 0x1a0]
    rax = t191;

    // 0x1810f577e: setne al
    rax = t192;

    // 0x1810f5781: or al, bl
    rax = t193;

    // 0x1810f578a: movzx r10d, al
    r10 = t194;

    // 0x1810f578e: and r10d, ebx
    r10 = t195;

    // 0x1810f579c: mov r9, rcx
    r9 = v9250;

    // 0x1810f57aa: or r10, rsi
    r10 = v8694;

    // 0x1810f57b1: add r10, r11
    r10 = v9414;

    // 0x1810f57bb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3143;

    // 0x1810f57d5: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v5907;

    // 0x1810f57df: mov rdi, r10
    rdi = v9563;

    // 0x1810f57e6: or rcx, rdi
    rcx = v9537;

    // 0x1810f5807: or rcx, rax
    rcx = v9611;

    // 0x1810f580a: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3035;

    // 0x1810f5811: sub r13, rcx
    r13 = t196;

    // 0x1810f5818: add r13, rcx
    r13 = v9627;

    // 0x1810f581b: mov rdx, r11
    rdx = v9531;

    // 0x1810f5821: imul rdx, r9
    rdx = v9658;

    // 0x1810f582b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3115;

    // 0x1810f5834: lea ecx, [rdi + r8]
    rcx = t197;

    // 0x1810f5838: and ecx, r9d
    rcx = t198;

    // 0x1810f583b: mov r10, r8
    r10 = v8977;

    // 0x1810f583e: shr r10, 0x1f
    r10 = t199;

    // 0x1810f5842: mov r11, rdi
    r11 = v9672;

    // 0x1810f5845: mov rsi, rdi
    rsi = v9672;

    // 0x1810f5856: seta dil
    rdi = t200;

    // 0x1810f585a: add r10d, edi
    r10 = t201;

    // 0x1810f585d: add r11d, r10d
    r11 = t201;

    // 0x1810f5860: and r9d, r11d
    r9 = t202;

    // 0x1810f5863: shl r11, 0x1f
    r11 = t203;

    // 0x1810f5867: or rcx, r11
    rcx = t204;

    // 0x1810f586a: shr r8, 0x3e
    r8 = t205;

    // 0x1810f586e: mov rax, rsi
    rax = v9705;

    // 0x1810f5875: add al, r8b
    rax = t206;

    // 0x1810f587b: seta r9b
    r9 = t207;

    // 0x1810f5886: sete r10b
    r10 = t208;

    // 0x1810f588a: and dil, r10b
    rdi = t209;

    // 0x1810f588d: or dil, r9b
    rdi = t210;

    // 0x1810f5890: add dil, al
    rdi = t211;

    // 0x1810f589d: and r10, rcx
    r10 = t212;

    // 0x1810f58a0: movzx eax, dil
    rax = t213;

    // 0x1810f58a4: shl rax, 0x3e
    rax = t214;

    // 0x1810f58a8: or r10, rax
    r10 = t215;

    // 0x1810f58b5: imul rdi, r10
    rdi = t216;

    // 0x1810f58b9: sub r10, r13
    r10 = t217;

    // 0x1810f58bc: sub r10, rdx
    r10 = t218;

    // 0x1810f58c4: sub rdi, r13
    rdi = t219;

    // 0x1810f58c7: sub rdi, rdx
    rdi = t220;

    // 0x1810f58ca: sub rdi, r10
    rdi = v9905;

    // 0x1810f58d5: add rsi, r10
    rsi = v9893;

    // 0x1810f58d8: mov rax, rsi
    rax = v9927;

    // 0x1810f58de: sub rax, rdi
    rax = v9937;

    // 0x1810f58eb: mov r8, qword ptr [rbp - 0x188]
    r8 = v7528;

    // 0x1810f58f2: mov r12, r8
    r12 = v9955;

    // 0x1810f58f5: xor r12, r9
    r12 = v9953;

    // 0x1810f58fc: mov rcx, r12
    rcx = v9966;

    // 0x1810f5903: mov r14, r12
    r14 = v9966;

    // 0x1810f5917: add r11, rax
    r11 = v9995;

    // 0x1810f592b: xor r8, rax
    r8 = v10016;

    // 0x1810f5932: mov rcx, r8
    rcx = v10025;

    // 0x1810f5939: mov r9, r8
    r9 = v10025;

    // 0x1810f5968: mov r12, qword ptr [rbp - 0x40]
    r12 = v7355;

    // 0x1810f5970: sub rcx, rsi
    rcx = v10083;

    // 0x1810f5973: sub rcx, rdi
    rcx = v10093;

    // 0x1810f5976: sub rcx, r11
    rcx = v10101;

    // 0x1810f5990: mov r14, qword ptr [rbp - 0x18]
    r14 = v2831;

    // 0x1810f599d: sub rcx, r10
    rcx = v10146;

    // 0x1810f59a0: mov r10, qword ptr [rbp - 0x98]
    r10 = v7926;

    // 0x1810f59ab: sub rcx, rdi
    rcx = v10154;

    // 0x1810f59ae: sub rcx, r11
    rcx = v10168;

    // 0x1810f59b1: sub rcx, rax
    rcx = v10176;

    // 0x1810f59c1: add rsi, rdi
    rsi = v9921;

    // 0x1810f59c4: add rsi, r11
    rsi = v10089;

    // 0x1810f59c7: add rsi, rax
    rsi = v10164;

    // 0x1810f59ca: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8343;

    // 0x1810f59d2: add rsi, r8
    rsi = v10228;

    // 0x1810f59e9: mov r14, qword ptr [rbp - 0x50]
    r14 = v3048;

    // 0x1810f59ed: sub rax, r14
    rax = v10253;

    // 0x1810f59fd: mov rax, rdx
    rax = v10272;

    // 0x1810f5a04: mov r13, r12
    r13 = v10087;

    // 0x1810f5a15: sub rcx, rax
    rcx = v10290;

    // 0x1810f5a18: sub rdx, rax
    rdx = v10272;

    // 0x1810f5a1b: add rax, r14
    rax = v10260;

    // 0x1810f5a22: add rax, rcx
    rax = v10318;

    // 0x1810f5a25: sub rdx, rcx
    rdx = v10302;

    // 0x1810f5a2c: add rdx, rax
    rdx = v10322;

    // 0x1810f5a40: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3063;

    // 0x1810f5a47: imul rdi, rcx
    rdi = t221;

    // 0x1810f5a4b: mov rdx, qword ptr [rbp - 0x178]
    rdx = v8525;

    // 0x1810f5a52: sub rcx, rdx
    rcx = v10363;

    // 0x1810f5a55: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8546;

    // 0x1810f5a60: sub r15, rsi
    r15 = v8579;

    // 0x1810f5a63: imul r15, qword ptr [rbp - 0x30]
    r15 = v10385;

    // 0x1810f5a6c: add rax, r15
    rax = v10393;

    // 0x1810f5a6f: add r15, rsi
    r15 = v10393;

    // 0x1810f5a72: sub rcx, r15
    rcx = t222;

    // 0x1810f5a7d: add r15, rdx
    r15 = v10407;

    // 0x1810f5a9b: sub rdi, r15
    rdi = t223;

    // 0x1810f5a9e: sub rsi, r15
    rsi = t224;

    // 0x1810f5aa1: add rax, rcx
    rax = v10399;

    // 0x1810f5aa4: sub rdi, rcx
    rdi = v10450;

    // 0x1810f5aa7: sub rsi, rcx
    rsi = v10458;

    // 0x1810f5aaa: mov rcx, rdi
    rcx = v10474;

    // 0x1810f5ab1: sub rsi, rcx
    rsi = v10482;

    // 0x1810f5abe: add rdx, rsi
    rdx = t225;

    // 0x1810f5ac1: add rax, rcx
    rax = v10466;

    // 0x1810f5ac4: sub rdi, rcx
    rdi = v10474;

    // 0x1810f5acb: mov r15, r10
    r15 = v10162;

    // 0x1810f5ace: add rax, rdx
    rax = v10514;

    // 0x1810f5ad1: sub rdi, rdx
    rdi = v10522;

    // 0x1810f5ad8: add rdi, rax
    rdi = v10536;

    // 0x1810f5ae2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3654;

    // 0x1810f5ae9: add rax, rax
    rax = v10575;

    // 0x1810f5aec: mov r11, qword ptr [rbp - 0x90]
    r11 = v3648;

    // 0x1810f5af3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3650;

    // 0x1810f5afe: mov rcx, rsi
    rcx = v10589;

    // 0x1810f5b01: sub rcx, rax
    rcx = v10591;

    // 0x1810f5b1e: mov r8, rax
    r8 = v10612;

    // 0x1810f5b24: add r8, r8
    r8 = v10622;

    // 0x1810f5b27: lea rdx, [rax + rcx]
    rdx = v10612;

    // 0x1810f5b2b: mov rdi, rdx
    rdi = v10637;

    // 0x1810f5b2e: sub rdx, r8
    rdx = v10637;

    // 0x1810f5b31: mov r8, rax
    r8 = v10612;

    // 0x1810f5b61: mov rcx, rax
    rcx = v10612;

    // 0x1810f5b81: or rcx, rdx
    rcx = v10759;

    // 0x1810f5b84: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7660;

    // 0x1810f5b8b: or rax, qword ptr [rbp - 0x110]
    rax = v2964;

    // 0x1810f5b92: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v7869;

    // 0x1810f5b99: or rdi, rax
    rdi = v10798;

    // 0x1810f5b9c: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v7747;

    // 0x1810f5ba3: or rdx, rdi
    rdx = v10807;

    // 0x1810f5bc2: add rdi, qword ptr [rbp - 0x120]
    rdi = t226;

    // 0x1810f5bc9: mov rcx, rbx
    rcx = v10226;

    // 0x1810f5bcc: or rdx, rbx
    rdx = v10816;

    // 0x1810f5bcf: imul rdi, rdx
    rdi = v10835;

    // 0x1810f5bd3: add rdi, rax
    rdi = t227;

    // 0x1810f5bdd: mov rax, qword ptr [rbp - 0x128]
    rax = v3089;

    // 0x1810f5be4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3115;

    // 0x1810f5be8: sub rax, rdi
    rax = v10875;

    // 0x1810f5beb: mov rdx, r13
    rdx = v10286;

    // 0x1810f5bfb: or r8, qword ptr [rbp - 0x48]
    r8 = v10900;

    // 0x1810f5bff: or r8, r15
    r8 = v10907;

    // 0x1810f5c02: or r8, rcx
    r8 = v10914;

    // 0x1810f5c05: imul r8, rax
    r8 = v10879;

    // 0x1810f5c09: add r8, rdi
    r8 = v10928;

    // 0x1810f5c13: mov rax, r14
    rax = v10260;

    // 0x1810f5c16: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3128;

    // 0x1810f5c1a: sub rdi, r14
    rdi = v10953;

    // 0x1810f5c27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7456;

    // 0x1810f5c34: mov rax, rdi
    rax = v10955;

    // 0x1810f5c48: or rcx, rax
    rcx = v11006;

    // 0x1810f5c5d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3102;

    // 0x1810f5c64: sub rax, rcx
    rax = t228;

    // 0x1810f5c6b: add rax, rcx
    rax = v11060;

    // 0x1810f5c8b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3881;

    // 0x1810f5c95: add r8, r8
    r8 = v11105;

    // 0x1810f5c98: lea rdi, [rcx + r13]
    rdi = v11093;

    // 0x1810f5c9c: mov rsi, rdi
    rsi = v11120;

    // 0x1810f5c9f: sub rdi, r8
    rdi = v11120;

    // 0x1810f5cbc: mov r8, rbx
    r8 = v11143;

    // 0x1810f5cc8: mov rdx, r8
    rdx = v11155;

    // 0x1810f5ccf: mov r8, rbx
    r8 = v11143;

    // 0x1810f5cd9: mov r10, qword ptr [rbp - 0x88]
    r10 = v4874;

    // 0x1810f5ce4: mov r14, qword ptr [rbp - 0x10]
    r14 = v4914;

    // 0x1810f5cef: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4896;

    // 0x1810f5d01: mov r11, rdi
    r11 = v11124;

    // 0x1810f5d04: lea r10, [r14 + rdi]
    r10 = v11124;

    // 0x1810f5d0b: mov rdx, r14
    rdx = v11224;

    // 0x1810f5d12: add rdi, rdi
    rdi = v11236;

    // 0x1810f5d15: mov r14, r10
    r14 = v11234;

    // 0x1810f5d18: sub r10, rdi
    r10 = v11234;

    // 0x1810f5d1b: mov rdi, rcx
    rdi = v11093;

    // 0x1810f5d54: or r15, r10
    r15 = v11328;

    // 0x1810f5d65: sub rcx, rax
    rcx = t229;

    // 0x1810f5d70: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11036;

    // 0x1810f5d74: sub rdx, rax
    rdx = t230;

    // 0x1810f5d77: add rax, rcx
    rax = v11074;

    // 0x1810f5d7a: sub rdx, rcx
    rdx = v11418;

    // 0x1810f5d82: add rdx, rax
    rdx = v11426;

    // 0x1810f5d89: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3853;

    // 0x1810f5d92: mov r10, qword ptr [rbp - 0x90]
    r10 = v3648;

    // 0x1810f5d9c: add rcx, rcx
    rcx = v11471;

    // 0x1810f5d9f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3868;

    // 0x1810f5da6: mov rax, rdi
    rax = v11486;

    // 0x1810f5da9: sub rax, rcx
    rax = v11488;

    // 0x1810f5db0: mov r11, rdx
    r11 = v11465;

    // 0x1810f5db3: mov rdx, rsi
    rdx = v11498;

    // 0x1810f5dbd: sub rdx, rcx
    rdx = v11502;

    // 0x1810f5dc9: add rdx, rdx
    rdx = v11534;

    // 0x1810f5dcc: add rsi, rax
    rsi = v11490;

    // 0x1810f5dd6: sub rsi, rdx
    rsi = v11549;

    // 0x1810f5de5: add r13, r11
    r13 = v11500;

    // 0x1810f5de8: mov r12, qword ptr [rbp - 0x80]
    r12 = v3838;

    // 0x1810f5dec: mov r15, qword ptr [rbp - 0x18]
    r15 = v10589;

    // 0x1810f5df0: add r15, r12
    r15 = v11604;

    // 0x1810f5df3: add r15, r13
    r15 = v11596;

    // 0x1810f5df6: add r13, r10
    r13 = v11469;

    // 0x1810f5df9: add r15, rax
    r15 = v11490;

    // 0x1810f5dfc: add r13, rax
    r13 = v11490;

    // 0x1810f5dff: sub r15, rdx
    r15 = v11632;

    // 0x1810f5e02: sub r13, rdx
    r13 = v11640;

    // 0x1810f5e1f: mov rsi, rdx
    rsi = v11675;

    // 0x1810f5e22: add rcx, rcx
    rcx = v11589;

    // 0x1810f5e2c: mov rax, r13
    rax = v11656;

    // 0x1810f5e2f: sub rax, rcx
    rax = v11704;

    // 0x1810f5e39: mov rdx, r12
    rdx = v11604;

    // 0x1810f5e42: sub r9, rcx
    r9 = v11734;

    // 0x1810f5e50: sub r9, r10
    r9 = v11736;

    // 0x1810f5e5e: add r9, r9
    r9 = v11776;

    // 0x1810f5e61: mov r14, qword ptr [rbp - 0x118]
    r14 = v4180;

    // 0x1810f5e68: mov edx, r14d
    rdx = t231;

    // 0x1810f5e72: lea r13, [r15 + rdx]
    r13 = v11794;

    // 0x1810f5e76: sub r15, rcx
    r15 = v11648;

    // 0x1810f5e7d: mov rdx, rsi
    rdx = v11683;

    // 0x1810f5e80: mov r12, rsi
    r12 = v11683;

    // 0x1810f5e83: sub rdx, r11
    rdx = v11819;

    // 0x1810f5e86: add rdx, r15
    rdx = v11823;

    // 0x1810f5e89: mov rax, r15
    rax = v11809;

    // 0x1810f5e8c: sub rax, r10
    rax = v11839;

    // 0x1810f5e93: sub rax, r9
    rax = v11841;

    // 0x1810f5e9b: mov r10, r13
    r10 = v11807;

    // 0x1810f5e9e: sub r10, r11
    r10 = v11877;

    // 0x1810f5ea1: sub r10, rcx
    r10 = v11879;

    // 0x1810f5ea8: add rsi, rsi
    rsi = v11870;

    // 0x1810f5eab: mov r9, qword ptr [rbp - 0x100]
    r9 = v4942;

    // 0x1810f5ebc: lea r13, [r10 + rcx]
    r13 = v11887;

    // 0x1810f5ec0: sub r13, rsi
    r13 = v11929;

    // 0x1810f5ec3: mov rcx, r10
    rcx = v11887;

    // 0x1810f5ec6: sub rcx, rsi
    rcx = v11939;

    // 0x1810f5ed0: add rcx, rcx
    rcx = v11960;

    // 0x1810f5ed7: sub r13, rcx
    r13 = v11931;

    // 0x1810f5eda: mov ecx, r13d
    rcx = t231;

    // 0x1810f5edd: and ecx, 0xf4d85eb0
    rcx = t232;

    // 0x1810f5ee3: add rcx, rcx
    rcx = t233;

    // 0x1810f5eec: add r10, r13
    r10 = t234;

    // 0x1810f5ef3: sub r10, rcx
    r10 = t235;

    // 0x1810f5f00: and r10, r14
    r10 = t236;

    // 0x1810f5f0d: mov r9, qword ptr [rbp - 0x78]
    r9 = v3115;

    // 0x1810f5f14: or rcx, r10
    rcx = v12043;

    // 0x1810f5f21: imul r11, rcx
    r11 = t237;

    // 0x1810f5f25: sub r11, r9
    r11 = v12070;

    // 0x1810f5f2d: add r11, r9
    r11 = v12052;

    // 0x1810f5f37: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11155;

    // 0x1810f5f3b: imul rcx, qword ptr [rbp - 0x138]
    rcx = t238;

    // 0x1810f5f43: imul rbx, qword ptr [rbp - 0x140]
    rbx = t239;

    // 0x1810f5f4b: imul r8, qword ptr [rbp - 0x148]
    r8 = t240;

    // 0x1810f5f53: add r8, rbx
    r8 = t241;

    // 0x1810f5f56: shl r8, 0x12
    r8 = t242;

    // 0x1810f5f5a: add r8, rcx
    r8 = t243;

    // 0x1810f5f61: mov r9, r12
    r9 = v11821;

    // 0x1810f5f67: add rax, rax
    rax = v12155;

    // 0x1810f5f6a: mov r11, rdx
    r11 = v11831;

    // 0x1810f5f6d: sub rdx, rax
    rdx = v11831;

    // 0x1810f5f70: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11224;

    // 0x1810f5f78: mov rdi, rdx
    rdi = v12172;

    // 0x1810f5f7b: add rdx, rcx
    rdx = v12172;

    // 0x1810f5f7e: add rax, rax
    rax = v12184;

    // 0x1810f5f81: mov ebx, r8d
    rbx = t244;

    // 0x1810f5f84: add rbx, rdx
    rbx = t245;

    // 0x1810f5f87: sub rbx, rax
    rbx = v12212;

    // 0x1810f5f8a: mov rsi, rdx
    rsi = v12193;

    // 0x1810f5f8d: sub rsi, rax
    rsi = v12228;

    // 0x1810f5f92: and eax, r8d
    rax = t246;

    // 0x1810f5f95: add rax, rax
    rax = t247;

    // 0x1810f5f98: mov r8, rbx
    r8 = v12220;

    // 0x1810f5f9b: sub rbx, rax
    rbx = t248;

    // 0x1810f5f9e: mov r15, qword ptr [rbp - 0x90]
    r15 = v11656;

    // 0x1810f5fa5: mov rcx, r14
    rcx = v12041;

    // 0x1810f5fab: mov r14, qword ptr [rbp - 0x88]
    r14 = v11706;

    // 0x1810f5fb5: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11736;

    // 0x1810f5fd7: and r13, rcx
    r13 = t249;

    // 0x1810f5fe2: mov rax, r9
    rax = v12153;

    // 0x1810f5fe5: mov r13, r9
    r13 = v12153;

    // 0x1810f6003: and r8, rcx
    r8 = t250;

    // 0x1810f601c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11549;

    // 0x1810f6030: mov r11, qword ptr [rbp - 0xf8]
    r11 = v11498;

    // 0x1810f6045: mov rax, qword ptr [rbp - 0x110]
    rax = v11568;

    // 0x1810f6070: mov r11, r12
    r11 = v12288;

    // 0x1810f607c: mov rax, r13
    rax = v12427;

    // 0x1810f607f: mov r12, r13
    r12 = v12427;

    // 0x1810f60b4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12465;

    // 0x1810f60dd: mov r15, qword ptr [rbp - 0x138]
    r15 = v12508;

    // 0x1810f60ea: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12447;

    // 0x1810f6102: and rbx, rsi
    rbx = t251;

    // 0x1810f6105: mov rsi, qword ptr [rbp - 0x148]
    rsi = v12483;

    // 0x1810f610f: adc r11d, eax
    r11 = t252;

    // 0x1810f6129: adc r12d, r13d
    r12 = t253;

    // 0x1810f612c: sub r12d, r11d
    r12 = t254;

    // 0x1810f612f: shl r12, 0x25
    r12 = t255;

    // 0x1810f6133: or r12, rbx
    r12 = t256;

    // 0x1810f6140: imul rax, r12
    rax = t257;

    // 0x1810f6144: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12086;

    // 0x1810f614b: sub rax, rsi
    rax = v12939;

    // 0x1810f614e: mov r9, qword ptr [rbp - 0x98]
    r9 = v7926;

    // 0x1810f615b: mov r11, qword ptr [rbp - 0x38]
    r11 = t258;

    // 0x1810f6166: seta cl
    rcx = t259;

    // 0x1810f616b: mov r8, qword ptr [rbp - 0x30]
    r8 = t260;

    // 0x1810f6173: seta dl
    rdx = t261;

    // 0x1810f6178: mov r14, qword ptr [rbp - 0x10]
    r14 = v12391;

    // 0x1810f617f: seta bl
    rbx = t262;

    // 0x1810f6182: mov r11, qword ptr [rbp - 0x70]
    r11 = t263;

    // 0x1810f6189: adc ebx, edx
    rbx = t264;

    // 0x1810f6192: adc edi, 0
    rdi = t265;

    // 0x1810f6198: mov r12, qword ptr [rbp - 0x218]
    r12 = v2673;

    // 0x1810f619f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8469;

    // 0x1810f61aa: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8705;

    // 0x1810f61b6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9384;

    // 0x1810f61c2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9512;

    // 0x1810f61ce: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10232;

    // 0x1810f61dd: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10342;

    // 0x1810f61ec: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10556;

    // 0x1810f61fb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10856;

    // 0x1810f620a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10932;

    // 0x1810f6219: adc edi, ecx
    rdi = t266;

    // 0x1810f621b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11446;

    // 0x1810f6227: sub edi, ebx
    rdi = t267;

    // 0x1810f6229: shl rdi, 0x25
    rdi = t268;

    // 0x1810f622d: sub r10, rsi
    r10 = v12043;

    // 0x1810f6230: add r10, rdi
    r10 = t269;

    // 0x1810f6233: sub r10, rax
    r10 = v13225;

    // 0x1810f6236: mov r11, qword ptr [rbp - 0x20]
    r11 = v8343;

    // 0x1810f623e: add r10, rsi
    r10 = v12943;

    // 0x1810f6241: add r10, rax
    r10 = v12955;

    // 0x1810f6256: mov rcx, qword ptr [rbp - 0x200]
    rcx = v7263;

    // 0x1810f625d: sub rax, rcx
    rax = t270;

    // 0x1810f6260: mov r8, qword ptr [rbp - 0x40]
    r8 = v7355;

    // 0x1810f6268: add rax, rcx
    rax = v13276;

    // 0x1810f626b: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v7944;

    // 0x1810f6272: sub rdx, rax
    rdx = t271;

    // 0x1810f627f: add rcx, rdx
    rcx = t272;

    // 0x1810f6282: add rax, qword ptr [rbp - 0x168]
    rax = t273;

    // 0x1810f6293: add rdx, rax
    rdx = t274;

    // 0x1810f629a: add rdx, rcx
    rdx = v13330;

    // 0x1810f62af: mov rax, qword ptr [rbp - 0x210]
    rax = v6791;

    // 0x1810f62b6: imul rcx, rax
    rcx = v13361;

    // 0x1810f62cb: imul rdx, rax
    rdx = v13377;

    // 0x1810f62e1: sub rdx, rax
    rdx = v13379;

    // 0x1810f62f6: sub rdx, rsi
    rdx = v13397;

    // 0x1810f630a: sub rdx, rdi
    rdx = v13419;

    // 0x1810f631e: sub rdx, r8
    rdx = v13441;

    // 0x1810f6332: add rax, rcx
    rax = v13369;

    // 0x1810f6335: add rax, rsi
    rax = v13485;

    // 0x1810f6338: add rax, rdi
    rax = v13493;

    // 0x1810f633b: add rax, r8
    rax = v13501;

    // 0x1810f633e: add rax, r9
    rax = v13509;

    // 0x1810f6358: pop rbp
    rbp = v2057;

    // 0x1803d640e: mov rsp, r12
    rsp = v13060;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13075;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13088;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13101;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13114;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13127;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13140;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13153;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13166;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13188;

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
    rax = v13255;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v13597;

    // 0x180185f4a: mov rdi, rcx
    rdi = v13583;

    // 0x180185f57: mov r15, rcx
    r15 = v13583;

    // 0x180185f5e: mov r13, r15
    r13 = v13747;

    // 0x180185f65: mov rbx, r15
    rbx = v13747;

    // 0x180185f6c: mov r12, r13
    r12 = v13753;

    // 0x180185f74: xor r12, r15
    r12 = v13773;

    // 0x180185f7b: xor r12, rdi
    r12 = v13787;

    // 0x180185f7e: shl rsi, 9
    rsi = t275;

    // 0x180185f82: or rsi, r8
    rsi = t276;

    // 0x180185f99: shr r13, cl
    r13 = 0x0;

    // 0x180185f9c: xor r15, r13
    r15 = v13747;

    // 0x180185fa3: xor r15, rdi
    r15 = v13829;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18018602e: xor r8, rdi
    r8 = v13918;

    // 0x180186031: xor r8, rax
    r8 = v13920;

    // 0x18018603e: imul rax, r12
    rax = 0x0;

    // 0x180186049: sub r9, rax
    r9 = v13940;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee7f = t284;
    *(uint8_t*)0x7fff001fee7e = t285;
    *(uint8_t*)0x7fff001fee7d = t286;
    *(uint8_t*)0x7fff001fee7c = t287;
    *(uint8_t*)0x7fff001fee7b = t288;
    *(uint8_t*)0x7fff001fee7a = t289;
    *(uint8_t*)0x7fff001fee79 = t290;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001feebf = t298;
    *(uint8_t*)0x7fff001feebe = t299;
    *(uint8_t*)0x7fff001feebd = t300;
    *(uint8_t*)0x7fff001feebc = t301;
    *(uint8_t*)0x7fff001feebb = t302;
    *(uint8_t*)0x7fff001feeba = t303;
    *(uint8_t*)0x7fff001feeb9 = t304;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t305;
    *(uint8_t*)0x7fff001feec6 = t306;
    *(uint8_t*)0x7fff001feec5 = t307;
    *(uint8_t*)0x7fff001feec4 = t308;
    *(uint8_t*)0x7fff001feec3 = t309;
    *(uint8_t*)0x7fff001feec2 = t310;
    *(uint8_t*)0x7fff001feec1 = t311;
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
    *(uint8_t*)0x7fff001feee7 = t312;
    *(uint8_t*)0x7fff001feee6 = t313;
    *(uint8_t*)0x7fff001feee5 = t314;
    *(uint8_t*)0x7fff001feee4 = t315;
    *(uint8_t*)0x7fff001feee3 = t316;
    *(uint8_t*)0x7fff001feee2 = t317;
    *(uint8_t*)0x7fff001feee1 = t318;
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
    *(uint8_t*)0x7fff001feeff = t319;
    *(uint8_t*)0x7fff001feefe = t320;
    *(uint8_t*)0x7fff001feefd = t321;
    *(uint8_t*)0x7fff001feefc = t322;
    *(uint8_t*)0x7fff001feefb = t323;
    *(uint8_t*)0x7fff001feefa = t324;
    *(uint8_t*)0x7fff001feef9 = t325;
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
    *(uint8_t*)0x7fff001fef0f = t326;
    *(uint8_t*)0x7fff001fef0e = t327;
    *(uint8_t*)0x7fff001fef0d = t328;
    *(uint8_t*)0x7fff001fef0c = t329;
    *(uint8_t*)0x7fff001fef0b = t330;
    *(uint8_t*)0x7fff001fef0a = t331;
    *(uint8_t*)0x7fff001fef09 = t332;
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
    *(uint8_t*)0x7fff001fef37 = t333;
    *(uint8_t*)0x7fff001fef36 = t334;
    *(uint8_t*)0x7fff001fef35 = t335;
    *(uint8_t*)0x7fff001fef34 = t336;
    *(uint8_t*)0x7fff001fef33 = t337;
    *(uint8_t*)0x7fff001fef32 = t338;
    *(uint8_t*)0x7fff001fef31 = t339;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef7f = t347;
    *(uint8_t*)0x7fff001fef7e = t348;
    *(uint8_t*)0x7fff001fef7d = t349;
    *(uint8_t*)0x7fff001fef7c = t350;
    *(uint8_t*)0x7fff001fef7b = t351;
    *(uint8_t*)0x7fff001fef7a = t352;
    *(uint8_t*)0x7fff001fef79 = t353;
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
    *(uint8_t*)0x7fff001fefbf = t354;
    *(uint8_t*)0x7fff001fefbe = t355;
    *(uint8_t*)0x7fff001fefbd = t356;
    *(uint8_t*)0x7fff001fefbc = t357;
    *(uint8_t*)0x7fff001fefbb = t358;
    *(uint8_t*)0x7fff001fefba = t359;
    *(uint8_t*)0x7fff001fefb9 = t360;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4522: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013e2a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013e2b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810f438e: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810f439d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xe8;
    *(uint8_t*)0x7fff001fecce = 0xfc;
    *(uint8_t*)0x7fff001feccd = 0xa2;
    *(uint8_t*)0x7fff001feccc = 0xf;
    *(uint8_t*)0x7fff001feccb = 0x38;
    *(uint8_t*)0x7fff001fecca = 0x71;
    *(uint8_t*)0x7fff001fecc9 = 0xb8;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1810f43a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1810f43b5: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1810f43d8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf2827c23f9cefe05;

    // 0x1810f43ee: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf2827c23f9cefe06;

    // 0x1810f43f5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2873;

    // 0x1810f4406: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2890;

    // 0x1810f4433: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x96302722ee9989e1;

    // 0x1810f4439: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v2964;

    // 0x1810f444c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x96302722ee9989e2;

    // 0x1810f4454: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t368;
    *(uint8_t*)0x7fff001fed5e = t369;
    *(uint8_t*)0x7fff001fed5d = t370;
    *(uint8_t*)0x7fff001fed5c = t371;
    *(uint8_t*)0x7fff001fed5b = t372;
    *(uint8_t*)0x7fff001fed5a = t373;
    *(uint8_t*)0x7fff001fed59 = t374;
    *(uint64_t*)0x7fff001fed58 = v2994;

    // 0x1810f4463: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint8_t*)0x7fff001fec13 = 0x7f;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xb6;
    *(uint64_t*)0x7fff001fec10 = v3009;

    // 0x1810f446f: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t375;
    *(uint8_t*)0x7fff001fec2e = t376;
    *(uint8_t*)0x7fff001fec2d = t377;
    *(uint8_t*)0x7fff001fec2c = t378;
    *(uint8_t*)0x7fff001fec2b = t379;
    *(uint8_t*)0x7fff001fec2a = t380;
    *(uint8_t*)0x7fff001fec29 = t381;
    *(uint64_t*)0x7fff001fec28 = v3022;

    // 0x1810f447e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v3035;

    // 0x1810f448d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x1810f44a1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t389;
    *(uint8_t*)0x7fff001fed2e = t390;
    *(uint8_t*)0x7fff001fed2d = t391;
    *(uint8_t*)0x7fff001fed2c = t392;
    *(uint8_t*)0x7fff001fed2b = t393;
    *(uint8_t*)0x7fff001fed2a = t394;
    *(uint8_t*)0x7fff001fed29 = t395;
    *(uint64_t*)0x7fff001fed28 = v3063;

    // 0x1810f44b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t396;
    *(uint8_t*)0x7fff001fed16 = t397;
    *(uint8_t*)0x7fff001fed15 = t398;
    *(uint8_t*)0x7fff001fed14 = t399;
    *(uint8_t*)0x7fff001fed13 = t400;
    *(uint8_t*)0x7fff001fed12 = t401;
    *(uint8_t*)0x7fff001fed11 = t402;
    *(uint64_t*)0x7fff001fed10 = v3076;

    // 0x1810f44bf: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3089;

    // 0x1810f44ce: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t403;
    *(uint8_t*)0x7fff001fed06 = t404;
    *(uint8_t*)0x7fff001fed05 = t405;
    *(uint8_t*)0x7fff001fed04 = t406;
    *(uint8_t*)0x7fff001fed03 = t407;
    *(uint8_t*)0x7fff001fed02 = t408;
    *(uint8_t*)0x7fff001fed01 = t409;
    *(uint64_t*)0x7fff001fed00 = v3102;

    // 0x1810f44dd: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3115;

    // 0x1810f44e9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3128;

    // 0x1810f44fb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3143;

    // 0x1810f45ac: mov qword ptr [rbp - 0x218], r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xee;
    *(uint64_t*)0x7fff001fec18 = v2673;

    // 0x1810f45d0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1810f45e1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3359;

    // 0x1810f45f1: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3386;

    // 0x1810f45f9: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3401;

    // 0x1810f4604: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3416;

    // 0x1810f462c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t410;
    *(uint8_t*)0x7fff001fedf6 = t411;
    *(uint8_t*)0x7fff001fedf5 = t412;
    *(uint8_t*)0x7fff001fedf4 = t413;
    *(uint8_t*)0x7fff001fedf3 = t414;
    *(uint8_t*)0x7fff001fedf2 = t415;
    *(uint8_t*)0x7fff001fedf1 = t416;
    *(uint64_t*)0x7fff001fedf0 = v3457;

    // 0x1810f463e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t417;
    *(uint8_t*)0x7fff001fee0e = t418;
    *(uint8_t*)0x7fff001fee0d = t419;
    *(uint8_t*)0x7fff001fee0c = t420;
    *(uint8_t*)0x7fff001fee0b = t421;
    *(uint8_t*)0x7fff001fee0a = t422;
    *(uint8_t*)0x7fff001fee09 = t423;
    *(uint64_t*)0x7fff001fee08 = v3435;

    // 0x1810f4645: cmp r8, 8
    *(bytes<0>*)<sym> = t424;

    // 0x1810f4649: mov ecx, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x1810f464f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v3477;

    // 0x1810f4653: adc ecx, 0
    *(bytes<0>*)<sym> = t433;

    // 0x1810f4667: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3451;

    // 0x1810f4683: cmp rdi, 0xc
    *(bytes<0>*)<sym> = t434;

    // 0x1810f4687: mov esi, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x1810f468a: adc esi, 0
    *(bytes<0>*)<sym> = t436;

    // 0x1810f46aa: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3648;

    // 0x1810f46b1: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3650;

    // 0x1810f46ba: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3654;

    // 0x1810f4707: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4711: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3838;

    // 0x1810f4720: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3853;

    // 0x1810f472f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3868;

    // 0x1810f473a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3881;

    // 0x1810f474a: mov qword ptr [r15 + r9], rax
    *(uint64_t*)0x7fff001fed68 = v3902;

    // 0x1810f474e: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f476b: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4775: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x9f8e;

    // 0x1810f47a8: cmp r14, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t437;

    // 0x1810f47b0: mov eax, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x1810f47b3: adc eax, 0
    *(bytes<0>*)<sym> = t439;

    // 0x1810f47df: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t440;
    *(uint8_t*)0x7fff001fecfe = t441;
    *(uint8_t*)0x7fff001fecfd = t442;
    *(uint8_t*)0x7fff001fecfc = t443;
    *(uint8_t*)0x7fff001fecfb = t444;
    *(uint8_t*)0x7fff001fecfa = t445;
    *(uint8_t*)0x7fff001fecf9 = t446;
    *(uint64_t*)0x7fff001fecf8 = v4117;

    // 0x1810f47e6: mov eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1810f47e8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t448;
    *(uint8_t*)0x7fff001fecee = t449;
    *(uint8_t*)0x7fff001feced = t450;
    *(uint8_t*)0x7fff001fecec = t451;
    *(uint8_t*)0x7fff001feceb = t452;
    *(uint8_t*)0x7fff001fecea = t453;
    *(uint8_t*)0x7fff001fece9 = t454;
    *(uint64_t*)0x7fff001fece8 = v4136;

    // 0x1810f47ef: shr ecx, 0x12
    *(bytes<0>*)<sym> = t455;

    // 0x1810f47f2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v4150;

    // 0x1810f481e: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t463;

    // 0x1810f4824: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t464;
    *(uint8_t*)0x7fff001fed1e = t465;
    *(uint8_t*)0x7fff001fed1d = t466;
    *(uint8_t*)0x7fff001fed1c = t467;
    *(uint8_t*)0x7fff001fed1b = t468;
    *(uint8_t*)0x7fff001fed1a = t469;
    *(uint8_t*)0x7fff001fed19 = t470;
    *(uint64_t*)0x7fff001fed18 = v4180;

    // 0x1810f4855: and ecx, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x1810f485a: and edx, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x1810f4860: and r9d, 0x34e85
    *(bytes<0>*)<sym> = t472;

    // 0x1810f4867: add r9d, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x1810f486a: lea esi, [rax + 0x74e85]
    *(bytes<0>*)<sym> = t474;

    // 0x1810f4870: and esi, r13d
    *(bytes<0>*)<sym> = t475;

    // 0x1810f4873: neg r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1810f487e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4884: cmp ecx, r8d
    *(bytes<0>*)<sym> = v4277;

    // 0x1810f4887: lea ecx, [rax + r9 + 0x74e85]
    *(bytes<0>*)<sym> = t477;

    // 0x1810f4893: sub r15d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x1810f4898: shr eax, 0x12
    *(bytes<0>*)<sym> = t479;

    // 0x1810f489b: lea eax, [rax + r15*2]
    *(bytes<0>*)<sym> = t480;

    // 0x1810f489f: and eax, 0x23b
    *(bytes<0>*)<sym> = t481;

    // 0x1810f48a4: and ecx, r13d
    *(bytes<0>*)<sym> = t482;

    // 0x1810f48a7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v4414;

    // 0x1810f48ab: cmp esi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1810f48b1: cmp esi, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1810f48b8: sub r15d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1810f48bb: shl r15d, 0x13
    *(bytes<0>*)<sym> = t493;

    // 0x1810f48d0: cmp rcx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t494;

    // 0x1810f48d4: mov eax, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x1810f48d7: adc eax, 0
    *(bytes<0>*)<sym> = t495;

    // 0x1810f494e: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4955: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4975: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4981: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4988: lea edx, [r15 + rdx - 0x77180000]
    *(bytes<0>*)<sym> = t496;

    // 0x1810f499b: mov dword ptr [r14 + r15], edx
    *(uint8_t*)0x7fff001fed6b = t497;
    *(uint8_t*)0x7fff001fed6a = t498;
    *(uint8_t*)0x7fff001fed69 = t499;
    *(uint32_t*)0x7fff001fed68 = v4755;

    // 0x1810f49c7: cmp r8, 0x18
    *(bytes<0>*)<sym> = t500;

    // 0x1810f49cf: mov eax, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x1810f49d2: adc eax, 0
    *(bytes<0>*)<sym> = t502;

    // 0x1810f49f1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4874;

    // 0x1810f4a03: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4896;

    // 0x1810f4a0d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4914;

    // 0x1810f4a4c: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4942;

    // 0x1810f4a9c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4aa2: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4ac0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4ac6: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xa335;

    // 0x1810f4ae2: mov dword ptr [r8 + rdx], eax
    *(uint32_t*)0x7fff001fed68 = 0x5788a335;

    // 0x1810f4b28: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = t503;

    // 0x1810f4b2c: adc r13d, 0
    *(bytes<0>*)<sym> = t504;

    // 0x1810f4b76: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed6f = t505;
    *(uint8_t*)0x7fff001fed6e = t506;
    *(uint8_t*)0x7fff001fed6d = t507;
    *(uint8_t*)0x7fff001fed6c = t508;
    *(uint8_t*)0x7fff001fed6b = t509;
    *(uint8_t*)0x7fff001fed6a = t510;
    *(uint8_t*)0x7fff001fed69 = t511;
    *(uint64_t*)0x7fff001fed68 = v5402;

    // 0x1810f4b7f: mov eax, edx
    *(bytes<0>*)<sym> = t512;

    // 0x1810f4b81: and eax, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1810f4b83: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = t514;
    *(uint8_t*)0x7fff001fecd6 = t515;
    *(uint8_t*)0x7fff001fecd5 = t516;
    *(uint8_t*)0x7fff001fecd4 = t517;
    *(uint32_t*)0x7fff001fecd4 = v5426;

    // 0x1810f4b8e: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t518;

    // 0x1810f4b91: and esi, edi
    *(bytes<0>*)<sym> = t519;

    // 0x1810f4b9d: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = t520;
    *(uint8_t*)0x7fff001fec56 = t521;
    *(uint8_t*)0x7fff001fec55 = t522;
    *(uint8_t*)0x7fff001fec54 = t523;
    *(uint8_t*)0x7fff001fec53 = t524;
    *(uint8_t*)0x7fff001fec52 = t525;
    *(uint8_t*)0x7fff001fec51 = t526;
    *(uint64_t*)0x7fff001fec50 = v5458;

    // 0x1810f4ba6: cmp esi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1810f4bab: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t528;

    // 0x1810f4baf: lea edx, [rcx + rdi]
    *(bytes<0>*)<sym> = t529;

    // 0x1810f4bc3: not edx
    *(bytes<0>*)<sym> = t530;

    // 0x1810f4bc5: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t531;

    // 0x1810f4bce: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t532;

    // 0x1810f4be0: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x1810f4cfe: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5885;

    // 0x1810f4d0f: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5907;

    // 0x1810f4d38: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4d4a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1810f4d56: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4d68: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f4d96: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6157;

    // 0x1810f4de8: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6259;

    // 0x1810f4f01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6eb822c53988ffef;

    // 0x1810f4f18: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6382;

    // 0x1810f4f50: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa9224ef74c91a2d4;

    // 0x1810f4f57: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1810f4f9c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x86608931cc402522;

    // 0x1810f4fa2: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1810f4fbb: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6791;

    // 0x1810f503b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t535;
    *(uint8_t*)0x7fff001fec96 = t536;
    *(uint8_t*)0x7fff001fec95 = t537;
    *(uint8_t*)0x7fff001fec94 = t538;
    *(uint8_t*)0x7fff001fec93 = t539;
    *(uint8_t*)0x7fff001fec92 = t540;
    *(uint8_t*)0x7fff001fec91 = t541;
    *(uint64_t*)0x7fff001fec90 = v6936;

    // 0x1810f5081: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t542;
    *(uint8_t*)0x7fff001fec9e = t543;
    *(uint8_t*)0x7fff001fec9d = t544;
    *(uint8_t*)0x7fff001fec9c = t545;
    *(uint8_t*)0x7fff001fec9b = t546;
    *(uint8_t*)0x7fff001fec9a = t547;
    *(uint8_t*)0x7fff001fec99 = t548;
    *(uint64_t*)0x7fff001fec98 = v7016;

    // 0x1810f50c7: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t549;
    *(uint8_t*)0x7fff001feca6 = t550;
    *(uint8_t*)0x7fff001feca5 = t551;
    *(uint8_t*)0x7fff001feca4 = t552;
    *(uint8_t*)0x7fff001feca3 = t553;
    *(uint8_t*)0x7fff001feca2 = t554;
    *(uint8_t*)0x7fff001feca1 = t555;
    *(uint64_t*)0x7fff001feca0 = v7096;

    // 0x1810f50d6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x9e;

    // 0x1810f50e1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7135;

    // 0x1810f512f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7234;

    // 0x1810f513d: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t556;
    *(uint8_t*)0x7fff001fec36 = t557;
    *(uint8_t*)0x7fff001fec35 = t558;
    *(uint8_t*)0x7fff001fec34 = t559;
    *(uint8_t*)0x7fff001fec33 = t560;
    *(uint8_t*)0x7fff001fec32 = t561;
    *(uint8_t*)0x7fff001fec31 = t562;
    *(uint64_t*)0x7fff001fec30 = v7263;

    // 0x1810f5147: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v6821;

    // 0x1810f5185: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7355;

    // 0x1810f51ab: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7389;

    // 0x1810f51c8: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7436;

    // 0x1810f51d6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7456;

    // 0x1810f51dd: cmp r9, rax
    *(bytes<0>*)<sym> = v7474;

    // 0x1810f51e3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810f5260: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7660;

    // 0x1810f52a8: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7747;

    // 0x1810f52c3: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7528;

    // 0x1810f52fe: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5304: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7869;

    // 0x1810f5345: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0xa7;
    *(uint8_t*)0x7fff001fec3e = 0x8d;
    *(uint8_t*)0x7fff001fec3d = 0x4a;
    *(uint8_t*)0x7fff001fec3c = 0xa5;
    *(uint8_t*)0x7fff001fec3b = 0xd9;
    *(uint8_t*)0x7fff001fec3a = 0x81;
    *(uint8_t*)0x7fff001fec39 = 0x27;
    *(uint64_t*)0x7fff001fec38 = v7944;

    // 0x1810f5418: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7926;

    // 0x1810f5465: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa18d3e07f0967210;

    // 0x1810f54e2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8343;

    // 0x1810f54e9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x6a;
    *(uint8_t*)0x7fff001fed8d = 0x83;
    *(uint8_t*)0x7fff001fed8c = 0xab;
    *(uint8_t*)0x7fff001fed8b = 0x4c;
    *(uint8_t*)0x7fff001fed8a = 0x36;
    *(uint8_t*)0x7fff001fed89 = 0xef;
    *(uint64_t*)0x7fff001fed88 = v8469;

    // 0x1810f54f9: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1810f5534: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8525;

    // 0x1810f5563: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8639;

    // 0x1810f5588: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t563;
    *(uint8_t*)0x7fff001fed66 = t564;
    *(uint8_t*)0x7fff001fed65 = t565;
    *(uint8_t*)0x7fff001fed64 = t566;
    *(uint8_t*)0x7fff001fed63 = t567;
    *(uint8_t*)0x7fff001fed62 = t568;
    *(uint8_t*)0x7fff001fed61 = t569;
    *(uint64_t*)0x7fff001fed60 = v8705;

    // 0x1810f55bf: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810f55c7: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810f55e1: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f55f6: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5628: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8546;

    // 0x1810f5636: mov eax, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x1810f5639: or eax, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x1810f563c: add r11d, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x1810f5645: and r11d, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x1810f5648: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x1810f564a: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t575;

    // 0x1810f564e: add r9d, 0x1ff
    *(bytes<0>*)<sym> = t576;

    // 0x1810f5655: and r9d, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1810f565b: cmp dword ptr [rbp - 0x15c], r11d
    *(bytes<0>*)<sym> = t578;

    // 0x1810f5668: cmp r9d, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x1810f566e: mov eax, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x1810f5671: sub eax, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1810f5684: and edx, 7
    *(bytes<0>*)<sym> = t582;

    // 0x1810f5687: add r10d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x1810f568a: cmp eax, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x1810f5690: mov r11d, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x1810f5693: add r11d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1810f569f: cmp r10d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1810f56a7: movzx eax, bl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x1810f5744: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t590;
    *(uint8_t*)0x7fff001fed5e = t591;
    *(uint8_t*)0x7fff001fed5d = t592;
    *(uint8_t*)0x7fff001fed5c = t593;
    *(uint8_t*)0x7fff001fed5b = t594;
    *(uint8_t*)0x7fff001fed5a = t595;
    *(uint8_t*)0x7fff001fed59 = t596;
    *(uint64_t*)0x7fff001fed58 = v9384;

    // 0x1810f5787: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x9f;

    // 0x1810f578a: movzx r10d, al
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x1810f578e: and r10d, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x1810f57b4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9512;

    // 0x1810f57cf: cmp ecx, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f57e9: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5834: lea ecx, [rdi + r8]
    *(bytes<0>*)<sym> = t570;

    // 0x1810f5838: and ecx, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x1810f5854: cmp eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1810f585a: add r10d, edi
    *(bytes<0>*)<sym> = t602;

    // 0x1810f5860: and r9d, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x1810f5878: cmp r14d, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x1810f587f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t605;

    // 0x1810f58a0: movzx eax, dil
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x1810f59d5: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10232;

    // 0x1810f5a2f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10342;

    // 0x1810f5adb: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t608;
    *(uint8_t*)0x7fff001fed2e = t609;
    *(uint8_t*)0x7fff001fed2d = t610;
    *(uint8_t*)0x7fff001fed2c = t611;
    *(uint8_t*)0x7fff001fed2b = t612;
    *(uint8_t*)0x7fff001fed2a = t613;
    *(uint8_t*)0x7fff001fed29 = t614;
    *(uint64_t*)0x7fff001fed28 = v10556;

    // 0x1810f5b47: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10589;

    // 0x1810f5b4b: cmp r11, rsi
    *(bytes<0>*)<sym> = v10585;

    // 0x1810f5b52: cmp rsi, rcx
    *(bytes<0>*)<sym> = v10589;

    // 0x1810f5b6f: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5b78: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5bd6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t615;
    *(uint8_t*)0x7fff001fed16 = t616;
    *(uint8_t*)0x7fff001fed15 = t617;
    *(uint8_t*)0x7fff001fed14 = t618;
    *(uint8_t*)0x7fff001fed13 = t619;
    *(uint8_t*)0x7fff001fed12 = t620;
    *(uint8_t*)0x7fff001fed11 = t621;
    *(uint64_t*)0x7fff001fed10 = v10856;

    // 0x1810f5c0c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v10932;

    // 0x1810f5c23: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810f5c3a: cmp rax, qword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = v11006;

    // 0x1810f5c4b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11036;

    // 0x1810f5ccb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v11155;

    // 0x1810f5d0e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11224;

    // 0x1810f5d31: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5d3d: cmp r10, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5d44: cmp r14, rdx
    *(bytes<0>*)<sym> = v11297;

    // 0x1810f5d4a: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f5d85: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v11446;

    // 0x1810f5db6: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11498;

    // 0x1810f5dc0: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11515;

    // 0x1810f5dcf: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11549;

    // 0x1810f5dd9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11568;

    // 0x1810f5e25: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11656;

    // 0x1810f5e32: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11706;

    // 0x1810f5e49: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11736;

    // 0x1810f5e53: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v11757;

    // 0x1810f5e68: mov edx, r14d
    *(bytes<0>*)<sym> = t629;

    // 0x1810f5e6b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t630;
    *(uint8_t*)0x7fff001fed76 = t631;
    *(uint8_t*)0x7fff001fed75 = t632;
    *(uint8_t*)0x7fff001fed74 = t633;
    *(uint8_t*)0x7fff001fed73 = t634;
    *(uint8_t*)0x7fff001fed72 = t635;
    *(uint8_t*)0x7fff001fed71 = t636;
    *(uint64_t*)0x7fff001fed70 = v11794;

    // 0x1810f5e8f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11841;

    // 0x1810f5ea4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t637;
    *(uint8_t*)0x7fff001fee06 = t638;
    *(uint8_t*)0x7fff001fee05 = t639;
    *(uint8_t*)0x7fff001fee04 = t640;
    *(uint8_t*)0x7fff001fee03 = t634;
    *(uint8_t*)0x7fff001fee02 = t635;
    *(uint8_t*)0x7fff001fee01 = t636;
    *(uint64_t*)0x7fff001fee00 = v11887;

    // 0x1810f5eb5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11916;

    // 0x1810f5ec9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t641;
    *(uint8_t*)0x7fff001fee1e = t642;
    *(uint8_t*)0x7fff001fee1d = t643;
    *(uint8_t*)0x7fff001fee1c = t644;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v11941;

    // 0x1810f5ed3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t634;
    *(uint8_t*)0x7fff001fedfa = t635;
    *(uint8_t*)0x7fff001fedf9 = t636;
    *(uint64_t*)0x7fff001fedf8 = v11931;

    // 0x1810f5edd: and ecx, 0xf4d85eb0
    *(bytes<0>*)<sym> = t649;

    // 0x1810f5eef: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t650;
    *(uint8_t*)0x7fff001fedc6 = t651;
    *(uint8_t*)0x7fff001fedc5 = t652;
    *(uint8_t*)0x7fff001fedc4 = t653;
    *(uint8_t*)0x7fff001fedc3 = t654;
    *(uint8_t*)0x7fff001fedc2 = t655;
    *(uint8_t*)0x7fff001fedc1 = t656;
    *(uint64_t*)0x7fff001fedc0 = v12014;

    // 0x1810f5f30: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12086;

    // 0x1810f5f5d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11860;

    // 0x1810f5f81: mov ebx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x1810f5f92: and eax, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x1810f5fbf: and qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = 0x0;

    // 0x1810f5fc3: and qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = 0x0;

    // 0x1810f5fc7: and qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = 0x0;

    // 0x1810f5fcb: and qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t659;
    *(uint8_t*)0x7fff001fedfe = t660;
    *(uint8_t*)0x7fff001fedfd = t661;
    *(uint8_t*)0x7fff001fedfc = t662;
    *(uint8_t*)0x7fff001fedfb = t663;
    *(uint8_t*)0x7fff001fedfa = t664;
    *(uint8_t*)0x7fff001fedf9 = t665;
    *(uint64_t*)0x7fff001fedf8 = t258;

    // 0x1810f5fcf: and qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = t260;

    // 0x1810f5fd3: and qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t673;
    *(uint8_t*)0x7fff001fee1e = t674;
    *(uint8_t*)0x7fff001fee1d = t675;
    *(uint8_t*)0x7fff001fee1c = t676;
    *(uint8_t*)0x7fff001fee1b = t677;
    *(uint8_t*)0x7fff001fee1a = t678;
    *(uint8_t*)0x7fff001fee19 = t679;
    *(uint64_t*)0x7fff001fee18 = t680;

    // 0x1810f5fda: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t681;
    *(uint8_t*)0x7fff001fee26 = t682;
    *(uint8_t*)0x7fff001fee25 = t683;
    *(uint8_t*)0x7fff001fee24 = t684;
    *(uint8_t*)0x7fff001fee23 = t685;
    *(uint8_t*)0x7fff001fee22 = t686;
    *(uint8_t*)0x7fff001fee21 = t687;
    *(uint64_t*)0x7fff001fee20 = v12391;

    // 0x1810f5fde: and qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t688;
    *(uint8_t*)0x7fff001fedc6 = t689;
    *(uint8_t*)0x7fff001fedc5 = t690;
    *(uint8_t*)0x7fff001fedc4 = t691;
    *(uint8_t*)0x7fff001fedc3 = t692;
    *(uint8_t*)0x7fff001fedc2 = t693;
    *(uint8_t*)0x7fff001fedc1 = t694;
    *(uint64_t*)0x7fff001fedc0 = t263;

    // 0x1810f5feb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xf4;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0x5e;
    *(uint64_t*)0x7fff001fede0 = v12429;

    // 0x1810f5ff2: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xf4;
    *(uint8_t*)0x7fff001fecf2 = 0xd8;
    *(uint8_t*)0x7fff001fecf1 = 0x5e;
    *(uint64_t*)0x7fff001fecf0 = v12447;

    // 0x1810f5ffc: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xd8;
    *(uint8_t*)0x7fff001feda9 = 0x5e;
    *(uint64_t*)0x7fff001feda8 = v12465;

    // 0x1810f6006: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t695;
    *(uint8_t*)0x7fff001fecee = t696;
    *(uint8_t*)0x7fff001feced = t697;
    *(uint8_t*)0x7fff001fecec = t698;
    *(uint8_t*)0x7fff001feceb = t699;
    *(uint8_t*)0x7fff001fecea = t700;
    *(uint8_t*)0x7fff001fece9 = t701;
    *(uint64_t*)0x7fff001fece8 = v12483;

    // 0x1810f6013: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xf4;
    *(uint8_t*)0x7fff001fecfa = 0xd8;
    *(uint8_t*)0x7fff001fecf9 = 0x5e;
    *(uint64_t*)0x7fff001fecf8 = v12508;

    // 0x1810f6023: cmp qword ptr [rbp - 0xa0], rsi
    *(bytes<0>*)<sym> = v3868;

    // 0x1810f6037: cmp qword ptr [rbp - 0x130], r11
    *(bytes<0>*)<sym> = v11515;

    // 0x1810f604c: cmp rax, qword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = v12571;

    // 0x1810f6059: cmp rax, rsi
    *(bytes<0>*)<sym> = v12571;

    // 0x1810f6060: cmp r15, r14
    *(bytes<0>*)<sym> = v12270;

    // 0x1810f6066: cmp r11, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = v12552;

    // 0x1810f6073: cmp r12, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = v12288;

    // 0x1810f608d: cmp qword ptr [rbp - 0x150], rdi
    *(bytes<0>*)<sym> = v3650;

    // 0x1810f609b: cmp qword ptr [rbp - 0x60], r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f60aa: cmp r11, rdi
    *(bytes<0>*)<sym> = v12712;

    // 0x1810f60bb: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f60e4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f60f1: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f610c: cmp rsi, rbx
    *(bytes<0>*)<sym> = t702;

    // 0x1810f610f: adc r11d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x1810f611b: cmp rdx, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810f6126: cmp rsi, r15
    *(bytes<0>*)<sym> = t704;

    // 0x1810f6129: adc r12d, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x1810f612c: sub r12d, r11d
    *(bytes<0>*)<sym> = t706;

    // 0x1810f615f: cmp qword ptr [rbp - 0x118], r11
    *(bytes<0>*)<sym> = t707;

    // 0x1810f616f: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = t708;

    // 0x1810f617c: cmp r14, r11
    *(bytes<0>*)<sym> = t709;

    // 0x1810f6186: cmp r11, r10
    *(bytes<0>*)<sym> = t710;

    // 0x1810f6189: adc ebx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x1810f618b: cmp r8, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t712;

    // 0x1810f6192: adc edi, 0
    *(bytes<0>*)<sym> = t713;

    // 0x1810f6195: cmp r11, r14
    *(bytes<0>*)<sym> = t714;

    // 0x1810f61a6: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xa2;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0x4c;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v13062;

    // 0x1810f61b1: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t715;
    *(uint8_t*)0x7fff001fee4e = t716;
    *(uint8_t*)0x7fff001fee4d = t717;
    *(uint8_t*)0x7fff001fee4c = t718;
    *(uint8_t*)0x7fff001fee4b = t719;
    *(uint8_t*)0x7fff001fee4a = t720;
    *(uint8_t*)0x7fff001fee49 = t721;
    *(uint64_t*)0x7fff001fee48 = v13075;

    // 0x1810f61bd: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t722;
    *(uint8_t*)0x7fff001fee7e = t723;
    *(uint8_t*)0x7fff001fee7d = t724;
    *(uint8_t*)0x7fff001fee7c = t725;
    *(uint8_t*)0x7fff001fee7b = t726;
    *(uint8_t*)0x7fff001fee7a = t727;
    *(uint8_t*)0x7fff001fee79 = t728;
    *(uint64_t*)0x7fff001fee78 = v13088;

    // 0x1810f61c9: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13101;

    // 0x1810f61d5: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13114;

    // 0x1810f61e4: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13127;

    // 0x1810f61f3: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t729;
    *(uint8_t*)0x7fff001fef0e = t730;
    *(uint8_t*)0x7fff001fef0d = t731;
    *(uint8_t*)0x7fff001fef0c = t732;
    *(uint8_t*)0x7fff001fef0b = t733;
    *(uint8_t*)0x7fff001fef0a = t734;
    *(uint8_t*)0x7fff001fef09 = t735;
    *(uint64_t*)0x7fff001fef08 = v13140;

    // 0x1810f6202: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t736;
    *(uint8_t*)0x7fff001fef36 = t737;
    *(uint8_t*)0x7fff001fef35 = t738;
    *(uint8_t*)0x7fff001fef34 = t739;
    *(uint8_t*)0x7fff001fef33 = t740;
    *(uint8_t*)0x7fff001fef32 = t741;
    *(uint8_t*)0x7fff001fef31 = t742;
    *(uint64_t*)0x7fff001fef30 = v13153;

    // 0x1810f6211: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13166;

    // 0x1810f6219: adc edi, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1810f621f: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t744;
    *(uint8_t*)0x7fff001fef66 = t745;
    *(uint8_t*)0x7fff001fef65 = t746;
    *(uint8_t*)0x7fff001fef64 = t747;
    *(uint8_t*)0x7fff001fef63 = t748;
    *(uint8_t*)0x7fff001fef62 = t749;
    *(uint8_t*)0x7fff001fef61 = t750;
    *(uint64_t*)0x7fff001fef60 = v13188;

    // 0x1810f6227: sub edi, ebx
    *(bytes<0>*)<sym> = t751;

    // 0x1810f6244: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13255;

    // 0x1810f629d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v13342;

    // 0x1803d6411: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803d6416;

    // 0x1803d641e: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803d6423;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t759;
    *(uint8_t*)0x7fff001feff6 = t760;
    *(uint8_t*)0x7fff001feff5 = t761;
    *(uint8_t*)0x7fff001feff4 = t762;
    *(uint8_t*)0x7fff001feff3 = t763;
    *(uint8_t*)0x7fff001feff2 = t764;
    *(uint8_t*)0x7fff001feff1 = t765;
    *(uint64_t*)0x7fff001feff0 = v13591;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t766;
    *(uint8_t*)0x7fff001fefee = t767;
    *(uint8_t*)0x7fff001fefed = t768;
    *(uint8_t*)0x7fff001fefec = t769;
    *(uint8_t*)0x7fff001fefeb = t770;
    *(uint8_t*)0x7fff001fefea = t771;
    *(uint8_t*)0x7fff001fefe9 = t772;
    *(uint64_t*)0x7fff001fefe8 = v13595;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t773;
    *(uint8_t*)0x7fff001fefe6 = t774;
    *(uint8_t*)0x7fff001fefe5 = t775;
    *(uint8_t*)0x7fff001fefe4 = t776;
    *(uint8_t*)0x7fff001fefe3 = t777;
    *(uint8_t*)0x7fff001fefe2 = t778;
    *(uint8_t*)0x7fff001fefe1 = t779;
    *(uint64_t*)0x7fff001fefe0 = v13615;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13605;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t780;
    *(uint8_t*)0x7fff001fefd6 = t781;
    *(uint8_t*)0x7fff001fefd5 = t782;
    *(uint8_t*)0x7fff001fefd4 = t783;
    *(uint8_t*)0x7fff001fefd3 = t784;
    *(uint8_t*)0x7fff001fefd2 = t785;
    *(uint8_t*)0x7fff001fefd1 = t786;
    *(uint64_t*)0x7fff001fefd0 = v13611;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t787;
    *(uint8_t*)0x7fff001fefce = t788;
    *(uint8_t*)0x7fff001fefcd = t789;
    *(uint8_t*)0x7fff001fefcc = t790;
    *(uint8_t*)0x7fff001fefcb = t791;
    *(uint8_t*)0x7fff001fefca = t792;
    *(uint8_t*)0x7fff001fefc9 = t793;
    *(uint64_t*)0x7fff001fefc8 = v13569;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t794;
    *(uint8_t*)0x7fff001fefc6 = t795;
    *(uint8_t*)0x7fff001fefc5 = t796;
    *(uint8_t*)0x7fff001fefc4 = t797;
    *(uint8_t*)0x7fff001fefc3 = t798;
    *(uint8_t*)0x7fff001fefc2 = t799;
    *(uint8_t*)0x7fff001fefc1 = t800;
    *(uint64_t*)0x7fff001fefc0 = v13603;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a5808580: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
